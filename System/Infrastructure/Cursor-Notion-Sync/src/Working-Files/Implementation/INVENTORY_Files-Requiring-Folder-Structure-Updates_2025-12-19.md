---
Type: INVENTORY
Purpose: Complete inventory of ALL files requiring updates for standard folder structure changes
Date: 2025-12-19
Status: Critical - Pre-Migration Checklist
---

**Complete File Inventory for Folder Structure Changes**

# ❯ INVENTORY: Files Requiring Updates for Folder Structure Changes

**Prepared for:** System-wide folder structure migration  
**Date:** December 19, 2025  
**Purpose:** Complete inventory of ALL files that must be updated to prevent duplication, sync failures, deletion, or other issues when implementing standard folder structure changes

---

## Changes Being Implemented

1. **6-Folder Structure:** Update from "5 folders" to "6 folders" (add `Archive/`)
2. **Archive Folder:** Add `Archive/` as standard folder (capital A, lowercase rest)
3. **Archive Exclusion:** Add `"**/Archive/**"` to `exclude_patterns` in all Notion sync configs
4. **System Location:** Potentially move System to root `System/` (not hidden)

---

## CRITICAL: Update Categories

**Total Files Requiring Updates: 50** [UPDATED: Reduced from 71 after archiving obsolete scripts]

- **Config Files:** 7 files (CRITICAL - sync will break if not updated)
- **Python Scripts:** 6 files (CRITICAL - scripts will fail if not updated) [REDUCED: 25 obsolete scripts archived]
- **Cursor Rules:** 15 files (CRITICAL - rules will be incorrect if not updated)
- **Documentation:** 21 files (MEDIUM - documentation will be outdated)
- **Shell Scripts:** 11 files (MEDIUM - scripts may fail if paths wrong)

---

## 1. NOTION SYNC CONFIG FILES (7 files - CRITICAL)

**Why Critical:** Sync will break if `sync_scope` or `exclude_patterns` are not updated. Files will sync incorrectly or not sync at all.

### File 1: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/xbto_notion_config.json`

**Current State:**
- Contains `sync_scope` with `XBTO AI/System/...` paths
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns`
2. Update `sync_scope` paths if System moves to root:
   - `XBTO AI/System/Playbooks/` → `System/1_Governance/Playbooks/` (if System moves)
   - Keep as-is if System stays in `XBTO AI/System/`

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct
- [ ] No duplicate paths in `sync_scope`

---

### File 2: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/harper_notion_config.json`

**Current State:**
- Contains `sync_scope` for harperOS brands
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns`

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct

---

### File 3: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/notion_config.json`

**Current State:**
- Generic config file
- Contains `sync_scope` with `System/...` paths
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns`
2. Update `sync_scope` paths if System moves to root

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct

---

### File 4: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/notion_config.template.json`

**Current State:**
- Template for new configs
- Contains `sync_scope` with `System/...` paths
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns`
2. Update `sync_scope` paths if System moves to root
3. Update comments to mention Archive exclusion

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct
- [ ] Comments updated

---

### File 5: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/Archive/notion_config.json`

**Current State:**
- Archived config file
- Contains `sync_scope` with `System/...` paths
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns` (for historical reference)
2. Update `sync_scope` paths if System moves to root

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct

---

### File 6: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/Archive/notion_config.template.json`

