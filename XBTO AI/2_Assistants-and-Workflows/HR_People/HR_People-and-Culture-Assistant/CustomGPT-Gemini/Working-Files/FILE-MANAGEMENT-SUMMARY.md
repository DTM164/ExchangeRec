# ✅ File Management Rules - Applied to HR People & Culture

**Date:** November 17, 2025  
**Issue:** 3 Instructions files in HR folder, setup/launch docs at root instead of copilot folder  
**Fix:** Cleaned up immediately + added comprehensive rules to playbook

---

## What Was Wrong

**Before:**
```
/ (root)
├── SETUP-GUIDE_People-Culture-Copilot-Gemini.md ← WRONG LOCATION
├── LAUNCH-READY_People-Culture-Copilot-v2.md ← WRONG LOCATION
├── FIXED_HR-Instructions-Comparison.md ← WRONG LOCATION
├── ANALYSIS_People-Culture-Copilot-Gemini-Compatibility.md ← WRONG LOCATION
└── XBTO/Copilots/HR-People-and-Culture/
    ├── Instructions_HR_People-and-Culture-Copilot.md
    ├── Instructions_HR_People-and-Culture-Copilot_ORIGINAL.md ← DUPLICATE
    └── Instructions_HR_People-and-Culture-Copilot_STREAMLINED.md ← DUPLICATE
```

**Issues:**
- 3 Instructions files (should be 1)
- Setup/Launch docs at root (should be in copilot folder)
- Analysis docs at root (should be in copilot folder/Working-Files)
- No Working-Files/ folder

---

## What's Fixed

**After:**
```
/XBTO/Copilots/HR-People-and-Culture/
├── Instructions_HR_People-and-Culture-Copilot.md ← ONE active version
├── SETUP-GUIDE_People-Culture-Copilot-Gemini.md ← In copilot folder
├── LAUNCH-READY_People-Culture-Copilot-v2.md ← In copilot folder
└── Working-Files/
    ├── Instructions_HR_People-and-Culture-Copilot_ORIGINAL.md
    ├── Instructions_HR_People-and-Culture-Copilot_STREAMLINED.md
    ├── ANALYSIS_People-Culture-Copilot-Gemini-Compatibility.md
    ├── FIXED_HR-Instructions-Comparison.md
    └── COMPLETE_People-Culture-Copilot-Link-Integration.md
```

**Fixed:**
- ✅ Only 1 Instructions file active
- ✅ Old Instructions in Working-Files/
- ✅ Setup/Launch docs in copilot folder
- ✅ Analysis docs in Working-Files/
- ✅ No orphaned files at root

---

## Rules Added to Playbook

### Section: FILE MANAGEMENT RULES (CRITICAL)

**Location in playbook:** After "Archive Patterns", before "Quality Checklist"

**What's codified:**

1. **Rule 1: One Active Instructions File Only**
   - Move old versions to Working-Files/ immediately
   - Use canonical name (no _v2, _FINAL, etc.)

2. **Rule 2: All Copilot Files Stay IN Copilot Folder**
   - Instructions, Setup, Launch, Analysis docs → IN copilot folder
   - NOTHING copilot-specific at root

