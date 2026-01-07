## Migration Plan

### Phase 1: Fix Current Competitor Analysis Bloat (Immediate)

1. Consolidate 8 files → 2 files 2. Delete redundant summaries/previews/reports 3. Archive to Working-Files/Archive/

### Phase 2: Add System Rules (This Session)

1. Update `.cursorrules` with documentation discipline 2. Create this playbook 3. Update `Playbook_File-Management.md` with retention policy

### Phase 3: Create Audit Script (Next Session)

1. `audit-documentation-bloat.sh` 2. Keyword trigger: "audit docs" 3. Automated recommendations

---

## Summary

**Current problem:** AI creates 8 files with massive overlap for every task **Root cause:** No constraints on file creation, no length limits, no cleanup protocol **Fix:** 7 golden rules + 3-layer enforcement + mandatory cleanup **Result:** ONE comprehensive document per task, Working-Files/ stays clean, zero overlap

**Key insight:** More documentation ≠ better documentation. Clarity comes from consolidation, not proliferation.

---

**Last Updated:** 2025-11-27

**Purpose:** Prevent documentation bloat, enforce single source of truth

**Governs:** When to document, how many files, length limits, cleanup

**Enforces:** Model-agnostic rules for all AI assistants

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every documentation decision must follow:**

- **SIMPLE** - One document per task, no redundancy
- **PREDICTABLE** - Same structure every time, clear decision rules
- **SYSTEMATIC** - Mandatory checklists, self-validating process
**This playbook enforces the golden rule through:**

- Pre-flight checklist (validate before creating)
- Mandatory length limits (force clarity)
- Single source of truth (eliminate duplication)
- Systematic cleanup triggers (prevent bloat)
---

## The Golden Rules (Documentation-Specific)

### Rule 0: Playbook and Standard Creation (CRITICAL)

**MANDATORY: Cannot create Playbooks or Standards by default**

**Rules:**

- ❌ **NEVER create files with `Playbook_` or `System_` prefix directly in Tier 1/2 folders**
- ✅ **MUST create as working file first** in `System/4_Working-Files/` (e.g., `DRAFT_Playbook_*.md`, `ANALYSIS_*.md`, `RECOMMENDATION_*.md`)
- ✅ **CAN suggest adding to existing playbook/standard** - propose specific additions to user
- ✅ **CAN suggest creating new playbook/standard** - propose creation, but user must explicitly approve
- ✅ **User approval required** - Only create `Playbook_*` or `System_*` files after user explicitly approves
**Workflow:** 1. Create working file in `System/4_Working-Files/` (e.g., `DRAFT_Playbook_New-Topic.md` or `ANALYSIS_New-Playbook-Needed.md`) 2. Suggest to user: "This content should become a Playbook/Standard. Should I create `Playbook_New-Topic.md` in `System/1_Governance/Playbooks/`?" 3. Wait for explicit user approval before creating in Tier 1/2 4. Only after approval: Create the Playbook/Standard in permanent location

**Exception:** Updating existing Playbooks/Standards (edit in place is allowed)

---

### Rule 1: ONE Primary Document Per Major Task

**Default:** Every task gets ONE comprehensive document, not 5-8 separate files.

**Structure:** ```markdown

# [Task Name]

## Executive Summary (1 page max)

[TL;DR for leadership/stakeholders]

## Core Content (5-8 pages)

[Analysis, findings, recommendations, implementation]

## Deployment Guide (1 page)

[What to do next, testing checklist]

## Appendix (reference only)

[Raw data, technical details, full before/after text] ```

**Total: ONE file, 10 pages max**

---

### Rule 2: Use Sections, Not Separate Files

**Bad pattern (creates bloat):** ``` EXECUTIVE-SUMMARY.md ANALYSIS.md RECOMMENDATIONS.md BEFORE-AFTER-PREVIEW.md COMPLETION-REPORT.md TEAM-BRIEF.md DOCUMENTATION-INDEX.md ```

**Good pattern (single source of truth):** ``` ANALYSIS-AND-IMPLEMENTATION_[Task-Name]_[Date].md   ├── § Executive Summary (leadership)   ├── § Key Findings (data)   ├── § Recommendations (what to change)   ├── § Before/After (top 3 examples)   ├── § Deployment Guide (next steps)   └── § Appendix (reference) ```

