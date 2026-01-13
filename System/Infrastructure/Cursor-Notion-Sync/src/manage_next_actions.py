#!/usr/bin/env python3
"""
Next Actions Notion Database Manager
Manages tasks in the Next Actions Notion database (add, update, delete, query)

Usage:
    python manage_next_actions.py add "Task name" --category "XBTO" --priority "High" --due "2025-12-15"
    python manage_next_actions.py update <page_id> --done
    python manage_next_actions.py delete <page_id>
    python manage_next_actions.py list --category "XBTO" --priority "High"
    python manage_next_actions.py query --done false

Database ID: 29ba4e19626780809196f42e7e617359
Properties: Task (title), Category (select), Priority (select), Due (date), Done (checkbox)

Author: Michael Chauliac
Created: 2025-12-11
"""

import json
import sys
import requests
import argparse
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any, List

# Database ID for Next Actions (32-char hex, will be formatted as UUID)
NEXT_ACTIONS_DB_ID_RAW = "29ba4e19626780809196f42e7e617359"

def format_database_id(db_id: str) -> str:
    """Format 32-char hex database ID as UUID format."""
    if len(db_id) == 32 and '-' not in db_id:
        return f"{db_id[:8]}-{db_id[8:12]}-{db_id[12:16]}-{db_id[16:20]}-{db_id[20:]}"
    return db_id

NEXT_ACTIONS_DB_ID = format_database_id(NEXT_ACTIONS_DB_ID_RAW)

# Load Notion API token from config
# Try harperOS config first (Next Actions is in harperOS workspace), fallback to XBTO config
HARPER_CONFIG_PATH = Path(__file__).parent.parent / "config" / "harper_notion_config.json"
XBTO_CONFIG_PATH = Path(__file__).parent.parent / "config" / "notion_config.json"

def load_config():
    """Load Notion API token from config file. Try harperOS first, then XBTO."""
    # Try harperOS config first (Next Actions database is in harperOS workspace)
    for config_path in [HARPER_CONFIG_PATH, XBTO_CONFIG_PATH]:
        try:
            if config_path.exists():
                with open(config_path, 'r') as f:
                    config = json.load(f)
                token = config.get('notion_api_token')
                if token and not token.startswith('YOUR_'):
                    return token
        except (FileNotFoundError, json.JSONDecodeError):
            continue
    
    print(f"❌ Error: Could not find valid Notion API token")
    print(f"   Checked: {HARPER_CONFIG_PATH.name} and {XBTO_CONFIG_PATH.name}")
    sys.exit(1)

def get_headers(token: str) -> Dict[str, str]:
    """Get Notion API headers."""
    return {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }

def create_task(
    token: str,
    task: str,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    due: Optional[str] = None,
    done: bool = False
) -> Optional[Dict[str, Any]]:
    """Create a new task in the Next Actions database."""
    headers = get_headers(token)
    
    properties = {
        "Task": {
            "title": [{"text": {"content": task}}]
        }
    }
    
    if category:
        properties["Category"] = {"select": {"name": category}}
    
    if priority:
        properties["Priority"] = {"select": {"name": priority}}
    
    if due:
        properties["Due"] = {"date": {"start": due}}
    
    properties["Done"] = {"checkbox": done}
    
    payload = {
        "parent": {"database_id": NEXT_ACTIONS_DB_ID},
        "properties": properties
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"❌ Error: Database not found or not shared with integration")
            print(f"   Please share the database with your Notion integration")
            print(f"   Database ID: {NEXT_ACTIONS_DB_ID}")
            return None
        else:
            print(f"❌ Error creating task: {response.status_code}")
            print(response.text[:500])
            return None
    except Exception as e:
        print(f"❌ Exception creating task: {e}")
        return None

def update_task(
    token: str,
    page_id: str,
    task: Optional[str] = None,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    due: Optional[str] = None,
    done: Optional[bool] = None
) -> bool:
    """Update an existing task."""
    headers = get_headers(token)
    
    properties = {}
    
    if task:
        properties["Task"] = {"title": [{"text": {"content": task}}]}
    
    if category:
        properties["Category"] = {"select": {"name": category}}
    
    if priority:
        properties["Priority"] = {"select": {"name": priority}}
    
    if due:
        properties["Due"] = {"date": {"start": due}}
    
    if done is not None:
        properties["Done"] = {"checkbox": done}
    
    if not properties:
        print("❌ No properties to update")
        return False
    
    payload = {"properties": properties}
    
    try:
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return True
        else:
            print(f"❌ Error updating task: {response.status_code}")
            print(response.text[:500])
            return False
    except Exception as e:
        print(f"❌ Exception updating task: {e}")
        return False

def delete_task(token: str, page_id: str) -> bool:
    """Archive (soft delete) a task in Notion."""
    headers = get_headers(token)
    
    payload = {"archived": True}
    
    try:
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return True
        else:
            print(f"❌ Error deleting task: {response.status_code}")
            print(response.text[:500])
            return False
    except Exception as e:
        print(f"❌ Exception deleting task: {e}")
        return False

