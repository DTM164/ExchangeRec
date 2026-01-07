---
Type: STRATEGY
Purpose: New sync approach that avoids status check failures
Date: 2025-12-10
Status: Complete
---

# New Sync Approach - Manifest-Only Filtering

## The Problem

**Status check fails** because it makes API calls for every file to check Notion metadata. With 315+ files, this causes timeouts.

**Original sync fails** because it processes ALL files, even unchanged ones, taking hours.

## The Solution: Manifest-Only Filtering

### How It Works

1. **NO API calls during filtering** - Uses only:
   - Manifest data (local JSON file)
   - Local file checks (mtime, hash)
   - No Notion API calls until we know a file needs syncing

2. **Fast filtering** - Checks:
   - File not in manifest → NEW (needs sync)
   - File in manifest but status != 'synced' → NOT SYNCED (needs sync)
   - File mtime changed → CHANGED (needs sync)
   - File mtime unchanged → SKIP (no API call)

3. **Only sync changed files** - Makes API calls only for files that actually need syncing

### Usage

**Basic (sync all changed files):**
```bash
python3 sync_manifest_only.py --config xbto_notion_config.json --yes
```

**Batch mode (sync N files at a time):**
```bash
python3 sync_manifest_only.py --config xbto_notion_config.json --batch 50 --yes
```

**Dry run (preview what would sync):**
```bash
python3 sync_manifest_only.py --config xbto_notion_config.json --dry-run
```

## Benefits

✅ **Fast filtering** - No API calls until we know file needs syncing
✅ **Predictable** - Only processes changed files
✅ **Batch support** - Can sync in chunks
✅ **No status check needed** - Uses manifest directly

## Comparison

| Approach | Filtering Method | API Calls | Speed |
|----------|-----------------|-----------|-------|
| **Original** | Processes all files | Every file | Very slow (hours) |
| **Status-first** | Status check (API calls) | Every file | Fails (timeouts) |
| **Manifest-only** | Manifest + local checks | Only changed files | Fast (minutes) |

## Workflow

1. **Filter files** (manifest + local checks, no API)
2. **Show list** of files that need syncing
3. **Confirm** (or use --yes)
4. **Sync** only those files (makes API calls)

---

**Status:** Ready to use. This approach avoids the status check failure entirely.

