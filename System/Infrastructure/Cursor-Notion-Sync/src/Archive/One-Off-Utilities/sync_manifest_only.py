#!/usr/bin/env python3
"""
Ultra-fast sync using ONLY manifest + local file checks.
NO API calls until we know a file needs syncing.
"""

import sys
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, get_file_metadata, get_file_mtime,
    file_changed, sync_file, BASE_PATH, path_has_z_folder, is_z_input_file
)

def filter_changed_files_manifest_only(manifest, all_files):
    """Filter files using ONLY manifest + local checks. NO API calls."""
    changed_files = []
    manifest_data = manifest.data.get("files", {})
    
    print("Filtering files (manifest + local checks only, no API calls)...")
    print()
    
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        relative_key = str(relative_path)
        
        # Skip excluded files
        if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
            continue
        
        # Skip files that don't exist
        if not file_path.exists():
            continue
        
        file_state = manifest_data.get(relative_key)
        
        if not file_state:
            # Not in manifest - needs sync
            changed_files.append(file_path)
            if len(changed_files) <= 20:
                print(f"  [{len(changed_files)}] NEW: {relative_path}")
        elif file_state.get('status') != 'synced':
            # In manifest but not synced - needs sync
            changed_files.append(file_path)
            if len(changed_files) <= 20:
                print(f"  [{len(changed_files)}] NOT SYNCED: {relative_path}")
        else:
            # In manifest and marked as synced - check if changed locally
            # Fast mtime check first
            current_mtime = get_file_mtime(file_path)
            stored_mtime = file_state.get('mtime')
            
            if current_mtime is not None and stored_mtime is not None:
                if abs(current_mtime - stored_mtime) < 0.001:
                    # mtime unchanged - skip (no API call needed)
                    continue
            
            # mtime changed - check hash (read file)
            metadata = get_file_metadata(file_path)
            if file_changed(metadata, file_state):
                changed_files.append(file_path)
                if len(changed_files) <= 20:
                    print(f"  [{len(changed_files)}] CHANGED: {relative_path}")
    
    return changed_files

def main():
    print("=" * 60)
    print("Fast Sync: Manifest-Only Filtering")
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
    
    # Test connection (one-time check)
    if not test_notion_connection(config):
        sys.exit(1)
    
    manifest = ManifestManager()
    
    # Find all files in scope
    all_files = find_files_to_sync(config)
    print(f"ℹ Found {len(all_files)} total files in sync scope")
    print()
    
    # Filter using ONLY manifest + local checks (NO API calls)
    changed_files = filter_changed_files_manifest_only(manifest, all_files)
    
    if not changed_files:
        print()
        print("✓ No files need syncing - everything is up to date!")
        return
    
    print()
    print("=" * 60)
    print(f"Files to sync: {len(changed_files)} (out of {len(all_files)} total)")
    print("=" * 60)
    print()
    
    if len(changed_files) > 20:
        print(f"First 20 files:")
        for i, f in enumerate(changed_files[:20], 1):
            print(f"  {i}. {Path(f).relative_to(BASE_PATH)}")
        print(f"  ... and {len(changed_files) - 20} more")
    else:
        for i, f in enumerate(changed_files, 1):
            print(f"  {i}. {Path(f).relative_to(BASE_PATH)}")
    print()
    
    # Check for batch limit
    batch_size = None
    if '--batch' in sys.argv:
        idx = sys.argv.index('--batch')
        if idx + 1 < len(sys.argv):
            try:
                batch_size = int(sys.argv[idx + 1])
            except ValueError:
                print("Error: --batch requires a number")
                sys.exit(1)
    
    if batch_size:
        print(f"⚠ BATCH MODE: Syncing only first {batch_size} files")
        changed_files = changed_files[:batch_size]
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
    
    from cursor_to_notion_sync import SyncLock
    import time
    
    start_time = time.time()
    
    try:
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
                    # Get metadata (already calculated during filtering, but recalc to be safe)
                    metadata = get_file_metadata(file_path)
                    
                    # Sync file (this makes API calls)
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
    except KeyboardInterrupt:
        print()
        print()
        print("⚠ Sync interrupted by user")
        print(f"Progress: {success_count} synced, {error_count} errors")
        manifest.save()
        sys.exit(1)
    
    # Save manifest
    manifest.save()
    
    print()
    print("=" * 60)
    print(f"Complete: {success_count} synced, {error_count} errors")
    print("=" * 60)

if __name__ == "__main__":
    main()

