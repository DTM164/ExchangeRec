#!/usr/bin/env python3
"""
Diagnostic script to test what type of object each ID is
"""
import requests
import json

TOKEN = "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"

ids_to_test = {
    "Departmental Copilots (WORKS)": "2ab9a0d5-9e49-80fd-995a-cc0277d85c5a",
    "Knowledge Base URL 1": "2ad9a0d5-9e49-8095-aa06-dc583ed5873f",
    "Knowledge Base URL 2 (user provided)": "1379a0d5-9e49-800b-82c7-c5a2178abc66"
}

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Notion-Version": "2022-06-28"
}

print("=" * 80)
print("Notion ID Diagnostic Test")
print("=" * 80)
print()

for name, page_id in ids_to_test.items():
    print(f"\n{name}")
    print(f"ID: {page_id}")
    print("-" * 80)
    
    # Test 1: Try as Page
    print("Testing as PAGE:")
    try:
        response = requests.get(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"  ✓ SUCCESS - This is a PAGE")
            print(f"  Object type: {data.get('object')}")
            if 'properties' in data and 'title' in data['properties']:
                title = data['properties']['title'].get('title', [{}])[0].get('plain_text', 'N/A')
                print(f"  Title: {title}")
        else:
            print(f"  ✗ FAILED as page - Status {response.status_code}")
            if response.status_code == 404:
                print(f"  Error: {response.json().get('message', 'Unknown')}")
    except Exception as e:
        print(f"  ✗ ERROR: {e}")
    
    # Test 2: Try as Database
    print("\nTesting as DATABASE:")
    try:
        response = requests.get(f"https://api.notion.com/v1/databases/{page_id}", headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"  ✓ SUCCESS - This is a DATABASE")
            print(f"  Object type: {data.get('object')}")
            title = data.get('title', [{}])
            if title:
                title_text = title[0].get('plain_text', 'N/A')
                print(f"  Title: {title_text}")
        else:
            print(f"  ✗ FAILED as database - Status {response.status_code}")
    except Exception as e:
        print(f"  ✗ ERROR: {e}")
    
    print()

print("=" * 80)
print("Diagnosis Complete")
print("=" * 80)


