---
Type: STRATEGY
Purpose: Strategy to fix Notion-Cursor structure mismatch and achieve 1:1 mapping
Date: 2025-12-29
Status: Complete
---

**Strategy: Fix Notion-Cursor Structure Mismatch**

# ❯ STRATEGY: Fix Notion-Cursor Structure Mismatch

**Prepared for:** Sync Integrity Fix  
**Date:** December 29, 2025  
**Purpose:** Achieve 1:1 mapping between Notion and Cursor structures

---

## Problem Summary

**Notion shows:** Files directly under `3_Commercial` (root level)  
**Cursor has:** Files organized in subfolders (`BD_Sales/`, `MK_Marketing/`, etc.)  
**Result:** No 1:1 mapping - Notion structure diverges from Cursor structure

---

## Fix Strategy (3-Phase Approach)

### Phase 1: Discovery (Immediate)

**Goal:** Understand the full extent of the mismatch

**Actions:**
1. **Query Notion API** for all pages under `3_Commercial`
   - Get all child pages
   - Get all databases
   - Map Notion structure (pages and hierarchy)

2. **Compare with Cursor structure**
   - List all files in `harperOS/3_Commercial/`
   - Map Cursor structure (files and folders)
   - Identify mismatches:
     - Files in Notion but not in Cursor (Notion-native content)
     - Files in Cursor but not in Notion (missing from sync)
     - Structure differences (root-level vs subfolders)

3. **Create mismatch report**
   - Document all Notion-native content
   - Document all structure mismatches
   - Prioritize by impact

**Output:** Complete mismatch report with actionable list


---

### Phase 2: Pull Notion-Native Content (Immediate)

**Goal:** Bring Notion-native content to Cursor to achieve 1:1 mapping

**Actions:**
1. **Extend existing pull script** (`SCRIPT_Pull-Notion-Old-Files_*.py`)
   - Add function to query `3_Commercial` page
   - Add function to discover all child pages recursively
   - Add function to pull page content to markdown
   - Add function to place files in correct Cursor locations

2. **Pull Notion-native content**
   - For each Notion-native file:
     - Pull content from Notion
     - Determine correct Cursor location (based on Notion structure or manual mapping)
     - Save to Cursor as markdown file

3. **Handle structure differences**
   - If Notion has file at root level but Cursor has it in subfolder:
     - Option A: Move file in Cursor to match Notion (if Notion is correct)
     - Option B: Pull file and place in Cursor subfolder (if Cursor is correct)
   - Decision: Cursor structure is source of truth (pull to Cursor subfolders)

**Output:** All Notion-native content pulled to Cursor


---

### Phase 3: Re-sync and Validate (Immediate)

**Goal:** Verify 1:1 mapping achieved

**Actions:**
1. **Run full sync** (Cursor → Notion)
   - Sync all files from Cursor to Notion
   - Creates correct structure in Notion (subfolders)

2. **Validate structure**
   - Query Notion API for structure
   - Compare with Cursor structure
   - Verify 1:1 mapping achieved

3. **Handle orphaned Notion pages**
   - Old root-level pages in Notion (if any remain)
   - Options:
     - Archive them (move to Archive folder)
     - Delete them (if safe - user approval required)
     - Leave them (if they're still needed)

**Output:** Validated 1:1 mapping


---

## Implementation Details

### Script: Discover Notion Structure

**File:** `SCRIPT_Discover-Notion-Structure_2025-12-29.py`

**Functions:**
1. `query_notion_structure(config, parent_page_id)` - Recursively query Notion pages
2. `map_notion_structure(config, root_page_id)` - Map entire Notion structure
3. `compare_with_cursor(notion_structure, cursor_path)` - Compare structures
4. `generate_mismatch_report(notion_structure, cursor_structure)` - Generate report

**Output:** JSON file with Notion structure and mismatch report

---

### Script: Pull Notion-Native Content

**File:** `SCRIPT_Pull-Notion-Native-Content_2025-12-29.py`

**Functions:**
1. `discover_notion_native_content(config, notion_structure, cursor_structure)` - Find Notion-native files
2. `pull_page_content(config, page_id)` - Pull page content from Notion
3. `determine_cursor_location(notion_path, cursor_structure)` - Determine where to place file in Cursor
4. `save_to_cursor(content, cursor_path)` - Save file to Cursor

**Output:** All Notion-native content pulled to Cursor

---

### Script: Validate 1:1 Mapping

**File:** `SCRIPT_Validate-Notion-Cursor-Mapping_2025-12-29.py`

**Functions:**
1. `query_notion_structure(config, root_page_id)` - Get Notion structure
2. `map_cursor_structure(cursor_path)` - Get Cursor structure
3. `compare_structures(notion_structure, cursor_structure)` - Compare
4. `validate_1_to_1_mapping(notion_structure, cursor_structure)` - Validate mapping

**Output:** Validation report (pass/fail with details)

---

## Decision Points

### Decision 1: Which Structure is Source of Truth?

**Answer:** Cursor is source of truth

**Rationale:**
- Cursor is where files are created and edited
- Notion is mirror/sync target
- Cursor structure should drive Notion structure

**Implication:** Pull Notion-native content to Cursor, then re-sync to create correct Notion structure

---

### Decision 2: What to Do with Orphaned Notion Pages?

**Answer:** Archive them (don't delete)

**Rationale:**
- Safer than deleting (can recover if needed)
- Preserves history
- Can clean up later if confirmed safe

**Implication:** Move orphaned pages to Archive folder in Notion

---

### Decision 3: How to Handle Structure Differences?

**Answer:** Pull to Cursor subfolders (Cursor structure is correct)

**Rationale:**
- Cursor structure is organized (subfolders)
- Notion root-level files are legacy/unorganized
- Better to have organized structure in both places

**Implication:** Pull Notion root-level files to appropriate Cursor subfolders

---

## Success Criteria

**Phase 1 Success:**
- ✅ Complete mismatch report generated
- ✅ All Notion-native content identified
- ✅ All structure differences documented

**Phase 2 Success:**
- ✅ All Notion-native content pulled to Cursor
- ✅ Files placed in correct Cursor locations
- ✅ No data loss (all content preserved)

**Phase 3 Success:**
- ✅ Full sync completed successfully
- ✅ Notion structure matches Cursor structure (1:1 mapping)
- ✅ Validation report shows zero mismatches

---

## Risk Mitigation

**Risk 1: Data Loss During Pull**
- **Mitigation:** Backup Notion content before pulling
- **Mitigation:** Test pull on single file first
- **Mitigation:** Verify content matches before saving

**Risk 2: Structure Conflicts**
- **Mitigation:** Document all structure differences before fixing
- **Mitigation:** Get user approval for structure changes
- **Mitigation:** Keep backup of both structures

**Risk 3: Sync Failures**
- **Mitigation:** Run dry-run sync first
- **Mitigation:** Fix any sync errors before full sync
- **Mitigation:** Validate after sync completes

---




---

## Next Steps

1. **Immediate:** Run Phase 1 (Discovery) to understand full extent
2. **Immediate:** Review mismatch report with user
3. **Immediate:** Execute Phase 2 (Pull Content) based on report
4. **Immediate:** Execute Phase 3 (Re-sync & Validate)
5. **Follow-up:** Add validation to master sync protocol to prevent future divergence

---

**Last Updated:** 2025-12-29

