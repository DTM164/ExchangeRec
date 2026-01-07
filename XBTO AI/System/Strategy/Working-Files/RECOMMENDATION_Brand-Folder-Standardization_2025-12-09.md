---
Type: RECOMMENDATION
Purpose: Standardize brand folder naming convention across all brands
Date: 2025-12-09
Status: For Review
---

# Brand Folder Standardization Recommendation

## Standard Structure (MANDATORY)

**All brand folders (except System) must have exactly 4 folders:**

1. `0_Downloads/` - Temporary downloads, imports, raw files
2. `1_Knowledge-Base/` - Knowledge files (KNW_*.md, REF_*.md)
3. `2_Assistants-and-Agents/` - Assistant Instructions, PRDs, Working-Files
4. `3_Strategy/` - Strategy documents, working files

**Rules:**
- ✅ Hyphen in `1_Knowledge-Base` (NOT space: `1_Knowledge Base`)
- ✅ No suffixes on `0_Downloads` (NOT `0_Downloads (XBTO)`)
- ✅ No `4_Logs/` folder (logs go to `System/4_Working-Files/` or brand-specific locations)
- ✅ Applies to: XBTO AI, harper, Sanofi, Uniswap, and any new brands

## Current State Analysis

| Brand | 0_Downloads | 1_Knowledge | 2_Assistants | 3_Strategy | 4_Logs | Status |
|-------|-------------|-------------|--------------|------------|--------|--------|
| **XBTO AI** | ⚠️ Has suffix `(XBTO)` | ✅ `1_Knowledge-Base` | ✅ Correct | ✅ Correct | ✅ None | Needs fix |
| **harper** | ❌ Missing | ❌ `1_Knowledge Base` (space) | ✅ Correct | ✅ Correct | ❌ Exists | Needs fix |
| **Sanofi** | ⚠️ Has suffix `(Sanofi)` | ❌ `1_Knowledge` (missing `-Base`) | ✅ Correct | ✅ Correct | ❌ Exists | Needs fix |
| **Uniswap** | ✅ Correct | ❌ `1_Knowledge Base` (space) | ✅ Correct | ✅ Correct | ❌ Exists | Needs fix |

## Systematic Approach

### Phase 1: Update Cursor Rules (MANDATORY FIRST)

**File:** `.cursor/rules/file-management.mdc`

**Changes:**
1. Update "Brand Structure" section to include `0_Downloads/`
2. Enforce `1_Knowledge-Base` (hyphen) naming
3. Add validation checklist for brand folder structure
4. Document migration steps for existing brands

**Why First:** Rules must be updated before fixing folders to prevent future violations.

### Phase 2: Fix Folder Structure (Systematic)

**Order of Operations:**
1. **harper** - Rename `1_Knowledge Base` → `1_Knowledge-Base`, create `0_Downloads/`, remove `4_Logs/`
2. **Uniswap** - Rename `1_Knowledge Base` → `1_Knowledge-Base`, remove `4_Logs/`
3. **Sanofi** - Rename `1_Knowledge` → `1_Knowledge-Base`, rename `0_Downloads (Sanofi)` → `0_Downloads`, remove `4_Logs/`
4. **XBTO AI** - Rename `0_Downloads (XBTO)` → `0_Downloads`

**Safety Checks:**
- Verify file counts before/after each rename
- Check for duplicate files (move unique files, keep newer versions)
- Update config files that reference old folder names
- Update sync manifest paths (will auto-update on next sync)

### Phase 3: Update Config Files

**Files to Update:**
- `System/Infrastructure/Cursor-Notion-Sync/config/xbto_notion_config.json` - Already uses `1_Knowledge-Base` ✅
- `System/Infrastructure/Cursor-Notion-Sync/config/harper_notion_config.json` - Check for folder references
- `System/Infrastructure/Cursor-Notion-Sync/src/cursor_to_notion_sync.py` - Already updated ✅

**Validation:**
- All configs reference `1_Knowledge-Base` (hyphen)
- All sync scopes use correct folder names
- No references to `1_Knowledge Base` (space) or `1_Knowledge` (no Base)

### Phase 4: Update Cursor Rules References

**Files to Update:**
- `.cursor/rules/file-management.mdc` - Brand structure section
- `.cursor/rules/assistant-development.mdc` - Knowledge base paths
- `.cursor/rules/knowledge-files.mdc` - Example paths
- `.cursor/rules/notion-sync.mdc` - Sync scope references
- `.cursor/rules/assistant-brand-copywriter.mdc` - Example paths
- `.cursor/rules/assistant-personal-brand-copywriter.mdc` - Example paths

**Search Pattern:** Find all instances of:
- `1_Knowledge Base` (space) → `1_Knowledge-Base` (hyphen)
- `1_Knowledge` (no Base) → `1_Knowledge-Base`
- Missing `0_Downloads/` references

## Implementation Checklist

**Before Starting:**
- [ ] Backup current folder structure (git commit)
- [ ] Review recommendation with user
- [ ] Get approval to proceed

**Phase 1: Update Rules**
- [ ] Update `file-management.mdc` Brand Structure section
- [ ] Add validation checklist for brand folders
- [ ] Update all rule files with correct folder names

**Phase 2: Fix Folders**
- [ ] harper: Rename `1_Knowledge Base` → `1_Knowledge-Base`
- [ ] harper: Create `0_Downloads/`
- [ ] harper: Remove `4_Logs/` (move any important files first)
- [ ] Uniswap: Rename `1_Knowledge Base` → `1_Knowledge-Base`
- [ ] Uniswap: Remove `4_Logs/`
- [ ] Sanofi: Rename `1_Knowledge` → `1_Knowledge-Base`
- [ ] Sanofi: Rename `0_Downloads (Sanofi)` → `0_Downloads`
- [ ] Sanofi: Remove `4_Logs/`
- [ ] XBTO AI: Rename `0_Downloads (XBTO)` → `0_Downloads`

**Phase 3: Update Configs**
- [ ] Verify `xbto_notion_config.json` uses `1_Knowledge-Base`
- [ ] Check `harper_notion_config.json` for folder references
- [ ] Update any hardcoded paths in sync script

**Phase 4: Final Validation**
- [ ] All brands have 4 folders: `0_Downloads/`, `1_Knowledge-Base/`, `2_Assistants-and-Agents/`, `3_Strategy/`
- [ ] No `4_Logs/` folders remain
- [ ] All folder names use hyphens (not spaces)
- [ ] All config files reference correct folder names
- [ ] All Cursor rules reference correct folder names
- [ ] Git commit with descriptive message

## Expected Impact

**Benefits:**
- ✅ Predictable structure across all brands
- ✅ Consistent naming (no spaces, no suffixes)
- ✅ Easier automation and scripting
- ✅ Clearer Notion sync mapping
- ✅ Prevents future naming violations

**Risks:**
- ⚠️ Sync manifest will need to update (auto-updates on next sync)
- ⚠️ Any hardcoded paths in scripts/docs need updating
- ⚠️ Notion pages may need manual cleanup if old folder names exist

**Mitigation:**
- Test sync after each brand fix
- Verify file counts before/after
- Keep git history for rollback if needed

