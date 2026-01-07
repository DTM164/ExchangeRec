---

## Configuration

**File:** `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`

### CRITICAL: Sync Scope Invariant (MANDATORY)

**NEVER modify `sync_scope` to remove or change the four root folders.**

**The four root folders MUST ALWAYS be in `sync_scope`:** 1. `XBTO AI/1_Knowledge Base/` 2. `XBTO AI/2_Assistants-and-Agents/` 3. `XBTO AI/3_Strategy/` 4. `System/1_Governance/`

**Why this matters:**

- These four folders mirror the four sections in Notion (Knowledge Base, Assistants, Strategy, System)
- Removing any folder breaks the complete mirror and makes the system unpredictable
- The sync script validates this on startup and will exit with an error if folders are missing
**If you need to sync a specific subfolder:**

- Use the sync script's filtering capabilities (if available)
- OR temporarily modify scope, sync, then IMMEDIATELY restore all four folders
- OR document the temporary change and restore it in the same operation
**Validation:**

- The sync script (`cursor_to_notion_sync.py`) validates `sync_scope` on startup
- If any of the four folders are missing, the script exits with a clear error message
- This prevents accidental configuration changes from breaking the system
- **Standalone validation:** Run `python3 validate_config.py` to check config integrity independently
**Key settings:** ```json {   "xbto_ai_root_page_id": "2b99a0d5-9e49-8195-a187-ed9265412bd0",   "root_folder_pages": {     "1_Knowledge Base": "2b99a0d5-9e49-80c0-a311-c6a305f37586",     "2_Assistants-and-Agents": "2b99a0d5-9e49-809d-8f61-d34c77a168f1",     "3_Strategy": "2b99a0d5-9e49-807b-8345-e608236c1392",     "1_Governance": "2b99a0d5-9e49-8046-80ee-f3f2f2b30f59"   },   "sync_settings": {     "sync_scope": [       "XBTO AI/1_Knowledge Base/",       "XBTO AI/2_Assistants-and-Agents/",       "XBTO AI/3_Strategy/",       "System/1_Governance/"     ],     "exclude_patterns": [       "**/Working-Files/**",       "**/_ZArchive/**",       "**/4_Logs/**"     ]   } } ```

**Important:** `notion_config.json` is gitignored - never commit your API token.

---

## When to Sync

**Run sync after:**

- Creating new knowledge files
- Updating existing knowledge files
- Adding new copilot instructions
- Converting DOCX files to MD (they become readable)
- Any bulk changes to synced content
**Don't sync:**

- Working files (excluded automatically)
- Files in `_ZArchive/` (excluded automatically)
- Log files (excluded automatically)
---

## Common Commands

**Status (Check sync differences):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --status ```

**Push (Cursor → Notion):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --yes ```

**Pull (Notion → Cursor):** ```bash python3 cursor_to_notion_sync.py --pull ```

**Check Notion Changes (Lightweight):** ```bash python3 cursor_to_notion_sync.py --check ```

**Dry run (preview):** ```bash python3 cursor_to_notion_sync.py --dry-run ```

**Validate config (check sync_scope integrity):** ```bash python3 validate_config.py ```

**Check manifest:** ```bash cat sync_manifest.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(f'Files synced: {len(d.get(\"files\", {}))}')" ```

---

## Troubleshooting

### Files Not Syncing

**Check:** 1. File is in sync scope (`XBTO AI/1_Knowledge Base/`, etc.) 2. File matches include patterns (`.md`, `.pdf`, etc.) 3. File not in excluded folders (`Working-Files/`, `_ZArchive/`, etc.)

**Fix:** Update `notion_config.json` → `sync_settings` → `sync_scope` or `exclude_patterns`

### Wrong Location in Notion

**Check:** `root_folder_pages` mapping in config matches your Cursor folder names

**Fix:** Update page IDs if you renamed folders in Notion

### Placeholder Format Wrong

**Expected:** Gray text `filename.pdf` (not clickable)

**If seeing code blocks:** Old format from earlier tests - delete and re-sync

### Z_Inputs Files Not Syncing

**Check:** `include_patterns` includes `**/Z_Inputs/**` or files match other patterns

**Fix:** Z_Inputs files should sync automatically - check `find_files_to_sync()` logic

---

## File Handling Details

### Markdown Files

- Full content synced
- Preserves formatting (bold, headings, lists)
- Frontmatter included
- Nested under folder structure
### Binary Files (PDF, DOCX, etc.)

- Inline text placeholder only
- Format: `📄 filename.ext` (gray text)
- Not clickable (no empty page)
- Shows file exists for reference
### Z_Inputs Files

- `.md` files → Full pages with `[Input]` prefix
- Binary files → Inline placeholders with `[Input]` prefix
- All synced to maintain audit trail
---

## Security

**Never commit:**

- `notion_config.json` (contains API token)
- `sync_manifest.json` (contains file hashes)
**Always commit:**

- `notion_config.template.json` (template only)
- Script files
- Documentation
---

## Support

**Questions about sync:**

- Check this playbook first
- Review `System/3_Infrastructure/Cursor-Notion-Sync/docs/README_Cursor-Notion-Sync.md`
- Contact: MC (AI Lead)
**Questions about Notion structure:**

- Check XBTO AI page in Notion
- Verify page IDs in config match Notion pages
**Last Updated:** November 28, 2025

**Purpose:** How to sync Cursor workspace to Notion XBTO AI page

**Mode:** Nested pages (mirrors Cursor folder structure)

## Current Setup

**Target:** XBTO AI Notion page with 4 sections:

- **Knowledge Base** → `XBTO AI/1_Knowledge Base/`
- **Assistants** → `XBTO AI/2_Assistants-and-Agents/`
- **Strategy** → `XBTO AI/3_Strategy/`
- **System** → `System/1_Governance/`
**Script Location:**

