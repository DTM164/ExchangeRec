#!/usr/bin/env python3
"""
Audit Skipped Files
Analyzes all files in sync scope and identifies which ones are skipped and why.

Usage:
    python3 audit_skipped_files.py --config ../config/harper_notion_config.json
"""

import sys
import json
from pathlib import Path
from collections import defaultdict

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, BASE_PATH, should_exclude, 
    path_has_z_folder, is_z_input_file, 
    get_file_metadata, file_changed, get_file_mtime,
    ManifestManager
)


def audit_skipped_files(config_path):
    """Audit all files to identify skipped files and reasons."""
    config = load_config(config_path)
    manifest = ManifestManager(manifest_path=Path(__file__).parent / "sync_manifest.json")
    
    sync_scope = config.get('sync_settings', {}).get('sync_scope', [])
    exclude_patterns = config.get('sync_settings', {}).get('exclude_patterns', [])
    SYNCABLE_EXTENSIONS = ('.md', '.pdf', '.docx', '.csv', '.xlsx', '.zip')
    
    # Categories for skipped files
    skipped_by_exclude = []
    skipped_by_z_folder = []
    skipped_unchanged = []
    skipped_wrong_extension = []
    skipped_not_in_scope = []
    
    all_files_found = []
    
    print("=" * 80)
    print("AUDIT: Skipped Files Analysis")
    print("=" * 80)
    print(f"Config: {config_path}")
    print(f"Sync Scope: {len(sync_scope)} paths")
    print(f"Exclude Patterns: {len(exclude_patterns)} patterns")
    print()
    
    # Find all files in sync scope
    for scope_path in sync_scope:
        full_path = BASE_PATH / scope_path
        if not full_path.exists():
            print(f"⚠️  Scope path does not exist: {scope_path}")
            continue
        
        for file_path in full_path.rglob('*'):
            if not file_path.is_file():
                continue
            
            relative_path = file_path.relative_to(BASE_PATH)
            all_files_found.append(file_path)
            
            # Check extension
            if file_path.suffix.lower() not in SYNCABLE_EXTENSIONS:
                skipped_wrong_extension.append({
                    'path': str(relative_path),
                    'extension': file_path.suffix,
                    'reason': f'Extension not syncable: {file_path.suffix}'
                })
                continue
            
            # Check exclude patterns
            try:
                if should_exclude(file_path, exclude_patterns):
                    skipped_by_exclude.append({
                        'path': str(relative_path),
                        'reason': 'Matches exclude pattern'
                    })
                    continue
            except ValueError:
                skipped_not_in_scope.append({
                    'path': str(relative_path),
                    'reason': 'Path outside base path'
                })
                continue
            
            # Check Z_ folders (except Z_Inputs)
            if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
                skipped_by_z_folder.append({
                    'path': str(relative_path),
                    'reason': 'In Z_ folder (not Z_Inputs)'
                })
                continue
            
            # Check if file is unchanged (already synced)
            file_state = manifest.get_file_state(file_path)
            if file_state and file_state.get('status') == 'synced':
                # Check if file changed
                current_mtime = get_file_mtime(file_path)
                stored_mtime = file_state.get('mtime')
                
                if current_mtime is not None and stored_mtime is not None:
                    if abs(current_mtime - stored_mtime) < 0.001:
                        # mtime unchanged - file unchanged
                        skipped_unchanged.append({
                            'path': str(relative_path),
                            'reason': 'File unchanged (already synced)',
                            'last_synced': file_state.get('last_synced', 'unknown')
                        })
                        continue
                    else:
                        # mtime changed - check hash
                        metadata = get_file_metadata(file_path)
                        if not file_changed(metadata, file_state):
                            skipped_unchanged.append({
                                'path': str(relative_path),
                                'reason': 'File unchanged (hash match)',
                                'last_synced': file_state.get('last_synced', 'unknown')
                            })
                            continue
    
    # Generate report
    print("=" * 80)
    print("SKIPPED FILES SUMMARY")
    print("=" * 80)
    print()
    
    total_skipped = (
        len(skipped_by_exclude) + 
        len(skipped_by_z_folder) + 
        len(skipped_unchanged) + 
        len(skipped_wrong_extension) + 
        len(skipped_not_in_scope)
    )
    
    print(f"Total files found: {len(all_files_found)}")
    print(f"Total skipped: {total_skipped}")
    print()
    
    # By exclude patterns
    if skipped_by_exclude:
        print(f"📁 Skipped by Exclude Patterns: {len(skipped_by_exclude)}")
        print("-" * 80)
        for item in skipped_by_exclude[:20]:  # Show first 20
            print(f"  {item['path']}")
        if len(skipped_by_exclude) > 20:
            print(f"  ... and {len(skipped_by_exclude) - 20} more")
        print()
    
    # By Z_ folders
    if skipped_by_z_folder:
        print(f"📁 Skipped by Z_ Folders: {len(skipped_by_z_folder)}")
        print("-" * 80)
        for item in skipped_by_z_folder[:20]:
            print(f"  {item['path']}")
        if len(skipped_by_z_folder) > 20:
            print(f"  ... and {len(skipped_by_z_folder) - 20} more")
        print()
    
    # Unchanged files
    if skipped_unchanged:
        print(f"✅ Skipped (Unchanged): {len(skipped_unchanged)}")
        print("-" * 80)
        print("  (These files are already synced and haven't changed)")
        print()
    
    # Wrong extension
    if skipped_wrong_extension:
        print(f"📄 Skipped (Wrong Extension): {len(skipped_wrong_extension)}")
        print("-" * 80)
        extensions = defaultdict(int)
        for item in skipped_wrong_extension:
            extensions[item['extension']] += 1
        for ext, count in sorted(extensions.items(), key=lambda x: -x[1]):
            print(f"  {ext}: {count} files")
        print()
    
    # Not in scope
    if skipped_not_in_scope:
        print(f"⚠️  Skipped (Not in Scope): {len(skipped_not_in_scope)}")
        print("-" * 80)
        for item in skipped_not_in_scope[:20]:
            print(f"  {item['path']}")
        if len(skipped_not_in_scope) > 20:
            print(f"  ... and {len(skipped_not_in_scope) - 20} more")
        print()
    
    # Generate detailed JSON report
    report = {
        'summary': {
            'total_files_found': len(all_files_found),
            'total_skipped': total_skipped,
            'skipped_by_exclude': len(skipped_by_exclude),
            'skipped_by_z_folder': len(skipped_by_z_folder),
            'skipped_unchanged': len(skipped_unchanged),
            'skipped_wrong_extension': len(skipped_wrong_extension),
            'skipped_not_in_scope': len(skipped_not_in_scope)
        },
        'skipped_by_exclude': skipped_by_exclude,
        'skipped_by_z_folder': skipped_by_z_folder,
        'skipped_unchanged': skipped_unchanged,
        'skipped_wrong_extension': skipped_wrong_extension,
        'skipped_not_in_scope': skipped_not_in_scope,
        'exclude_patterns': exclude_patterns,
        'sync_scope': sync_scope
    }
    
    # Save report
    from datetime import datetime
    report_path = Path(__file__).parent / "Working-Files" / f"AUDIT_Skipped-Files_{Path(config_path).stem}_{datetime.now().strftime('%Y-%m-%d')}.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print("=" * 80)
    print(f"✅ Detailed report saved to: {report_path}")
    print("=" * 80)
    
    return report


if __name__ == '__main__':
    import argparse
    from datetime import datetime
    
    parser = argparse.ArgumentParser(description='Audit skipped files in Notion sync')
    parser.add_argument('--config', required=True, help='Path to config file')
    args = parser.parse_args()
    
    audit_skipped_files(args.config)

