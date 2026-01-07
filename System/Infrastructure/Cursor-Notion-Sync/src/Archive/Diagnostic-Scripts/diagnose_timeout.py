#!/usr/bin/env python3
"""
Diagnostic script with timing to understand Notion API performance
"""

import json
import requests
import time
from pathlib import Path

config_path = Path(__file__).parent / "notion_config.json"
with open(config_path, 'r') as f:
    config = json.load(f)

headers = {
    "Authorization": f"Bearer {config['notion_api_token']}",
    "Notion-Version": "2022-06-28",
}

parent_id = config['xbto_ai_hq_page_id']

print("=" * 60)
print("Notion API Performance Diagnostic")
print("=" * 60)
print()
print("Expected timings:")
print("  - List child pages: < 1 second")
print("  - Get page metadata: < 1 second")
print("  - Get 10 blocks: < 2 seconds")
print("  - Get 100 blocks: < 5 seconds")
print()
print("If any call takes > 10 seconds, it's likely timing out.")
print()
print("=" * 60)
print()

# Test 1: List child pages
print("Test 1: List child pages (should be < 1 sec)")
start = time.time()
try:
    response = requests.get(
        f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=10",
        headers=headers,
        timeout=5
    )
    elapsed = time.time() - start
    print(f"  ✓ Completed in {elapsed:.2f} seconds")
    print(f"  Status: {response.status_code}")
    
    if response.status_code == 200:
        results = response.json().get('results', [])
        print(f"  Found {len(results)} children")
        
        # Find README
        readme_id = None
        for child in results:
            if child.get('type') == 'child_page':
                title = child.get('child_page', {}).get('title', '')
                if 'README' in title:
                    readme_id = child['id']
                    print(f"  ✓ Found README: '{title}'")
                    print(f"    ID: {readme_id[:8]}...")
                    break
        
        if readme_id:
            print()
            print("Test 2: Get page metadata (should be < 1 sec)")
            start = time.time()
            try:
                page_response = requests.get(
                    f"https://api.notion.com/v1/pages/{readme_id}",
                    headers=headers,
                    timeout=5
                )
                elapsed = time.time() - start
                print(f"  ✓ Completed in {elapsed:.2f} seconds")
                print(f"  Status: {page_response.status_code}")
                
                if page_response.status_code == 200:
                    print()
                    print("Test 3: Get first 5 blocks (should be < 2 sec)")
                    start = time.time()
                    try:
                        blocks_response = requests.get(
                            f"https://api.notion.com/v1/blocks/{readme_id}/children?page_size=5",
                            headers=headers,
                            timeout=10
                        )
                        elapsed = time.time() - start
                        print(f"  ✓ Completed in {elapsed:.2f} seconds")
                        print(f"  Status: {blocks_response.status_code}")
                        
                        if blocks_response.status_code == 200:
                            blocks = blocks_response.json().get('results', [])
                            print(f"  Got {len(blocks)} blocks")
                            print()
                            print("Test 4: Get all blocks (might take longer)")
                            print("  Starting... (will timeout after 15 seconds)")
                            start = time.time()
                            try:
                                all_blocks_response = requests.get(
                                    f"https://api.notion.com/v1/blocks/{readme_id}/children?page_size=100",
                                    headers=headers,
                                    timeout=15
                                )
                                elapsed = time.time() - start
                                print(f"  ✓ Completed in {elapsed:.2f} seconds")
                                print(f"  Status: {all_blocks_response.status_code}")
                                
                                if all_blocks_response.status_code == 200:
                                    all_blocks = all_blocks_response.json().get('results', [])
                                    print(f"  Got {len(all_blocks)} blocks")
                                    print()
                                    print("=" * 60)
                                    print("✓ ALL TESTS PASSED")
                                    print("=" * 60)
                                else:
                                    print(f"  ✗ Error: {all_blocks_response.text[:200]}")
                            except requests.exceptions.Timeout:
                                elapsed = time.time() - start
                                print(f"  ✗ TIMEOUT after {elapsed:.2f} seconds")
                                print("  → This is the problem! Getting all blocks times out.")
                            except Exception as e:
                                elapsed = time.time() - start
                                print(f"  ✗ Error after {elapsed:.2f} seconds: {e}")
                        else:
                            print(f"  ✗ Error: {blocks_response.text[:200]}")
                    except requests.exceptions.Timeout:
                        elapsed = time.time() - start
                        print(f"  ✗ TIMEOUT after {elapsed:.2f} seconds")
                        print("  → Problem: Even getting 5 blocks times out!")
                    except Exception as e:
                        elapsed = time.time() - start
                        print(f"  ✗ Error after {elapsed:.2f} seconds: {e}")
                else:
                    print(f"  ✗ Error: {page_response.text[:200]}")
            except requests.exceptions.Timeout:
                elapsed = time.time() - start
                print(f"  ✗ TIMEOUT after {elapsed:.2f} seconds")
            except Exception as e:
                elapsed = time.time() - start
                print(f"  ✗ Error after {elapsed:.2f} seconds: {e}")
    else:
        print(f"  ✗ Error: {response.text[:200]}")
except requests.exceptions.Timeout:
    elapsed = time.time() - start
    print(f"  ✗ TIMEOUT after {elapsed:.2f} seconds")
    print("  → Problem: Can't even list child pages!")
except Exception as e:
    elapsed = time.time() - start
    print(f"  ✗ Error after {elapsed:.2f} seconds: {e}")

print()
print("=" * 60)
print("Diagnostic complete!")
print("=" * 60)





