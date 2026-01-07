#!/usr/bin/env python3
"""
Manifest Path Migration Script

Migrates manifest entries from "1_Knowledge Base" (space) to "1_Knowledge-Base" (hyphen).

This fixes the path mismatch after folder rename from space to hyphen.
Without this migration, manifest lookups will fail and all files will be re-synced.
"""

import json
import shutil
from pathlib import Path
from datetime import datetime

MANIFEST_PATH = Path(__file__).parent / "sync_manifest.json"
BACKUP_SUFFIX = f".pre-migration-{datetime.now().strftime('%Y%m%d-%H%M%S')}.bak"

def migrate_manifest():
    """Migrate manifest entries from space to hyphen folder name."""
    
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
    old_pattern = "XBTO AI/1_Knowledge Base/"
    new_pattern = "XBTO AI/1_Knowledge-Base/"
    
    entries_to_migrate = [key for key in files.keys() if old_pattern in key]
    count = len(entries_to_migrate)
    
    if count == 0:
        print("✅ No entries to migrate (manifest already uses hyphen)")
        return True
    
    print(f"🔄 Migrating {count} entries...")
    
    # Migrate entries
    migrated = {}
    for old_key in entries_to_migrate:
        new_key = old_key.replace(old_pattern, new_pattern)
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
        "from": "1_Knowledge Base",
        "to": "1_Knowledge-Base",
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
    print("Manifest Path Migration")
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

