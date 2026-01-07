---
Type: ANALYSIS
Purpose: Complete scenario analysis for folder name matching with Option 1 (refined)
Date: 2025-12-12
Status: Complete
---

# ⬥ Complete Scenario Analysis: Folder Name Matching

**Question:** With Option 1 (refined), will hyphen/no-hyphen changes ever create duplicates?

**Answer:** **NO - Normalized matching prevents duplicates in ALL scenarios.**

---

## All Possible Scenarios

### Scenario 1: Initial Sync - No Folder Exists
- **Cursor:** `IP_Individual-Productivity` (hyphens)
- **Notion:** No folder exists
- **Sync:** Creates `IP_Individual-Productivity` (hyphens)
- **Result:** ✅ No duplicate

### Scenario 2: Initial Sync - Notion Folder Exists (Spaces, from old sync)
- **Cursor:** `IP_Individual-Productivity` (hyphens)
- **Notion:** `IP Individual Productivity` (spaces, from historical sync)
- **Sync:** Normalized matching finds it (`ip individual productivity` = `ip individual productivity`)
- **Result:** ✅ No duplicate, reuses existing folder

### Scenario 3: Initial Sync - Notion Folder Exists (Hyphens, manually created)
- **Cursor:** `IP_Individual-Productivity` (hyphens)
- **Notion:** `IP_Individual-Productivity` (hyphens, manually created)
- **Sync:** Exact match finds it
- **Result:** ✅ No duplicate, reuses existing folder

### Scenario 4: Initial Sync - Notion Folder Exists (Spaces, manually created)
- **Cursor:** `IP_Individual-Productivity` (hyphens)
- **Notion:** `IP Individual Productivity` (spaces, manually created)
- **Sync:** Normalized matching finds it
- **Result:** ✅ No duplicate, reuses existing folder

### Scenario 5: Someone Renames Notion Folder (Removes Hyphens)
- **Before:** Notion has `IP_Individual-Productivity` (hyphens)
- **Action:** User renames to `IP Individual Productivity` (spaces)
- **Cursor:** Still `IP_Individual-Productivity` (hyphens)
- **Sync:** Normalized matching finds renamed folder (`ip individual productivity` = `ip individual productivity`)
- **Result:** ✅ No duplicate, reuses renamed folder

### Scenario 6: Someone Renames Notion Folder (Adds Hyphens)
- **Before:** Notion has `IP Individual Productivity` (spaces)
- **Action:** User renames to `IP_Individual-Productivity` (hyphens)
- **Cursor:** `IP_Individual-Productivity` (hyphens)
- **Sync:** Exact match finds it
- **Result:** ✅ No duplicate, reuses renamed folder

### Scenario 7: Someone Renames Cursor Folder (Removes Hyphens)
- **Before:** Cursor has `IP_Individual-Productivity` (hyphens)
- **Action:** User renames local folder to `IP Individual Productivity` (spaces)
- **Notion:** `IP_Individual-Productivity` (hyphens)
- **Sync:** Looks for `IP Individual Productivity` (spaces), normalized matching finds Notion folder `IP_Individual-Productivity` (hyphens)
- **Result:** ✅ No duplicate, reuses existing Notion folder

### Scenario 8: Someone Renames Cursor Folder (Adds Hyphens)
- **Before:** Cursor has `IP Individual Productivity` (spaces) - but this violates Cursor rules!
- **Action:** User renames to `IP_Individual-Productivity` (hyphens) - fixes to match rules
- **Notion:** `IP Individual Productivity` (spaces)
- **Sync:** Looks for `IP_Individual-Productivity` (hyphens), normalized matching finds Notion folder `IP Individual Productivity` (spaces)
- **Result:** ✅ No duplicate, reuses existing Notion folder

### Scenario 9: Both Renamed (Different Directions)
- **Cursor:** Renamed to `IP_Individual-Productivity` (hyphens)
- **Notion:** Renamed to `IP Individual Productivity` (spaces)
- **Sync:** Normalized matching finds it (`ip individual productivity` = `ip individual productivity`)
- **Result:** ✅ No duplicate, reuses existing Notion folder

### Scenario 10: Multiple Renames Over Time
- **Initial:** Both `IP_Individual-Productivity` (hyphens)
- **Rename 1:** Notion → `IP Individual Productivity` (spaces)
- **Rename 2:** Notion → `IP_Individual-Productivity` (hyphens)
- **Rename 3:** Notion → `IP Individual Productivity` (spaces)
- **Cursor:** Still `IP_Individual-Productivity` (hyphens)
- **Sync:** Normalized matching always finds the current Notion folder, regardless of current name
- **Result:** ✅ No duplicate, always reuses existing folder

---

## Critical Analysis

### Why Normalized Matching Prevents Duplicates

**Normalized matching converts both names to the same format for comparison:**
- `IP_Individual-Productivity` → `ip individual productivity`
- `IP Individual Productivity` → `ip individual productivity`
- `IP_Individual_Productivity` → `ip individual productivity`
- All variations normalize to the same string → **Match found!**

### Edge Cases Covered

1. **Historical syncs created folders with spaces** → Normalized matching finds them
2. **Manual Notion folder creation with spaces** → Normalized matching finds them
3. **Manual Notion folder creation with hyphens** → Exact match finds them
4. **Notion folder renamed** → Normalized matching finds renamed folder
5. **Cursor folder renamed** → Normalized matching finds Notion folder
6. **Multiple renames** → Normalized matching always finds current folder

### What About File Duplication?

**Files sync to the folder found/created:**
- If folder found → Files sync to that folder (no duplicate files)
- If folder created → Files sync to new folder (no duplicate files)
- **Result:** No file duplication, files always go to the correct folder

---

## Confirmation

**With Option 1 (refined):**
- ✅ **No folder duplication** - Normalized matching finds existing folders regardless of naming
- ✅ **No file duplication** - Files sync to the found/created folder
- ✅ **Works for all scenarios** - Initial sync, manual creation, renames, multiple renames
- ✅ **Changes reflected** - Folder renames in either direction are handled correctly

**Conclusion:** **Option 1 (refined) prevents duplicates in ALL scenarios, whether changes happen in Cursor or Notion, at folder creation or later.**


