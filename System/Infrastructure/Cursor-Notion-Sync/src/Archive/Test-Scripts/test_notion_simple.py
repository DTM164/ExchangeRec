#!/usr/bin/env python3
"""
Simple test script to check Notion API connectivity
"""

import requests
import json

# Load config
with open('notion_config.json', 'r') as f:
    config = json.load(f)

token = config['notion_api_token']
page_id = config['xbto_ai_hq_page_id']

headers = {
    "Authorization": f"Bearer {token}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json"
}

print("Testing Notion API...")
print(f"Token: {token[:20]}...")
print(f"Page ID: {page_id}")
print()

# Test 1: Get user info
print("Test 1: Get user info...")
try:
    response = requests.get("https://api.notion.com/v1/users/me", headers=headers, timeout=5)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"✓ Connected as: {response.json().get('name')}")
    else:
        print(f"✗ Error: {response.text}")
except Exception as e:
    print(f"✗ Exception: {e}")

print()

# Test 2: Get page info
print("Test 2: Get page info...")
try:
    response = requests.get(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, timeout=5)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"✓ Page access confirmed")
    else:
        print(f"✗ Error: {response.text}")
except Exception as e:
    print(f"✗ Exception: {e}")

print()

# Test 3: Create a simple test page
print("Test 3: Create test page...")
payload = {
    "parent": {"page_id": page_id},
    "properties": {
        "title": {"title": [{"text": {"content": "API Test Page"}}]}
    },
    "children": [
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": "This is a test"}}]
            }
        }
    ]
}

try:
    response = requests.post("https://api.notion.com/v1/pages", 
                            headers=headers, 
                            json=payload,
                            timeout=10)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"✓ Page created successfully")
    else:
        print(f"✗ Error: {response.text}")
except Exception as e:
    print(f"✗ Exception: {e}")

print()
print("Done!")