- Script: `System/3_Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py`
- Config: `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`
**Structure:** Nested pages (not database) - mirrors Cursor folder hierarchy exactly

---

## Quick Start

### Check Sync Status

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

Shows comprehensive sync status across all 4 folders (both directions).

### Run Full Sync

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --yes ```

**What it does:**

- Syncs all files in scope (Knowledge Base, Assistants, Strategy, System)
- Creates nested folder structure in Notion
- `.md` files → Full pages with content
- Binary files (`.pdf`, `.docx`, etc.) → Inline text placeholders (📄 filename)
- `Z_Inputs/` files → Full pages with `[Input]` prefix
### Dry Run (Preview)

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --dry-run ```

Shows what would be synced without making changes.

---

## How Sync Works (Change Detection & Duplicate Prevention)

### Manifest-Based Tracking

**The sync uses a persistent manifest file** (`sync_manifest.json`) to track:

- **File hash (SHA256)** - Detects content changes
- **Notion page ID** - Links Cursor file to Notion page
- **Last sync timestamp** - Tracks when file was last synced
### Change Detection Process

**Before syncing each file:**

1. **Check manifest:** Does this file have a `notion_page_id`? 2. **Compare hash:** Has the file content changed since last sync? 3. **Decision:**    - **Unchanged** → Skip (no API call, no duplicate)    - **Changed** → Update existing Notion page    - **New file** → Create new Notion page

**Result:** Only changed files are synced. No duplicates. Efficient.

### Duplicate Prevention

**Three layers of protection:**

1. **Manifest lookup** - Primary: Uses stored Notion page ID 2. **Title search** - Backup: Searches for existing page by title before creating 3. **Hash comparison** - Change detection: Only updates if content changed

**Idempotent:** Running sync multiple times produces the same result (no duplicates).

---

## Two-Way Sync (Notion → Cursor)

### Pull Functionality

**The sync script supports pulling changes from Notion back to Cursor.**

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --pull ```

**What it does:**

- Reads manifest to find all synced files
- Checks each Notion page's `last_edited_time`
- Compares with manifest's stored timestamp
- If Notion is newer → Pulls content back to Cursor
- Converts Notion blocks → Markdown
- Updates local file
**Conflict handling:**

- If both Cursor and Notion changed → Creates `.local_backup` file
- Shows warning about conflict
- User can manually merge if needed
**Limitations:**

- Only pulls files already in manifest (must have been synced before)
- PDFs are skipped (placeholders only)
- Z_Inputs folders are skipped
### When to Use Pull

**Use `--pull` when:**

- Someone edited a file in Notion
- You want to bring those changes back to Cursor
- You need to sync Notion edits to local files
**Don't use `--pull` when:**

- File was never synced (not in manifest)
- You have local changes you want to keep (will create backup)
---

## Status (Comprehensive Sync Status)

**Purpose:** Show complete sync status across all 4 folders (both directions)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

**What it shows:**

- **Files in Cursor but not synced** (need sync)
- **Files synced but changed locally** (need update)
- **Files with Notion changes** (need pull)
- **Files with conflicts** (both changed)
- **Files up to date**
- **Organized by folder** (Knowledge Base, Assistants, Strategy, System)
**Example output:** ``` 📁 Knowledge Base    Up-to-date: 165    ⚠ Needs update (Cursor changed): 4    ⚠ Notion newer (run --pull): 23

📁 Assistants    Up-to-date: 22    ⚠ Not synced: 1    ⚠ Needs update (Cursor changed): 2 ```

**Use `--status` when:**

- Want to see overall sync health
- Need to identify what needs syncing
- Want to see differences across all folders
- Planning a sync operation
---

## Automated Nightly Checks

### The Problem

**Edge case:** Someone edits a file in Notion, but we don't know about it until we manually check.

**Solution:** Automated nightly check that detects Notion changes without pulling.

### Check Command (Lightweight Detection)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --check ```

**What it does:**

- Fetches only metadata (fast, no content download)
**Last Updated:** November 28, 2025

**Purpose:** How to sync Cursor workspace to Notion XBTO AI page

**Mode:** Nested pages (mirrors Cursor folder structure)

## Current Setup

**Target:** XBTO AI Notion page with 4 sections:

- **Knowledge Base** → `XBTO AI/1_Knowledge Base/`
- **Assistants** → `XBTO AI/2_Assistants-and-Agents/`
- **Strategy** → `XBTO AI/3_Strategy/`
- **System** → `System/1_Governance/`
**Script Location:**

- Script: `System/3_Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py`
- Config: `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`
**Structure:** Nested pages (not database) - mirrors Cursor folder hierarchy exactly

---

## Quick Start

### Check Sync Status

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

Shows comprehensive sync status across all 4 folders (both directions).

### Run Full Sync

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --yes ```

**What it does:**

- Syncs all files in scope (Knowledge Base, Assistants, Strategy, System)
- Creates nested folder structure in Notion
- `.md` files → Full pages with content
- Binary files (`.pdf`, `.docx`, etc.) → Inline text placeholders (📄 filename)
- `Z_Inputs/` files → Full pages with `[Input]` prefix
### Dry Run (Preview)

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --dry-run ```

Shows what would be synced without making changes.

---

## How Sync Works (Change Detection & Duplicate Prevention)

### Manifest-Based Tracking

**The sync uses a persistent manifest file** (`sync_manifest.json`) to track:

- **File hash (SHA256)** - Detects content changes
- **Notion page ID** - Links Cursor file to Notion page
- **Last sync timestamp** - Tracks when file was last synced
### Change Detection Process

**Before syncing each file:**

1. **Check manifest:** Does this file have a `notion_page_id`? 2. **Compare hash:** Has the file content changed since last sync? 3. **Decision:**    - **Unchanged** → Skip (no API call, no duplicate)    - **Changed** → Update existing Notion page    - **New file** → Create new Notion page

**Result:** Only changed files are synced. No duplicates. Efficient.