**Current State:**
- Archived template file
- Contains `sync_scope` with `System/...` paths
- Contains `exclude_patterns` with `**/Z_Archive/**` (missing `**/Archive/**`)

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns` (for historical reference)
2. Update `sync_scope` paths if System moves to root

**Validation:**
- [ ] `exclude_patterns` contains `"**/Archive/**"`
- [ ] `sync_scope` paths are correct

---

### File 7: `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/copilot_config.json`

**Current State:**
- Copilot-specific config
- May contain path references

**Changes Required:**
1. Review for System/Archive path references
2. Update if needed

**Validation:**
- [ ] No outdated path references

---

## 2. PYTHON SCRIPTS (6 files - CRITICAL) [UPDATED: 25 obsolete scripts archived]

**Why Critical:** Scripts will fail if `BASE_PATH` is wrong or path references are incorrect. Sync operations will break.

**Note:** 25 obsolete scripts were archived on 2025-12-19 following the principle: "If AI can regenerate it, don't maintain it." Only core, regularly-used scripts remain.

### File 1: `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py`

**Current State:**
- Contains `BASE_PATH` calculation: `Path(__file__).parent.parent.parent.parent.parent.parent.resolve()`
- Contains System path references
- Contains Archive references
- Contains Knowledge-Base references

**Changes Required:**
1. **If System moves to root:** Update `BASE_PATH` calculation (one less `parent` call)
   - Current: `file -> src/ -> Cursor-Notion-Sync/ -> Infrastructure/ -> System/ -> harperOS/ -> WORKSPACE_ROOT` (6 levels)
   - New: `file -> src/ -> Cursor-Notion-Sync/ -> Infrastructure/ -> System/ -> WORKSPACE_ROOT` (5 levels)
2. Update any hardcoded `harperOS/System/` paths to `System/`
3. Update Archive references: `ARCHIVE` → `Archive`
4. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`

**Validation:**
- [ ] `BASE_PATH` resolves to workspace root correctly
- [ ] No hardcoded `harperOS/System/` paths
- [ ] Archive references use `Archive` (not `ARCHIVE`)
- [ ] Knowledge-Base references use hyphen

---

### File 2: `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/migrate_manifest_paths.py`

**Current State:**
- Contains Knowledge-Base references
- Migrates manifest paths

**Changes Required:**
1. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`
2. Update Archive references if present: `ARCHIVE` → `Archive`

**Validation:**
- [ ] Knowledge-Base references use hyphen
- [ ] Archive references use `Archive`

---

### File 3: `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/migrate_manifest_harper_paths.py`

**Current State:**
- Migrates harper/ → harperOS paths

**Changes Required:**
1. Review for System path references
2. Update if System moves to root

**Validation:**
- [ ] No outdated path references

---

### File 4-6: Other Active Python Scripts

**Active Files (KEEP - Core Scripts):**
- `pull_cassidy_imports.py` - Contains BASE_PATH calculation (regular utility)
- `manage_next_actions.py` - Contains Archive references (active utility)
- `organize_cassidy_imports.py` - Contains System, BASE_PATH, Knowledge-Base references (regular utility)
- `validate_config.py` - Contains System, Knowledge-Base references (validation tool)

**Review Files (May archive if one-off):**
- `audit_all_workspaces.py` - Contains BASE_PATH calculation (review if one-off)

**Archived Files (NO LONGER NEED UPDATES):**
- ~~`test_file_placement.py`~~ - ARCHIVED (test script)
- ~~`diagnose_sync_failure.py`~~ - ARCHIVED (diagnostic script)
- ~~`cleanup_notion_pages.py`~~ - ARCHIVED (old utility)
- ~~`sync_with_prebuild.py`~~ - ARCHIVED (legacy sync)
- ~~`sync_changed_only.py`~~ - ARCHIVED (legacy sync)
- ~~`sync_copilot.py`~~ - ARCHIVED (legacy sync)
- ~~`sync_manifest_only.py`~~ - ARCHIVED (legacy sync)
- ~~`calendar_assistant.py`~~ - Not in sync src/ (different location)
- ~~`manage_chrome_tabs.py`~~ - Not in sync src/ (different location)

**Changes Required:**
1. Update `BASE_PATH` calculation if System moves (one less `parent` call)
2. Update System path references: `harperOS/System/` → `System/`
3. Update Archive references: `ARCHIVE` → `Archive`
4. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`

**Validation:**
- [ ] All scripts have correct `BASE_PATH` (if applicable)
- [ ] All System path references updated
- [ ] All Archive references use `Archive`
- [ ] All Knowledge-Base references use hyphen

---

## 3. CURSOR RULES (15 files - CRITICAL)

**Why Critical:** Rules define folder structure and file placement. If not updated, AI will create files in wrong locations, causing duplication and sync issues.

### File 1: `.cursor/rules/AUTO_file-management.mdc`

**Current State:**
- Defines "5 folders" structure
- Contains System folder structure documentation
- Contains Knowledge-Base references
- Contains Archive references (in archiving protocol)