**Exception:** Separate team brief ONLY if distributing to non-technical stakeholders who don't need implementation details.

---

### Rule 3: Mandatory Length Limits

**Max lengths by document type:**

| Document Type | Max Length | Max Pages | |--------------|------------|-----------| | Executive Summary | 500 words | 1 page | | Team Brief | 1,000 words | 2 pages | | Analysis/Implementation | 5,000 words | 10 pages | | Technical Spec | 2,500 words | 5 pages |

**Enforcement:** AI must validate word count before saving. If over limit, cut ruthlessly or split into logical sections WITHIN same file.

**Why:** Forces clarity. If you can't explain it in 10 pages, you don't understand it well enough.

---

### Rule 4: Working-Files/ Is For DRAFTS ONLY

**What belongs in Working-Files/:**

- ✅ Early drafts before finalization
- ✅ Scratchpad analysis (one file max)
- ✅ Raw data files (CSV, Excel, etc.)
- ✅ Version backups (archived instructions, knowledge files)
**What does NOT belong:**

- ❌ Multiple "final" documents
- ❌ Anything with "Complete" status
- ❌ Multiple summaries/briefs/reports
- ❌ Process validation files (VALIDATION_, INTEGRATION_, etc.)
**Retention rule:** After task marked "Complete": 1. Move final document to parent folder 2. Delete all intermediate drafts 3. Keep only: raw data + version backups

---

### Rule 5: Single Source of Truth

**If same information appears in 2+ places, you're doing it wrong.**

**How to fix:** 1. Choose ONE canonical location 2. Other docs link to it: "See [Doc Name] § [Section] for details" 3. Never copy/paste information across files

**Example:**

- "10 changes implemented" lives in ANALYSIS § Changes Implemented
- TEAM-BRIEF says: "See ANALYSIS § Changes Implemented for full details"
---

### Rule 6: No Meta-Documentation

**Forbidden patterns:**

- ❌ "How to use this document" sections
- ❌ "Documentation index" files
- ❌ "Reading guide by role"
- ❌ "Navigation guide"
**Why:** If your documentation needs a guide, it's too complex.

**Fix:** Use clear section headers and TOC instead.

**Exception:** Codebases with 50+ files may need index. Threshold: 50 files.

---

### Rule 7: Document Outcome, Not Process

**Don't document:**

- ❌ Validation reports ("VALIDATION_Instructions-Compression.md")
- ❌ Integration reports ("INTEGRATION_Bitwise-Analysis.md")
- ❌ Compression reports ("COMPRESSION_V2-to-V3.md")
**Do document:**

- ✅ What changed (in changelog)
- ✅ What we learned (in analysis)
- ✅ What to do next (in deployment guide)
**Process details:** Capture in git commits, not separate files.

---

## AI Pre-Flight Checklist (Before Creating ANY Document)

AI must answer these questions before creating a new file:

### 1. Single Source of Truth Check

- [ ] Does this information already exist in another file?
- [ ] Could this be added as a section to existing file X?
- [ ] Am I duplicating content?
**If YES to any:** Add to existing file instead.

---

### 2. Audience Check

- [ ] Am I creating separate files for different audiences?
- [ ] Could I use sections in ONE file instead?
**If YES to first question:** Use sections in single file instead.

---

### 3. Length Check

- [ ] Is this under the length limit for its type?
- [ ] If over limit, have I cut ruthlessly?
- [ ] Am I documenting process instead of outcome?
**If over limit:** Cut or restructure. Don't create separate files to avoid limit.

---

### 4. Lifespan Check

- [ ] Will this be read more than once?
- [ ] Is this outcome or process?
- [ ] Does this have "Complete" status?
**If process or one-time read:** Don't create file. Use git commit or conversation summary.

---

### 5. Necessity Check

- [ ] Is this a meta-document about other documents?
- [ ] Am I creating an index/guide for <10 files?
- [ ] Am I explaining how to use documentation?
**If YES to any:** Don't create. Use TOC and clear headers instead.

---

## Post-Task Cleanup Checklist

After marking any task "Complete", AI must:

### 1. Consolidate Documents

- [ ] Can I merge 3+ files into 1 comprehensive doc?
- [ ] Have I removed all duplication?
- [ ] Is there ONE primary document for this task?
---

### 2. Clean Working-Files/

