# Recommendation: File Management Simplification

**Date:** November 29, 2025  
**Status:** For Review  
**Purpose:** Simplify file management by consolidating working file locations

---

## Quick Reference: Changes Summary

| Current | Proposed | Action |
|---------|----------|--------|
| `[Brand]/4_Logs/` | ❌ Remove | No longer in use |
| `System/4_Drafts/` | `System/4_Working-Files/` | Rename folder |
| `[Copilot]/Working-Files/` | `[Copilot]/Working-Files/` | ✅ No change |

**New Decision Rule:**
- **Copilot work** → `[Copilot]/Working-Files/`
- **System work (or anything else)** → `System/4_Working-Files/`

---

## Current State (Confusing)

### Three Different "Working File" Locations
1. **`[Brand]/4_Logs/`** - Migration, validation, fix docs (per brand)
2. **`System/4_Drafts/`** - System-level in-progress work
3. **`[Copilot]/Working-Files/`** - Copilot-specific working documents

### Problems
- Unclear which location to use for system work
- 4_Logs is rarely used (mostly empty)
- Confusion between "Drafts" and "Working-Files"
- Multiple rules referencing different locations

---

## Proposed Simplification

### New Structure (Simple & Clear)

**1. Copilot Working-Files (NO CHANGE)**
- **Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Working-Files/`
- **Purpose:** Documents created FOR a specific copilot (analysis, recommendations, drafts)
- **Rule:** If `Working-Files/` doesn't exist, CREATE it

**2. System Working-Files (RENAMED & CONSOLIDATED)**
- **Location:** `System/4_Working-Files/` (renamed from `System/4_Drafts/`)
- **Purpose:** System-level work, optimization, architecture, ANYTHING ELSE by default
- **Rule:** All system work goes here (not in brand 4_Logs)

**3. 4_Logs (REMOVED)**
- **Status:** No longer in use
- **Action:** Remove from all rules and documentation

---

## Decision Tree (After Changes)

```
Is this document FOR a specific copilot?
│
├─ YES → [Copilot]/Working-Files/
│
└─ NO (System work, optimization, anything else)
   └─ System/4_Working-Files/
