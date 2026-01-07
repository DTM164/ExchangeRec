#!/usr/bin/env python3
"""
Cleanup script for Notion pages
Archives all pages in a specific folder to allow fresh sync

Usage:
    python cleanup_notion_pages.py [--dry-run] [--archive-all]
"""

import json
import sys
import requests
from pathlib import Path
from cursor_to_notion_sync import load_config, print_success, print_error, print_info, print_warning, test_notion_connection

def get_all_pages_recursive(config, parent_page_id, pages=None):
    """Recursively get all pages under a parent"""
    if pages is None:
        pages = []
    
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    try:
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{parent_page_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            results = response.json().get('results', [])
            for child in results:
                if child.get('type') == 'child_page':
                    page_id = child['id']
                    page_title = child.get('child_page', {}).get('title', '')
                    pages.append({
                        'id': page_id,
                        'title': page_title,
                        'parent': parent_page_id
                    })
                    # Recursively get children
                    get_all_pages_recursive(config, page_id, pages)
    except Exception as e:
        print_error(f"Error getting pages: {e}")
    
    return pages

def archive_page(config, page_id, dry_run=False):
    """Archive a Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    if dry_run:
        return True
    
    try:
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json={"archived": True},
            timeout=10
        )
        return response.status_code == 200
    except Exception as e:
        print_error(f"Error archiving page {page_id[:8]}...: {e}")
        return False

def cleanup_folder(config, folder_name, dry_run=False):
    """Archive all pages in a specific folder"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    root_page_id = config.get('xbto_ai_hq_page_id')
    
    # Find the folder page
    try:
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{root_page_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            results = response.json().get('results', [])
            folder_page_id = None
            
            for child in results:
                if child.get('type') == 'child_page':
                    child_title = child.get('child_page', {}).get('title', '')
                    if child_title == folder_name:
                        folder_page_id = child['id']
                        break
            
            if not folder_page_id:
                print_error(f"Folder '{folder_name}' not found")
                return False
            
            print_info(f"Found folder: {folder_name} ({folder_page_id[:8]}...)")
            
            # Get all pages recursively
            print_info("Scanning for pages to archive...")
            all_pages = get_all_pages_recursive(config, folder_page_id)
            
            if not all_pages:
                print_info("No pages found to archive")
                return True
            
            print_info(f"Found {len(all_pages)} pages to archive")
            print()
            
            # Archive all pages (deepest first to avoid issues)
            all_pages.reverse()  # Start with deepest pages
            
            archived_count = 0
            failed_count = 0
            
            for page in all_pages:
                if dry_run:
                    print_info(f"[DRY RUN] Would archive: {page['title']}")
                    archived_count += 1
                else:
                    if archive_page(config, page['id'], dry_run):
                        print_success(f"Archived: {page['title']}")
                        archived_count += 1
                    else:
                        print_error(f"Failed to archive: {page['title']}")
                        failed_count += 1
            
            print()
            print("=" * 60)
            if dry_run:
                print(f"[DRY RUN] Would archive {archived_count} pages")
            else:
                print(f"Cleanup complete: {archived_count} archived, {failed_count} failed")
            print("=" * 60)
            
            return True
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def archive_specific_folder(config, folder_name, dry_run=False):
    """Archive a specific folder by exact name match"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    root_page_id = config.get('xbto_ai_hq_page_id')
    
    try:
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{root_page_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            results = response.json().get('results', [])
            
            for child in results:
                if child.get('type') == 'child_page':
                    child_title = child.get('child_page', {}).get('title', '')
                    if child_title == folder_name:
                        page_id = child['id']
                        print_info(f"Found folder to archive: {folder_name} ({page_id[:8]}...)")
                        
                        if dry_run:
                            print_info(f"[DRY RUN] Would archive folder: {folder_name}")
                        else:
                            if archive_page(config, page_id, dry_run):
                                print_success(f"Archived folder: {folder_name}")
                                return True
                            else:
                                print_error(f"Failed to archive folder: {folder_name}")
                                return False
        return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def main():
    print("=" * 60)
    print("Notion Cleanup Script")
    print("=" * 60)
    print()
    
    config = load_config()
    
    if not test_notion_connection(config):
        sys.exit(1)
    
    dry_run = '--dry-run' in sys.argv
    
    if dry_run:
        print_warning("⚠ DRY RUN MODE - No changes will be made")
        print()
    
    # Archive the duplicate folder with underscores
    duplicate_folder = "01_Spoke_BD-and-Client-Services"
    
    print_info(f"Archiving duplicate folder: {duplicate_folder}")
    print()
    
    archive_specific_folder(config, duplicate_folder, dry_run)
    
    if not dry_run:
        print()
        print_info("✅ Duplicate folder archived!")

if __name__ == "__main__":
    main()

