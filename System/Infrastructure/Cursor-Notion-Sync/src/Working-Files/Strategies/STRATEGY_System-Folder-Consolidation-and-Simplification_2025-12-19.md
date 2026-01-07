---
Type: STRATEGY
Purpose: Consolidate all System folders to root System/ and simplify structure
Date: 2025-12-19
Status: For Review
---

**System Folder Consolidation and Simplification Strategy**

# ❯ STRATEGY: System Folder Consolidation and Simplification

**Prepared for:** System Architecture Review  
**Date:** December 19, 2025  
**Purpose:** Consolidate all System folders to root `System/` and simplify the folder structure

---

## Executive Summary

**Current State:**
- THREE System folders exist: `System/` (root), `harperOS/System/`, `XBTO AI/System/`
- Root `System/` has duplicate structure (both `1_Governance/` and direct `Playbooks/`, etc.)
- harperOS/System/ has only `Infrastructure/` and `1_Governance/`
- XBTO AI/System/ has Playbooks, Standards, References, Strategy, Templates, Assets

**Goal:**
- ONE System folder at root: `System/`
- Simplified structure (no duplicates, clear hierarchy)
- All content consolidated from harperOS/System/ and XBTO AI/System/

**Approach:**
1. Fix config files (Archive exclusion) ✅ COMPLETE
2. Consolidate all System content to root `System/`
3. Simplify structure (remove duplicates, flatten where appropriate)
4. Update all references (configs, scripts, Cursor rules)

---

## Current State Analysis

### Root System/ (135 .md files)
**Structure:**
```
System/
├── 1_Governance/        (44 items)
│   ├── Playbooks/
│   ├── References/
│   ├── Standards/
│   └── Strategy/
├── 2_Assets/            (2 items)
│   └── Templates/
├── Assets/              (6 items)
│   └── Meta-Agents/
├── Playbooks/           (23 items)  ← DUPLICATE of 1_Governance/Playbooks/
├── References/          (12 items)  ← DUPLICATE of 1_Governance/References/
├── Standards/           (18 items)  ← DUPLICATE of 1_Governance/Standards/
└── Strategy/            (42 items)  ← DUPLICATE of 1_Governance/Strategy/
```

**Issues:**
- ❌ Duplicate structure: Both `1_Governance/Playbooks/` AND `Playbooks/`
- ❌ Confusing: Which is canonical?
- ❌ Mixed patterns: Old (`1_Governance/`) and new (direct folders)

### harperOS/System/ (84 .md, 53 .py, 23 .sh, 20 .json)
**Structure:**
```
harperOS/System/
├── 1_Governance/        (2 items)
│   └── Playbooks/
└── Infrastructure/      (249 items)
    ├── Cursor-Notion-Sync/
    └── Google-Workspace-Integration/
```

**Content:**
- Infrastructure scripts and configs (CRITICAL - must preserve)
- 1 Governance playbook

### XBTO AI/System/ (143 .md, 1 .py, 3 .sh)
**Structure:**
```
XBTO AI/System/
├── Assets/              (16 items)
├── Playbooks/           (23 items)
├── References/          (13 items)
├── Standards/           (20 items)
├── Strategy/            (64 items)
├── Templates/           (31 items)
└── Working-Files/       (1 item)
```

**Content:**
- Client-specific System content
- Should this be consolidated or kept separate?

---

## Proposed Simplified Structure

### Root System/ (Consolidated)

**Simplified Structure:**
```
System/
├── Playbooks/           ← Operational procedures (consolidate from all sources)
├── Standards/           ← Behavioral rules (consolidate from all sources)
├── References/          ← Lookup docs, taxonomies (consolidate from all sources)
├── Strategy/            ← Vision & architecture (consolidate from all sources)
├── Templates/           ← Copy-paste starters (consolidate from all sources)
├── Infrastructure/      ← Technical systems (from harperOS/System/)
│   ├── Cursor-Notion-Sync/
│   └── Google-Workspace-Integration/
└── Working-Files/       ← In-progress work (temporary)
    ├── Scripts/
    └── Script-Outputs/
```

