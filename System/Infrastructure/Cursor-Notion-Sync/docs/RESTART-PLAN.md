# Restart Plan: Simple & Working Sync

## What Currently Works ✓
1. **Connection Test** - `test_notion_connection.py` works
2. **Basic Sync** - `cursor_to_notion_sync.py` can push files to Notion
3. **Folder Hierarchy** - Creates folder structure in Notion

## Core Problems to Fix ✗
1. **Duplicates** - Syncing same file twice creates duplicates instead of updating
2. **No Delete** - Deleting file in Cursor doesn't delete in Notion
3. **Timeouts** - Large syncs hang indefinitely

## User Requirements (In Order)
1. ✓ Cursor and Notion connect
2. ✗ Changing file name → changes in Notion (no duplication)
3. ✗ Deleting file in Cursor → deletes in Notion
4. ✗ Updating page in Cursor → updates in Notion

---

## Step-by-Step Rebuild

### Step 1: Test Connection (PROVEN TO WORK)
**Goal:** Verify Notion API works
**Script:** `test_notion_connection.py`
**Status:** ✓ WORKING

```bash
python3 test_notion_connection.py
```

### Step 2: Sync ONE File (TEST THIS)
**Goal:** Push one file to Notion
**What to test:**
- Does it create the page?
- Does it work without timeout?
- Can we see it in Notion?

**Create:** `simple_sync_one.py`
- No caching
- No batching
- Just one file
- Clear progress output

### Step 3: Update Same File (CRITICAL)
**Goal:** Running sync twice should UPDATE, not CREATE duplicate
**What to fix:**
- Match pages by normalized title
- Find existing page before creating new one
- Update if exists, create if doesn't

**This is the root cause of duplicates**

### Step 4: Sync Multiple Files
**Goal:** Once Step 3 works, scale to folder
**What to add:**
- Progress tracking (show each file)
- Error handling (continue on failure)
- Batch by folder (5 files at a time)

### Step 5: Delete Handling (Future)
**Goal:** Detect deleted files
**Approach:**
- Track synced files in a manifest
- Compare manifest vs current files
- Archive Notion pages for deleted files

---

## Immediate Action: Test Basic Sync

Create `simple_sync_one.py`:
- Takes ONE file path as argument
- Syncs it to Notion
- Shows clear output at each step
- No timeouts (10s max per API call)
- Returns success/failure

This will prove the core mechanism works before scaling up.