### Duplicate Prevention

**Three layers of protection:**

1. **Manifest lookup** - Primary: Uses stored Notion page ID 2. **Title search** - Backup: Searches for existing page by title before creating 3. **Hash comparison** - Change detection: Only updates if content changed

**Idempotent:** Running sync multiple times produces the same result (no duplicates).

---

## Two-Way Sync (Notion → Cursor)

### Pull Functionality

**The sync script supports pulling changes from Notion back to Cursor.**

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --pull ```

**What it does:**

- Reads manifest to find all synced files
- Checks each Notion page's `last_edited_time`
- Compares with manifest's stored timestamp
- If Notion is newer → Pulls content back to Cursor
- Converts Notion blocks → Markdown
- Updates local file
**Conflict handling:**

- If both Cursor and Notion changed → Creates `.local_backup` file
- Shows warning about conflict
- User can manually merge if needed
**Limitations:**

- Only pulls files already in manifest (must have been synced before)
- PDFs are skipped (placeholders only)
- Z_Inputs folders are skipped
### When to Use Pull

**Use `--pull` when:**

- Someone edited a file in Notion
- You want to bring those changes back to Cursor
- You need to sync Notion edits to local files
**Don't use `--pull` when:**

- File was never synced (not in manifest)
- You have local changes you want to keep (will create backup)
---

## Status (Comprehensive Sync Status)

**Purpose:** Show complete sync status across all 4 folders (both directions)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

**What it shows:**

- **Files in Cursor but not synced** (need sync)
- **Files synced but changed locally** (need update)
- **Files with Notion changes** (need pull)
- **Files with conflicts** (both changed)
- **Files up to date**
- **Organized by folder** (Knowledge Base, Assistants, Strategy, System)
**Example output:** ``` 📁 Knowledge Base    Up-to-date: 165    ⚠ Needs update (Cursor changed): 4    ⚠ Notion newer (run --pull): 23

📁 Assistants    Up-to-date: 22    ⚠ Not synced: 1    ⚠ Needs update (Cursor changed): 2 ```

**Use `--status` when:**

- Want to see overall sync health
- Need to identify what needs syncing
- Want to see differences across all folders
- Planning a sync operation
---

## Automated Nightly Checks

### The Problem

**Edge case:** Someone edits a file in Notion, but we don't know about it until we manually check.

**Solution:** Automated nightly check that detects Notion changes without pulling.

### Check Command (Lightweight Detection)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --check ```

**What it does:**

- Fetches only metadata (fast, no content download)
**Last Updated:** November 28, 2025

**Purpose:** How to sync Cursor workspace to Notion XBTO AI page

**Mode:** Nested pages (mirrors Cursor folder structure)

## Current Setup

**Target:** XBTO AI Notion page with 4 sections:

- **Knowledge Base** → `XBTO AI/1_Knowledge Base/`
- **Assistants** → `XBTO AI/2_Assistants-and-Agents/`
- **Strategy** → `XBTO AI/3_Strategy/`
- **System** → `System/1_Governance/`
**Script Location:**

- Script: `System/3_Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py`
- Config: `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`
**Structure:** Nested pages (not database) - mirrors Cursor folder hierarchy exactly

---

## Quick Start

### Check Sync Status

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

Shows comprehensive sync status across all 4 folders (both directions).

### Run Full Sync

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --yes ```

**What it does:**

- Syncs all files in scope (Knowledge Base, Assistants, Strategy, System)
- Creates nested folder structure in Notion
- `.md` files → Full pages with content
- Binary files (`.pdf`, `.docx`, etc.) → Inline text placeholders (📄 filename)
- `Z_Inputs/` files → Full pages with `[Input]` prefix
### Dry Run (Preview)

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --dry-run ```

Shows what would be synced without making changes.

---

## How Sync Works (Change Detection & Duplicate Prevention)

### Manifest-Based Tracking

**The sync uses a persistent manifest file** (`sync_manifest.json`) to track:

- **File hash (SHA256)** - Detects content changes
- **Notion page ID** - Links Cursor file to Notion page
- **Last sync timestamp** - Tracks when file was last synced
### Change Detection Process

**Before syncing each file:**

1. **Check manifest:** Does this file have a `notion_page_id`? 2. **Compare hash:** Has the file content changed since last sync? 3. **Decision:**    - **Unchanged** → Skip (no API call, no duplicate)    - **Changed** → Update existing Notion page    - **New file** → Create new Notion page

**Result:** Only changed files are synced. No duplicates. Efficient.

### Duplicate Prevention

**Three layers of protection:**

1. **Manifest lookup** - Primary: Uses stored Notion page ID 2. **Title search** - Backup: Searches for existing page by title before creating 3. **Hash comparison** - Change detection: Only updates if content changed

**Idempotent:** Running sync multiple times produces the same result (no duplicates).

---

## Two-Way Sync (Notion → Cursor)

### Pull Functionality

**The sync script supports pulling changes from Notion back to Cursor.**

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --pull ```

**What it does:**

- Reads manifest to find all synced files
- Checks each Notion page's `last_edited_time`
- Compares with manifest's stored timestamp
- If Notion is newer → Pulls content back to Cursor
- Converts Notion blocks → Markdown
- Updates local file
**Conflict handling:**

- If both Cursor and Notion changed → Creates `.local_backup` file
- Shows warning about conflict
- User can manually merge if needed
**Limitations:**

- Only pulls files already in manifest (must have been synced before)
- PDFs are skipped (placeholders only)
- Z_Inputs folders are skipped
### When to Use Pull

**Use `--pull` when:**

- Someone edited a file in Notion
- You want to bring those changes back to Cursor
- You need to sync Notion edits to local files
**Don't use `--pull` when:**

- File was never synced (not in manifest)
- You have local changes you want to keep (will create backup)
---

## Status (Comprehensive Sync Status)

**Purpose:** Show complete sync status across all 4 folders (both directions)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

**What it shows:**

- **Files in Cursor but not synced** (need sync)
- **Files synced but changed locally** (need update)
- **Files with Notion changes** (need pull)
- **Files with conflicts** (both changed)
- **Files up to date**
- **Organized by folder** (Knowledge Base, Assistants, Strategy, System)
**Example output:** ``` 📁 Knowledge Base    Up-to-date: 165    ⚠ Needs update (Cursor changed): 4    ⚠ Notion newer (run --pull): 23