```

**Simple Rule:** Copilot work → Copilot's Working-Files. Everything else → System/4_Working-Files.

---

## Files Requiring Updates

### Cursor Rules (.cursor/rules/*.mdc)

#### 1. file-management.mdc
**Changes Needed:**
- Remove `4_Logs/` from Brand Structure (line 27)
- Remove "Brand Logs" section (lines 116-124)
- Change `System/4_Drafts/` → `System/4_Working-Files/` (all references)
- Update Tier 4 section: "Drafts" → "Working-Files"
- Update NEW DOCUMENT WORKFLOW: `4_Drafts` → `4_Working-Files`
- Update System Rules: Remove 4_Logs references, update 4_Drafts → 4_Working-Files
- Update checklist: `System/4_Drafts/` → `System/4_Working-Files/`

**Specific Lines to Change:**
- Line 17: `System/4_Drafts/` → `System/4_Working-Files/`
- Line 27: Remove `4_Logs/` from list
- Lines 116-124: Remove entire "Brand Logs" section
- Line 158: `4_Drafts` → `4_Working-Files`
- Line 160: "Drafts" → "Working-Files"
- Line 165: `System/4_Drafts/` → `System/4_Working-Files/`
- Line 179: `4_Drafts` → `4_Working-Files`
- Line 182: `4_Drafts` → `4_Working-Files`

#### 2. output-optimization.mdc
**Changes Needed:**
- Update globs: `**/4_Drafts/**` → `**/4_Working-Files/**`
- Update scope: "files in `4_Drafts/`" → "files in `4_Working-Files/`"

**Specific Lines to Change:**
- Line 3: `**/4_Drafts/**` → `**/4_Working-Files/**`
- Line 18: `4_Drafts/` → `4_Working-Files/`

#### 3. documentation-discipline.mdc
**Changes Needed:**
- No changes needed (only references copilot Working-Files, not system)

---

### Playbooks (System/1_Governance/Playbooks/*.md)

#### 1. Playbook_File-Management.md
**Changes Needed:**
- Remove all references to `4_Logs/`
- Update "WHERE Working Files Go" section (lines 422-442)
- Change "System/Standards-and-Playbooks/Working-Files/" → "System/4_Working-Files/"
- Remove "Brand Logs & Progress Tracking" section (lines 166-186)
- Update examples to use `System/4_Working-Files/` instead of brand `4_Logs/`

**Specific Sections to Change:**
- **Lines 166-186:** Remove entire "Brand Logs & Progress Tracking" section
  - Remove table with MIGRATION-GUIDE_, MIGRATION-PROGRESS_, VALIDATION_, FIXES-REQUIRED_ prefixes
  - Remove "Why brand-specific Logs" explanation
  - Remove "AI Rule" about brand logs
- **Lines 422-442:** Update "WHERE Working Files Go" section
  - Line 429: Change `System/Standards-and-Playbooks/Working-Files/` → `System/4_Working-Files/`
  - Lines 438-442: Update all examples:
    - `Brief_AI-Native-XBTO-HQ-Architecture.md` → `System/4_Working-Files/` (not Standards-and-Playbooks)
    - `COPY_Spoke-Approach-Analysis.md` → `System/4_Working-Files/`
    - `Strategy-Docs_Rules.md` → `System/4_Working-Files/`
    - `Notion_Copilot-Entries_Content.md` → `System/4_Working-Files/`
    - `Uniswap-vs-PancakeSwap-POC-Plan.md` → `System/4_Working-Files/`

#### 2. Playbook_Documentation-Discipline.md
**Changes Needed:**
- Review for any 4_Logs references (if any)
- Ensure it only references copilot Working-Files (should be fine)

---

## Summary of Changes

### Remove
- ❌ `4_Logs/` folder from Brand Structure
- ❌ All "Brand Logs" sections and rules
- ❌ References to migration/validation docs in brand 4_Logs

### Rename
- ✅ `System/4_Drafts/` → `System/4_Working-Files/`
- ✅ "Tier 4: Drafts" → "Tier 4: Working-Files"

### Keep (No Change)
- ✅ Copilot `Working-Files/` locations and rules
- ✅ Copilot Working-Files creation exception

### Update
- ✅ All references to `System/4_Drafts/` → `System/4_Working-Files/`
- ✅ Decision tree: System work → `System/4_Working-Files/`
- ✅ Examples and documentation

---

## New Simplified Rules

### For Copilot Work
**Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Working-Files/`  
**When:** Documents FOR a specific copilot (analysis, recommendations, drafts, validation)

### For System Work
**Location:** `System/4_Working-Files/`  
**When:** System optimization, architecture, playbooks, standards, ANYTHING ELSE by default

### Decision Rule
**Is this FOR a copilot?** → Copilot's Working-Files  
**Is this system work?** → System/4_Working-Files  
**Everything else?** → System/4_Working-Files (default)

---

## Migration Notes

### Existing Files
- Files currently in `[Brand]/4_Logs/` → Move to `System/4_Working-Files/`
- Files currently in `System/4_Drafts/` → Rename folder to `System/4_Working-Files/`
- Files in copilot `Working-Files/` → No change (stay where they are)

### Folder Rename
- `System/4_Drafts/` → `System/4_Working-Files/` (simple rename)

---

## Benefits

1. **Simpler:** Two locations instead of three
2. **Clearer:** Copilot work vs System work (obvious distinction)
3. **Consistent:** "Working-Files" name used everywhere
4. **Less Confusion:** No more "Drafts" vs "Working-Files" vs "Logs"

---

## Approval Required

**Before implementing:**
1. Review this recommendation
2. Approve the simplification
3. Approve folder rename: `System/4_Drafts/` → `System/4_Working-Files/`
4. Approve removal of `4_Logs/` references

**After approval:**
1. Update all Cursor rules
2. Update all Playbooks
3. Rename `System/4_Drafts/` → `System/4_Working-Files/`
4. Move any files from `[Brand]/4_Logs/` to `System/4_Working-Files/`
5. Remove `4_Logs/` from documentation

---

**Ready for review and approval.**