3. **Rule 3: What Goes in Working-Files/**
   - Old Instructions versions
   - Analysis/Comparison docs (after launch)
   - Interim docs

4. **SYSTEMATIC APPLICATION (The Critical Part)**
   - **Pre-Flight Checklist:** Run BEFORE creating ANY file
   - **Post-Work Cleanup:** Run BEFORE saying "done"
   - **Built-In Triggers:** Automatic actions for common scenarios

---

## Pre-Flight Checklist (BEFORE Creating Files)

**Run EVERY TIME:**

```
□ What is this file?
  Instructions / Setup / Launch / Analysis / Comparison

□ Where does it belong?
  - Copilot folder: Instructions, Setup, Launch, Analysis
  - NOT root (never)

□ Is there already a version?
  - YES → Move old to Working-Files/ FIRST
  - NO → Proceed

□ Does Working-Files/ exist?
  - NO → mkdir -p Working-Files
  - YES → Proceed
```

---

## Post-Work Cleanup (AFTER Declaring Launch Ready)

**Run BEFORE saying "done":**

```
□ Count Instructions files
  Expected: 1 (not 2, not 3, exactly 1)
  Fix: mv old versions to Working-Files/

□ Check for files at root
  Look for: SETUP-GUIDE_*, LAUNCH-READY_*, ANALYSIS_*, FIXED_*
  Fix: mv to copilot folder or copilot folder/Working-Files/

□ Archive analysis/comparison docs
  Move to Working-Files/ after launch

□ Verify structure
  Run audit command:
  cd /XBTO/Copilots/[Copilot-Name]
  echo "Active: $(ls -1 *.md 2>/dev/null | wc -l) files"
  echo "Archived: $(ls -1 Working-Files/*.md 2>/dev/null | wc -l) files"
```

**Expected:**
- Active: 2-3 files (Instructions + Setup + Launch)
- Archived: 2+ files (old versions + analysis docs)

---

## Built-In Triggers (Automation)

**Trigger 1: Creating new Instructions**
```
IF creating Instructions_[Name].md
AND Instructions_[Name].md already exists
THEN:
  1. mkdir -p Working-Files
  2. mv Instructions_[Name].md Working-Files/Instructions_[Name]_[TAG].md
  3. Create new Instructions_[Name].md
```

**Trigger 2: Creating analysis doc**
```
IF creating ANALYSIS_* OR FIXED_* OR COMPLETE_*
THEN:
  - Create IN copilot folder (not root)
  - Plan to archive after launch
```

**Trigger 3: Declaring launch ready**
```
IF saying "launch ready" or "done"
THEN:
  1. Run Post-Work Cleanup checklist
  2. Verify only 1 Instructions file
  3. Verify no orphaned files at root
```

---

## What This Prevents

### Mistake 1: Multiple Instructions Files
- **Symptom:** 3 Instructions files in copilot folder
- **Prevention:** IMMEDIATELY after creating new version, move old to Working-Files/

### Mistake 2: Files at Root
- **Symptom:** SETUP-GUIDE, LAUNCH-READY at root
- **Prevention:** Create files IN copilot folder from the start

### Mistake 3: No Working-Files
- **Symptom:** Old files mixed with active files
- **Prevention:** Create Working-Files/ as soon as you have a second version

---

## How This Will Be Applied

**Every time I build a copilot:**

1. ✅ Read playbook File Management section FIRST
2. ✅ Run Pre-Flight Checklist BEFORE creating files
3. ✅ Create files IN copilot folder (never at root)
4. ✅ Move old versions to Working-Files/ IMMEDIATELY
5. ✅ Run Post-Work Cleanup BEFORE saying "done"
6. ✅ Verify file structure with audit command

**This ensures you never have to remind me again.**

---

## Updated Playbook Sections

### "Where Files Live" Table (Updated)

| File Type | Location |
|-----------|----------|
| Setup Guides | `/XBTO/Copilots/[Copilot-Name]/` (NOT root) |
| Analysis Docs | `/XBTO/Copilots/[Copilot-Name]/Working-Files/` |
| Launch Docs | `/XBTO/Copilots/[Copilot-Name]/` (NOT root) |
| Old Versions | `/XBTO/Copilots/[Copilot-Name]/Working-Files/` |

### Quality Checklist (Updated)

**New section: Filing System & File Management**
- Only 1 Instructions file
- Old versions in Working-Files/
- Setup/Launch docs in copilot folder (NOT root)
- Analysis docs in Working-Files/
- No orphaned files at root
- File count check: Active 2-3, Archived 2+

---

## Status

✅ **HR People & Culture folder cleaned up**
✅ **File Management rules added to playbook**
✅ **Pre-Flight and Post-Work checklists codified**
✅ **Built-In Triggers defined**
✅ **Quality Checklist updated**

**Next copilot build will follow these rules automatically.**

