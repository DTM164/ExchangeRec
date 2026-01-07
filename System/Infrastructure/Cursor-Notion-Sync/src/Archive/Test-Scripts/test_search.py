#!/usr/bin/env python3
"""
Test script to debug the search_existing_page function
"""

import json
import requests
from pathlib import Path

# Load config
with open('notion_config.json', 'r') as f:
    config = json.load(f)

parent_id = config['xbto_ai_hq_page_id']
test_title = "README"

headers = {
    "Authorization": f"Bearer {config['notion_api_token']}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json"
}

print(f"Testing search for: '{test_title}'")
print(f"Parent ID: {parent_id}")
print()

# Get all child pages
print("Fetching children...")
response = requests.get(
    f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=100",
    headers=headers,
    timeout=10
)

if response.status_code == 200:
    results = response.json().get('results', [])
    print(f"✓ Found {len(results)} children blocks")
    print()
    
    # Show all child_page blocks
    child_pages = []
    for child in results:
        child_type = child.get('type')
        if child_type == 'child_page':
            child_title = child.get('child_page', {}).get('title', '')
            child_id = child.get('id', '')
            child_pages.append((child_title, child_id))
            print(f"  child_page: '{child_title}'")
            print(f"    ID: {child_id}")
            print()
    
    print(f"Total child_page blocks: {len(child_pages)}")
    print()
    
    # Check for match
    print(f"Looking for exact match: '{test_title}'")
    matches = [cp for cp in child_pages if cp[0] == test_title]
    
    if matches:
        print(f"✓ FOUND {len(matches)} match(es):")
        for title, page_id in matches:
            print(f"  '{title}' -> {page_id}")
    else:
        print(f"✗ NO MATCH FOUND")
        print(f"  Available titles: {[cp[0] for cp in child_pages[:10]]}")
else:
    print(f"✗ Error: {response.status_code}")
    print(response.text[:500])


