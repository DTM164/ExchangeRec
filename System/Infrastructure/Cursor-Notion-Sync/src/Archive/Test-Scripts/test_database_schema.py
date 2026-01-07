#!/usr/bin/env python3
"""Get database schema to verify property names"""

import json
import requests
from pathlib import Path

config_path = Path(__file__).parent / "notion_config.json"
with open(config_path, 'r') as f:
    config = json.load(f)

database_id = config['xbto_ai_hq_database_id']

headers = {
    "Authorization": f"Bearer {config['notion_api_token']}",
    "Notion-Version": "2022-06-28",
}

print("Getting database schema...")
print(f"Database ID: {database_id}")
print()

try:
    response = requests.get(
        f"https://api.notion.com/v1/databases/{database_id}",
        headers=headers,
        timeout=10
    )
    
    if response.status_code == 200:
        db = response.json()
        properties = db.get('properties', {})
        
        print("Database properties:")
        print("=" * 60)
        for prop_name, prop_info in properties.items():
            prop_type = prop_info.get('type', 'unknown')
            print(f"  {prop_name}: {prop_type}")
            
            # Check if this is the title property
            if prop_type == 'title':
                print(f"    ⭐ THIS IS THE TITLE PROPERTY")
        
        print()
        print("=" * 60)
        print("✓ Schema retrieved successfully")
    else:
        print(f"✗ Error: {response.status_code}")
        print(response.text[:500])
except Exception as e:
    print(f"✗ Exception: {e}")





