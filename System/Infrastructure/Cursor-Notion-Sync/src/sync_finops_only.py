#!/usr/bin/env python3
"""
Sync only XBTO AI/1_Knowledge-Base/FO_FinOps/ folder to Notion
"""
import sys
from pathlib import Path

# Add script directory to path
sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, filter_changed_files, sync_file,
    BASE_PATH, print_info, print_success, print_error
)

def main():
    config_file = sys.argv[1] if len(sys.argv) > 1 else None
    config = load_config(config_file)
    
    if not test_notion_connection(config):
        sys.exit(1)
    
    manifest = ManifestManager()
    
    # Get all files in sync scope
    all_files = find_files_to_sync(config)
    
    # Filter to only FinOps files
    finops_files = [
        f for f in all_files 
        if 'XBTO AI/1_Knowledge-Base/FO_FinOps/' in str(f.relative_to(BASE_PATH))
    ]
    
    print_info(f"Found {len(finops_files)} files in XBTO AI/1_Knowledge-Base/FO_FinOps/ (out of {len(all_files)} total)")
    print()
    
    if not finops_files:
        print_info("No FinOps files to sync")
        return
    
    # Filter to changed files only
    changed_files = filter_changed_files(manifest, finops_files)
    
    if not changed_files:
        print_success("No FinOps files need syncing - all up to date")
        return
    
    print_success(f"Syncing {len(changed_files)} FinOps files...")
    print()
    
    # Sync each file
    success_count = 0
    failed_count = 0
    
    for i, file_path in enumerate(changed_files, 1):
        relative_path = file_path.relative_to(BASE_PATH)
        print_info(f"[{i}/{len(changed_files)}] Syncing: {relative_path}")
        try:
            if sync_file(config, manifest, file_path, dry_run=False):
                success_count += 1
            else:
                failed_count += 1
                print_error(f"  Failed to sync: {relative_path}")
        except Exception as e:
            print_error(f"  Error syncing {relative_path}: {e}")
            failed_count += 1
    
    print()
    print_success(f"FinOps sync complete: {success_count} succeeded, {failed_count} failed")
    
    # Save manifest
    manifest.save_manifest()

if __name__ == '__main__':
    main()