📁 Assistants    Up-to-date: 22    ⚠ Not synced: 1    ⚠ Needs update (Cursor changed): 2 ```

**Use `--status` when:**

- Want to see overall sync health
- Need to identify what needs syncing
- Want to see differences across all folders
- Planning a sync operation
---

## Automated Nightly Checks

### The Problem

**Edge case:** Someone edits a file in Notion, but we don't know about it until we manually check.

**Solution:** Automated nightly check that detects Notion changes without pulling.

### Check Command (Lightweight Detection)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --check ```

**What it does:**

- Fetches only metadata (fast, no content download)
- Compares Notion `last_edited_time` with manifest
- Reports files with Notion changes
- Detects conflicts (both Cursor and Notion changed)
- **Does NOT pull changes** (detection only)
**Output:** ``` ============================================================ Notion Change Check ============================================================

Up-to-date: 187 Notion has newer changes: 3 Conflicts (both changed): 1

Files with Notion changes (run --pull to sync):   - XBTO AI/1_Knowledge Base/BD_Sales/KNW_BD_HubSpot-Guide.md   - XBTO AI/2_Assistants-and-Agents/BD_Sales/BD-Trainee/Instructions.md   ...

⚠️  CONFLICTS (both Cursor and Notion changed):   - XBTO AI/3_Strategy/Decks/Roadmap.md   ... ```

### Nightly Automation

**Script:** `check_notion_changes_nightly.sh`

**Setup (macOS):** ```bash

# Edit crontab

crontab -e

# Add this line (runs at 2 AM daily)

0 2 * * * /Users/mcxbto/Documents/XBTO\ Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src/check_notion_changes_nightly.sh ```

**What it does:**

- Runs `--check` automatically every night
- Logs results to `logs/notion_check_YYYYMMDD.log`
- Keeps last 7 days of logs
- Reports if changes detected
**Review logs:** ```bash

# Check today's check

cat System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_check_$(date +%Y%m%d).log

# Check if changes detected

grep "ACTION REQUIRED" System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_check_*.log ```

### Workflow

**Daily:** 1. Nightly check runs automatically (2 AM) 2. Logs written to `logs/notion_check_YYYYMMDD.log`

**When changes detected:** 1. Review log file 2. Run `--check` manually to see details 3. If safe to pull: Run `--pull` 4. If conflicts: Resolve manually first

**Benefits:**

- ✅ Catches Notion edits we don't know about
- ✅ No manual checking required
- ✅ Fast (metadata only, no content download)
- ✅ Conflict detection before pulling
---

## Scheduled Daily Sync (Recommended)

### The Problem

**Large batch syncs timeout** when syncing many files at once (200+ files). This causes:

- Sync failures
- Incomplete updates
- Manual intervention required
### The Solution

**Daily incremental syncs** keep Notion in sync automatically, preventing large batch updates.

### Daily Sync Script

**Script:** `sync_notion_daily.sh`

**What it does:**

- Runs full sync (`--yes` flag, no prompts)
- Logs results to `logs/notion_sync_YYYYMMDD.log`
- Only syncs changed files (manifest-based)
- Keeps last 7 days of logs
**Setup (macOS):** ```bash

# Edit crontab

crontab -e

# Add this line (runs at 3 AM daily, after the nightly check)

0 3 * * * /Users/mcxbto/Documents/XBTO\ Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src/sync_notion_daily.sh ```

**Why 3 AM?**

- After nightly check (2 AM) detects Notion changes
- Low system usage
- Completes before workday starts
### Workflow

**Daily (automatic):** 1. **2 AM:** Nightly check runs (detects Notion changes) 2. **3 AM:** Daily sync runs (pushes Cursor changes to Notion) 3. Logs written to `logs/notion_sync_YYYYMMDD.log`

**Manual syncs:**

- Still available when needed
- Use `python3 cursor_to_notion_sync.py --yes`
- Daily sync handles routine updates automatically
**Benefits:**

- ✅ **No timeouts** - Only changed files synced (incremental)
- ✅ **Always in sync** - Daily updates prevent large batches
- ✅ **Automatic** - No manual intervention needed
- ✅ **Reliable** - Small batches complete successfully
**Review logs:** ```bash

# Check today's sync

cat System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_sync_$(date +%Y%m%d).log

# Check if sync succeeded

grep "Sync complete" System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_sync_*.log | tail -5 ```

---

## Script vs Notion MCP

### Why We Use the Python Script (Not MCP)

**You have a Notion MCP configured, but we use the Python script instead.**

**Script advantages:**

- ✅ **Manifest-based tracking** - Persistent state across runs
- ✅ **Change detection** - Hash-based, skips unchanged files
- ✅ **Batch operations** - Handles 200+ files efficiently
- ✅ **Error recovery** - Resumes from manifest on failure
- ✅ **Custom logic** - Nested pages, placeholders, Z_Inputs handling
- ✅ **Two-way sync** - Pull functionality built-in
**MCP limitations:**

- ❌ No persistent manifest (would need to rebuild state each time)
- ❌ No built-in change detection (would sync everything every time)
- ❌ Better for one-off operations than bulk sync
- ❌ Less control over sync logic and error handling
**Recommendation:** Keep using the Python script. The manifest system is more reliable for bulk sync operations.

---

## How It Works

### File Types

**Markdown files (`.md`):**

