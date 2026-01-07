---
Type: STRATEGY
Purpose: Two-phase sync approach to avoid API timeout failures
Date: 2025-12-10
Status: Complete
---

# Two-Phase Sync Approach

## The Problem

**Root Cause:** `get_nested_parent_page` makes API calls for each folder level:
- Checks if parent exists (API call)
- Lists children to find folder (API call - can timeout if many children)
- Creates folder if missing (API call)

**With 312 files × multiple folder levels = hundreds of API calls**
**Each API call can timeout (10 seconds)**
**Result: Sync hangs for hours**

## The Solution: Two-Phase Sync

### Phase 1: Pre-build Folder Structure
- Collect all unique folder paths from files
- Create/verify all folders FIRST (one-time operation)
- Folders cached, no need to check during file sync

### Phase 2: Sync Files
- Folders already exist (no API calls needed to create them)
- Only sync file content (faster, fewer API calls)
- Uses cached folder IDs

## Benefits

✅ **Eliminates folder creation API calls during sync**
✅ **Faster** - Folders pre-built, files sync quickly
✅ **More reliable** - Folder creation happens once, not per-file
✅ **Better error handling** - Know folder issues upfront

## Usage

```bash
# Two-phase sync (recommended)
python3 sync_with_prebuild.py --config xbto_notion_config.json --yes

# Or use manifest-only (if folders already exist)
python3 sync_manifest_only.py --config xbto_notion_config.json --yes
```

## When to Use

- **First sync or after major folder changes:** Use `sync_with_prebuild.py`
- **Regular syncs (folders unchanged):** Use `sync_manifest_only.py`

---

**Status:** Ready to use. This approach eliminates the folder creation bottleneck.

