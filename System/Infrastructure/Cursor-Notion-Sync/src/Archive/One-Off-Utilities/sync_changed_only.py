#!/usr/bin/env python3
"""
Fast sync that only processes changed files.
Uses status check to filter files before syncing.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, get_file_metadata, file_changed,
    get_file_mtime, sync_file, BASE_PATH
)

def get_changed_files_only(config, manifest, all_files):
    """Filter files to only those that need syncing."""
    changed_files = []
    manifest_data = manifest.data.get("files", {})
    
    print("Filtering files to sync (checking what changed)...")
    print()
    
    for idx, file_path in enumerate(all_files, 1):
        relative_path = Path(file_path).relative_to(BASE_PATH)
        relative_key = str(relative_path)
        
        # Skip excluded files
        from cursor_to_notion_sync import path_has_z_folder, is_z_input_file
        if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
            continue
        
        # Skip files that don't exist
        if not file_path.exists():
            continue
        
        file_state = manifest_data.get(relative_key)
        
        if not file_state:
            # Not synced - needs sync
            changed_files.append(file_path)
            if len(changed_files) <= 10:
                print(f"  [{len(changed_files)}] NEW: {relative_path}")
        else:
            # Check if changed using fast mtime check first
            current_mtime = get_file_mtime(file_path)
            stored_mtime = file_state.get('mtime')
            
            if current_mtime is not None and stored_mtime is not None:
                if abs(current_mtime - stored_mtime) < 0.001:
                    # mtime unchanged - skip
                    continue
            
            # mtime changed - check hash
            metadata = get_file_metadata(file_path)
            if file_changed(metadata, file_state):
                changed_files.append(file_path)
                if len(changed_files) <= 10:
                    print(f"  [{len(changed_files)}] CHANGED: {relative_path}")
    
    return changed_files

def main():
    print("=" * 60)
    print("Fast Sync: Changed Files Only")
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
    print_info = lambda msg: print(f"ℹ {msg}")
    print_info(f"Using config for workspace: {workspace}")
    print()
    
    # Test connection
    if not test_notion_connection(config):
        sys.exit(1)
    
    manifest = ManifestManager()
    
    # Find all files in scope
    all_files = find_files_to_sync(config)
    print_info(f"Found {len(all_files)} total files in sync scope")
    print()
    
    # Filter to only changed files
    changed_files = get_changed_files_only(config, manifest, all_files)
    
    if not changed_files:
        print()
        print("✓ No files need syncing - everything is up to date!")
        return
    
    print()
    print("=" * 60)
    print(f"Files to sync: {len(changed_files)} (out of {len(all_files)} total)")
    print("=" * 60)
    print()
    
    if len(changed_files) > 10:
        print(f"First 10 files:")
        for i, f in enumerate(changed_files[:10], 1):
            print(f"  {i}. {Path(f).relative_to(BASE_PATH)}")
        print(f"  ... and {len(changed_files) - 10} more")
    else:
        for i, f in enumerate(changed_files, 1):
            print(f"  {i}. {Path(f).relative_to(BASE_PATH)}")
    print()
    
    # Confirm
    if '--yes' not in sys.argv and '-y' not in sys.argv:
        response = input(f"Sync {len(changed_files)} changed files? (yes/no): ")
        if response.lower() != 'yes':
            print("Sync cancelled")
            return
    
    # Sync only changed files
    print()
    print("=" * 60)
    print(f"Syncing {len(changed_files)} files...")
    print("=" * 60)
    print()
    
    success_count = 0
    error_count = 0
    skipped_count = 0
    
    from cursor_to_notion_sync import SyncLock
    import time
    
    start_time = time.time()
    
    with SyncLock():
        for idx, file_path in enumerate(changed_files, 1):
            relative_path = Path(file_path).relative_to(BASE_PATH)
            
            elapsed = time.time() - start_time
            elapsed_min = int(elapsed / 60)
            elapsed_sec = int(elapsed % 60)
            
            if idx > 1:
                avg_time = elapsed / (idx - 1)
                remaining = len(changed_files) - idx
                eta_sec = avg_time * remaining
                eta_min = int(eta_sec / 60)
                eta_sec_remain = int(eta_sec % 60)
                print(f"[{idx}/{len(changed_files)}] {relative_path}")
                print(f"   ⏱  {elapsed_min}m {elapsed_sec}s | ETA: {eta_min}m {eta_sec_remain}s | ✓ {success_count} | ✗ {error_count}")
            else:
                print(f"[{idx}/{len(changed_files)}] {relative_path}")
            
            sys.stdout.flush()
            
            try:
                # Get metadata
                metadata = get_file_metadata(file_path)
                
                # Sync file
                result = sync_file(config, manifest, file_path, dry_run=False, metadata=metadata)
                
                if result is True:
                    success_count += 1
                else:
                    error_count += 1
            except Exception as exc:
                error_count += 1
                manifest.mark_error(file_path, status_detail='exception')
                print(f"   ✗ Error: {exc}")
                sys.stdout.flush()
    
    # Save manifest
    manifest.save()
    
    print()
    print("=" * 60)
    print(f"Complete: {success_count} synced, {error_count} errors")
    print("=" * 60)

if __name__ == "__main__":
    main()

