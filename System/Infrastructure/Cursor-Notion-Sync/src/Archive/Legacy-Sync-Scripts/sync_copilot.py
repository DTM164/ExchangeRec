#!/usr/bin/env python3
"""
MINIMALIST COPILOT SYNC
Syncs one copilot folder to Notion with manifest tracking
"""

import sys
import json
import requests
from pathlib import Path
import time
from markdown_to_notion import markdown_to_notion_blocks, split_blocks_for_api

# ============================================================================
# CONFIG
# ============================================================================

def load_notion_config():
    """Load Notion API config"""
    config_path = Path(__file__).parent / "notion_config.json"
    with open(config_path) as f:
        return json.load(f)

def load_copilot_config():
    """Load copilot sync config"""
    config_path = Path(__file__).parent / "copilot_config.json"
    with open(config_path) as f:
        return json.load(f)

# ============================================================================
# MANIFEST (Simple: filename -> page_id)
# ============================================================================

def load_manifest(folder_path):
    """Load sync manifest for a folder"""
    manifest_path = folder_path / ".notion_manifest.json"
    if manifest_path.exists():
        with open(manifest_path) as f:
            return json.load(f)
    return {}

def save_manifest(folder_path, manifest):
    """Save sync manifest"""
    manifest_path = folder_path / ".notion_manifest.json"
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)

# ============================================================================
# NOTION API (Minimal, safe)
# ============================================================================

def get_headers(config):
    """Get Notion API headers"""
    return {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }

def search_existing_page(config, title, parent_id):
    """Search for page by title in parent"""
    headers = get_headers(config)
    
    try:
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            results = response.json().get('results', [])
            for child in results:
                if child.get('type') == 'child_page':
                    child_title = child.get('child_page', {}).get('title', '')
                    if child_title == title:
                        return child['id']
        return None
    except:
        return None

def create_page(config, title, content, parent_id):
    """Create new Notion page with proper formatting"""
    headers = get_headers(config)
    
    # Convert markdown to Notion blocks
    blocks = markdown_to_notion_blocks(content)
    
    # Split into batches (Notion limit: 100 blocks per request)
    block_batches = split_blocks_for_api(blocks, max_per_batch=100)
    
    # Create page with first batch
    first_batch = block_batches[0] if block_batches else []
    
    payload = {
        "parent": {"page_id": parent_id},
        "properties": {
            "title": {"title": [{"text": {"content": title}}]}
        },
        "children": first_batch
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=15
        )
        if response.status_code != 200:
            return None
        
        page_id = response.json()['id']
        
        # Add remaining batches
        for batch in block_batches[1:]:
            try:
                requests.patch(
                    f"https://api.notion.com/v1/blocks/{page_id}/children",
                    headers=headers,
                    json={"children": batch},
                    timeout=15
                )
                time.sleep(0.3)
            except:
                pass
        
        return page_id
    except:
        return None

def update_page(config, page_id, content):
    """Update existing page (delete all blocks, add new formatted ones)"""
    headers = get_headers(config)
    
    # Delete existing blocks
    try:
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{page_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            existing_blocks = response.json().get('results', [])
            for block in existing_blocks:
                try:
                    requests.delete(
                        f"https://api.notion.com/v1/blocks/{block['id']}",
                        headers=headers,
                        timeout=10
                    )
                    time.sleep(0.1)
                except:
                    pass
    except:
        pass
    
    # Convert markdown to Notion blocks
    blocks = markdown_to_notion_blocks(content)
    
    # Split into batches
    block_batches = split_blocks_for_api(blocks, max_per_batch=100)
    
    # Add blocks in batches
    try:
        for batch in block_batches:
            response = requests.patch(
                f"https://api.notion.com/v1/blocks/{page_id}/children",
                headers=headers,
                json={"children": batch},
                timeout=15
            )
            if response.status_code != 200:
                return False
            time.sleep(0.3)
        return True
    except:
        return False

def archive_page(config, page_id):
    """Archive a Notion page"""
    headers = get_headers(config)
    
    try:
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json={"archived": True},
            timeout=10
        )
        return response.status_code == 200
    except:
        return False

# ============================================================================
# SYNC LOGIC (Binary: always update if exists)
# ============================================================================

