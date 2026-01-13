#!/usr/bin/env python3
"""
Comprehensive audit of all workspaces (harper, xbto, uniswap, sanofi).

Reports:
- Files changed locally but not synced to Notion
- Files changed in Notion but not synced to Cursor
- Files with conflicts (both changed)
- Files up to date
"""

import sys
import json
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, get_file_metadata, get_file_mtime,
    file_changed, BASE_PATH, path_has_z_folder, is_z_input_file,
    fetch_page_metadata
)

def audit_workspace(config_file, workspace_name):
    """Audit a single workspace."""
    print()
    print("=" * 80)
    print(f"Auditing Workspace: {workspace_name}")
    print("=" * 80)
    print()
    
    config = load_config(config_file)
    manifest = ManifestManager()
    
    # Test connection
    if not test_notion_connection(config):
        print(f"⚠ Connection failed for {workspace_name}, skipping...")
        return None
    
    # Find all files in scope
    all_files = find_files_to_sync(config)
    manifest_data = manifest.data.get("files", {})
    
    print(f"Found {len(all_files)} files in sync scope")
    print()
    
    # Categorize files
    local_changed = []  # Changed locally, not synced
    notion_changed = []  # Changed in Notion, not pulled
    conflicts = []  # Both changed
    up_to_date = []  # Both match
    not_synced = []  # Never synced
    errors = []  # Errors checking
    
    print("Analyzing files (local checks only, no API calls yet)...")
    print()
    
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        relative_key = str(relative_path)
        
        # Skip excluded files
        if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
            continue
        
        if not file_path.exists():
            continue
        
        file_state = manifest_data.get(relative_key)
        
        if not file_state:
            # Not in manifest - never synced
            not_synced.append({
                'file': str(relative_path),
                'reason': 'not_in_manifest'
            })
        elif file_state.get('status') != 'synced':
            # In manifest but not synced
            not_synced.append({
                'file': str(relative_path),
                'reason': f"status_{file_state.get('status')}"
            })
        else:
            # File is synced - check if changed locally
            notion_id = file_state.get('notion_page_id')
            if not notion_id or notion_id.startswith('inline:'):
                # Inline placeholder or missing ID
                continue
            
            current_mtime = get_file_mtime(file_path)
            stored_mtime = file_state.get('mtime')
            
            local_changed_flag = False
            if current_mtime is None or stored_mtime is None:
                local_changed_flag = True
            elif abs(current_mtime - stored_mtime) >= 0.001:
                # mtime changed, check hash
                metadata = get_file_metadata(file_path)
                if file_changed(metadata, file_state):
                    local_changed_flag = True
            
            # Check Notion (lightweight - metadata only)
            try:
                page_meta = fetch_page_metadata(config, notion_id)
                if not page_meta:
                    errors.append({
                        'file': str(relative_path),
                        'error': 'notion_page_missing'
                    })
                    continue
                
                notion_last_edit = page_meta.get("last_edited_time")
                stored_notion_edit = file_state.get("notion_last_edited")
                
                notion_changed_flag = notion_last_edit and notion_last_edit != stored_notion_edit
                
                # Categorize
                if local_changed_flag and notion_changed_flag:
                    conflicts.append({
                        'file': str(relative_path),
                        'notion_edit': notion_last_edit,
                        'stored_edit': stored_notion_edit
                    })
                elif local_changed_flag:
                    local_changed.append({
                        'file': str(relative_path),
                        'notion_id': notion_id[:8]
                    })
                elif notion_changed_flag:
                    notion_changed.append({
                        'file': str(relative_path),
                        'notion_edit': notion_last_edit,
                        'stored_edit': stored_notion_edit,
                        'notion_id': notion_id[:8]
                    })
                else:
                    up_to_date.append(str(relative_path))
            except Exception as e:
                errors.append({
                    'file': str(relative_path),
                    'error': str(e)
                })
    
    # Report results
    print(f"📊 Audit Results for {workspace_name}:")
    print()
    print(f"  ✅ Up to date: {len(up_to_date)}")
    print(f"  📝 Changed locally (need sync): {len(local_changed)}")
    print(f"  🔄 Changed in Notion (need pull): {len(notion_changed)}")
    print(f"  ⚠️  Conflicts (both changed): {len(conflicts)}")
    print(f"  📋 Never synced: {len(not_synced)}")
    print(f"  ❌ Errors: {len(errors)}")
    print()
    
    if local_changed:
        print(f"  📝 Files changed locally (need sync to Notion):")
        for item in local_changed[:10]:
            print(f"     - {item['file']}")
        if len(local_changed) > 10:
            print(f"     ... and {len(local_changed) - 10} more")
        print()
    
    if notion_changed:
        print(f"  🔄 Files changed in Notion (need pull to Cursor):")
        for item in notion_changed[:10]:
            print(f"     - {item['file']}")
        if len(notion_changed) > 10:
            print(f"     ... and {len(notion_changed) - 10} more")
        print()
    
    if conflicts:
        print(f"  ⚠️  Conflicts (both changed - manual resolution needed):")
        for item in conflicts[:10]:
            print(f"     - {item['file']}")
        if len(conflicts) > 10:
            print(f"     ... and {len(conflicts) - 10} more")
        print()
    
    if not_synced:
        print(f"  📋 Files never synced:")
        for item in not_synced[:10]:
            print(f"     - {item['file']} ({item['reason']})")
        if len(not_synced) > 10:
            print(f"     ... and {len(not_synced) - 10} more")
        print()
    
    if errors:
        print(f"  ❌ Errors checking files:")
        for item in errors[:5]:
            print(f"     - {item['file']}: {item['error']}")
        if len(errors) > 5:
            print(f"     ... and {len(errors) - 5} more")
        print()
    
    return {
        'workspace': workspace_name,
        'total_files': len(all_files),
        'up_to_date': len(up_to_date),
        'local_changed': len(local_changed),
        'notion_changed': len(notion_changed),
        'conflicts': len(conflicts),
        'not_synced': len(not_synced),
        'errors': len(errors),
        'local_changed_files': local_changed,
        'notion_changed_files': notion_changed,
        'conflict_files': conflicts,
        'not_synced_files': not_synced,
        'error_files': errors
    }

