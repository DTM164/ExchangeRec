#!/usr/bin/env python3
"""
Simple MVP: Pull ONE page from Notion → Cursor
No conflict detection, just overwrites the Cursor file
"""

import json
import requests
from pathlib import Path
import sys

def load_config():
    """Load configuration"""
    config_path = Path(__file__).parent / "notion_config.json"
    with open(config_path, 'r') as f:
        return json.load(f)

def get_page_blocks(config, page_id):
    """Get all blocks from a Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
    }
    
    blocks = []
    cursor = None
    retries = 3
    
    while True:
        url = f"https://api.notion.com/v1/blocks/{page_id}/children"
        params = {"page_size": 100}
        if cursor:
            params["start_cursor"] = cursor
        
        for attempt in range(retries):
            try:
                response = requests.get(url, headers=headers, params=params, timeout=30)
                if response.status_code == 200:
                    break
                elif attempt < retries - 1:
                    print(f"  ⚠ Retry {attempt + 1}/{retries}...")
                    import time
                    time.sleep(2)
                else:
                    print(f"  ✗ API error: {response.status_code}")
                    return blocks
            except requests.exceptions.Timeout:
                if attempt < retries - 1:
                    print(f"  ⚠ Timeout, retry {attempt + 1}/{retries}...")
                    import time
                    time.sleep(2)
                else:
                    print(f"  ✗ Timeout after {retries} attempts")
                    return blocks
            except Exception as e:
                print(f"  ✗ Error: {e}")
                return blocks
        
        data = response.json()
        new_blocks = data.get('results', [])
        blocks.extend(new_blocks)
        print(f"  ✓ Got {len(new_blocks)} blocks (total: {len(blocks)})")
        
        if not data.get('has_more'):
            break
        cursor = data.get('next_cursor')
    
    return blocks

def blocks_to_markdown(blocks):
    """Convert Notion blocks to markdown (simple version)"""
    markdown = []
    
    for block in blocks:
        block_type = block.get('type')
        
        if block_type == 'heading_1':
            text = extract_text(block['heading_1']['rich_text'])
            markdown.append(f"# {text}\n\n")
        
        elif block_type == 'heading_2':
            text = extract_text(block['heading_2']['rich_text'])
            markdown.append(f"## {text}\n\n")
        
        elif block_type == 'heading_3':
            text = extract_text(block['heading_3']['rich_text'])
            markdown.append(f"### {text}\n\n")
        
        elif block_type == 'paragraph':
            text = extract_text(block['paragraph']['rich_text'])
            if text.strip():
                markdown.append(f"{text}\n\n")
        
        elif block_type == 'bulleted_list_item':
            text = extract_text(block['bulleted_list_item']['rich_text'])
            markdown.append(f"- {text}\n")
        
        elif block_type == 'numbered_list_item':
            text = extract_text(block['numbered_list_item']['rich_text'])
            markdown.append(f"1. {text}\n")
        
        # Add more block types as needed
    
    return ''.join(markdown)

def extract_text(rich_text_array):
    """Extract plain text from Notion rich_text array"""
    result = []
    for item in rich_text_array:
        text = item.get('text', {}).get('content', '')
        annotations = item.get('annotations', {})
        
        # Simple formatting (can be enhanced later)
        if annotations.get('bold'):
            text = f"**{text}**"
        if annotations.get('italic'):
            text = f"*{text}*"
        if annotations.get('code'):
            text = f"`{text}`"
        
        # Links
        if item.get('href'):
            text = f"[{text}]({item['href']})"
        
        result.append(text)
    
    return ''.join(result)

def find_page_by_title(config, title, parent_id, max_depth=2):
    """Find a Notion page by title, searching recursively under parent.

    This matches the Knowledge Base structure:
    Knowledge Base -> Department page (e.g. BU Business) -> KNW/REF page.
    """
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
    }

    # Breadth-first search up to max_depth levels
    from collections import deque

    queue = deque()
    queue.append((parent_id, 0))

    while queue:
        current_parent, depth = queue.popleft()

        if depth > max_depth:
            continue

        try:
            response = requests.get(
                f"https://api.notion.com/v1/blocks/{current_parent}/children?page_size=100",
                headers=headers,
                timeout=10
            )
        except Exception as e:
            print(f"  ✗ Error listing children for {current_parent[:8]}: {e}")
            continue

        if response.status_code != 200:
            print(f"  ✗ Failed to list children for {current_parent[:8]}: {response.status_code}")
            continue

        results = response.json().get('results', [])
        for child in results:
            if child.get('type') == 'child_page':
                child_title = child.get('child_page', {}).get('title', '')
                if child_title == title:
                    return child['id']
                # Enqueue child pages to search deeper (departments, subfolders)
                if depth < max_depth:
                    queue.append((child['id'], depth + 1))

    return None

def find_cursor_file_by_title(title):
    """Find Cursor file by matching title to KNW/REF filenames under XBTO/Knowledge."""
    base_path = Path(__file__).parent.parent.parent
    scope = [
        base_path / "XBTO/Knowledge"
    ]
    
    # First, try exact stem match (expected: page title == filename without extension)
    for scope_path in scope:
        if not scope_path.exists():
            continue
        for md_file in scope_path.rglob("*.md"):
            if md_file.stem == title:
                return md_file
    
    # Fallback: normalized comparison (spaces vs underscores/dashes)
    normalized_title = title.replace('_', ' ').replace('-', ' ').strip().lower()
    for scope_path in scope:
        if not scope_path.exists():
            continue
        for md_file in scope_path.rglob("*.md"):
            normalized_stem = md_file.stem.replace('_', ' ').replace('-', ' ').strip().lower()
            if normalized_stem == normalized_title:
                return md_file
    
    return None

def pull_page(config, page_title, dry_run=False):
    """Pull one page from Notion to Cursor"""
    parent_id = config['xbto_ai_hq_page_id']
    
    # Find Notion page
    print(f"🔍 Looking for Notion page: '{page_title}'...")
    page_id = find_page_by_title(config, page_title, parent_id)
    
    if not page_id:
        print(f"❌ Page '{page_title}' not found in Notion")
        return False
    
    print(f"✓ Found Notion page: {page_id[:8]}...")
    
    # Get page content
    print("📥 Fetching content from Notion...")
    blocks = get_page_blocks(config, page_id)
    print(f"✓ Got {len(blocks)} blocks")
    
    # Convert to markdown
    print("🔄 Converting to markdown...")
    markdown_content = blocks_to_markdown(blocks)
    
    # Find Cursor file
    print(f"🔍 Looking for Cursor file...")
    cursor_file = find_cursor_file_by_title(page_title)
    
    if not cursor_file:
        print(f"❌ No Cursor file found for '{page_title}'")
        print(f"   Create the file first, then pull will work")
        return False
    
    print(f"✓ Found Cursor file: {cursor_file}")
    
    if dry_run:
        print("\n[DRY RUN] Would update:")
        print(f"  {cursor_file}")
        print(f"\nPreview (first 500 chars):")
        print(markdown_content[:500])
        return True
    
    # Write to Cursor file
    print(f"💾 Writing to Cursor file...")
    cursor_file.write_text(markdown_content)
    print(f"✓ Done! Updated: {cursor_file}")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python notion_to_cursor_pull.py <page-title> [--dry-run]")
        print("\nExample:")
        print("  python notion_to_cursor_pull.py 'README'")
        print("  python notion_to_cursor_pull.py 'BD Trainee Copilot Instructions' --dry-run")
        sys.exit(1)
    
    page_title = sys.argv[1]
    dry_run = '--dry-run' in sys.argv
    
    config = load_config()
    
    print("=" * 60)
    print("Notion → Cursor Pull (MVP)")
    print("=" * 60)
    if dry_run:
        print("⚠ DRY RUN MODE - No changes will be made\n")
    
    success = pull_page(config, page_title, dry_run)
    
    if success:
        print("\n" + "=" * 60)
        print("✓ Pull complete!")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("✗ Pull failed")
        print("=" * 60)
        sys.exit(1)