**Changes Required:**
1. Update "5 folders" → "6 folders"
2. Add `Archive/` as folder #6
3. Update System location: `harperOS/System/` → `System/` (if System moves)
4. Update Archive references: `ARCHIVE` → `Archive`
5. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`
6. Update examples to include `Archive/`

**Validation:**
- [ ] Structure shows "6 folders"
- [ ] `Archive/` is folder #6
- [ ] System location is correct
- [ ] Archive references use `Archive`
- [ ] Knowledge-Base references use hyphen
- [ ] Examples include `Archive/`

---

### File 2: `.cursor/rules/PROMPT_notion-sync.mdc`

**Current State:**
- Contains System path references in `sync_scope`
- Contains Archive references in `exclude_patterns`
- Contains Knowledge-Base references

**Changes Required:**
1. Add `"**/Archive/**"` to `exclude_patterns` examples
2. Update System path references if System moves
3. Update Archive references: `ARCHIVE` → `Archive`
4. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`
5. Update comments to mention Archive exclusion

**Validation:**
- [ ] `exclude_patterns` examples include `"**/Archive/**"`
- [ ] System paths are correct
- [ ] Archive references use `Archive`
- [ ] Knowledge-Base references use hyphen

---

### File 3: `.cursor/rules/PROMPT_archiving-protocol.mdc`

**Current State:**
- Contains Archive location references
- Contains System references
- Contains Knowledge-Base references

**Changes Required:**
1. Update Archive location: `ARCHIVE/` → `Archive/`
2. Update Archive examples: `ARCHIVE_*` → `Archive_*`
3. Update System references if System moves
4. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base`

**Validation:**
- [ ] Archive references use `Archive` (not `ARCHIVE`)
- [ ] System references are correct
- [ ] Knowledge-Base references use hyphen

---

### File 4: `.cursor/rules/PROMPT_file-management.mdc`

**Current State:**
- Contains System references
- Contains Archive references
- Contains folder structure definitions

**Changes Required:**
1. Update System references if System moves
2. Update Archive references: `ARCHIVE` → `Archive`
3. Update folder structure to show 6 folders

**Validation:**
- [ ] System references are correct
- [ ] Archive references use `Archive`
- [ ] Folder structure shows 6 folders

---

### Files 5-15: Other Cursor Rules

**Files:**
- `PROMPT_assistant-development.mdc` - System, Knowledge-Base, folder structure
- `PROMPT_debugging-and-root-cause-analysis.mdc` - System, folder structure
- `PROMPT_assistant-activation-system.mdc` - System references
- `PROMPT_communication-style.mdc` - System references
- `AUTO_brand-naming.mdc` - System, folder structure
- `AUTO_knowledge-files.mdc` - System, Knowledge-Base
- `MASTER-PROMPT_Activate-Cursor-Rules.mdc` - System, folder structure
- `AUTO_instructions-naming.mdc` - System, folder structure
- `PROMPT_output-optimization.mdc` - System, Knowledge-Base, folder structure
- `PROMPT_rule-codification-detection.mdc` - System, folder structure
- `PROMPT_assistant-validation-audit.mdc` - Folder structure

**Changes Required:**
1. Update System references if System moves
2. Update Archive references: `ARCHIVE` → `Archive` (if present)
3. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base` (if present)
4. Update folder structure references (if present)

**Validation:**
- [ ] System references are correct
- [ ] Archive references use `Archive` (if present)
- [ ] Knowledge-Base references use hyphen (if present)
- [ ] Folder structure references are correct (if present)

---

## 4. DOCUMENTATION FILES (21 files - MEDIUM)

**Why Medium:** Documentation being outdated is less critical than config/script failures, but should be updated for accuracy.

### Files Requiring Updates:

