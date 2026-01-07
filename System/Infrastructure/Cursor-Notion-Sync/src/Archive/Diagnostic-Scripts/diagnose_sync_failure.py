#!/usr/bin/env python3
"""
Diagnose why sync claims success but files don't appear in Notion
"""

import json
import requests
from pathlib import Path

# Load config
config_path = Path(__file__).parent / "notion_config.json"
with open(config_path, 'r') as f:
    config = json.load(f)

# Load manifest
manifest_path = Path(__file__).parent / "sync_manifest.json"
with open(manifest_path, 'r') as f:
    manifest = json.load(f)

headers = {
    "Authorization": f"Bearer {config['notion_api_token']}",
    "Notion-Version": "2022-06-28"
}

print("=" * 60)
print("Notion Sync Diagnostic")
print("=" * 60)
print()

# Test 1: Check if we can access the Knowledge Base page
print("TEST 1: Can we access the Knowledge Base page?")
kb_page_id = config['xbto_ai_hq_page_id']
print(f"Knowledge Base ID: {kb_page_id}")

try:
    response = requests.get(f"https://api.notion.com/v1/pages/{kb_page_id}", headers=headers, timeout=10)
    if response.status_code == 200:
        page_data = response.json()
        print(f"✓ YES - Page exists")
        print(f"  Title: {page_data.get('properties', {}).get('title', {}).get('title', [{}])[0].get('plain_text', 'N/A')}")
        print(f"  Archived: {page_data.get('archived', False)}")
    else:
        print(f"✗ NO - Status {response.status_code}")
        print(f"  Error: {response.text}")
except Exception as e:
    print(f"✗ ERROR: {e}")

print()

# Test 2: Check if newly created pages actually exist
print("TEST 2: Do newly created pages actually exist?")
print()

new_files = [
    ("KNW_BD_Master-Retrieval-BD-Trainee.md", "2ae9a0d5-9e49-8198-add2-eb10aed44aed"),
    ("KNW_HR_Employee-Onboarding-Essentials.md", "2ae9a0d5-9e49-8114-bb50-e58efa0e57f3"),
    ("KNW_MK_XBTO-Copilots-and-Resources.md", "2ae9a0d5-9e49-8126-9947-cdb9105a28db")
]

for filename, page_id in new_files:
    print(f"Checking: {filename}")
    try:
        response = requests.get(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, timeout=10)
        if response.status_code == 200:
            page_data = response.json()
            print(f"  ✓ Page exists")
            print(f"    Archived: {page_data.get('archived', False)}")
            print(f"    Parent type: {page_data.get('parent', {}).get('type', 'unknown')}")
            print(f"    Parent ID: {page_data.get('parent', {}).get('page_id', 'N/A')}")
            print(f"    Created: {page_data.get('created_time', 'N/A')}")
            print(f"    URL: https://www.notion.so/xbto/{page_id}")
        else:
            print(f"  ✗ Page NOT FOUND - Status {response.status_code}")
            print(f"    Error: {response.text}")
    except Exception as e:
        print(f"  ✗ ERROR: {e}")
    print()

# Test 3: Check what children the Knowledge Base page has
print("TEST 3: What children does the Knowledge Base page have?")
print()

try:
    response = requests.get(
        f"https://api.notion.com/v1/blocks/{kb_page_id}/children?page_size=100",
        headers=headers,
        timeout=10
    )
    if response.status_code == 200:
        children = response.json().get('results', [])
        print(f"Found {len(children)} direct children:")
        for child in children:
            if child.get('type') == 'child_page':
                title = child.get('child_page', {}).get('title', 'Untitled')
                child_id = child['id']
                print(f"  - {title} ({child_id})")
    else:
        print(f"✗ Failed to get children - Status {response.status_code}")
        print(f"  Error: {response.text}")
except Exception as e:
    print(f"✗ ERROR: {e}")

print()
print("=" * 60)
print("Diagnostic complete")
print("=" * 60)