def main():
    print("=" * 80)
    print("Comprehensive Workspace Audit")
    print("=" * 80)
    print()
    print("Auditing all workspaces: harper, xbto, uniswap, sanofi")
    print()
    
    workspaces = [
        ('harper_notion_config.json', 'harper (includes Sanofi, Uniswap)'),
        ('xbto_notion_config.json', 'XBTO AI')
    ]
    
    all_results = []
    
    for config_file, workspace_name in workspaces:
        config_path = Path(__file__).parent.parent / "config" / config_file
        if not config_path.exists():
            print(f"⚠ Config file not found: {config_file}, skipping...")
            continue
        
        result = audit_workspace(config_file, workspace_name)
        if result:
            all_results.append(result)
    
    # Summary
    print()
    print("=" * 80)
    print("Summary Across All Workspaces")
    print("=" * 80)
    print()
    
    total_files = sum(r['total_files'] for r in all_results)
    total_up_to_date = sum(r['up_to_date'] for r in all_results)
    total_local_changed = sum(r['local_changed'] for r in all_results)
    total_notion_changed = sum(r['notion_changed'] for r in all_results)
    total_conflicts = sum(r['conflicts'] for r in all_results)
    total_not_synced = sum(r['not_synced'] for r in all_results)
    total_errors = sum(r['errors'] for r in all_results)
    
    print(f"Total files across all workspaces: {total_files}")
    print()
    print(f"✅ Up to date: {total_up_to_date} ({total_up_to_date/total_files*100:.1f}%)")
    print(f"📝 Changed locally (need sync): {total_local_changed}")
    print(f"🔄 Changed in Notion (need pull): {total_notion_changed}")
    print(f"⚠️  Conflicts (both changed): {total_conflicts}")
    print(f"📋 Never synced: {total_not_synced}")
    print(f"❌ Errors: {total_errors}")
    print()
    
    # Detailed breakdown by workspace
    for result in all_results:
        print(f"{result['workspace']}:")
        print(f"  Total: {result['total_files']}")
        print(f"  Up to date: {result['up_to_date']}")
        print(f"  Local changed: {result['local_changed']}")
        print(f"  Notion changed: {result['notion_changed']}")
        print(f"  Conflicts: {result['conflicts']}")
        print(f"  Not synced: {result['not_synced']}")
        print(f"  Errors: {result['errors']}")
        print()
    
    print("=" * 80)
    print("Audit Complete")
    print("=" * 80)

if __name__ == "__main__":
    main()