1. `harperOS/System/Infrastructure/Google-Workspace-Integration/README.md`
2. `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/TELEGRAM_SETUP.md`
3. `harperOS/System/Infrastructure/Cursor-Notion-Sync/config/QUICK_SETUP_CHECKLIST.md`
4. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/RESTART-PLAN.md`
5. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/CONTEXT-FOR-NEW-AGENT.md`
6. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/Playbook_Knowledge-Notion-Sync-Prompts_2025-11-21.md`
7. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/DIAGNOSIS_Sync-Issues-Root-Cause-Analysis.md`
8. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/QUICK-START.md`
9. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/SETUP-GUIDE.md`
10. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/README_Cursor-Notion-Sync.md`
11. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/SYSTEM-OVERVIEW.md`
12. `harperOS/System/Infrastructure/Cursor-Notion-Sync/docs/EXTENSION-VS-CUSTOM-COMPARISON.md`
13. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/STRATEGY_File-Placement-System_2025-12-10.md`
14. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/README_SETUP.md`
15. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/VALIDATION_File-Placement-System_2025-12-10.md`
16. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/FILE-MOVEMENT-LOG_2025-12-10.md`
17. `harperOS/System/Infrastructure/Google-Workspace-Integration/config/GOOGLE_DOCS_SHEETS_SETUP.md`
18. `harperOS/System/Infrastructure/Google-Workspace-Integration/config/MULTI_ACCOUNT_SETUP.md`
19. `harperOS/System/Infrastructure/Google-Workspace-Integration/config/APPS_SCRIPT_SETUP.md`
20. `harperOS/System/Infrastructure/Google-Workspace-Integration/config/GMAIL_API_SETUP.md`
21. `harperOS/System/Infrastructure/Google-Workspace-Integration/config/DROPBOX_SIGN_SETUP.md`

**Changes Required:**
1. Update System path references: `harperOS/System/` → `System/` (if System moves)
2. Update Archive references: `ARCHIVE` → `Archive` (if present)
3. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base` (if present)
4. Update folder structure examples (if present)

**Validation:**
- [ ] System path references are correct
- [ ] Archive references use `Archive` (if present)
- [ ] Knowledge-Base references use hyphen (if present)
- [ ] Examples are accurate

---

## 5. SHELL SCRIPTS (11 files - MEDIUM)

**Why Medium:** Scripts may fail if paths are wrong, but less critical than Python scripts.

### Files Requiring Updates:

1. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/sync_harper_daily.sh`
2. `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/sync_background.sh`
3. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_CRITICAL-FIX-MK-MARKETING-CLEANUP.sh`
4. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_PHASE-2-MIGRATION-SCRIPT.sh`
5. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_PHASE-1-MIGRATION-SCRIPT.sh`
6. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_PHASE-2A-SYSTEM-FOLDERS-ONLY.sh`
7. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_FIX-ALL-KNOWLEDGE-DEPARTMENTS.sh`
8. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh`
9. `harperOS/System/Infrastructure/Working-Files/Scripts/Script_CLEANUP-SCREENSHOT-2-MARKETING-DRAFTS.sh`
10. `XBTO AI/System/Assets/Tools/check-knowledge-dependencies.sh`
11. `XBTO AI/System/Assets/Tools/validate-copilot-deployment.sh`

**Changes Required:**
1. Update `cd` commands: `harperOS/System/...` → `System/...` (if System moves)
2. Update path references in comments
3. Update Archive references: `ARCHIVE` → `Archive` (if present)
4. Update Knowledge-Base references: `1_Knowledge Base` → `1_Knowledge-Base` (if present)

**Validation:**
- [ ] `cd` commands use correct paths
- [ ] Path references in comments are correct
- [ ] Archive references use `Archive` (if present)
- [ ] Knowledge-Base references use hyphen (if present)

---

## 6. MANIFEST FILE (1 file - CRITICAL)

**File:** `harperOS/System/Infrastructure/Cursor-Notion-Sync/src/sync_manifest.json`

**Current State:**
- Contains file paths for all synced files
- May contain `harperOS/System/...` paths
- May contain `XBTO AI/System/...` paths
- May contain `1_Knowledge Base` paths (space)

**Changes Required:**
1. **If System moves to root:** Migrate all `harperOS/System/...` paths to `System/...`
2. **If System moves to root:** Migrate all `XBTO AI/System/...` paths to `System/...`
3. Migrate all `1_Knowledge Base` paths to `1_Knowledge-Base` (if not already done)
4. Migrate all `ARCHIVE` paths to `Archive` (if present)

**Validation:**
- [ ] All System paths updated (if System moves)
- [ ] All Knowledge-Base paths use hyphen
- [ ] All Archive paths use `Archive`
- [ ] Manifest validates correctly

---