def query_tasks(
    token: str,
    category: Optional[str] = None,
    priority: Optional[str] = None,
    done: Optional[bool] = None,
    limit: int = 100
) -> List[Dict[str, Any]]:
    """Query tasks from the Next Actions database."""
    headers = get_headers(token)
    
    filters = []
    
    if category:
        filters.append({
            "property": "Category",
            "select": {"equals": category}
        })
    
    if priority:
        filters.append({
            "property": "Priority",
            "select": {"equals": priority}
        })
    
    if done is not None:
        filters.append({
            "property": "Done",
            "checkbox": {"equals": done}
        })
    
    # Build filter - only include if we have filters
    payload = {
        "sorts": [
            {"property": "Category", "direction": "ascending"},
            {"property": "Priority", "direction": "descending"},
            {"property": "Due", "direction": "ascending"}
        ]
    }
    
    # Add filter only if we have filters
    if filters:
        if len(filters) == 1:
            payload["filter"] = filters[0]
        else:
            payload["filter"] = {"and": filters}
    
    all_results = []
    has_more = True
    start_cursor = None
    
    try:
        while has_more and len(all_results) < limit:
            if start_cursor:
                payload["start_cursor"] = start_cursor
            
            response = requests.post(
                f"https://api.notion.com/v1/databases/{NEXT_ACTIONS_DB_ID}/query",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                all_results.extend(data.get("results", []))
                has_more = data.get("has_more", False)
                start_cursor = data.get("next_cursor")
            elif response.status_code == 404:
                print(f"❌ Error: Database not found or not shared with integration")
                print(f"   Please share the database with your Notion integration")
                print(f"   Database ID: {NEXT_ACTIONS_DB_ID}")
                break
            else:
                print(f"❌ Error querying tasks: {response.status_code}")
                print(response.text[:500])
                break
        
        return all_results[:limit]
    except Exception as e:
        print(f"❌ Exception querying tasks: {e}")
        return []

def format_task(page: Dict[str, Any]) -> str:
    """Format a task page for display."""
    props = page.get("properties", {})
    
    task = props.get("Task", {}).get("title", [{}])[0].get("plain_text", "N/A")
    category = props.get("Category", {}).get("select", {}).get("name", "—")
    priority = props.get("Priority", {}).get("select", {}).get("name", "—")
    due = props.get("Due", {}).get("date", {}).get("start", "—")
    done = props.get("Done", {}).get("checkbox", False)
    
    page_id = page.get("id", "N/A")
    status = "✓" if done else "○"
    
    return f"{status} [{page_id[:8]}...] {task} | {category} | {priority} | {due}"

def main():
    parser = argparse.ArgumentParser(description="Manage Next Actions Notion database")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("task", help="Task name")
    add_parser.add_argument("--category", help="Category (select value)")
    add_parser.add_argument("--priority", choices=["High", "Medium", "Low"], help="Priority")
    add_parser.add_argument("--due", help="Due date (YYYY-MM-DD)")
    add_parser.add_argument("--done", action="store_true", help="Mark as done")
    
    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing task")
    update_parser.add_argument("page_id", help="Notion page ID")
    update_parser.add_argument("--task", help="New task name")
    update_parser.add_argument("--category", help="Category (select value)")
    update_parser.add_argument("--priority", choices=["High", "Medium", "Low"], help="Priority")
    update_parser.add_argument("--due", help="Due date (YYYY-MM-DD)")
    update_parser.add_argument("--done", action="store_true", help="Mark as done")
    update_parser.add_argument("--not-done", action="store_true", help="Mark as not done")
    
    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete (archive) a task")
    delete_parser.add_argument("page_id", help="Notion page ID")
    
    # List command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--category", help="Filter by category")
    list_parser.add_argument("--priority", choices=["High", "Medium", "Low"], help="Filter by priority")
    list_parser.add_argument("--done", type=lambda x: x.lower() == "true", help="Filter by done status (true/false)")
    list_parser.add_argument("--limit", type=int, default=100, help="Maximum number of results")
    
    # Query command (same as list)
    query_parser = subparsers.add_parser("query", help="Query tasks (same as list)")
    query_parser.add_argument("--category", help="Filter by category")
    query_parser.add_argument("--priority", choices=["High", "Medium", "Low"], help="Filter by priority")
    query_parser.add_argument("--done", type=lambda x: x.lower() == "true", help="Filter by done status (true/false)")
    query_parser.add_argument("--limit", type=int, default=100, help="Maximum number of results")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    token = load_config()
    
    if args.command == "add":
        result = create_task(
            token,
            args.task,
            category=args.category,
            priority=args.priority,
            due=args.due,
            done=args.done
        )
        if result:
            print(f"✅ Task created: {args.task}")
            print(f"   Page ID: {result.get('id', 'N/A')}")
        else:
            sys.exit(1)
    
    elif args.command == "update":
        done_value = None
        if args.done:
            done_value = True
        elif args.not_done:
            done_value = False
        
        success = update_task(
            token,
            args.page_id,
            task=args.task,
            category=args.category,
            priority=args.priority,
            due=args.due,
            done=done_value
        )
        if success:
            print(f"✅ Task updated: {args.page_id}")
        else:
            sys.exit(1)
    
    elif args.command == "delete":
        success = delete_task(token, args.page_id)
        if success:
            print(f"✅ Task deleted (archived): {args.page_id}")
        else:
            sys.exit(1)
    
    elif args.command in ["list", "query"]:
        results = query_tasks(
            token,
            category=args.category,
            priority=args.priority,
            done=args.done,
            limit=args.limit
        )
        
        if results:
            print(f"\n📋 Found {len(results)} task(s):\n")
            for page in results:
                print(format_task(page))
        else:
            print("📋 No tasks found")

if __name__ == "__main__":
    main()

