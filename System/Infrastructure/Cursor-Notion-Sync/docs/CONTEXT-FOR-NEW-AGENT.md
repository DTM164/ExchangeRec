# Context for New Agent: Cursor-Notion Sync System

**Last Updated:** November 13, 2025  
**Status:** Production-ready, actively syncing BD & Client Services copilots

---

## What This System Does

**Purpose:** One-way sync from Cursor markdown files → Notion pages, creating a readable knowledge base that mirrors the Cursor folder structure.

**Key Principle:** Cursor is the source of truth. Notion is a read-only published view. All changes happen in Cursor, sync to Notion automatically.

---

## Current State

### ✅ What Works
- **Manual sync:** `python3 cursor_to_notion_sync.py` syncs all files
- **Watch mode:** `python3 cursor_to_notion_sync.py --watch` auto-syncs on file save
- **Folder hierarchy:** Creates folder pages in Notion matching Cursor structure
- **Naming convention:** Handles `Instructions_`, `Knowledge_`, `README_` prefixes
- **Archived page handling:** Automatically unarchives parent pages if needed
- **Cleanup script:** `cleanup_notion_pages.py` archives duplicate/old pages
- **Long paragraph handling:** Automatically splits paragraphs >2000 chars into multiple blocks
- **Progress tracking:** Shows `[X/Y]` progress during sync with 500ms delay between files

### ⚠️ Known Issues
1. **Duplicates:** Old pages with underscores/dashes vs new pages with spaces (need cleanup)
2. **Timeouts:** Large syncs (47+ files) can timeout - needs batching or better progress tracking
3. **Notion API limits:** 
   - Rate limiting on large batches (mitigated with 500ms delay)
   - 100 blocks per request limit (truncates at 100 blocks)
4. **File renames:** Notion pages don't move automatically (manual cleanup needed)
5. **File deletions:** Deleted files remain in Notion (manual cleanup needed)

---

## Folder Structure Standard

### New Flattened Pattern (Applied to BD Trainee Copilot, CS copilots)

```
[Copilot-Name]/
├── 01_Product-Docs/
│   ├── 01_Initial-Brief.md
│   └── 02_PRD.md
├── 02_AI-Knowledge-Base_and_Instructions/  (or 02_CustomGPT-Files-and-Instructions/)
│   ├── Instructions_[Copilot-Name].md
│   ├── Knowledge_[Dept]_[Topic].md
│   ├── Knowledge_00_[Ordered-Topic].md
│   ├── README_[Topic].md
│   └── Z_Inputs/  (excluded from sync)
└── Z_Reference-and-Archive/  (excluded from sync)
```

### Naming Conventions

**Folder Names:**
- `02_AI-Knowledge-Base_and_Instructions` → Maps to `02_CustomGPT-Files-and-Instructions` in Notion
- Numbers prefix for ordering: `01_`, `02_`, etc.

**File Names:**
- **Instructions:** `Instructions_[Copilot-Name].md`
  - Example: `Instructions_BD-Trainee-Copilot.md`
- **Knowledge:** `Knowledge_[Dept]_[Topic].md` or `Knowledge_00_[Topic].md`
  - Examples: `Knowledge_BD_Role-and-KPIs.md`, `Knowledge_00_BD-Onboarding-Curriculum.md`
- **README:** `README_[Topic].md`
  - Example: `README_Hub-Knowledge-References.md`

**Title Generation (for Notion):**
- `Instructions_BD-Trainee-Copilot.md` → "Instructions BD Trainee Copilot"
- `Knowledge_BD_Role-and-KPIs.md` → "Knowledge BD Role and KPIs"
- `Knowledge_Hub_MasterRetrieval_CS.md` → "Knowledge Hub Master Retrieval CS" (camelCase split)

---

## Configuration

**File:** `System/Cursor-Notion-Sync/notion_config.json` (gitignored)

```json
{
  "notion_api_token": "YOUR_TOKEN",
  "xbto_ai_hq_page_id": "2a69a0d59e498004862edfe56a9ae749",
  "sync_settings": {
    "auto_sync_on_save": false,
    "sync_scope": [
      "Main/01_Spoke_BD-and-Client-Services/"
    ],
    "exclude_patterns": [
      "**/Working-Files/**",
      "**/Z_Inputs/**",
      "**/.DS_Store"
    ]
  }
}
```

**Current Sync Scope (from template):**
- `Main/00_Hub_Company-Wide/` (Brand, company-wide copilots)
- `Main/10_Spoke_BD-and-Client-Services/` (BD, CS copilots)
- `Main/12_Spoke_Marketing/` (Marketing copilots)

**Note:** Actual sync scope depends on `notion_config.json` (per-user configuration)

---

## Key Files

### Core Scripts
- **`cursor_to_notion_sync.py`** - Main sync script (800+ lines)
  - Handles folder hierarchy creation
  - Converts markdown → Notion blocks
  - Manages page updates vs creates
  - Watch mode for auto-sync

- **`cleanup_notion_pages.py`** - Cleanup utility
  - Archives duplicate/old pages
  - Recursively finds all pages in folder

