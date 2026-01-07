---
Type: PLAN
Purpose: Implementation plan for System folder consolidation and simplification
Date: 2025-12-19
Status: For Approval - Follow-On After Standard Folder Changes
---

**System Folder Consolidation - Implementation Plan**

# ❯ PLAN: System Folder Consolidation and Simplification

**Prepared for:** System Architecture Update  
**Date:** December 19, 2025  
**Purpose:** Consolidate all System folders to root System/ and simplify structure

---

## Final System Folder Structure

**Target Structure:**
```
System/                    (at workspace root)
├── Infrastructure/       (from harperOS/System/Infrastructure/)
├── Playbooks/            (consolidate from all sources)
├── References/           (consolidate from all sources, includes Standards)
├── Templates/            (consolidate from all sources)
└── Archive/              (consolidate duplicates, Meta-Agents)
    └── Duplicates/       (duplicate files)
```

**Key Changes:**
1. **Flatten `1_Governance/` wrapper** - Remove wrapper, move contents:
   - `1_Governance/Standards/` → `System/References/` (Standards become References)
   - `1_Governance/Playbooks/` → `System/Playbooks/`
   - `1_Governance/References/` → `System/References/` (merge)
   - `1_Governance/Strategy/` → `harperOS/3_Strategy/` (move to harperOS, not System)

2. **Flatten `2_Assets/` wrapper** - Remove wrapper, move contents:
   - `2_Assets/Templates/` → `System/Templates/`
   - `Assets/Meta-Agents/` → `System/Archive/` (Meta-Agents to Archive)

3. **Consolidate duplicates** - Move duplicate files to `System/Archive/Duplicates/`

