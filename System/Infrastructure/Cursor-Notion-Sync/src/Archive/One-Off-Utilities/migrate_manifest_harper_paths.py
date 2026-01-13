#!/usr/bin/env python3
"""
Manifest Path Migration Script - harperOS Naming

Migrates manifest entries from "harper/" (without OS) to "harperOS/" (with OS).

This fixes the path mismatch after folder rename from harper to harperOS.
Without this migration, manifest lookups will fail and all files will be re-synced.
"""

import json
import shutil
from pathlib import Path
from datetime import datetime

MANIFEST_PATH = Path(__file__).parent / "sync_manifest.json"
BACKUP_SUFFIX = f".pre-harper-migration-{datetime.now().strftime('%Y%m%d-%H%M%S')}.bak"

def migrate_manifest():
    """Migrate manifest entries from harper/ to harperOS/."""
    
    if not MANIFEST_PATH.exists():
        print(f"❌ Manifest not found: {MANIFEST_PATH}")
        return False
    
    # Load manifest
    print(f"📖 Loading manifest: {MANIFEST_PATH}")
    with open(MANIFEST_PATH, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
    
    # Backup original
    backup_path = MANIFEST_PATH.with_suffix('.json' + BACKUP_SUFFIX)
    print(f"💾 Creating backup: {backup_path.name}")
    shutil.copy2(MANIFEST_PATH, backup_path)
    
    # Count entries to migrate
    files = manifest.get("files", {})
    old_pattern = "harper/"
    new_pattern = "harperOS/"
    
    entries_to_migrate = [key for key in files.keys() if key.startswith(old_pattern)]
    count = len(entries_to_migrate)
    
    if count == 0:
        print("✅ No entries to migrate (manifest already uses harperOS)")
        return True
    
    print(f"🔄 Migrating {count} entries from 'harper/' to 'harperOS/'...")
    
    # Migrate entries
    migrated = {}
    for old_key in entries_to_migrate:
        new_key = old_key.replace(old_pattern, new_pattern, 1)  # Replace only first occurrence
        migrated[old_key] = new_key
        # Move entry to new key
        files[new_key] = files.pop(old_key)
    
    # Update manifest
    manifest["files"] = files
    
    # Add migration metadata
    if "migrations" not in manifest:
        manifest["migrations"] = []
    manifest["migrations"].append({
        "date": datetime.now().isoformat(),
        "type": "path_migration",
        "from": "harper",
        "to": "harperOS",
        "entries_migrated": count
    })
    
    # Save migrated manifest
    print(f"💾 Saving migrated manifest...")
    with open(MANIFEST_PATH, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    
    print(f"✅ Migration complete:")
    print(f"   - Migrated: {count} entries")
    print(f"   - Backup: {backup_path.name}")
    print(f"   - Manifest: {MANIFEST_PATH}")
    
    return True

if __name__ == "__main__":
    print("=" * 60)
    print("Manifest Path Migration - harperOS Naming")
    print("=" * 60)
    print()
    
    success = migrate_manifest()
    
    if success:
        print()
        print("✅ Migration successful!")
        print("   Next: Run sync to verify manifest entries match file paths")
    else:
        print()
        print("❌ Migration failed!")
        exit(1)

