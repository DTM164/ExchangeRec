#!/usr/bin/env python3
"""Quick test to see if we can connect to Notion API"""

import json
import requests
from pathlib import Path

config_path = Path(__file__).parent / "notion_config.json"
with open(config_path, 'r') as f:
    config = json.load(f)

headers = {
    "Authorization": f"Bearer {config['notion_api_token']}",
    "Notion-Version": "2022-06-28",
}

parent_id = config['xbto_ai_hq_page_id']

print("Testing Notion API connection...")
print(f"Parent ID: {parent_id[:8]}...")
print()

# Test 1: Get child pages (should be fast)
print("1. Getting child pages...")
try:
    response = requests.get(
        f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=10",
        headers=headers,
        timeout=10
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        results = response.json().get('results', [])
        print(f"   ✓ Got {len(results)} children")
        
        # Find README
        for child in results:
            if child.get('type') == 'child_page':
                title = child.get('child_page', {}).get('title', '')
                if 'README' in title:
                    page_id = child['id']
                    print(f"   ✓ Found README page: {title}")
                    print(f"   Page ID: {page_id[:8]}...")
                    print()
                    
                    # Test 2: Get just first 5 blocks
                    print("2. Getting first 5 blocks from README page...")
                    try:
                        block_response = requests.get(
                            f"https://api.notion.com/v1/blocks/{page_id}/children?page_size=5",
                            headers=headers,
                            timeout=10
                        )
                        print(f"   Status: {block_response.status_code}")
                        if block_response.status_code == 200:
                            blocks = block_response.json().get('results', [])
                            print(f"   ✓ Got {len(blocks)} blocks")
                            print()
                            print("3. Block types found:")
                            for i, block in enumerate(blocks[:5]):
                                block_type = block.get('type')
                                if block_type == 'heading_3':
                                    text = block['heading_3']['rich_text'][0]['text']['content']
                                    print(f"   {i+1}. {block_type}: {text[:50]}...")
                                elif block_type == 'paragraph':
                                    text = block['paragraph']['rich_text'][0]['text']['content'] if block['paragraph']['rich_text'] else ''
                                    print(f"   {i+1}. {block_type}: {text[:50]}...")
                                else:
                                    print(f"   {i+1}. {block_type}")
                        else:
                            print(f"   ✗ Error: {block_response.text[:200]}")
                    except Exception as e:
                        print(f"   ✗ Exception: {e}")
                    break
    else:
        print(f"   ✗ Error: {response.text[:200]}")
except Exception as e:
    print(f"   ✗ Exception: {e}")

print()
print("Done!")





