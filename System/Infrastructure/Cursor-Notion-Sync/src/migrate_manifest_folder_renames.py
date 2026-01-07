#!/usr/bin/env python3
"""
Migrate manifest paths for standard folder structure changes:
- 0_Downloads/ → 0_Inputs/
- 2_Assistants-and-Agents/ → 2_Assistants-and-Workflows/
- Cassidy Files Imports [move to correct folder]/ → 4_Cassidy-Files-Imports/
- Archive/ → 5_Archive/
"""

import json
import sys
from pathlib import Path

# Get script directory
SCRIPT_DIR = Path(__file__).parent
MANIFEST_FILE = SCRIPT_DIR / "sync_manifest.json"
BACKUP_SUFFIX = ".pre-folder-rename-migration"

def migrate_manifest_paths():
    """Migrate all manifest path keys to new folder names."""
    
    # Load manifest
    if not MANIFEST_FILE.exists():
        print(f"❌ Manifest file not found: {MANIFEST_FILE}")
        sys.exit(1)
    
    print(f"📖 Loading manifest: {MANIFEST_FILE}")
    with open(MANIFEST_FILE, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
    
    # Create backup
    backup_file = MANIFEST_FILE.with_suffix(MANIFEST_FILE.suffix + BACKUP_SUFFIX)
    print(f"💾 Creating backup: {backup_file}")
    with open(backup_file, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    
    # Migration mappings
    migrations = {
        '0_Downloads/': '0_Inputs/',
        '2_Assistants-and-Agents/': '2_Assistants-and-Workflows/',
        'Cassidy Files Imports [move to correct folder]/': '4_Cassidy-Files-Imports/',
        'Archive/': '5_Archive/',
    }
    
    # Track changes
    changes = {old: 0 for old in migrations.keys()}
    total_changes = 0
    
    # Migrate paths in 'files' dictionary (if present)
    if 'files' in manifest:
        files_dict = manifest['files']
        new_files = {}
        
        for old_path, file_data in files_dict.items():
            new_path = old_path
            
            # Apply all migrations
            for old_folder, new_folder in migrations.items():
                if old_folder in new_path:
                    new_path = new_path.replace(old_folder, new_folder)
                    changes[old_folder] += 1
                    total_changes += 1
            
            new_files[new_path] = file_data
        
        manifest['files'] = new_files
    
    # Also migrate any top-level path keys (if manifest structure is flat)
    new_manifest = {}
    for old_path, file_data in manifest.items():
        if old_path in ['version', 'last_sync', 'last_pull', 'files', 'folders', 'migrations']:
            # Preserve metadata keys
            new_manifest[old_path] = file_data
            continue
        
        new_path = old_path
        
        # Apply all migrations
        for old_folder, new_folder in migrations.items():
            if old_folder in new_path:
                new_path = new_path.replace(old_folder, new_folder)
                if old_path not in ['version', 'last_sync', 'last_pull', 'files', 'folders', 'migrations']:
                    changes[old_folder] += 1
                    total_changes += 1
        
        new_manifest[new_path] = file_data
    
    # Report changes
    print()
    print("=" * 60)
    print("Migration Summary")
    print("=" * 60)
    print()
    for old_folder, new_folder in migrations.items():
        count = changes[old_folder]
        if count > 0:
            print(f"  {old_folder} → {new_folder}: {count} paths")
    print()
    print(f"Total paths migrated: {total_changes}")
    print()
    
    if total_changes == 0:
        print("⚠️  No paths found to migrate. Manifest may already be up to date.")
        return
    
    # Write migrated manifest
    print(f"💾 Writing migrated manifest: {MANIFEST_FILE}")
    with open(MANIFEST_FILE, 'w', encoding='utf-8') as f:
        json.dump(new_manifest, f, indent=2, ensure_ascii=False)
    
    print()
    print("=" * 60)
    print("✅ Migration complete!")
    print("=" * 60)
    print()
    print(f"Backup saved: {backup_file}")
    print(f"Manifest updated: {MANIFEST_FILE}")
    print()

if __name__ == "__main__":
    migrate_manifest_paths()