- [ ] Move final document to parent folder
- [ ] Delete all intermediate drafts (VALIDATION_, INTEGRATION_, etc.)
- [ ] Keep only: raw data + version backups
- [ ] Archive or delete completed task docs
**Command:** ```bash

# Archive completed docs

cd Working-Files/ mkdir -p Archive/[Date]_[Task-Name]/ mv *[Task-Name]*[Date]* Archive/[Date]_[Task-Name]/

# Keep raw data files in main Working-Files/

```

---

### 3. Validate Length

- [ ] Primary document under 10 pages (5,000 words)?
- [ ] Team brief under 2 pages (1,000 words)?
- [ ] No files over their limit?
---

### 4. Final Scan

```bash

# Check for bloat

wc -l Working-Files/*.md | tail -1  # Should be <2,000 lines total find Working-Files/ -name "*SUMMARY*" -o -name "*REPORT*" -o -name "*PREVIEW*" | wc -l  # Should be 0 ```

---

## Examples: Good vs. Bad

### ❌ BAD: Current Competitor Analysis State

**Created:** 1. ANALYSIS_Competitor-LinkedIn-Posts_5-Company-Comparison.md (657 lines) 2. RECOMMENDATIONS_Competitor-Analysis-Integration.md (865 lines) 3. EXECUTIVE-SUMMARY_Competitor-Analysis-and-Implementation.md (94 lines) 4. BEFORE-AFTER-PREVIEW_Top-3-Changes.md (248 lines) 5. COMPLETION-REPORT_Competitor-Analysis-Implementation.md (179 lines) 6. TEAM-BRIEF_Social-Media-Copilot-V5-Update.md (340 lines) 7. DOCUMENTATION-INDEX_Competitor-Analysis.md (190 lines) 8. CHANGELOG_v5-Competitor-Analysis-Integration.md (115 lines)

**Total:** 8 files, 2,688+ lines, massive overlap

**Why this is bad:**

- "10 changes" documented in 6 different files
- Need a "documentation index" to navigate 7 files
- Nobody will read all 8 files
- Maintenance nightmare
---

### ✅ GOOD: Consolidated Approach

**Should have been:**

**File 1: `ANALYSIS-AND-IMPLEMENTATION_Competitor-Analysis_2025-11-27.md`** (ONE FILE) ```markdown

# Competitor Analysis & V5 Implementation

## § Executive Summary (1 page)

[What we found, what we changed, expected impact]

## § Key Findings (2 pages)

[Engagement benchmarks, 4 gaps, 3 winning formulas]

## § Changes Implemented (3 pages)

[10 changes with before/after examples]

## § Deployment Guide (1 page)

[Upload checklist, testing, next steps]

## § Appendix

[Raw data, full competitor examples, technical notes] ``` **Total: 1 file, ~1,500 lines, zero overlap**

**Optional File 2: `TEAM-BRIEF_V5-Update_2025-11-27.md`** (500 words)

- TL;DR for non-technical stakeholders
- Links to main doc for details
**Total: 2 files max**

---

## Enforcement Strategy

### Layer 1: `.cursorrules` (Workspace-Level)

Add documentation discipline rules (text above) to workspace configuration.

**Trigger:** Every file creation **Check:** Pre-flight validation checklist **Enforcement:** AI must validate before creating

---

### Layer 2: Playbook (Reference)

This playbook serves as canonical reference for documentation rules.

**Trigger:** AI uncertain about whether to create file **Check:** Consult playbook rules **Enforcement:** Manual (AI references playbook)

---

### Layer 3: Automated Audit

Create validation script: `System/Tools/audit-documentation-bloat.sh`

**Trigger:** User types "audit docs" or "check bloat" **Check:**

- Count files in Working-Files/
- Find files over length limits
- Detect duplicate content patterns
- Flag meta-documentation
**Enforcement:** Automated scan with recommendations

---

## Migration Plan

### Phase 1: Fix Current Competitor Analysis Bloat (Immediate)

1. Consolidate 8 files → 2 files 2. Delete redundant summaries/previews/reports 3. Archive to Working-Files/Archive/

### Phase 2: Add System Rules (This Session)

1. Update `.cursorrules` with documentation discipline 2. Create this playbook 3. Update `Playbook_File-Management.md` with retention policy

### Phase 3: Create Audit Script (Next Session)

