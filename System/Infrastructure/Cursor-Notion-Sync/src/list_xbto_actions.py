#!/usr/bin/env python3
"""
List all XBTO Next Actions in a clean formatted way
"""

import requests
import json
from pathlib import Path
from datetime import datetime

# Load harper config
config_path = Path(__file__).parent.parent / 'config' / 'harper_notion_config.json'
with open(config_path, 'r') as f:
    config = json.load(f)

token = config['notion_api_token']
db_id = '29ba4e19-6267-8080-9196-f42e7e617359'

headers = {
    'Authorization': f'Bearer {token}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

# Query all XBTO NA tasks
payload = {
    'filter': {
        'property': 'Category',
        'select': {'equals': 'XBTO NA'}
    },
    'sorts': [
        {'property': 'Done', 'direction': 'ascending'},
        {'property': 'Priority', 'direction': 'descending'},
        {'property': 'Due', 'direction': 'ascending'}
    ]
}

all_results = []
has_more = True
start_cursor = None

while has_more:
    if start_cursor:
        payload['start_cursor'] = start_cursor
    
    response = requests.post(
        f'https://api.notion.com/v1/databases/{db_id}/query',
        headers=headers,
        json=payload,
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        all_results.extend(data.get('results', []))
        has_more = data.get('has_more', False)
        start_cursor = data.get('next_cursor')
    else:
        break

def safe_get(obj, *keys, default=None):
    """Safely get nested dictionary values."""
    for key in keys:
        if isinstance(obj, dict):
            obj = obj.get(key)
        else:
            return default
        if obj is None:
            return default
    return obj if obj is not None else default

def get_task_name(props):
    """Extract task name from Task property."""
    task_obj = props.get('Task', {})
    if not isinstance(task_obj, dict):
        return 'N/A'
    
    title_array = task_obj.get('title', [])
    if not title_array or not isinstance(title_array, list):
        return 'N/A'
    
    if len(title_array) > 0:
        first_item = title_array[0]
        if isinstance(first_item, dict):
            # Try plain_text first, then text.content
            return first_item.get('plain_text') or safe_get(first_item, 'text', 'content', default='N/A')
    
    return 'N/A'

def format_due_date(due_obj):
    """Format due date with status indicators."""
    if not due_obj or not isinstance(due_obj, dict):
        return 'No due date'
    
    due_date_obj = due_obj.get('date')
    if not due_date_obj or not isinstance(due_date_obj, dict):
        return 'No due date'
    
    due = due_date_obj.get('start')
    if not due:
        return 'No due date'
    
    try:
        due_date = datetime.fromisoformat(due.replace('Z', '+00:00'))
        due_str = due_date.strftime('%Y-%m-%d')
        today = datetime.now(due_date.tzinfo)
        days_diff = (due_date.date() - today.date()).days
        
        if days_diff < 0:
            return f'{due_str} ⚠️ OVERDUE ({abs(days_diff)} days)'
        elif days_diff == 0:
            return f'{due_str} 🔴 TODAY'
        elif days_diff <= 7:
            return f'{due_str} 🟡 ({days_diff} days)'
        else:
            return f'{due_str} ({days_diff} days)'
    except:
        return due

# Separate incomplete and complete
incomplete = []
complete = []

for page in all_results:
    props = page.get('properties', {})
    done_obj = props.get('Done', {})
    is_done = safe_get(done_obj, 'checkbox', default=False)
    
    if is_done:
        complete.append(page)
    else:
        incomplete.append(page)

# Print header
print(f'\n📋 XBTO Next Actions - Complete List\n')
print('=' * 120)

if incomplete:
    print(f'\n🔴 INCOMPLETE TASKS ({len(incomplete)} tasks)\n')
    print('-' * 120)
    
    # Group by priority
    high_priority = []
    medium_priority = []
    low_priority = []
    no_priority = []
    
    for page in incomplete:
        props = page.get('properties', {})
        priority_obj = props.get('Priority', {})
        priority = safe_get(priority_obj, 'select', 'name', default='')
        
        if priority == 'High':
            high_priority.append(page)
        elif priority == 'Medium':
            medium_priority.append(page)
        elif priority == 'Low':
            low_priority.append(page)
        else:
            no_priority.append(page)
    
    def format_task_display(page, index):
        props = page.get('properties', {})
        task = get_task_name(props)
        priority_obj = props.get('Priority', {})
        priority = safe_get(priority_obj, 'select', 'name', default='—')
        due_obj = props.get('Due', {})
        due_str = format_due_date(due_obj)
        page_id = page.get('id', 'N/A')
        
        priority_icon = '🔴' if priority == 'High' else '🟡' if priority == 'Medium' else '🟢' if priority == 'Low' else '⚪'
        
        print(f'{index}. {task}')
        print(f'   Priority: {priority_icon} {priority} | Due: {due_str} | ID: {page_id[:8]}...')
        print()
    
    counter = 1
    
    if high_priority:
        print('🔴 HIGH PRIORITY\n')
        for page in high_priority:
            format_task_display(page, counter)
            counter += 1
    
    if medium_priority:
        print('🟡 MEDIUM PRIORITY\n')
        for page in medium_priority:
            format_task_display(page, counter)
            counter += 1
    
    if low_priority:
        print('🟢 LOW PRIORITY\n')
        for page in low_priority:
            format_task_display(page, counter)
            counter += 1
    
    if no_priority:
        print('⚪ NO PRIORITY\n')
        for page in no_priority:
            format_task_display(page, counter)
            counter += 1

if complete:
    print(f'\n✅ COMPLETED TASKS ({len(complete)} tasks)\n')
    print('-' * 120)
    for i, page in enumerate(complete, 1):
        props = page.get('properties', {})
        task = get_task_name(props)
        due_obj = props.get('Due', {})
        due_str = format_due_date(due_obj)
        print(f'{i}. {task} | Due: {due_str}')

print('\n' + '=' * 120)
print(f'\n📊 Summary: {len(incomplete)} incomplete | {len(complete)} completed | {len(all_results)} total\n')