## 7. PLAYBOOKS (1 file - MEDIUM)

**File:** `harperOS/System/1_Governance/Playbooks/Playbook_Standard-Folder-Structure_2025-12-19.md`

**Current State:**
- Documents 6-folder structure
- Contains System location: `harperOS/System/`
- Contains Archive references: `Archive/`

**Changes Required:**
1. Update System location: `harperOS/System/` → `System/` (if System moves)
2. Verify Archive references use `Archive` (should already be correct)

**Validation:**
- [ ] System location is correct
- [ ] Archive references use `Archive`

---

## Update Checklist (MANDATORY)

### Pre-Migration

- [ ] Review this inventory
- [ ] Identify all file conflicts (duplicate filenames)
- [ ] Create backup of all config files
- [ ] Create backup of manifest file
- [ ] Document current state

### During Migration

- [ ] Update all 7 config files (add `"**/Archive/**"` to `exclude_patterns`)
- [ ] Update all 17 Python scripts (`BASE_PATH`, path references)
- [ ] Update all 15 Cursor rules (folder structure, path references)
- [ ] Update manifest file (if System moves)
- [ ] Update documentation files (path references)

### Post-Migration Validation

- [ ] All config files have `"**/Archive/**"` in `exclude_patterns`
- [ ] All Python scripts have correct `BASE_PATH`
- [ ] All Cursor rules reference correct paths
- [ ] Manifest file paths are correct
- [ ] Run Notion sync dry-run (verify no errors)
- [ ] Test Python scripts (verify they work)
- [ ] Verify no duplicate folders in Notion
- [ ] Verify Archive folders are excluded from sync

---

## Risk Mitigation

### High-Risk Areas

1. **Config Files Not Updated:**
   - **Risk:** Sync will break, files will sync incorrectly
   - **Mitigation:** Update all 7 config files before testing sync
   - **Test:** Run dry-run sync after updates

2. **Python BASE_PATH Wrong:**
   - **Risk:** Scripts can't find files, sync fails
   - **Mitigation:** Update `BASE_PATH` calculation, test scripts
   - **Test:** Run scripts after migration

3. **Manifest Paths Wrong:**
   - **Risk:** Files re-sync, duplicates created
   - **Mitigation:** Migrate manifest paths, validate
   - **Test:** Check manifest after migration

4. **Cursor Rules Outdated:**
   - **Risk:** AI creates files in wrong locations
   - **Mitigation:** Update all 15 rules before migration
   - **Test:** Test file creation workflows

---

## Quick Reference: What Needs Updating

### Archive Folder Changes

**Add to ALL config files:**
```json
"exclude_patterns": [
  "**/Archive/**",  // ADD THIS
  // ... existing patterns
]
```

**Update in ALL files:**
- `ARCHIVE` → `Archive`
- `archive` → `Archive`
- `ARCHIVE_*` → `Archive_*`

### Knowledge-Base Changes

**Update in ALL files:**
- `1_Knowledge Base` → `1_Knowledge-Base` (space → hyphen)

### System Location Changes (if System moves)

**Update in ALL files:**
- `harperOS/System/` → `System/`
- `XBTO AI/System/` → `System/`
- Update `BASE_PATH` calculation (one less `parent` call)

### Folder Structure Changes

**Update in ALL Cursor rules:**
- "5 folders" → "6 folders"
- Add `Archive/` as folder #6

---

## Summary

**Total Files:** 50 [UPDATED: Reduced from 71]

**By Priority:**
- **CRITICAL (28 files):** Config files (7) + Python scripts (6) + Cursor rules (15) [REDUCED: 11 fewer critical files]
- **MEDIUM (32 files):** Documentation (21) + Shell scripts (11)

**By Change Type:**
- **Archive exclusion:** 7 config files
- **Archive naming:** All files with Archive references
- **Knowledge-Base hyphen:** All files with Knowledge-Base references
- **System location:** All files with System references (if System moves)
- **Folder structure:** 15 Cursor rules

**Estimated Time:**
- Config files: 30 minutes
- Python scripts: 2-3 hours
- Cursor rules: 2-3 hours
- Documentation: 1-2 hours
- Shell scripts: 1 hour
- **Total:** ~6-9 hours

---

*harperOS.*