1. `audit-documentation-bloat.sh` 2. Keyword trigger: "audit docs" 3. Automated recommendations

---

## Summary

**Current problem:** AI creates 8 files with massive overlap for every task **Root cause:** No constraints on file creation, no length limits, no cleanup protocol **Fix:** 7 golden rules + 3-layer enforcement + mandatory cleanup **Result:** ONE comprehensive document per task, Working-Files/ stays clean, zero overlap

**Key insight:** More documentation ≠ better documentation. Clarity comes from consolidation, not proliferation.

---

**Last Updated:** 2025-11-27

**Purpose:** Prevent documentation bloat, enforce single source of truth

**Governs:** When to document, how many files, length limits, cleanup

**Enforces:** Model-agnostic rules for all AI assistants

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every documentation decision must follow:**

- **SIMPLE** - One document per task, no redundancy
- **PREDICTABLE** - Same structure every time, clear decision rules
- **SYSTEMATIC** - Mandatory checklists, self-validating process
**This playbook enforces the golden rule through:**

- Pre-flight checklist (validate before creating)
- Mandatory length limits (force clarity)
- Single source of truth (eliminate duplication)
- Systematic cleanup triggers (prevent bloat)
---

## The Golden Rules (Documentation-Specific)

### Rule 0: Playbook and Standard Creation (CRITICAL)

**MANDATORY: Cannot create Playbooks or Standards by default**

**Rules:**

- ❌ **NEVER create files with `Playbook_` or `System_` prefix directly in Tier 1/2 folders**
- ✅ **MUST create as working file first** in `System/4_Working-Files/` (e.g., `DRAFT_Playbook_*.md`, `ANALYSIS_*.md`, `RECOMMENDATION_*.md`)
- ✅ **CAN suggest adding to existing playbook/standard** - propose specific additions to user
- ✅ **CAN suggest creating new playbook/standard** - propose creation, but user must explicitly approve
- ✅ **User approval required** - Only create `Playbook_*` or `System_*` files after user explicitly approves
**Workflow:** 1. Create working file in `System/4_Working-Files/` (e.g., `DRAFT_Playbook_New-Topic.md` or `ANALYSIS_New-Playbook-Needed.md`) 2. Suggest to user: "This content should become a Playbook/Standard. Should I create `Playbook_New-Topic.md` in `System/1_Governance/Playbooks/`?" 3. Wait for explicit user approval before creating in Tier 1/2 4. Only after approval: Create the Playbook/Standard in permanent location

**Exception:** Updating existing Playbooks/Standards (edit in place is allowed)

---

### Rule 1: ONE Primary Document Per Major Task

**Default:** Every task gets ONE comprehensive document, not 5-8 separate files.

**Structure:** ```markdown

# [Task Name]

## Executive Summary (1 page max)

[TL;DR for leadership/stakeholders]

## Core Content (5-8 pages)

[Analysis, findings, recommendations, implementation]

## Deployment Guide (1 page)

[What to do next, testing checklist]

## Appendix (reference only)

[Raw data, technical details, full before/after text] ```

**Total: ONE file, 10 pages max**

---

### Rule 2: Use Sections, Not Separate Files

**Bad pattern (creates bloat):** ``` EXECUTIVE-SUMMARY.md ANALYSIS.md RECOMMENDATIONS.md BEFORE-AFTER-PREVIEW.md COMPLETION-REPORT.md TEAM-BRIEF.md DOCUMENTATION-INDEX.md ```

**Good pattern (single source of truth):** ``` ANALYSIS-AND-IMPLEMENTATION_[Task-Name]_[Date].md   ├── § Executive Summary (leadership)   ├── § Key Findings (data)   ├── § Recommendations (what to change)   ├── § Before/After (top 3 examples)   ├── § Deployment Guide (next steps)   └── § Appendix (reference) ```

**Exception:** Separate team brief ONLY if distributing to non-technical stakeholders who don't need implementation details.

---

### Rule 3: Mandatory Length Limits

**Max lengths by document type:**

| Document Type | Max Length | Max Pages | |--------------|------------|-----------| | Executive Summary | 500 words | 1 page | | Team Brief | 1,000 words | 2 pages | | Analysis/Implementation | 5,000 words | 10 pages | | Technical Spec | 2,500 words | 5 pages |

