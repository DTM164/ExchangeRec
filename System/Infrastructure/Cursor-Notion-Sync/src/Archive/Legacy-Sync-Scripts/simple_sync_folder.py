#!/usr/bin/env python3
"""
SIMPLE SYNC: Sync all markdown files in a folder
"""

import sys
import json
import requests
from pathlib import Path
import time

def load_config():
    """Load Notion config"""
    config_path = Path(__file__).parent / "notion_config.json"
    with open(config_path) as f:
        return json.load(f)

def search_existing_page(config, title, parent_id):
    """Search for existing page with this title"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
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
        else:
            return None
    except Exception as e:
        print(f"⚠ Search error: {e}")
        return None

def update_page(config, page_id, title, content):
    """Update existing Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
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
                except:
                    pass
    except:
        pass
    
    # Add new blocks
    blocks = []
    for line in content.split('\n'):
        line = line.strip()
        if line and not line.startswith('#'):
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": line[:2000]}}]
                }
            })
    
    try:
        response = requests.patch(
            f"https://api.notion.com/v1/blocks/{page_id}/children",
            headers=headers,
            json={"children": blocks[:10]},
            timeout=10
        )
        if response.status_code == 200:
            return {"id": page_id}
        else:
            return None
    except Exception as e:
        return None

def create_page(config, title, content, parent_id):
    """Create a Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # Simple conversion: just paragraphs
    blocks = []
    for line in content.split('\n'):
        line = line.strip()
        if line and not line.startswith('#'):
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": line[:2000]}}]
                }
            })
    
    payload = {
        "parent": {"page_id": parent_id},
        "properties": {
            "title": {"title": [{"text": {"content": title}}]}
        },
        "children": blocks[:10]
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        return None

def sync_file(config, file_path, parent_id):
    """Sync one file to Notion"""
    title = file_path.stem
    
    try:
        content = file_path.read_text()
    except Exception as e:
        return f"✗ Read error: {e}"
    
    # Search for existing
    existing_page_id = search_existing_page(config, title, parent_id)
    
    # Update or create
    if existing_page_id:
        result = update_page(config, existing_page_id, title, content)
        action = "UPDATED"
    else:
        result = create_page(config, title, content, parent_id)
        action = "CREATED"
    
    if result:
        return f"✓ {action}"
    else:
        return f"✗ Failed"

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 simple_sync_folder.py <folder_path>")
        print("\nExample:")
        print('  python3 simple_sync_folder.py "/Users/mcxbto/Documents/XBTO Copilots/Main/01_Spoke_BD-and-Client-Services/BD-Trainee-Copilot/01_Product-Docs"')
        sys.exit(1)
    
    folder_path = Path(sys.argv[1])
    
    print("=" * 60)
    print("SIMPLE SYNC: Folder")
    print("=" * 60)
    print()
    
    # Load config
    try:
        config = load_config()
        print("✓ Config loaded")
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
    
    # Find markdown files
    print(f"\nScanning: {folder_path.name}")
    md_files = list(folder_path.glob("*.md"))
    
    if not md_files:
        print("✗ No markdown files found")
        sys.exit(1)
    
    print(f"✓ Found {len(md_files)} files")
    print()
    
    # Sync each file
    parent_id = config['xbto_ai_hq_page_id']
    created = 0
    updated = 0
    failed = 0
    
    for i, file_path in enumerate(md_files, 1):
        print(f"[{i}/{len(md_files)}] {file_path.name}...")
        result = sync_file(config, file_path, parent_id)
        print(f"        {result}")
        
        if "CREATED" in result:
            created += 1
        elif "UPDATED" in result:
            updated += 1
        else:
            failed += 1
        
        # Small delay to avoid rate limiting
        if i < len(md_files):
            time.sleep(0.5)
    
    # Summary
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total:   {len(md_files)} files")
    print(f"Created: {created}")
    print(f"Updated: {updated}")
    print(f"Failed:  {failed}")

if __name__ == "__main__":
    main()