**Key Changes:**
1. **Remove `1_Governance/` wrapper** - Flatten to direct folders (Playbooks/, Standards/, etc.)
2. **Remove `2_Assets/` wrapper** - Move Templates/ to root level
3. **Consolidate duplicates** - Merge `1_Governance/Playbooks/` + `Playbooks/` → `Playbooks/`
4. **Keep Infrastructure/** - Preserve from harperOS/System/ (critical scripts)
5. **Add Working-Files/** - For system-level working documents

**Rationale:**
- **SIMPLE:** No nested wrappers (`1_Governance/`, `2_Assets/`)
- **PREDICTABLE:** Direct folder names (Playbooks/, Standards/, etc.)
- **SYSTEMATIC:** Clear hierarchy, no duplicates

---

## Consolidation Plan

### Phase 1: Content Review (MANDATORY - Following Archiving Protocol)

**Before moving anything, review all content:**

1. **Root System/ content:**
   - Identify duplicates (`1_Governance/Playbooks/` vs `Playbooks/`)
   - Compare timestamps (keep newer versions)
   - Identify unique content in each location

2. **harperOS/System/ content:**
   - Infrastructure/ is CRITICAL (must preserve)
   - 1_Governance/Playbooks/ - check if duplicate of root Playbooks/

3. **XBTO AI/System/ content:**
   - Determine if client-specific (keep separate) or workspace-wide (consolidate)
   - If workspace-wide, consolidate to root System/
   - If client-specific, keep in XBTO AI/System/ or move to XBTO AI/3_Strategy/

**Output:** Content inventory with consolidation decisions

---

### Phase 2: Consolidation (Following Preserve-First Protocol)

**Step 1: Consolidate Root System/ (Remove Duplicates)**
- Merge `1_Governance/Playbooks/` + `Playbooks/` → `Playbooks/` (keep newer)
- Merge `1_Governance/Standards/` + `Standards/` → `Standards/` (keep newer)
- Merge `1_Governance/References/` + `References/` → `References/` (keep newer)
- Merge `1_Governance/Strategy/` + `Strategy/` → `Strategy/` (keep newer)
- Move `2_Assets/Templates/` → `Templates/` (remove wrapper)
- Move `Assets/Meta-Agents/` → `Meta-Agents/` (or keep in Assets/ if needed)
- Archive `1_Governance/` folder (after consolidation)
- Archive `2_Assets/` folder (after moving Templates/)

**Step 2: Move harperOS/System/ to Root System/**
- Move `harperOS/System/Infrastructure/` → `System/Infrastructure/`
- Move `harperOS/System/1_Governance/Playbooks/` → Merge with `System/Playbooks/`
- Archive `harperOS/System/` folder (after moving)

**Step 3: Handle XBTO AI/System/**
- **Decision needed:** Is XBTO AI/System/ client-specific or workspace-wide?
- **If workspace-wide:** Consolidate to root System/ (merge duplicates)
- **If client-specific:** Keep in XBTO AI/System/ or move to XBTO AI/3_Strategy/

**Step 4: Create Working-Files/**
- Create `System/Working-Files/` if doesn't exist
- Move any temporary files from all System locations

---

### Phase 3: Update All References

**Following PROMPT_folder-structure-changes.mdc protocol:**

1. **Config Files (7 files):**
   - Update `sync_scope` paths: `harperOS/System/...` → `System/...`
   - Update `XBTO AI/System/...` → `System/...` (if consolidating)

2. **Python Scripts (6 files):**
   - Update `BASE_PATH` calculation (one less `parent` call - System at root)
   - Update hardcoded `harperOS/System/` paths → `System/`

3. **Cursor Rules (15 files):**
   - Update System location: `harperOS/System/` → `System/`
   - Update structure documentation (remove `1_Governance/` wrapper)

4. **Manifest File:**
   - Migrate all `harperOS/System/...` paths → `System/...`
   - Migrate all `XBTO AI/System/...` paths → `System/...` (if consolidating)

5. **Documentation (21 files):**
   - Update all System path references

---

## Decision Points

### Decision 1: XBTO AI/System/ - Consolidate or Keep Separate?

**Option A: Consolidate (Workspace-Wide)**
- **Rationale:** System is workspace infrastructure, not client-specific
- **Action:** Move all XBTO AI/System/ content to root System/ (merge duplicates)
- **Result:** ONE System folder, all workspace infrastructure

**Option B: Keep Separate (Client-Specific)**
- **Rationale:** XBTO AI/System/ contains client-specific content
- **Action:** Keep XBTO AI/System/ or move to XBTO AI/3_Strategy/
- **Result:** Root System/ for workspace-wide, XBTO AI/System/ for client-specific

**Recommendation:** **Option A** - System is workspace infrastructure. If content is client-specific, it belongs in `XBTO AI/3_Strategy/`, not `XBTO AI/System/`.

---

### Decision 2: Structure Simplification - Remove Wrappers?

**Option A: Flatten (Remove 1_Governance/, 2_Assets/)**
- **Structure:** `System/Playbooks/`, `System/Standards/`, etc. (direct)
- **Rationale:** SIMPLE, PREDICTABLE, no nested wrappers
- **Result:** Cleaner structure, easier navigation

**Option B: Keep Wrappers (1_Governance/, 2_Assets/)**
- **Structure:** `System/1_Governance/Playbooks/`, `System/2_Assets/Templates/`
- **Rationale:** Groups related content, tiered structure
- **Result:** More organized but more nested

**Recommendation:** **Option A** - Flatten structure. Wrappers add complexity without clear benefit. Direct folder names are SIMPLE and PREDICTABLE.

---

## Implementation Checklist

**Before Starting:**
- [ ] Content review complete (identify duplicates, unique content)
- [ ] Decision on XBTO AI/System/ (consolidate or keep separate)
- [ ] Decision on structure simplification (flatten or keep wrappers)
- [ ] Backup all System folders

**Phase 1: Content Review**
- [ ] Inventory root System/ content (duplicates identified)
- [ ] Inventory harperOS/System/ content
- [ ] Inventory XBTO AI/System/ content
- [ ] Consolidation decisions documented

**Phase 2: Consolidation**
- [ ] Merge duplicates in root System/ (remove 1_Governance/ wrapper)
- [ ] Move harperOS/System/Infrastructure/ to root System/
- [ ] Handle XBTO AI/System/ (consolidate or keep separate)
- [ ] Create System/Working-Files/ if needed
- [ ] Archive old System folders

**Phase 3: Update References**
- [ ] Update all 7 config files (sync_scope paths)
- [ ] Update all 6 Python scripts (BASE_PATH, hardcoded paths)
- [ ] Update all 15 Cursor rules (System location, structure)
- [ ] Update manifest file (migrate paths)
- [ ] Update documentation (21 files)

**Phase 4: Validation**
- [ ] Run sync dry-run (verify no errors)
- [ ] Test Python scripts (verify BASE_PATH correct)
- [ ] Verify no duplicate folders in Notion
- [ ] Verify Archive exclusion works

---

## Risk Assessment

### HIGH RISK

**1. Infrastructure Scripts Break**
- **Risk:** Moving Infrastructure/ breaks BASE_PATH calculations
- **Mitigation:** Update BASE_PATH in all 6 Python scripts BEFORE moving
- **Status:** ⚠️ Must fix BASE_PATH first

**2. Config Sync Scope Breaks**
- **Risk:** Moving System breaks sync_scope paths
- **Mitigation:** Update all 7 config files BEFORE moving
- **Status:** ⚠️ Must update configs first

### MEDIUM RISK

**3. Duplicate Content Merged Incorrectly**
- **Risk:** Wrong version kept during merge
- **Mitigation:** Content review first, compare timestamps, keep newer
- **Status:** ⚠️ Requires careful review

**4. Manifest Path Mismatches**
- **Risk:** Manifest has old paths, causes re-syncs
- **Mitigation:** Migrate manifest paths after consolidation
- **Status:** ⚠️ Requires migration script

---

## Recommendations

### IMMEDIATE (Before Consolidation)

1. **Content Review (MANDATORY):**
   - Inventory all three System folders
   - Identify duplicates and unique content
   - Document consolidation decisions

2. **Update BASE_PATH (CRITICAL):**
   - Update all 6 Python scripts BEFORE moving Infrastructure/
   - Change from 6 levels to 5 levels (System at root)

3. **Update Config Files (CRITICAL):**
   - Update all 7 config files sync_scope paths
   - Change `harperOS/System/...` → `System/...`

### DURING CONSOLIDATION

4. **Follow Preserve-First Protocol:**
   - Review content before moving
   - Merge duplicates carefully (keep newer)
   - Archive old folders (never delete)

5. **Test After Each Phase:**
   - Test Python scripts after BASE_PATH update
   - Test sync after config update
   - Verify no duplicates created

### AFTER CONSOLIDATION

6. **Update All References:**
   - Follow 8-step protocol from PROMPT_folder-structure-changes.mdc
   - Update all 50 files in inventory
   - Migrate manifest paths

7. **Validation:**
   - Run sync dry-run
   - Test all Python scripts
   - Verify structure is correct

---

## Next Steps

1. **Get approval on decisions:**
   - XBTO AI/System/ - consolidate or keep separate?
   - Structure - flatten or keep wrappers?

2. **Content review:**
   - Inventory all System folders
   - Identify duplicates and unique content

3. **Update BASE_PATH and configs:**
   - Fix Python scripts BEFORE moving
   - Fix config files BEFORE moving

4. **Execute consolidation:**
   - Follow preserve-first protocol
   - Merge duplicates carefully
   - Archive old folders

5. **Update all references:**
   - Follow 8-step protocol
   - Update all 50 files

---

*harperOS.*