**Enforcement:** AI must validate word count before saving. If over limit, cut ruthlessly or split into logical sections WITHIN same file.

**Why:** Forces clarity. If you can't explain it in 10 pages, you don't understand it well enough.

---

### Rule 4: Working-Files/ Is For DRAFTS ONLY

**What belongs in Working-Files/:**

- ✅ Early drafts before finalization
- ✅ Scratchpad analysis (one file max)
- ✅ Raw data files (CSV, Excel, etc.)
- ✅ Version backups (archived instructions, knowledge files)
**What does NOT belong:**

- ❌ Multiple "final" documents
- ❌ Anything with "Complete" status
- ❌ Multiple summaries/briefs/reports
- ❌ Process validation files (VALIDATION_, INTEGRATION_, etc.)
**Retention rule:** After task marked "Complete": 1. Move final document to parent folder 2. Delete all intermediate drafts 3. Keep only: raw data + version backups

---

### Rule 5: Single Source of Truth

**If same information appears in 2+ places, you're doing it wrong.**

**How to fix:** 1. Choose ONE canonical location 2. Other docs link to it: "See [Doc Name] § [Section] for details" 3. Never copy/paste information across files

**Example:**

- "10 changes implemented" lives in ANALYSIS § Changes Implemented
- TEAM-BRIEF says: "See ANALYSIS § Changes Implemented for full details"
---

### Rule 6: No Meta-Documentation

**Forbidden patterns:**

- ❌ "How to use this document" sections
- ❌ "Documentation index" files
- ❌ "Reading guide by role"
- ❌ "Navigation guide"
**Why:** If your documentation needs a guide, it's too complex.

**Fix:** Use clear section headers and TOC instead.

**Exception:** Codebases with 50+ files may need index. Threshold: 50 files.

---

### Rule 7: Document Outcome, Not Process

**Don't document:**

- ❌ Validation reports ("VALIDATION_Instructions-Compression.md")
- ❌ Integration reports ("INTEGRATION_Bitwise-Analysis.md")
- ❌ Compression reports ("COMPRESSION_V2-to-V3.md")
**Do document:**

- ✅ What changed (in changelog)
- ✅ What we learned (in analysis)
- ✅ What to do next (in deployment guide)
**Process details:** Capture in git commits, not separate files.

---

## AI Pre-Flight Checklist (Before Creating ANY Document)

AI must answer these questions before creating a new file:

### 1. Single Source of Truth Check

- [ ] Does this information already exist in another file?
- [ ] Could this be added as a section to existing file X?
- [ ] Am I duplicating content?
**If YES to any:** Add to existing file instead.

---

### 2. Audience Check

- [ ] Am I creating separate files for different audiences?
- [ ] Could I use sections in ONE file instead?
**If YES to first question:** Use sections in single file instead.

---

### 3. Length Check

- [ ] Is this under the length limit for its type?
- [ ] If over limit, have I cut ruthlessly?
- [ ] Am I documenting process instead of outcome?
**If over limit:** Cut or restructure. Don't create separate files to avoid limit.

---

### 4. Lifespan Check

- [ ] Will this be read more than once?
- [ ] Is this outcome or process?
- [ ] Does this have "Complete" status?
**If process or one-time read:** Don't create file. Use git commit or conversation summary.

---

### 5. Necessity Check

- [ ] Is this a meta-document about other documents?
- [ ] Am I creating an index/guide for <10 files?
- [ ] Am I explaining how to use documentation?
**If YES to any:** Don't create. Use TOC and clear headers instead.

---

## Post-Task Cleanup Checklist

After marking any task "Complete", AI must:

### 1. Consolidate Documents

- [ ] Can I merge 3+ files into 1 comprehensive doc?
- [ ] Have I removed all duplication?
- [ ] Is there ONE primary document for this task?
---

### 2. Clean Working-Files/

- [ ] Move final document to parent folder
- [ ] Delete all intermediate drafts (VALIDATION_, INTEGRATION_, etc.)
- [ ] Keep only: raw data + version backups
- [ ] Archive or delete completed task docs
**Command:** ```bash

# Archive completed docs

cd Working-Files/ mkdir -p Archive/[Date]_[Task-Name]/ mv *[Task-Name]*[Date]* Archive/[Date]_[Task-Name]/

# Keep raw data files in main Working-Files/

```

---

### 3. Validate Length

