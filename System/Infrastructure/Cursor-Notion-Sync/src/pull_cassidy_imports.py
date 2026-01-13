#!/usr/bin/env python3
"""
Pull files from Notion page "4_Files-to-Import" (or "6_Files-to-Import" for harperOS)
and save them to Cursor workspace.
"""

import os
import sys
import json
import requests
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Import from main sync script
from cursor_to_notion_sync import (
    load_config,
    fetch_page_blocks,
    notion_blocks_to_markdown,
    BASE_PATH
)

def find_page_by_title(config, title, parent_id):
    """Find a Notion page by title under a parent page."""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    # Get all child pages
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
    except Exception as e:
        print(f"Error finding page: {e}")
    
    return None

def get_all_child_pages(config, parent_id):
    """Get all child pages under a parent page."""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    pages = []
    start_cursor = None
    
    while True:
        params = {"page_size": 100}
        if start_cursor:
            params["start_cursor"] = start_cursor
        
        try:
            response = requests.get(
                f"https://api.notion.com/v1/blocks/{parent_id}/children",
                headers=headers,
                params=params,
                timeout=10
            )
            if response.status_code != 200:
                break
            
            data = response.json()
            results = data.get('results', [])
            
            for child in results:
                if child.get('type') == 'child_page':
                    child_title = child.get('child_page', {}).get('title', '')
                    pages.append({
                        'id': child['id'],
                        'title': child_title
                    })
            
            if not data.get('has_more'):
                break
            start_cursor = data.get('next_cursor')
        except Exception as e:
            print(f"Error fetching child pages: {e}")
            break
    
    return pages

def pull_file_from_notion(config, page_id, page_title, output_dir):
    """Pull a single file from Notion and save to Cursor."""
    print(f"📥 Pulling: {page_title}")
    
    # Get page content
    blocks = fetch_page_blocks(config, page_id)
    if not blocks:
        print(f"  ⚠️  No content found")
        return False
    
    # Convert to markdown
    markdown = notion_blocks_to_markdown(blocks)
    if not markdown.strip():
        print(f"  ⚠️  Empty content")
        return False
    
    # Create filename from title
    filename = page_title
    if not filename.endswith('.md'):
        filename = filename + '.md'
    
    # Save to file
    output_path = output_dir / filename
    output_path.write_text(markdown, encoding='utf-8')
    print(f"  ✓ Saved: {output_path.relative_to(BASE_PATH)}")
    
    return True

def main():
    print("=" * 60)
    print("Pull Files-to-Import from Notion")
    print("=" * 60)
    print()
    
    # Load config
    config = load_config('xbto_notion_config.json')
    
    # Determine folder name based on workspace
    workspace = config.get('workspace', 'xbto')
    if workspace == 'harperOS':
        import_folder_name = "6_Files-to-Import"
        brand_folder = "harperOS"
    else:
        import_folder_name = "4_Files-to-Import"
        brand_folder = "XBTO AI"
    
    # Find the parent page
    parent_page_id = config.get('xbto_ai_root_page_id') or config.get('xbto_ai_hq_page_id')
    if not parent_page_id:
        print("❌ xbto_ai_root_page_id not configured")
        sys.exit(1)
    
    # Find import page
    print(f"🔍 Looking for '{import_folder_name}'...")
    import_page_id = find_page_by_title(
        config,
        import_folder_name,
        parent_page_id
    )
    
    if not import_page_id:
        print("❌ Page not found. Checking root folder structure...")
        # Try finding it under root folder pages
        root_folder_pages = config.get('root_folder_pages', {})
        for folder_name, folder_id in root_folder_pages.items():
            import_page_id = find_page_by_title(
                config,
                import_folder_name,
                folder_id
            )
            if import_page_id:
                break
        
        if not import_page_id:
            print("❌ Page not found in any root folder")
            sys.exit(1)
    
    print(f"✓ Found page: {import_page_id[:8]}...")
    print()
    
    # Get all child pages (the files)
    print("📋 Getting list of files...")
    child_pages = get_all_child_pages(config, import_page_id)
    print(f"✓ Found {len(child_pages)} files")
    print()
    
    if not child_pages:
        print("⚠️  No files found in this page")
        return
    
    # Create output directory
    output_dir = BASE_PATH / brand_folder / import_folder_name
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"📁 Output directory: {output_dir.relative_to(BASE_PATH)}")
    print()
    
    # Pull each file
    print("=" * 60)
    print("Pulling files...")
    print("=" * 60)
    print()
    
    success_count = 0
    error_count = 0
    
    for i, page in enumerate(child_pages, 1):
        print(f"[{i}/{len(child_pages)}] ", end="")
        if pull_file_from_notion(config, page['id'], page['title'], output_dir):
            success_count += 1
        else:
            error_count += 1
        print()
    
    print()
    print("=" * 60)
    print(f"Complete: {success_count} succeeded, {error_count} failed")
    print("=" * 60)

if __name__ == "__main__":
    main()