- Synced as full pages with content
- Nested under appropriate folder structure
- `Z_Inputs/` files get `[Input]` prefix in title
**Binary files (`.pdf`, `.docx`, `.csv`, `.xlsx`, `.zip`):**

- Synced as inline text placeholders
- Format: `filename.pdf` (gray text, not clickable)
- Shows file exists without creating empty pages
### Folder Structure

**Cursor structure:** ``` XBTO AI/ ├── 1_Knowledge Base/ │   ├── BD_Sales/ │   │   └── KNW_BD_HubSpot-Pipeline-Guide.md │   └── MK_Marketing/ │       └── Z_Inputs/ │           └── File_MK_Brand voice_27 Mar 2025_Final.pdf ├── 2_Assistants-and-Agents/ │   └── BD_Sales/ │       └── BD-Trainee/ │           └── Cassidy/ │               └── Instructions_Cassidy_BD-Trainee_Cassidy_v1.md └── 3_Strategy/     └── Decks/         └── Copilot-Operational-Maturity-Roadmap.md ```

**Notion structure (mirrors exactly):** ``` XBTO AI (root page) ├── Knowledge Base (section page) │   ├── BD_Sales (folder page) │   │   └── KNW_BD_HubSpot-Pipeline-Guide (content page) │   └── MK_Marketing (folder page) │       └── Z_Inputs (folder page) │           └── 📄 File_MK_Brand voice_27 Mar 2025_Final.pdf (inline text) ├── Assistants (section page) │   └── BD_Sales/.../Cassidy/ │       └── Instructions_Cassidy_BD-Trainee_Cassidy_v1 (content page) └── Strategy (section page)     └── Decks (folder page)         └── Copilot-Operational-Maturity-Roadmap (content page) ```

---

## Configuration

**File:** `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`

### CRITICAL: Sync Scope Invariant (MANDATORY)

**NEVER modify `sync_scope` to remove or change the four root folders.**

**The four root folders MUST ALWAYS be in `sync_scope`:** 1. `XBTO AI/1_Knowledge Base/` 2. `XBTO AI/2_Assistants-and-Agents/` 3. `XBTO AI/3_Strategy/` 4. `System/1_Governance/`

**Why this matters:**

- These four folders mirror the four sections in Notion (Knowledge Base, Assistants, Strategy, System)
- Removing any folder breaks the complete mirror and makes the system unpredictable
- The sync script validates this on startup and will exit with an error if folders are missing
**If you need to sync a specific subfolder:**

- Use the sync script's filtering capabilities (if available)
- OR temporarily modify scope, sync, then IMMEDIATELY restore all four folders
- OR document the temporary change and restore it in the same operation
**Validation:**

- The sync script (`cursor_to_notion_sync.py`) validates `sync_scope` on startup
- If any of the four folders are missing, the script exits with a clear error message
- This prevents accidental configuration changes from breaking the system
- **Standalone validation:** Run `python3 validate_config.py` to check config integrity independently
**Key settings:** ```json {   "xbto_ai_root_page_id": "2b99a0d5-9e49-8195-a187-ed9265412bd0",   "root_folder_pages": {     "1_Knowledge Base": "2b99a0d5-9e49-80c0-a311-c6a305f37586",     "2_Assistants-and-Agents": "2b99a0d5-9e49-809d-8f61-d34c77a168f1",     "3_Strategy": "2b99a0d5-9e49-807b-8345-e608236c1392",     "1_Governance": "2b99a0d5-9e49-8046-80ee-f3f2f2b30f59"   },   "sync_settings": {     "sync_scope": [       "XBTO AI/1_Knowledge Base/",       "XBTO AI/2_Assistants-and-Agents/",       "XBTO AI/3_Strategy/",       "System/1_Governance/"     ],     "exclude_patterns": [       "**/Working-Files/**",       "**/Z_Archive/**",       "**/4_Logs/**"     ]   } } ```

**Important:** `notion_config.json` is gitignored - never commit your API token.

---

## When to Sync

**Run sync after:**

- Creating new knowledge files
- Updating existing knowledge files
- Adding new copilot instructions
- Converting DOCX files to MD (they become readable)
- Any bulk changes to synced content
**Don't sync:**

- Working files (excluded automatically)
- Files in `Z_Archive/` (excluded automatically)
- Log files (excluded automatically)
---

## Common Commands

**Status (Check sync differences):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --status ```

**Push (Cursor → Notion):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --yes ```

**Pull (Notion → Cursor):** ```bash python3 cursor_to_notion_sync.py --pull ```

**Check Notion Changes (Lightweight):** ```bash python3 cursor_to_notion_sync.py --check ```

**Dry run (preview):** ```bash python3 cursor_to_notion_sync.py --dry-run ```

**Validate config (check sync_scope integrity):** ```bash python3 validate_config.py ```

**Check manifest:** ```bash cat sync_manifest.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(f'Files synced: {len(d.get(\"files\", {}))}')" ```

---

## Troubleshooting

### Files Not Syncing

**Check:** 1. File is in sync scope (`XBTO AI/1_Knowledge Base/`, etc.) 2. File matches include patterns (`.md`, `.pdf`, etc.) 3. File not in excluded folders (`Working-Files/`, `Z_Archive/`, etc.)

**Fix:** Update `notion_config.json` → `sync_settings` → `sync_scope` or `exclude_patterns`

### Wrong Location in Notion

**Check:** `root_folder_pages` mapping in config matches your Cursor folder names

**Fix:** Update page IDs if you renamed folders in Notion

### Placeholder Format Wrong

**Expected:** Gray text `filename.pdf` (not clickable)

**If seeing code blocks:** Old format from earlier tests - delete and re-sync

### Z_Inputs Files Not Syncing

**Check:** `include_patterns` includes `**/Z_Inputs/**` or files match other patterns

**Fix:** Z_Inputs files should sync automatically - check `find_files_to_sync()` logic

---

## File Handling Details

### Markdown Files