### Config Files
- **`notion_config.template.json`** - Template (committed)
- **`notion_config.json`** - Actual config (gitignored, per-user)

---

## How Sync Works

### Process Flow
1. **Find files:** Scans `sync_scope` for `.md` files, excludes `exclude_patterns`
2. **Build folder hierarchy:** Creates folder pages in Notion matching Cursor structure
3. **Search for existing:** Checks if page exists in parent folder by title
4. **Update or create:** Updates existing page or creates new one
5. **Convert content:** Markdown → Notion blocks (headings, paragraphs, lists)

### Folder Hierarchy Logic
- Starts at `xbto_ai_hq_page_id` (root)
- Creates folder pages for each path segment (skips "Main")
- Maps folder names: `02_AI-Knowledge-Base_and_Instructions` → `02_CustomGPT-Files-and-Instructions`
- Caches folder page IDs to avoid repeated API calls

### Title Generation
- Handles prefixes: `Instructions_`, `Knowledge_`, `README_`
- Replaces underscores/dashes with spaces
- Splits camelCase: `MasterRetrieval` → `Master Retrieval`
- Collapses multiple spaces

---

## Common Issues & Fixes

### Issue 1: Duplicate Pages
**Symptom:** Same file appears twice in Notion (one with underscores, one with spaces)

**Fix:**
```bash
# Archive old duplicates
python3 cleanup_notion_pages.py

# Then re-sync
python3 cursor_to_notion_sync.py
```

### Issue 2: Timeout on Large Syncs
**Symptom:** Script hangs or times out with 40+ files

**Fix:**
- Added progress tracking `[1/47] Syncing: ...`
- Added 500ms delay between files
- Consider batching by copilot folder

### Issue 3: "Archived ancestor" Error
**Symptom:** `Can't edit page on block with an archived ancestor`

**Fix:** Script automatically unarchives parent pages before creating children

### Issue 4: Paragraph Too Long Error
**Symptom:** `body.children[X].paragraph.rich_text[0].text.content.length should be ≤ 2000`

**Fix:** ✅ **RESOLVED** - Script automatically splits long paragraphs into multiple blocks using `split_long_text()` function

---

## Recent Changes (Nov 13, 2025)

1. **Flattened folder structure:** Removed nested `Instructions/` and `Knowledge/` folders
2. **Naming convention:** Files use prefixes (`Instructions_`, `Knowledge_`, `README_`)
3. **Folder mapping:** `02_AI-Knowledge-Base_and_Instructions` → `02_CustomGPT-Files-and-Instructions`
4. **Title cleaning:** Improved camelCase handling and space normalization
5. **Archived page handling:** Auto-unarchive parent pages
6. **Progress tracking:** Shows `[X/Y]` progress during sync with 500ms delay
7. **Watch mode:** Added `--watch` flag for auto-sync on file changes
8. **Long paragraph handling:** Implemented `split_long_text()` to handle Notion's 2000 char limit

---

## Next Steps / TODOs

1. **Fix duplicates:** Archive old pages with underscores/dashes in titles
2. **Batch sync:** Split large syncs into smaller batches to avoid timeouts
3. **File rename detection:** Track file moves/renames and update Notion pages
4. **File deletion:** Archive Notion pages when files deleted in Cursor
5. **Two-way sync:** Notion → Cursor pull (MVP exists but has timeout issues)
6. **Block limit handling:** Handle files with >100 blocks (currently truncates)

---

## Team

- **Michael Chauliac** - AI Lead (primary maintainer)
- **Pierre Merzeau** - Head of Market Data & MOBO
- **Ali Ansar** - Quantitative Researcher
- **Olivier Chau** - CPO & CTO

---

## Quick Commands

```bash
# Test connection
python3 cursor_to_notion_sync.py --dry-run

# Sync all files
python3 cursor_to_notion_sync.py

# Watch mode (auto-sync on save)
python3 cursor_to_notion_sync.py --watch

# Cleanup duplicates
python3 cleanup_notion_pages.py

# Sync specific folder (update config first)
python3 cursor_to_notion_sync.py
```

---

## Architecture Decisions

### Why One-Way Sync?
- Cursor = source of truth (git-tracked)
- Notion = read-only published view
- Avoids sync conflicts
- Simpler to maintain

### Why Folder Pages (Not Database)?
- Database entries can't be nested under pages
- Folder structure is more important than database properties
- Can add properties later via frontmatter if needed

### Why Manual Command (Not Auto)?
- Control over when to sync
- Preview with `--dry-run`
- Batch multiple edits
- No background process overhead

---

## File Locations

- **Sync scripts:** `System/Cursor-Notion-Sync/`
- **Copilots:** `Main/01_Spoke_BD-and-Client-Services/`
- **Config:** `System/Cursor-Notion-Sync/notion_config.json` (gitignored)
- **Documentation:** `System/Cursor-Notion-Sync/README*.md`

---

## Current Sync Status

**Last successful sync:** November 13, 2025  
**Files synced:** 47 markdown files  
**Copilots synced:** 3 (BD Trainee, CS Client Servicing, CS Onboarding)  
**Issues:** Duplicates need cleanup (old pages with underscores/dashes)