def sync_folder(notion_config, folder_path, parent_id, dry_run=True):
    """Sync one folder to Notion"""
    
    # Load current manifest
    manifest = load_manifest(folder_path)
    
    # Get current files
    md_files = list(folder_path.glob("*.md"))
    current_files = {f.name: f for f in md_files}
    
    # Calculate changes
    to_create = []
    to_update = []
    to_archive = []
    
    # Check current files
    for filename, filepath in current_files.items():
        if filename in manifest:
            to_update.append((filename, filepath, manifest[filename]))
        else:
            to_create.append((filename, filepath))
    
    # Check for deleted files
    for filename in manifest:
        if filename not in current_files:
            to_archive.append((filename, manifest[filename]))
    
    # Show plan
    print(f"\n📁 Folder: {folder_path.name}")
    print(f"   Files: {len(current_files)}")
    print(f"   Create: {len(to_create)}")
    print(f"   Update: {len(to_update)}")
    print(f"   Archive: {len(to_archive)}")
    
    # Safety check
    if len(to_archive) > 5:
        print(f"\n⚠️  WARNING: Would archive {len(to_archive)} pages!")
        print("   This seems like a lot. Check if files were accidentally deleted.")
        if not dry_run:
            response = input("   Continue anyway? (type 'yes' to confirm): ")
            if response.lower() != 'yes':
                print("   Aborted.")
                return False
    
    if dry_run:
        print("\n   [DRY RUN - No changes made]")
        return True
    
    # Execute sync
    print("\n   Syncing...")
    new_manifest = {}
    
    # Create new pages
    for filename, filepath in to_create:
        title = filepath.stem
        content = filepath.read_text()
        page_id = create_page(notion_config, title, content, parent_id)
        if page_id:
            new_manifest[filename] = page_id
            print(f"   ✓ Created: {filename}")
        else:
            print(f"   ✗ Failed: {filename}")
        time.sleep(0.3)
    
    # Update existing pages (ALWAYS, no change detection)
    for filename, filepath, page_id in to_update:
        content = filepath.read_text()
        success = update_page(notion_config, page_id, content)
        if success:
            new_manifest[filename] = page_id
            print(f"   ✓ Updated: {filename}")
        else:
            print(f"   ✗ Failed: {filename}")
        time.sleep(0.3)
    
    # Archive deleted pages
    for filename, page_id in to_archive:
        success = archive_page(notion_config, page_id)
        if success:
            print(f"   ✓ Archived: {filename}")
        else:
            print(f"   ✗ Failed to archive: {filename}")
        time.sleep(0.3)
    
    # Save manifest
    save_manifest(folder_path, new_manifest)
    print(f"   ✓ Manifest saved")
    
    return True

# ============================================================================
# MAIN
# ============================================================================

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 sync_copilot.py <copilot_name> [--execute]")
        print("\nExample:")
        print('  python3 sync_copilot.py "BD-Trainee-Copilot"           # Dry run (safe)')
        print('  python3 sync_copilot.py "BD-Trainee-Copilot" --execute # Actually sync')
        print("\nConfigured copilots:")
        try:
            copilot_config = load_copilot_config()
            for name in copilot_config.keys():
                print(f"  - {name}")
        except:
            pass
        sys.exit(1)
    
    copilot_name = sys.argv[1]
    dry_run = "--execute" not in sys.argv
    
    print("=" * 70)
    print("MINIMALIST COPILOT SYNC")
    print("=" * 70)
    
    # Load configs
    try:
        notion_config = load_notion_config()
        copilot_config = load_copilot_config()
    except Exception as e:
        print(f"\n✗ Config error: {e}")
        sys.exit(1)
    
    # Get copilot config
    if copilot_name not in copilot_config:
        print(f"\n✗ Copilot '{copilot_name}' not found in copilot_config.json")
        sys.exit(1)
    
    config = copilot_config[copilot_name]
    parent_id = config.get('notion_parent_id')
    
    if not parent_id:
        print(f"\n✗ No notion_parent_id set for '{copilot_name}'")
        print("   Edit copilot_config.json and add the Notion parent page ID")
        sys.exit(1)
    
    # Find copilot folder
    workspace = Path(__file__).parent.parent.parent
    
    # Try different base paths
    possible_paths = [
        workspace / "Main" / "01_Spoke_BD-and-Client-Services" / copilot_name,
        workspace / "Main" / "00_Hub_Company-Wide" / copilot_name,
        workspace / "Main" / "02_Spoke_Marketing" / copilot_name,
        workspace / "Main" / "04_Spoke_HR-People" / copilot_name,
        workspace / "Main" / "05_Spoke_Risk-Compliance" / copilot_name,
    ]
    
    copilot_path = None
    for path in possible_paths:
        if path.exists():
            copilot_path = path
            break
    
    if not copilot_path:
        print(f"\n✗ Copilot folder not found for '{copilot_name}'")
        print("   Searched in:")
        for path in possible_paths:
            print(f"   - {path}")
        sys.exit(1)
    
    print(f"\nCopilot: {copilot_name}")
    print(f"Mode: {'DRY RUN' if dry_run else 'EXECUTE'}")
    
    if dry_run:
        print("\n⚠️  DRY RUN MODE - No changes will be made")
        print("   Run with --execute to actually sync")
    
    # Sync each folder
    folders_to_sync = config.get('folders_to_sync', [])
    
    if not folders_to_sync:
        print("\n✗ No folders configured to sync")
        sys.exit(1)
    
    for folder_name in folders_to_sync:
        # Handle "." as current folder
        if folder_name == ".":
            folder_path = copilot_path
        else:
            folder_path = copilot_path / folder_name
        
        if not folder_path.exists():
            print(f"\n⚠️  Folder not found: {folder_name} (skipping)")
            continue
        
        # Count files and warn if many
        md_files = list(folder_path.glob("*.md"))
        if len(md_files) > 15:
            print(f"\n⚠️  WARNING: {len(md_files)} files in {folder_name}")
            print("   This may take longer than usual")
            if not dry_run:
                response = input("   Continue? (yes/no): ")
                if response.lower() != 'yes':
                    print("   Skipped.")
                    continue
        
        success = sync_folder(notion_config, folder_path, parent_id, dry_run)
        
        if not success:
            print(f"\n✗ Sync failed for {folder_name}")
    
    print("\n" + "=" * 70)
    if dry_run:
        print("DRY RUN COMPLETE - No changes made")
        print("Run with --execute to apply changes")
    else:
        print("SYNC COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    main()

