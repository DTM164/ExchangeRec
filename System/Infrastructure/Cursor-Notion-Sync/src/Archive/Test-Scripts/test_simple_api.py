#!/usr/bin/env python3
"""Minimal test - just get page info, not blocks"""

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

print("Testing minimal Notion API call...")
print()

# Just get child pages list (this worked before)
print("Getting child pages list...")
try:
    response = requests.get(
        f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=10",
        headers=headers,
        timeout=5
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        results = response.json().get('results', [])
        print(f"✓ Got {len(results)} children")
        
        # Find README
        for child in results:
            if child.get('type') == 'child_page':
                title = child.get('child_page', {}).get('title', '')
                if 'README' in title:
                    page_id = child['id']
                    print(f"✓ Found: '{title}'")
                    print(f"  Page ID: {page_id}")
                    print()
                    
                    # Try getting page metadata (not blocks)
                    print("Getting page metadata (not blocks)...")
                    try:
                        page_response = requests.get(
                            f"https://api.notion.com/v1/pages/{page_id}",
                            headers=headers,
                            timeout=5
                        )
                        print(f"  Status: {page_response.status_code}")
                        if page_response.status_code == 200:
                            page_data = page_response.json()
                            print(f"  ✓ Got page metadata")
                            print(f"  Last edited: {page_data.get('last_edited_time', 'N/A')}")
                        else:
                            print(f"  ✗ Error: {page_response.text[:200]}")
                    except Exception as e:
                        print(f"  ✗ Exception: {type(e).__name__}: {e}")
                    break
    else:
        print(f"✗ Error: {response.text[:200]}")
except Exception as e:
    print(f"✗ Exception: {type(e).__name__}: {e}")

print()
print("Test complete!")