- Full content synced
- Preserves formatting (bold, headings, lists)
- Frontmatter included
- Nested under folder structure
### Binary Files (PDF, DOCX, etc.)

- Inline text placeholder only
- Format: `📄 filename.ext` (gray text)
- Not clickable (no empty page)
- Shows file exists for reference
### Z_Inputs Files

- `.md` files → Full pages with `[Input]` prefix
- Binary files → Inline placeholders with `[Input]` prefix
- All synced to maintain audit trail
---

## Security

**Never commit:**

- `notion_config.json` (contains API token)
- `sync_manifest.json` (contains file hashes)
**Always commit:**

- `notion_config.template.json` (template only)
- Script files
- Documentation
---

## Support

**Questions about sync:**

- Check this playbook first
- Review `System/3_Infrastructure/Cursor-Notion-Sync/docs/README_Cursor-Notion-Sync.md`
- Contact: MC (AI Lead)
**Questions about Notion structure:**

- Check XBTO AI page in Notion
- Verify page IDs in config match Notion pages
**Last Updated:** November 28, 2025

**Purpose:** How to sync Cursor workspace to Notion XBTO AI page

**Mode:** Nested pages (mirrors Cursor folder structure)

## Current Setup

**Target:** XBTO AI Notion page with 4 sections:

- **Knowledge Base** → `XBTO AI/1_Knowledge Base/`
- **Assistants** → `XBTO AI/2_Assistants-and-Agents/`
- **Strategy** → `XBTO AI/3_Strategy/`
- **System** → `System/1_Governance/`
**Script Location:**

- Script: `System/3_Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py`
- Config: `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`
**Structure:** Nested pages (not database) - mirrors Cursor folder hierarchy exactly

---

## Quick Start

### Check Sync Status

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

Shows comprehensive sync status across all 4 folders (both directions).

### Run Full Sync

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --yes ```

**What it does:**

- Syncs all files in scope (Knowledge Base, Assistants, Strategy, System)
- Creates nested folder structure in Notion
- `.md` files → Full pages with content
- Binary files (`.pdf`, `.docx`, etc.) → Inline text placeholders (📄 filename)
- `Z_Inputs/` files → Full pages with `[Input]` prefix
### Dry Run (Preview)

```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --dry-run ```

Shows what would be synced without making changes.

---

## How Sync Works (Change Detection & Duplicate Prevention)

### Manifest-Based Tracking

**The sync uses a persistent manifest file** (`sync_manifest.json`) to track:

- **File hash (SHA256)** - Detects content changes
- **Notion page ID** - Links Cursor file to Notion page
- **Last sync timestamp** - Tracks when file was last synced
### Change Detection Process

**Before syncing each file:**

1. **Check manifest:** Does this file have a `notion_page_id`? 2. **Compare hash:** Has the file content changed since last sync? 3. **Decision:**    - **Unchanged** → Skip (no API call, no duplicate)    - **Changed** → Update existing Notion page    - **New file** → Create new Notion page

**Result:** Only changed files are synced. No duplicates. Efficient.

### Duplicate Prevention

**Three layers of protection:**

1. **Manifest lookup** - Primary: Uses stored Notion page ID 2. **Title search** - Backup: Searches for existing page by title before creating 3. **Hash comparison** - Change detection: Only updates if content changed

**Idempotent:** Running sync multiple times produces the same result (no duplicates).

---

## Two-Way Sync (Notion → Cursor)

### Pull Functionality

**The sync script supports pulling changes from Notion back to Cursor.**

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --pull ```

**What it does:**

- Reads manifest to find all synced files
- Checks each Notion page's `last_edited_time`
- Compares with manifest's stored timestamp
- If Notion is newer → Pulls content back to Cursor
- Converts Notion blocks → Markdown
- Updates local file
**Conflict handling:**

- If both Cursor and Notion changed → Creates `.local_backup` file
- Shows warning about conflict
- User can manually merge if needed
**Limitations:**

- Only pulls files already in manifest (must have been synced before)
- PDFs are skipped (placeholders only)
- Z_Inputs folders are skipped
### When to Use Pull

**Use `--pull` when:**

- Someone edited a file in Notion
- You want to bring those changes back to Cursor
- You need to sync Notion edits to local files
**Don't use `--pull` when:**

- File was never synced (not in manifest)
- You have local changes you want to keep (will create backup)
---

## Status (Comprehensive Sync Status)

**Purpose:** Show complete sync status across all 4 folders (both directions)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --status ```

**What it shows:**

- **Files in Cursor but not synced** (need sync)
- **Files synced but changed locally** (need update)
- **Files with Notion changes** (need pull)
- **Files with conflicts** (both changed)
- **Files up to date**
- **Organized by folder** (Knowledge Base, Assistants, Strategy, System)
**Example output:** ``` 📁 Knowledge Base    Up-to-date: 165    ⚠ Needs update (Cursor changed): 4    ⚠ Notion newer (run --pull): 23

📁 Assistants    Up-to-date: 22    ⚠ Not synced: 1    ⚠ Needs update (Cursor changed): 2 ```

**Use `--status` when:**

- Want to see overall sync health
- Need to identify what needs syncing
- Want to see differences across all folders
- Planning a sync operation
---

## Automated Nightly Checks

### The Problem

**Edge case:** Someone edits a file in Notion, but we don't know about it until we manually check.

**Solution:** Automated nightly check that detects Notion changes without pulling.

### Check Command (Lightweight Detection)

**Command:** ```bash cd "/Users/mcxbto/Documents/XBTO Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src" python3 cursor_to_notion_sync.py --check ```

**What it does:**

- Fetches only metadata (fast, no content download)
- Compares Notion `last_edited_time` with manifest
- Reports files with Notion changes
- Detects conflicts (both Cursor and Notion changed)
- **Does NOT pull changes** (detection only)
**Output:** ``` ============================================================ Notion Change Check ============================================================

