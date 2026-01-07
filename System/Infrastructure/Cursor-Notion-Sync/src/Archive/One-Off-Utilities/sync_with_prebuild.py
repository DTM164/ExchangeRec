#!/usr/bin/env python3
"""
Two-phase sync: Pre-build folder structure, then sync files.
Avoids API call timeouts by building hierarchy first.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, get_file_metadata, get_file_mtime,
    file_changed, sync_file, BASE_PATH, path_has_z_folder, 
    is_z_input_file, get_nested_parent_page, get_or_create_folder_page
)

def prebuild_folder_structure(config, all_files):
    """Pre-build all folder pages to avoid timeouts during sync."""
    print("=" * 60)
    print("Phase 1: Pre-building Folder Structure")
    print("=" * 60)
    print()
    
    # Collect unique folder paths
    folder_paths = set()
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        parts = relative_path.parts[:-1]  # Exclude filename
        
        # Build folder path incrementally
        for i in range(1, len(parts) + 1):
            folder_path = Path(*parts[:i])
            folder_paths.add(folder_path)
    
    print(f"Found {len(folder_paths)} unique folder paths to create")
    print()
    
    # Sort by depth (shallow first)
    folder_paths = sorted(folder_paths, key=lambda p: len(p.parts))
    
    # Pre-build folders
    created = 0
    existing = 0
    errors = 0
    
    root_folder_pages = config.get('root_folder_pages', {})
    brand_root_pages = config.get('brand_root_pages', {})
    
    for folder_path in folder_paths:
        parts = folder_path.parts
        
        # Find root
        root_page_id = None
        start_index = 0
        
        if len(parts) >= 1 and parts[0] in brand_root_pages:
            root_page_id = brand_root_pages[parts[0]]
            start_index = 1
        else:
            for i, part in enumerate(parts):
                if part in root_folder_pages:
                    root_page_id = root_folder_pages[part]
                    start_index = i + 1
                    break
            
            if not root_page_id and len(parts) >= 2 and parts[0] == "XBTO AI":
                if parts[1] in root_folder_pages:
                    root_page_id = root_folder_pages[parts[1]]
                    start_index = 2
        
        if not root_page_id:
            continue
        
        # Build hierarchy
        current_parent = root_page_id
        remaining = parts[start_index:]
        
        for folder_name in remaining:
            if folder_name.startswith('.') or folder_name == '__pycache__':
                continue
            
            try:
                folder_id = get_or_create_folder_page(config, folder_name, current_parent, create_missing=True)
                if folder_id:
                    current_parent = folder_id
                    created += 1
                    if created <= 10:
                        print(f"  [{created}] Created/verified: {'/'.join(parts[:parts.index(folder_name)+1])}")
                else:
                    existing += 1
            except Exception as e:
                errors += 1
                print(f"  ✗ Error creating {folder_name}: {e}")
    
    print()
    print(f"✓ Pre-build complete: {created} folders created/verified, {existing} existing, {errors} errors")
    print()
    return created, errors

def main():
    print("=" * 60)
    print("Two-Phase Sync: Pre-build + Sync")
    print("=" * 60)
    print()
    
    # Load config
    config_file = None
    if '--config' in sys.argv:
        idx = sys.argv.index('--config')
        if idx + 1 < len(sys.argv):
            config_file = sys.argv[idx + 1]
    
    config = load_config(config_file)
    workspace = config.get('workspace', 'unknown')
    print(f"ℹ Using config for workspace: {workspace}")
    print()
    
    # Test connection
    if not test_notion_connection(config):
        sys.exit(1)
    
    manifest = ManifestManager()
    
    # Find all files
    all_files = find_files_to_sync(config)
    print(f"ℹ Found {len(all_files)} total files in sync scope")
    print()
    
    # Phase 1: Pre-build folder structure
    created, errors = prebuild_folder_structure(config, all_files)
    
    if errors > 0:
        print(f"⚠ {errors} folder creation errors - sync may fail")
        response = input("Continue anyway? (yes/no): ")
        if response.lower() != 'yes':
            return
    
    # Phase 2: Filter changed files (manifest only, no API)
    print("=" * 60)
    print("Phase 2: Filtering Changed Files")
    print("=" * 60)
    print()
    
    changed_files = []
    manifest_data = manifest.data.get("files", {})
    
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        relative_key = str(relative_path)
        
        if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
            continue
        if not file_path.exists():
            continue
        
        file_state = manifest_data.get(relative_key)
        
        if not file_state or file_state.get('status') != 'synced':
            changed_files.append(file_path)
        else:
            current_mtime = get_file_mtime(file_path)
            stored_mtime = file_state.get('mtime')
            if current_mtime and stored_mtime and abs(current_mtime - stored_mtime) < 0.001:
                continue
            metadata = get_file_metadata(file_path)
            if file_changed(metadata, file_state):
                changed_files.append(file_path)
    
    if not changed_files:
        print("✓ No files need syncing")
        return
    
    print(f"Files to sync: {len(changed_files)}")
    print()
    
    if '--yes' not in sys.argv:
        response = input(f"Sync {len(changed_files)} files? (yes/no): ")
        if response.lower() != 'yes':
            return
    
    # Phase 3: Sync files (folders already exist, should be fast)
    print()
    print("=" * 60)
    print(f"Phase 3: Syncing {len(changed_files)} Files")
    print("=" * 60)
    print()
    
    from cursor_to_notion_sync import SyncLock
    import time
    
    success_count = 0
    error_count = 0
    start_time = time.time()
    
    try:
        with SyncLock():
            for idx, file_path in enumerate(changed_files, 1):
                relative_path = Path(file_path).relative_to(BASE_PATH)
                elapsed = time.time() - start_time
                
                print(f"[{idx}/{len(changed_files)}] {relative_path}")
                sys.stdout.flush()
                
                try:
                    metadata = get_file_metadata(file_path)
                    result = sync_file(config, manifest, file_path, dry_run=False, metadata=metadata)
                    if result:
                        success_count += 1
                    else:
                        error_count += 1
                except Exception as e:
                    error_count += 1
                    print(f"   ✗ Error: {e}")
                    sys.stdout.flush()
    except KeyboardInterrupt:
        print("\n⚠ Interrupted")
        manifest.save()
        sys.exit(1)
    
    manifest.save()
    
    print()
    print("=" * 60)
    print(f"Complete: {success_count} synced, {error_count} errors")
    print("=" * 60)

if __name__ == "__main__":
    main()

