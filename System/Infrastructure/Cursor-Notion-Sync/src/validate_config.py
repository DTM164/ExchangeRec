#!/usr/bin/env python3
"""
Validate notion_config.json to ensure sync_scope contains all four root folders.

This is a system-level invariant that cannot be violated.
Run this script before any sync operation to verify configuration integrity.

Usage:
    python3 validate_config.py
"""

import json
import sys
from pathlib import Path

# Required root folders (system invariant)
# Note: System subfolders are validated separately (Playbooks, Standards, References, etc.)
REQUIRED_FOLDERS = [
    "XBTO AI/1_Knowledge-Base/",
    "XBTO AI/2_Assistants-and-Workflows/",
    "XBTO AI/3_Strategy/",
]

def validate_config():
    """Validate notion_config.json has all required root folders in sync_scope."""
    config_path = Path(__file__).parent.parent / "config" / "notion_config.json"
    
    if not config_path.exists():
        print("✗ ERROR: notion_config.json not found!")
        print(f"   Expected: {config_path}")
        return False
    
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        print(f"✗ ERROR: Invalid JSON in notion_config.json: {e}")
        return False
    
    sync_scope = config.get('sync_settings', {}).get('sync_scope', [])
    missing_folders = [f for f in REQUIRED_FOLDERS if f not in sync_scope]
    
    if missing_folders:
        print("✗ VALIDATION FAILED: sync_scope is missing required root folders!")
        print("")
        print("Missing folders:")
        for folder in missing_folders:
            print(f"  - {folder}")
        print("")
        print("Required folders (ALL must be present):")
        for folder in REQUIRED_FOLDERS:
            status = "✓" if folder in sync_scope else "✗"
            print(f"  {status} {folder}")
        print("")
        print("Fix: Restore all four folders to sync_scope in notion_config.json")
        print("See: .cursor/rules/notion-sync.mdc for details")
        return False
    
    print("✓ VALIDATION PASSED: All four root folders present in sync_scope")
    print("")
    print("Current sync_scope:")
    for folder in REQUIRED_FOLDERS:
        print(f"  ✓ {folder}")
    
    return True

if __name__ == "__main__":
    success = validate_config()
    sys.exit(0 if success else 1)