Up-to-date: 187 Notion has newer changes: 3 Conflicts (both changed): 1

Files with Notion changes (run --pull to sync):   - XBTO AI/1_Knowledge Base/BD_Sales/KNW_BD_HubSpot-Guide.md   - XBTO AI/2_Assistants-and-Agents/BD_Sales/BD-Trainee/Instructions.md   ...

⚠️  CONFLICTS (both Cursor and Notion changed):   - XBTO AI/3_Strategy/Decks/Roadmap.md   ... ```

### Nightly Automation

**Script:** `check_notion_changes_nightly.sh`

**Setup (macOS):** ```bash

# Edit crontab

crontab -e

# Add this line (runs at 2 AM daily)

0 2 * * * /Users/mcxbto/Documents/XBTO\ Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src/check_notion_changes_nightly.sh ```

**What it does:**

- Runs `--check` automatically every night
- Logs results to `logs/notion_check_YYYYMMDD.log`
- Keeps last 7 days of logs
- Reports if changes detected
**Review logs:** ```bash

# Check today's check

cat System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_check_$(date +%Y%m%d).log

# Check if changes detected

grep "ACTION REQUIRED" System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_check_*.log ```

### Workflow

**Daily:** 1. Nightly check runs automatically (2 AM) 2. Logs written to `logs/notion_check_YYYYMMDD.log`

**When changes detected:** 1. Review log file 2. Run `--check` manually to see details 3. If safe to pull: Run `--pull` 4. If conflicts: Resolve manually first

**Benefits:**

- ✅ Catches Notion edits we don't know about
- ✅ No manual checking required
- ✅ Fast (metadata only, no content download)
- ✅ Conflict detection before pulling
---

## Scheduled Daily Sync (Recommended)

### The Problem

**Large batch syncs timeout** when syncing many files at once (200+ files). This causes:

- Sync failures
- Incomplete updates
- Manual intervention required
### The Solution

**Daily incremental syncs** keep Notion in sync automatically, preventing large batch updates.

### Daily Sync Script

**Script:** `sync_notion_daily.sh`

**What it does:**

- Runs full sync (`--yes` flag, no prompts)
- Logs results to `logs/notion_sync_YYYYMMDD.log`
- Only syncs changed files (manifest-based)
- Keeps last 7 days of logs
**Setup (macOS):** ```bash

# Edit crontab

crontab -e

# Add this line (runs at 3 AM daily, after the nightly check)

0 3 * * * /Users/mcxbto/Documents/XBTO\ Copilots/System/3_Infrastructure/Cursor-Notion-Sync/src/sync_notion_daily.sh ```

**Why 3 AM?**

- After nightly check (2 AM) detects Notion changes
- Low system usage
- Completes before workday starts
### Workflow

**Daily (automatic):** 1. **2 AM:** Nightly check runs (detects Notion changes) 2. **3 AM:** Daily sync runs (pushes Cursor changes to Notion) 3. Logs written to `logs/notion_sync_YYYYMMDD.log`

**Manual syncs:**

- Still available when needed
- Use `python3 cursor_to_notion_sync.py --yes`
- Daily sync handles routine updates automatically
**Benefits:**

- ✅ **No timeouts** - Only changed files synced (incremental)
- ✅ **Always in sync** - Daily updates prevent large batches
- ✅ **Automatic** - No manual intervention needed
- ✅ **Reliable** - Small batches complete successfully
**Review logs:** ```bash

# Check today's sync

cat System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_sync_$(date +%Y%m%d).log

# Check if sync succeeded

