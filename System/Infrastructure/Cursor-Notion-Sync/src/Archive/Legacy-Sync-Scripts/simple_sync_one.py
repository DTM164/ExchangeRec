#!/usr/bin/env python3
"""
SIMPLE TEST: Sync ONE file to Notion
No caching, no complexity, just basic sync
"""

import sys
import json
import requests
from pathlib import Path

def load_config():
    """Load Notion config"""
    config_path = Path(__file__).parent / "notion_config.json"
    with open(config_path) as f:
        return json.load(f)

def test_connection(config):
    """Test Notion API connection"""
    print("Testing connection...")
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    try:
        response = requests.get("https://api.notion.com/v1/users/me", headers=headers, timeout=5)
        if response.status_code == 200:
            print("✓ Connected")
            return True
        else:
            print(f"✗ Connection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def search_existing_page(config, title, parent_id):
    """Search for existing page with this title"""
    print(f"Searching for existing page: {title}")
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
                        print(f"✓ Found existing page: {child['id']}")
                        return child['id']
            print("✓ No existing page found")
            return None
        else:
            print(f"⚠ Search failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"⚠ Search error: {e}")
        return None

def update_page(config, page_id, title, content):
    """Update existing Notion page"""
    print(f"Updating page: {title}")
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
            print(f"✓ Page updated successfully")
            return {"id": page_id}
        else:
            print(f"✗ Update failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def create_page(config, title, content, parent_id):
    """Create a Notion page"""
    print(f"Creating new page: {title}")
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # Simple conversion: just paragraphs
    blocks = []
    for line in content.split('\n'):
        line = line.strip()
        if line and not line.startswith('#'):  # Skip headers for now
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
        "children": blocks[:10]  # Only first 10 blocks for testing
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            print(f"✓ Page created successfully")
            return response.json()
        else:
            print(f"✗ Failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 simple_sync_one.py <file_path>")
        print("\nExample:")
        print("  python3 simple_sync_one.py '../Main/01_Spoke_BD-and-Client-Services/BD-Trainee-Copilot/01_Product-Docs/01_Initial-Brief.md'")
        sys.exit(1)
    
    file_path = Path(sys.argv[1])
    
    print("=" * 60)
    print("SIMPLE SYNC: One File")
    print("=" * 60)
    print()
    
    # Step 1: Load config
    print("Step 1: Loading config...")
    try:
        config = load_config()
        print("✓ Config loaded")
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
    
    # Step 2: Test connection
    print("\nStep 2: Testing connection...")
    if not test_connection(config):
        sys.exit(1)
    
    # Step 3: Read file
    print(f"\nStep 3: Reading file...")
    print(f"Path: {file_path}")
    if not file_path.exists():
        print(f"✗ File not found")
        sys.exit(1)
    
    content = file_path.read_text()
    print(f"✓ Read {len(content)} characters")
    
    # Step 4: Search for existing page
    print(f"\nStep 4: Searching for existing page...")
    title = file_path.stem  # Use filename without extension
    parent_id = config['xbto_ai_hq_page_id']
    
    existing_page_id = search_existing_page(config, title, parent_id)
    
    # Step 5: Update or Create
    print(f"\nStep 5: Syncing to Notion...")
    if existing_page_id:
        result = update_page(config, existing_page_id, title, content)
        action = "UPDATED"
    else:
        result = create_page(config, title, content, parent_id)
        action = "CREATED"
    
    if result:
        print("\n" + "=" * 60)
        print(f"SUCCESS - {action}")
        print("=" * 60)
        print(f"Page ID: {result['id']}")
        if 'url' in result:
            print(f"URL: {result['url']}")
    else:
        print("\n" + "=" * 60)
        print("FAILED")
        print("=" * 60)
        sys.exit(1)

if __name__ == "__main__":
    main()