- [ ] Primary document under 10 pages (5,000 words)?
- [ ] Team brief under 2 pages (1,000 words)?
- [ ] No files over their limit?
---

### 4. Final Scan

```bash

# Check for bloat

wc -l Working-Files/*.md | tail -1  # Should be <2,000 lines total find Working-Files/ -name "*SUMMARY*" -o -name "*REPORT*" -o -name "*PREVIEW*" | wc -l  # Should be 0 ```

---

## Examples: Good vs. Bad

### ❌ BAD: Current Competitor Analysis State

**Created:** 1. ANALYSIS_Competitor-LinkedIn-Posts_5-Company-Comparison.md (657 lines) 2. RECOMMENDATIONS_Competitor-Analysis-Integration.md (865 lines) 3. EXECUTIVE-SUMMARY_Competitor-Analysis-and-Implementation.md (94 lines) 4. BEFORE-AFTER-PREVIEW_Top-3-Changes.md (248 lines) 5. COMPLETION-REPORT_Competitor-Analysis-Implementation.md (179 lines) 6. TEAM-BRIEF_Social-Media-Copilot-V5-Update.md (340 lines) 7. DOCUMENTATION-INDEX_Competitor-Analysis.md (190 lines) 8. CHANGELOG_v5-Competitor-Analysis-Integration.md (115 lines)

**Total:** 8 files, 2,688+ lines, massive overlap

**Why this is bad:**

- "10 changes" documented in 6 different files
- Need a "documentation index" to navigate 7 files
- Nobody will read all 8 files
- Maintenance nightmare
---

### ✅ GOOD: Consolidated Approach

**Should have been:**

**File 1: `ANALYSIS-AND-IMPLEMENTATION_Competitor-Analysis_2025-11-27.md`** (ONE FILE) ```markdown

# Competitor Analysis & V5 Implementation

## § Executive Summary (1 page)

[What we found, what we changed, expected impact]

## § Key Findings (2 pages)

[Engagement benchmarks, 4 gaps, 3 winning formulas]

## § Changes Implemented (3 pages)

[10 changes with before/after examples]

## § Deployment Guide (1 page)

[Upload checklist, testing, next steps]

## § Appendix

[Raw data, full competitor examples, technical notes] ``` **Total: 1 file, ~1,500 lines, zero overlap**

**Optional File 2: `TEAM-BRIEF_V5-Update_2025-11-27.md`** (500 words)

- TL;DR for non-technical stakeholders
- Links to main doc for details
**Total: 2 files max**

---

## Enforcement Strategy

### Layer 1: `.cursorrules` (Workspace-Level)

Add documentation discipline rules (text above) to workspace configuration.

**Trigger:** Every file creation **Check:** Pre-flight validation checklist **Enforcement:** AI must validate before creating

---

### Layer 2: Playbook (Reference)

This playbook serves as canonical reference for documentation rules.

**Trigger:** AI uncertain about whether to create file **Check:** Consult playbook rules **Enforcement:** Manual (AI references playbook)

---

### Layer 3: Automated Audit

Create validation script: `System/Tools/audit-documentation-bloat.sh`

**Trigger:** User types "audit docs" or "check bloat" **Check:**

- Count files in Working-Files/
- Find files over length limits
- Detect duplicate content patterns
- Flag meta-documentation
**Enforcement:** Automated scan with recommendations

---

## Migration Plan

### Phase 1: Fix Current Competitor Analysis Bloat (Immediate)

1. Consolidate 8 files → 2 files 2. Delete redundant summaries/previews/reports 3. Archive to Working-Files/Archive/

### Phase 2: Add System Rules (This Session)

1. Update `.cursorrules` with documentation discipline 2. Create this playbook 3. Update `Playbook_File-Management.md` with retention policy

### Phase 3: Create Audit Script (Next Session)

1. `audit-documentation-bloat.sh` 2. Keyword trigger: "audit docs" 3. Automated recommendations

---

## Summary

**Current problem:** AI creates 8 files with massive overlap for every task **Root cause:** No constraints on file creation, no length limits, no cleanup protocol **Fix:** 7 golden rules + 3-layer enforcement + mandatory cleanup **Result:** ONE comprehensive document per task, Working-Files/ stays clean, zero overlap

**Key insight:** More documentation ≠ better documentation. Clarity comes from consolidation, not proliferation.

---