grep "Sync complete" System/3_Infrastructure/Cursor-Notion-Sync/logs/notion_sync_*.log | tail -5 ```

---

## Script vs Notion MCP

### Why We Use the Python Script (Not MCP)

**You have a Notion MCP configured, but we use the Python script instead.**

**Script advantages:**

- ✅ **Manifest-based tracking** - Persistent state across runs
- ✅ **Change detection** - Hash-based, skips unchanged files
- ✅ **Batch operations** - Handles 200+ files efficiently
- ✅ **Error recovery** - Resumes from manifest on failure
- ✅ **Custom logic** - Nested pages, placeholders, Z_Inputs handling
- ✅ **Two-way sync** - Pull functionality built-in
**MCP limitations:**

- ❌ No persistent manifest (would need to rebuild state each time)
- ❌ No built-in change detection (would sync everything every time)
- ❌ Better for one-off operations than bulk sync
- ❌ Less control over sync logic and error handling
**Recommendation:** Keep using the Python script. The manifest system is more reliable for bulk sync operations.

---

## How It Works

### File Types

**Markdown files (`.md`):**

- Synced as full pages with content
- Nested under appropriate folder structure
- `Z_Inputs/` files get `[Input]` prefix in title
**Binary files (`.pdf`, `.docx`, `.csv`, `.xlsx`, `.zip`):**

- Synced as inline text placeholders
- Format: `filename.pdf` (gray text, not clickable)
- Shows file exists without creating empty pages
### Folder Structure

**Cursor structure:** ``` XBTO AI/ ├── 1_Knowledge Base/ │   ├── BD_Sales/ │   │   └── KNW_BD_HubSpot-Pipeline-Guide.md │   └── MK_Marketing/ │       └── Z_Inputs/ │           └── File_MK_Brand voice_27 Mar 2025_Final.pdf ├── 2_Assistants-and-Agents/ │   └── BD_Sales/ │       └── BD-Trainee/ │           └── Cassidy/ │               └── Instructions_Cassidy_BD-Trainee_Cassidy_v1.md └── 3_Strategy/     └── Decks/         └── Copilot-Operational-Maturity-Roadmap.md ```

**Notion structure (mirrors exactly):** ``` XBTO AI (root page) ├── Knowledge Base (section page) │   ├── BD_Sales (folder page) │   │   └── KNW_BD_HubSpot-Pipeline-Guide (content page) │   └── MK_Marketing (folder page) │       └── Z_Inputs (folder page) │           └── 📄 File_MK_Brand voice_27 Mar 2025_Final.pdf (inline text) ├── Assistants (section page) │   └── BD_Sales/.../Cassidy/ │       └── Instructions_Cassidy_BD-Trainee_Cassidy_v1 (content page) └── Strategy (section page)     └── Decks (folder page)         └── Copilot-Operational-Maturity-Roadmap (content page) ```

---

## Configuration

**File:** `System/3_Infrastructure/Cursor-Notion-Sync/config/notion_config.json`

### CRITICAL: Sync Scope Invariant (MANDATORY)

**NEVER modify `sync_scope` to remove or change the four root folders.**

**The four root folders MUST ALWAYS be in `sync_scope`:** 1. `XBTO AI/1_Knowledge Base/` 2. `XBTO AI/2_Assistants-and-Agents/` 3. `XBTO AI/3_Strategy/` 4. `System/1_Governance/`

**Why this matters:**

- These four folders mirror the four sections in Notion (Knowledge Base, Assistants, Strategy, System)
- Removing any folder breaks the complete mirror and makes the system unpredictable
- The sync script validates this on startup and will exit with an error if folders are missing
**If you need to sync a specific subfolder:**

- Use the sync script's filtering capabilities (if available)
- OR temporarily modify scope, sync, then IMMEDIATELY restore all four folders
- OR document the temporary change and restore it in the same operation
**Validation:**

- The sync script (`cursor_to_notion_sync.py`) validates `sync_scope` on startup
- If any of the four folders are missing, the script exits with a clear error message
- This prevents accidental configuration changes from breaking the system
- **Standalone validation:** Run `python3 validate_config.py` to check config integrity independently
**Key settings:** ```json {   "xbto_ai_root_page_id": "2b99a0d5-9e49-8195-a187-ed9265412bd0",   "root_folder_pages": {     "1_Knowledge Base": "2b99a0d5-9e49-80c0-a311-c6a305f37586",     "2_Assistants-and-Agents": "2b99a0d5-9e49-809d-8f61-d34c77a168f1",     "3_Strategy": "2b99a0d5-9e49-807b-8345-e608236c1392",     "1_Governance": "2b99a0d5-9e49-8046-80ee-f3f2f2b30f59"   },   "sync_settings": {     "sync_scope": [       "XBTO AI/1_Knowledge Base/",       "XBTO AI/2_Assistants-and-Agents/",       "XBTO AI/3_Strategy/",       "System/1_Governance/"     ],     "exclude_patterns": [       "**/Working-Files/**",       "**/Z_Archive/**",       "**/4_Logs/**"     ]   } } ```

**Important:** `notion_config.json` is gitignored - never commit your API token.

---

## When to Sync

**Run sync after:**

- Creating new knowledge files
- Updating existing knowledge files
- Adding new copilot instructions
- Converting DOCX files to MD (they become readable)
- Any bulk changes to synced content
**Don't sync:**

- Working files (excluded automatically)
- Files in `Z_Archive/` (excluded automatically)
- Log files (excluded automatically)
---

## Common Commands

**Status (Check sync differences):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --status ```

**Push (Cursor → Notion):** ```bash cd System/3_Infrastructure/Cursor-Notion-Sync/src python3 cursor_to_notion_sync.py --yes ```

**Pull (Notion → Cursor):** ```bash python3 cursor_to_notion_sync.py --pull ```

**Check Notion Changes (Lightweight):** ```bash python3 cursor_to_notion_sync.py --check ```

**Dry run (preview):** ```bash python3 cursor_to_notion_sync.py --dry-run ```

**Validate config (check sync_scope integrity):** ```bash python3 validate_config.py ```

**Check manifest:** ```bash cat sync_manifest.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(f'Files synced: {len(d.get(\"files\", {}))}')" ```

---

## Troubleshooting

### Files Not Syncing

**Check:** 1. File is in sync scope (`XBTO AI/1_Knowledge Base/`, etc.) 2. File matches include patterns (`.md`, `.pdf`, etc.) 3. File not in excluded folders (`Working-Files/`, `Z_Archive/`, etc.)

**Fix:** Update `notion_config.json` → `sync_settings` → `sync_scope` or `exclude_patterns`

### Wrong Location in Notion

**Check:** `root_folder_pages` mapping in config matches your Cursor folder names

**Fix:** Update page IDs if you renamed folders in Notion

### Placeholder Format Wrong

**Expected:** Gray text `filename.pdf` (not clickable)

**If seeing code blocks:** Old format from earlier tests - delete and re-sync

### Z_Inputs Files Not Syncing

**Check:** `include_patterns` includes `**/Z_Inputs/**` or files match other patterns

**Fix:** Z_Inputs files should sync automatically - check `find_files_to_sync()` logic

---

## File Handling Details

### Markdown Files

- Full content synced
- Preserves formatting (bold, headings, lists)
- Frontmatter included
- Nested under folder structure
### Binary Files (PDF, DOCX, etc.)

- Inline text placeholder only
- Format: `📄 filename.ext` (gray text)
- Not clickable (no empty page)
- Shows file exists for reference
### Z_Inputs Files

- `.md` files → Full pages with `[Input]` prefix
- Binary files → Inline placeholders with `[Input]` prefix
- All synced to maintain audit trail
---

## Security

**Never commit:**

- `notion_config.json` (contains API token)
- `sync_manifest.json` (contains file hashes)
**Always commit:**

- `notion_config.template.json` (template only)
- Script files
- Documentation
---

## Support

**Questions about sync:**

- Check this playbook first
- Review `System/3_Infrastructure/Cursor-Notion-Sync/docs/README_Cursor-Notion-Sync.md`
- Contact: MC (AI Lead)
**Questions about Notion structure:**

- Check XBTO AI page in Notion
- Verify page IDs in config match Notion pages
