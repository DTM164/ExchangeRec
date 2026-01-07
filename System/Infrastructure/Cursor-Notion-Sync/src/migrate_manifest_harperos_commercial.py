#!/usr/bin/env python3
"""
Migration script to update manifest paths from harperOS/3_Strategy/ to harperOS/3_Commercial/

This script migrates all manifest entries to reflect the new harperOS folder structure.
"""

import json
import sys
from pathlib import Path

def migrate_manifest(manifest_path):
    """Migrate manifest paths from 3_Strategy to 3_Commercial for harperOS."""
    
    print(f"Loading manifest from: {manifest_path}")
    
    # Load manifest
    with open(manifest_path, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
    
    # Track changes
    changes_made = 0
    old_paths = []
    new_paths = []
    
    # Migrate paths in "files" section
    if "files" in manifest:
        new_files = {}
        for old_path, file_data in manifest["files"].items():
            new_path = old_path
            if old_path.startswith("harperOS/3_Strategy/"):
                new_path = old_path.replace("harperOS/3_Strategy/", "harperOS/3_Commercial/", 1)
                old_paths.append(old_path)
                new_paths.append(new_path)
                changes_made += 1
                print(f"  Migrating: {old_path} → {new_path}")
            new_files[new_path] = file_data
        manifest["files"] = new_files
    
    # Report results
    print(f"\nMigration complete:")
    print(f"  - Total paths migrated: {changes_made}")
    print(f"  - Old paths: {len(old_paths)}")
    print(f"  - New paths: {len(new_paths)}")
    
    if changes_made > 0:
        # Backup original manifest
        backup_path = manifest_path.with_suffix('.json.backup')
        print(f"\nCreating backup: {backup_path}")
        with open(backup_path, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
        
        # Write migrated manifest
        print(f"Writing migrated manifest: {manifest_path}")
        with open(manifest_path, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
        
        print("\n✅ Migration successful!")
        print(f"   Backup saved to: {backup_path}")
    else:
        print("\n✅ No paths to migrate (manifest already up to date)")
    
    return changes_made

if __name__ == "__main__":
    # Get manifest path
    script_dir = Path(__file__).parent
    manifest_path = script_dir / "sync_manifest.json"
    
    if not manifest_path.exists():
        print(f"ERROR: Manifest file not found: {manifest_path}")
        sys.exit(1)
    
    print("=" * 60)
    print("harperOS Manifest Migration: 3_Strategy → 3_Commercial")
    print("=" * 60)
    print()
    
    try:
        changes = migrate_manifest(manifest_path)
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ ERROR: Migration failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