4. **Move Infrastructure/** - From `harperOS/System/Infrastructure/` → `System/Infrastructure/`

---

## Current State Analysis

### Root System/ (135 .md files)
**Current Structure:**
```
System/
├── 1_Governance/         (44 items)
│   ├── Playbooks/
│   ├── References/
│   ├── Standards/
│   └── Strategy/
├── 2_Assets/             (2 items)
│   └── Templates/
├── Assets/                (6 items)
│   └── Meta-Agents/
├── Playbooks/            (23 items)  ← DUPLICATE of 1_Governance/Playbooks/
├── References/           (12 items)  ← DUPLICATE of 1_Governance/References/
├── Standards/            (18 items)  ← DUPLICATE of 1_Governance/Standards/
└── Strategy/             (42 items)  ← DUPLICATE of 1_Governance/Strategy/
```

**Actions Required:**
- Merge `1_Governance/Playbooks/` + `Playbooks/` → `System/Playbooks/` (keep newer)
- Merge `1_Governance/References/` + `References/` → `System/References/` (keep newer)
- Move `1_Governance/Standards/` → `System/References/` (Standards become References)
- Move `1_Governance/Strategy/` → `harperOS/3_Strategy/` (move to harperOS, not System)
- Move `2_Assets/Templates/` → `System/Templates/`
- Move `Assets/Meta-Agents/` → `System/Archive/`
- Archive `1_Governance/` folder (after moving contents)
- Archive `2_Assets/` folder (after moving Templates/)
- Archive `Assets/` folder (after moving Meta-Agents/)

### harperOS/System/ (84 .md, 53 .py, 23 .sh, 20 .json)
**Current Structure:**
```
harperOS/System/
├── 1_Governance/         (2 items)
│   └── Playbooks/
└── Infrastructure/       (249 items)
    ├── Cursor-Notion-Sync/
    └── Google-Workspace-Integration/
```

**Actions Required:**
- Move `harperOS/System/Infrastructure/` → `System/Infrastructure/`
- Move `harperOS/System/1_Governance/Playbooks/` → Merge with `System/Playbooks/`
- Archive `harperOS/System/` folder (after moving)

### XBTO AI/System/ (143 .md, 1 .py, 3 .sh)
**Current Structure:**
```
XBTO AI/System/
├── Assets/               (16 items)
├── Playbooks/            (23 items)
├── References/          (13 items)
├── Standards/           (20 items)
├── Strategy/             (64 items)
├── Templates/            (31 items)
└── Working-Files/        (1 item)
```

**Actions Required:**
- Move `XBTO AI/System/Playbooks/` → Merge with `System/Playbooks/`
- Move `XBTO AI/System/References/` → Merge with `System/References/`
- Move `XBTO AI/System/Standards/` → Merge with `System/References/` (Standards become References)
- Move `XBTO AI/System/Strategy/` → `harperOS/3_Strategy/` (move to harperOS, not System)
- Move `XBTO AI/System/Templates/` → Merge with `System/Templates/`
- Move `XBTO AI/System/Assets/` → Review (may be duplicates or unique)
- Move `XBTO AI/System/Working-Files/` → `System/Working-Files/` (if workspace-wide) or keep in XBTO AI
- Archive `XBTO AI/System/` folder (after moving)

---

## Implementation Steps (Following Preserve-First Protocol)

### Step 1: Content Review (MANDATORY - BLOCKING)

**Before moving ANY files, review all content:**

1. **Root System/ content:**
   - Compare `1_Governance/Playbooks/` vs `Playbooks/` (identify duplicates, keep newer)
   - Compare `1_Governance/References/` vs `References/` (identify duplicates, keep newer)
   - Compare `1_Governance/Standards/` vs `Standards/` (identify duplicates, keep newer)
   - Compare `1_Governance/Strategy/` vs `Strategy/` (identify duplicates, keep newer)
   - List all files in `Assets/Meta-Agents/` (move to Archive)
   - List all files in `2_Assets/Templates/` (move to Templates/)

2. **harperOS/System/ content:**
   - List all files in `Infrastructure/` (move to System/Infrastructure/)
   - Compare `1_Governance/Playbooks/` with root `System/Playbooks/` (identify duplicates)

3. **XBTO AI/System/ content:**
   - Compare all folders with root System/ (identify duplicates, unique content)
   - Determine if Strategy files are workspace-wide or XBTO-specific

**Output:** Content inventory with consolidation decisions (duplicates identified, unique content documented)

---

### Step 2: Create Target Structure (MANDATORY)

**Create target folders if they don't exist:**
- `System/Infrastructure/` (if doesn't exist)
- `System/Playbooks/` (if doesn't exist)
- `System/References/` (if doesn't exist)
- `System/Templates/` (if doesn't exist)
- `System/Archive/` (if doesn't exist)
- `System/Archive/Duplicates/` (if doesn't exist)

---

### Step 3: Move Infrastructure/ (MANDATORY - BLOCKING)

**Move from harperOS/System/Infrastructure/ → System/Infrastructure/**

1. **Move entire folder:**
   ```bash
   mv harperOS/System/Infrastructure System/Infrastructure
   ```

2. **Verify:**
   - All files moved (count files before/after)
   - No files lost
   - Structure preserved

---

### Step 4: Consolidate Playbooks/ (MANDATORY - BLOCKING)

**Merge all Playbooks/ sources → System/Playbooks/**

1. **Sources to merge:**
   - `System/1_Governance/Playbooks/`
   - `System/Playbooks/` (root)
   - `harperOS/System/1_Governance/Playbooks/`
   - `XBTO AI/System/Playbooks/`

2. **Process:**
   - Compare files by filename (identify duplicates)
   - Keep newer version (compare timestamps)
   - Move older duplicates to `System/Archive/Duplicates/`
   - Move unique files to `System/Playbooks/`
   - Move newer files to `System/Playbooks/`

3. **Verify:**
   - All unique files in `System/Playbooks/`
   - Duplicates in `System/Archive/Duplicates/`
   - No files lost

---

### Step 5: Consolidate References/ (MANDATORY - BLOCKING)

**Merge all References/ and Standards/ → System/References/**

1. **Sources to merge:**
   - `System/1_Governance/References/`
   - `System/References/` (root)
   - `System/1_Governance/Standards/` (Standards become References)
   - `System/Standards/` (root - Standards become References)
   - `XBTO AI/System/References/`
   - `XBTO AI/System/Standards/` (Standards become References)

2. **Process:**
   - Compare files by filename (identify duplicates)
   - Keep newer version (compare timestamps)
   - Move older duplicates to `System/Archive/Duplicates/`
   - Move unique files to `System/References/`
   - Move newer files to `System/References/`

3. **Verify:**
   - All unique files in `System/References/`
   - Duplicates in `System/Archive/Duplicates/`
   - No files lost

---

### Step 6: Consolidate Templates/ (MANDATORY - BLOCKING)

**Merge all Templates/ sources → System/Templates/**

1. **Sources to merge:**
   - `System/2_Assets/Templates/`
   - `XBTO AI/System/Templates/`

2. **Process:**
   - Compare files by filename (identify duplicates)
   - Keep newer version (compare timestamps)
   - Move older duplicates to `System/Archive/Duplicates/`
   - Move unique files to `System/Templates/`
   - Move newer files to `System/Templates/`

3. **Verify:**
   - All unique files in `System/Templates/`
   - Duplicates in `System/Archive/Duplicates/`
   - No files lost

---

### Step 7: Move Strategy/ to harperOS (MANDATORY - BLOCKING)

**Move all Strategy/ files → harperOS/3_Strategy/**

1. **Sources to move:**
   - `System/1_Governance/Strategy/`
   - `System/Strategy/` (root)
   - `XBTO AI/System/Strategy/`

2. **Process:**
   - Compare files by filename (identify duplicates)
   - Keep newer version (compare timestamps)
   - Move older duplicates to `System/Archive/Duplicates/`
   - Move unique files to `harperOS/3_Strategy/`
   - Move newer files to `harperOS/3_Strategy/`

3. **Verify:**
   - All unique files in `harperOS/3_Strategy/`
   - Duplicates in `System/Archive/Duplicates/`
   - No files lost

---

### Step 8: Move Meta-Agents to Archive (MANDATORY - BLOCKING)

**Move Assets/Meta-Agents/ → System/Archive/**

1. **Source:**
   - `System/Assets/Meta-Agents/`

2. **Process:**
   - Move all files from `System/Assets/Meta-Agents/` → `System/Archive/`
   - Preserve file structure if needed

3. **Verify:**
   - All files moved to `System/Archive/`
   - No files lost

---

### Step 9: Archive Old Folders (MANDATORY - BLOCKING)

**After all content moved, archive old folders:**

1. **Folders to archive:**
   - `System/1_Governance/` (after contents moved)
   - `System/2_Assets/` (after Templates/ moved)
   - `System/Assets/` (after Meta-Agents/ moved)
   - `System/Playbooks/` (if duplicate, after merge)
   - `System/References/` (if duplicate, after merge)
   - `System/Standards/` (if duplicate, after merge)
   - `System/Strategy/` (if duplicate, after move to harperOS)
   - `harperOS/System/` (after Infrastructure/ moved)
   - `XBTO AI/System/` (after all contents moved)

2. **Process:**
   - Rename with `ARCHIVE_` prefix
   - Add date suffix: `ARCHIVE_[Folder-Name]_2025-12-19`
   - Move to `System/Archive/` (if small) or workspace root `ARCHIVE/` (if large)

3. **Verify:**
   - All old folders archived
   - No active folders with old structure

---

### Step 10: Update All References (MANDATORY - BLOCKING)

**Following PROMPT_folder-structure-changes.mdc protocol:**

1. **Config Files (7 files):**
   - Update `sync_scope` paths: `harperOS/System/...` → `System/...`
   - Update `XBTO AI/System/...` → Remove (System at root now)

2. **Python Scripts (6 files):**
   - Update `BASE_PATH` calculation (one less `parent` call - System at root)
   - Update hardcoded `harperOS/System/` paths → `System/`

3. **Cursor Rules (15 files):**
   - Update System location: `harperOS/System/` → `System/`
   - Update structure documentation (remove `1_Governance/`, `2_Assets/` wrappers)
   - Update folder structure (Infrastructure, Playbooks, References, Templates, Archive)

4. **Manifest File:**
   - Migrate all `harperOS/System/...` paths → `System/...`
   - Migrate all `XBTO AI/System/...` paths → `System/...`

5. **Documentation (21 files):**
   - Update all System path references
   - Update structure documentation

---

### Step 11: Post-Implementation Validation (MANDATORY - BLOCKING)

**After all changes:**

1. **Run Sync Dry-Run:**
   ```bash
   python3 cursor_to_notion_sync.py --config ../config/harper_notion_config.json --dry-run
   python3 cursor_to_notion_sync.py --config ../config/xbto_notion_config.json --dry-run
   ```
   - Verify no errors
   - Verify new System structure detected
   - Verify no duplicate folders

2. **Test Python Scripts:**
   - Run `validate_config.py`
   - Test sync operations
   - Verify BASE_PATH correct

3. **Verify Manifest:**
   - Check manifest has new paths
   - Verify no old paths remain
   - Verify no duplicates

4. **Verify Structure:**
   - `System/Infrastructure/` exists
   - `System/Playbooks/` exists
   - `System/References/` exists
   - `System/Templates/` exists
   - `System/Archive/` exists
   - `System/Archive/Duplicates/` exists
   - No `1_Governance/` or `2_Assets/` folders remain

---

## Risk Assessment

### HIGH RISK

**1. File Loss During Moves**
- **Risk:** Files lost during move operations
- **Mitigation:** Count files before/after each move, verify no loss
- **Status:** ⚠️ Must verify after each step

**2. Duplicate Files Merged Incorrectly**
- **Risk:** Wrong version kept during merge
- **Mitigation:** Compare timestamps, keep newer, archive older
- **Status:** ⚠️ Requires careful comparison

**3. BASE_PATH Breaks**
- **Risk:** Python scripts fail if BASE_PATH not updated
- **Mitigation:** Update BASE_PATH BEFORE moving Infrastructure/
- **Status:** ⚠️ Must update scripts first

### MEDIUM RISK

**4. Manifest Path Mismatches**
- **Risk:** Manifest has old paths, causes re-syncs
- **Mitigation:** Migrate manifest paths after consolidation
- **Status:** ⚠️ Requires migration script

**5. Config Sync Scope Errors**
- **Risk:** Config files have old paths, sync fails
- **Mitigation:** Update all config files BEFORE consolidation
- **Status:** ⚠️ Must update configs first

---

## Validation Checklist

**Before Starting:**
- [ ] Content review complete (duplicates identified, unique content documented)
- [ ] Target structure created (all folders exist)
- [ ] BASE_PATH updated in all 6 Python scripts
- [ ] All 7 config files updated (sync_scope paths)

**During Implementation:**
- [ ] Infrastructure/ moved (verify file count)
- [ ] Playbooks/ consolidated (duplicates to Archive/Duplicates/)
- [ ] References/ consolidated (Standards merged, duplicates to Archive/Duplicates/)
- [ ] Templates/ consolidated (duplicates to Archive/Duplicates/)
- [ ] Strategy/ moved to harperOS (duplicates to Archive/Duplicates/)
- [ ] Meta-Agents moved to Archive
- [ ] Old folders archived

**After Implementation:**
- [ ] Sync dry-run passes (new structure detected)
- [ ] Python scripts work (BASE_PATH correct)
- [ ] Manifest paths migrated (no old paths)
- [ ] Structure is correct (no 1_Governance/, 2_Assets/ remain)
- [ ] No files lost (verify file counts)

---

## Next Steps

1. **Complete standard folder structure changes first** (Phase 1)
2. **Validate standard folder changes** (sync dry-run, test scripts)
3. **Then proceed with System consolidation** (Phase 2 - this plan)
4. **Follow preserve-first protocol** (content review, careful moves)
5. **Never delete files** (only move/archive)

---

*harperOS.*

