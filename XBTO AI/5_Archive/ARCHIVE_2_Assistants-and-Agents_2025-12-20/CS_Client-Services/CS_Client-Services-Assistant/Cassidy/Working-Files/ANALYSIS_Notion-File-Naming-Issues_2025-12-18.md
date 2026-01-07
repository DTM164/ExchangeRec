**File-Type**: Analysis

**Purpose**: Document Cassidy's file naming violations when uploading to Notion and provide corrections

**Date**: 2025-12-18

**Status**: Complete

# Cassidy Notion Upload - File Naming Issues

## Problem

When Cassidy's Master Copilot (formerly Knowledge Assistant Builder/KAB) uploaded files to Notion (Cassidy Files Imports page), it did NOT follow XBTO's file naming conventions. Several files have incorrect naming that violates systematic naming rules.

---

## Files in Notion "Cassidy Files Imports [move to correct folder]"

### Correct Names (No Changes Needed) ✅

1. **PRD_CS_Client-Services_Assistant_v1_2025-12-09.md** ✅
   - Correct format: `PRD_[Dept]_[Topic]_[Name]_v[N]_YYYY-MM-DD.md`

2. **Instructions_Cassidy_CS_Client-Services_Assistant_v1_2025-12-09.md** ✅
   - Correct format: `Instructions_Cassidy_[Dept]_[Topic]_[Name]_v[N]_YYYY-MM-DD.md`

3. **KNW_CS_Communication-Style-Guide_2025-12-09.md** ✅
   - Correct format: `KNW_[Dept]_[Topic]_[Name]_YYYY-MM-DD.md`

4. **KNW_CS_Issue-Classification-Guide_2025-12-09.md** ✅
   - Correct format: `KNW_[Dept]_[Topic]_[Name]_YYYY-MM-DD.md`

5. **KNW_CS_Escalation-Writing-Rules_2025-12-09.md** ✅
   - Correct format: `KNW_[Dept]_[Topic]_[Name]_YYYY-MM-DD.md`

---

### Incorrect Names (Need Correction) ❌

6. **WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md** ❌
   - **Issue:** Missing department prefix `_CS_` after WORKFLOW
   - **Should be:** `WORKFLOW_CS_Auto-Acknowledge-and-Route_2025-12-09.md`
   - **Why:** Workflow files follow format: `WORKFLOW_[Dept]_[Name]_YYYY-MM-DD.md`

7. **WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md** ❌
   - **Issue:** Missing department prefix `_CS_` after WORKFLOW (using hyphen instead)
   - **Should be:** `WORKFLOW_CS_Draft-Resolution-Email_2025-12-09.md`
   - **Why:** Workflow files follow format: `WORKFLOW_[Dept]_[Name]_YYYY-MM-DD.md`

8. **ANALYSIS_KAB_Notion-Integration-Instructions_2025-12-09.md** ❌
   - **Issue 1:** Wrong department prefix (KAB is old name, should be System)
   - **Issue 2:** This is a System/Master Copilot file, NOT a CS file
   - **Issue 3:** Should NOT be in CS folder at all
   - **Should be:** This file belongs in `System/Assets/Meta-Agents/` or `System/Strategy/Working-Files/`
   - **Correct name:** `ANALYSIS_System_Notion-Integration-Instructions_2025-12-09.md` OR `ANALYSIS_Master-Copilot_Notion-Integration-Instructions_2025-12-09.md`

9. **Other Master Copilot files visible in screenshot** ❌
   - These appear to be Master Copilot template files
   - Should NOT be in CS folder
   - Should be in appropriate System locations

---

## Corrected File Names

### Files that need renaming:

| Current Name | Correct Name | Reason |
|-------------|--------------|--------|
| `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md` | `WORKFLOW_CS_Auto-Acknowledge-and-Route_2025-12-09.md` | Dept prefix uses underscore, not hyphen |
| `WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md` | `WORKFLOW_CS_Draft-Resolution-Email_2025-12-09.md` | Dept prefix uses underscore, not hyphen |

### Files that need to be moved (not CS files):

- `ANALYSIS_KAB_Notion-Integration-Instructions_2025-12-09.md` → Move to System folder (rename to use System or Master-Copilot prefix)
- Any other Master Copilot/System files → Move to appropriate System locations

---

## What Should Be in "Cassidy Files Imports [move to correct folder]"

**Answer:** NOTHING.

This folder is a temporary staging area. Files should be uploaded directly to their correct Notion locations via sync, not manually via Cassidy's file upload feature.

**Correct Workflow:**
1. Files created in Cursor (correct locations)
2. Sync script pushes files to Notion (preserving folder structure)
3. Files appear in correct Notion locations automatically
4. No manual "Cassidy Files Imports" step needed

**Current Problem:**
- Master KAB uploaded files to Notion manually
- Files ended up in temporary "Cassidy Files Imports" page
- Naming conventions not enforced
- Files need to be moved to correct Notion locations

---

## Correct Notion Locations

### CS Assistant Files

**Knowledge Files** → Should be in Notion "Knowledge Base" section:
- `KNW_CS_Communication-Style-Guide_2025-12-09.md`
- `KNW_CS_Issue-Classification-Guide_2025-12-09.md`
- `KNW_CS_Escalation-Writing-Rules_2025-12-09.md`

**Assistant Files** → Should be in Notion "Assistants" section → "CS Client Services Assistant" folder:
- `Instructions_Cassidy_CS_Client-Services_Assistant_v1_2025-12-09.md`
- `PRD_CS_Client-Services_Assistant_v1_2025-12-09.md`

**Workflow Files** → Should be in Notion "Assistants" section → "CS Client Services Assistant" → "Working Files":
- `WORKFLOW_CS_Auto-Acknowledge-and-Route_2025-12-09.md` (after renaming)
- `WORKFLOW_CS_Draft-Resolution-Email_2025-12-09.md` (after renaming)

### System/Master Copilot Files

**Should NOT be in CS folder at all** → Move to Notion "System" section:
- `ANALYSIS_KAB_Notion-Integration-Instructions_2025-12-09.md` (rename to System or Master-Copilot prefix)
- Any Master Copilot template files
- Any other System files

---

## Action Items

### Immediate:

1. **Rename files in Cursor** (if they exist with wrong names):
   - `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md` → `WORKFLOW_CS_Auto-Acknowledge-and-Route_2025-12-09.md`
   - `WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md` → `WORKFLOW_CS_Draft-Resolution-Email_2025-12-09.md`

2. **Move misplaced System files** in Cursor:
   - Move `ANALYSIS_KAB_Notion-Integration-Instructions_2025-12-09.md` to appropriate System location

3. **Run Notion sync** to update Notion with correct file names and locations

4. **Delete "Cassidy Files Imports" page in Notion** after sync completes (files will be in correct locations)

### Going Forward:

- **Never use Cassidy's manual file upload** for systematic file creation
- **Always use sync script** to push Cursor files to Notion
- **Enforce naming conventions in Cursor** before syncing to Notion
- **Master KAB should generate files in Cursor**, not upload to Notion directly

---

## Root Cause

**Problem:** Master Copilot (in Cassidy) has a "Notion Integration" feature that uploads files directly to Notion. This bypasses:
- Cursor's file naming enforcement
- Cursor's folder structure rules
- Sync script's systematic organization

**Solution:** 
- Disable or don't use Master Copilot's direct Notion upload
- Generate files in Cursor first
- Use sync script to push to Notion
- This ensures naming conventions and folder structure are correct

---

**Last Updated:** 2025-12-18

