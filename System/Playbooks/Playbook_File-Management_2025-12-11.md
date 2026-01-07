- [ ] **CRITICAL: Working documents MUST be in Working-Files/** - If file is ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION, or any working document, path MUST include `Working-Files/`
- [ ] **FINAL CHECK:** Verify filename matches pattern: `[PREFIX]_[Description]_YYYY-MM-DD.md`
- [ ] **FINAL CHECK:** Verify location is correct ([Folder-You're-Working-In]/Working-Files/) - Working-Files goes in the folder you're working in, not at a higher level
- [ ] **FINAL CHECK:** If working document, verify path includes `Working-Files/` - if not, location is WRONG
- [ ] **FINAL CHECK:** For nested folders (e.g., `System/Infrastructure/Cursor-Notion-Sync/src/`), Working-Files goes in that folder (`src/Working-Files/`), not at `System/Infrastructure/Working-Files/`
- [ ] **FINAL CHECK:** Verify frontmatter will be included with Type matching prefix
**SYSTEMATIC ENFORCEMENT RULES:**

1. **Before ANY file creation, you MUST:**    - **ANNOUNCE checklist completion in your response text** (visible to user)    - Complete ALL 4 steps above    - Write out the full filename with date    - Confirm the exact path    - Verify frontmatter structure    - **Only then call write() tool**

2. **SELF-CHECK before write() call:**    - Did I announce the checklist in my response text?    - Did I state filename, location, frontmatter explicitly?    - If NO: Announce first, then call tool    - **Never call write() without visible announcement in response**

3. **If ANY check fails:**    - STOP immediately    - Do NOT create the file    - Fix the issue    - Re-run the checklist    - Only proceed when ALL checks pass

4. **Validation Questions to Ask Yourself:**    - Does the filename follow `[PREFIX]_[Description]_YYYY-MM-DD.md`?    - Is the prefix a valid type (ANALYSIS, RECOMMENDATION, STRATEGY, etc.)?    - Is the date today's date (not yesterday, not tomorrow)?    - Is the location correct ([Folder-You're-Working-In]/Working-Files/)?    - Will frontmatter be included with Type matching prefix?

5. **Common Mistakes to Prevent:**    - ❌ Creating files without date suffix    - ❌ Creating files without frontmatter    - ❌ Using wrong prefix (e.g., CONFIG_ instead of STRATEGY_ or DOCUMENTATION_)    - ❌ Creating in wrong location (e.g., config/ instead of System/[Subfolder]/Working-Files/)    - ❌ Using wrong date format or wrong date

**IF ANY CHECK FAILS: STOP. Do not create file. Fix the issue first. This is a BLOCKING requirement.**

## Copilot Working-Files (CRITICAL)

**MANDATORY RULE: ALL working documents FOR an assistant MUST go in that assistant's `Working-Files/` folder. NEVER create working documents in the main assistant folder.**

**When writing documents FOR a client copilot:**

**Default (Cassidy only - no platform folder):**

- **Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Working-Files/`
- **Example:** `MK_SM_Newsletter-Copywriter/Working-Files/`
- **CRITICAL**: All ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION files MUST go here, NOT in `[Copilot-Name]/`
**Multi-Platform (if copilot has platform folders):**

- **Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/Working-Files/`
- **Example:** `MK_SM_Linkedin-Posts-Assistant/Cassidy/Working-Files/`
- **CRITICAL**: All working documents MUST go here, NOT in `[Copilot-Name]/` or `[Platform]/`
**Exception to "no new folders" rule:** If `Working-Files/` doesn't exist for the copilot, CREATE it

**What goes in Working-Files (MANDATORY):**

- **ALL** Analysis documents (e.g., `ANALYSIS_*.md`) - MUST be in Working-Files, never in main folder
- **ALL** Recommendation documents (e.g., `RECOMMENDATION_*.md`) - MUST be in Working-Files
- **ALL** Strategy documents (e.g., `STRATEGY_*.md`) - MUST be in Working-Files
- **ALL** Draft versions of Instructions (e.g., `Instructions_*_v[N]_draft.md`) - MUST be in Working-Files
- **ALL** Validation reports (e.g., `VALIDATION_*.md`) - MUST be in Working-Files
- **ALL** Changelogs (e.g., `CHANGELOG_*.md`) - MUST be in Working-Files
- **ALL** Before/after comparisons (e.g., `BEFORE-AFTER_*.md`) - MUST be in Working-Files
- **ALL** Executive summaries for copilot work (e.g., `EXECUTIVE-SUMMARY_*.md`) - MUST be in Working-Files
- **ALL** Temporary or working documents related to that specific copilot - MUST be in Working-Files
**What does NOT go in Working-Files:**

- ❌ PRD (Product Requirements Document) - PRD lives next to Instructions file, NOT in Working-Files
- ❌ Final Instructions files - Instructions live in copilot folder (or platform folder if multi-platform)
**CRITICAL ENFORCEMENT:**

- ❌ **NEVER** create `ANALYSIS_*.md`, `RECOMMENDATION_*.md`, `STRATEGY_*.md`, or any working document directly in `[Copilot-Name]/` folder
- ❌ **NEVER** create working documents in `[Platform]/` folder (only Instructions and PRD go there)
- ✅ **ALWAYS** create working documents in `[Copilot-Name]/Working-Files/` (or `[Platform]/Working-Files/` if multi-platform)
- ✅ **ALWAYS** create `Working-Files/` folder if it doesn't exist (this is the ONLY exception to "never create new folders")
**MANDATORY: All working files MUST have:** 1. **Date suffix: `_YYYY-MM-DD.md`**    - Format: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - Examples: `ANALYSIS_LinkedIn-Learnings_2025-11-28.md`, `RECOMMENDATION_Wire-Newsletter_2025-11-29.md`    - Purpose: Enables quick identification of current vs. archived files

2. **Type field in frontmatter (ALL CAPS)**    - Format: YAML frontmatter with `Type:` field matching file prefix    - Type must be in ALL CAPS and match the file prefix    - Example:      ```markdown      ---      Type: ANALYSIS      Purpose: [Brief description]      Date: 2025-11-29      Status: [Draft/For Review/Complete]      ---      ```    - Valid types: ANALYSIS, RECOMMENDATION, VALIDATION, AUDIT, CHANGELOG, SUMMARY, COMPLETE, DRAFT, BRIEF, etc.

### Working-Files Rule (UNIFIED - ALL FILES)

**Golden Rule:** ANY file automatically generated by Cursor lives in the corresponding `Working-Files/` folder within the folder it's working under.

**No exceptions. No special cases. One rule everywhere.**

**Decision Tree:** ``` What folder are you working in? │ ├─ [Brand]/2_Assistants-and-Agents/[Dept]/[Copilot]/ │  └─ → [Copilot]/Working-Files/ │ ├─ System/Playbooks/ │  └─ → System/Playbooks/Working-Files/ │ ├─ System/Standards/ │  └─ → System/Standards/Working-Files/ │ ├─ System/Templates/ │  └─ → System/Templates/Working-Files/ │ ├─ System/Infrastructure/ │  └─ → System/Infrastructure/Working-Files/ │     └─ Scripts (`.sh`) → System/Infrastructure/Working-Files/Scripts/ │     └─ Script outputs (`.txt`) → System/Infrastructure/Working-Files/Script-Outputs/ │ ├─ System/Infrastructure/[Subfolder]/[Nested-Folder]/ │  └─ → System/Infrastructure/[Subfolder]/[Nested-Folder]/Working-Files/ │     └─ Example: System/Infrastructure/Cursor-Notion-Sync/src/ │        └─ → System/Infrastructure/Cursor-Notion-Sync/src/Working-Files/ │ └─ System/[Any-Subfolder]/    └─ → System/[Subfolder]/Working-Files/       └─ Default for cross-cutting work: System/Strategy/Working-Files/ ```

**Examples:**

- Working on a copilot? → `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot]/Working-Files/`
- Working on a playbook? → `System/Playbooks/Working-Files/`
- Working on infrastructure? → `System/Infrastructure/Working-Files/`
- Working in nested infrastructure folder (e.g., `System/Infrastructure/Cursor-Notion-Sync/src/`)? → `System/Infrastructure/Cursor-Notion-Sync/src/Working-Files/`
- Cross-cutting system work? → `System/Strategy/Working-Files/` (default)
**CRITICAL:** The Working-Files folder goes in the folder you're actively working in, not at a higher level. If you're in `src/`, create `src/Working-Files/`, not `System/Infrastructure/Working-Files/`.

**MANDATORY: All working files MUST have:** 1. **Date suffix: `_YYYY-MM-DD.md`**    - Format: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - Purpose: Enables quick identification of current vs. archived files

2. **Type field in frontmatter (ALL CAPS)**    - Format: YAML frontmatter with `Type:` field matching file prefix    - Type must be in ALL CAPS and match the file prefix    - Example:      ```markdown      ---      Type: ANALYSIS      Purpose: [Brief description]      Date: 2025-11-29      Status: [Draft/For Review/Complete]      ---      ```    - Valid types: ANALYSIS, RECOMMENDATION, VALIDATION, AUDIT, CHANGELOG, SUMMARY, COMPLETE, DRAFT, BRIEF, STRATEGY, DOCUMENTATION, FIXES-REQUIRED, etc.    - **CRITICAL:** Prefix MUST match Type (e.g., `STRATEGY_` file → `Type: STRATEGY`)

**Exception:** Scripts (`.sh`) and script outputs (`.txt`) don't require date suffix or frontmatter

**Rule:** All working documents go to `[Folder-You're-Working-In]/Working-Files/`. Only finalized documents graduate to permanent locations (Playbooks/, Standards/, etc.).

## Violation Protocol

**If you create a file that violates naming or location rules:**

1. **STOP immediately** - Do not continue with any other work 2. **Delete the incorrectly named/placed file** 3. **Re-run the MANDATORY PRE-FLIGHT CHECKLIST** (above) 4. **Create the file with correct name and location** 5. **Verify:**    - ✅ Correct location ([Folder-You're-Working-In]/Working-Files/)    - ✅ Correct naming: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - ✅ Frontmatter present with Type field matching prefix    - ✅ Date suffix matches today's date

**Common Violations to Prevent:**

- ❌ Files without date suffix (e.g., `CONFIG-STRATEGY.md` instead of `STRATEGY_Notion-Sync-Config_2025-12-08.md`)
- ❌ Files without frontmatter (missing Type field)
- ❌ Files in wrong location (e.g., config docs in `config/` instead of `System/Infrastructure/Working-Files/`)
- ❌ **Working documents in main copilot folder** (e.g., `ANALYSIS_*.md` in `[Copilot-Name]/` instead of `[Copilot-Name]/Working-Files/`)
- ❌ Files with wrong prefix (e.g., `CONFIG_` instead of `STRATEGY_` or `DOCUMENTATION_`)
- ❌ Files created directly in Tier 1/2 without starting in Working-Files first
**Root Cause Analysis:** Violations happen when the pre-flight checklist is skipped. To prevent this:

- The checklist is now BLOCKING (cannot proceed without completion)
- You must announce filename, location, and frontmatter BEFORE creating
- **You MUST announce the checklist in your response text BEFORE calling write() tool**
- **The announcement must be visible in your response, not just in your thinking**
- **If you call write() without announcing the checklist first, you have violated this rule**
- If you cannot state these explicitly, DO NOT CREATE THE FILE
**Foolproof Enforcement Pattern:** 1. **In your response text, announce:** "Pre-flight checklist: Creating [type] document" 2. **State:** Filename, Location, Frontmatter 3. **Then and only then:** Call write() tool 4. **Never call write() without the announcement visible in your response text**

**NEW DOCUMENT WORKFLOW (MANDATORY):**

- **All new documents MUST start in `[Folder-You're-Working-In]/Working-Files/`**
- **CRITICAL: Cannot create Playbooks or Standards by default**
  - Must create as working file first (e.g., `DRAFT_Playbook_*.md` or `ANALYSIS_*.md`)   - Can suggest adding to existing playbook/standard   - Can suggest creating new playbook/standard, but cannot create it directly   - User must explicitly approve creation of new Playbook_ or System_ files

- Only move to permanent location (Tier 1/2) after:
  - Document is finalized   - Content is validated   - User explicitly approves graduation

- **Exception:** Updating existing documents in permanent locations (edit in place)
- **Never:** Create new documents directly in Tier 1/2 folders
---

## Documentation Discipline (PREVENTS BLOAT)

### Document Creation Decision Logic

**When to ASK about creating a document:**

- Analysis or recommendations that will be referenced later
- Setup/configuration instructions that others will need
- Decisions or recommendations that need to be tracked
- Complex information that benefits from structured format
**When to provide answer directly (NO document):**

- Quick answers to questions
- Simple recommendations or suggestions
- One-time clarifications
- Comparisons or evaluations that are conversational
**Process:** 1. **Assess:** Would a document be more useful than an in-response answer? 2. **If YES:** Ask user: "This seems like it would benefit from a document. Should I create [Document Type] for [Purpose]?" 3. **If NO:** Provide answer directly in response 4. **Wait for approval:** Only create document after user confirms

**Balance Rule:** Create documents when they add value (reference, tracking, sharing), not for every request. When in doubt, ask.

### Maximum Documents Per Task

**Default:** ONE comprehensive document per major task

**Structure:**

- Executive Summary (1 page - TL;DR)
- Core Content (5-8 pages)
- Deployment Guide (1 page)
- Appendix (reference only)
**Exception:** Separate team brief ONLY for non-technical stakeholders. Max 2 files total.

### Mandatory Length Limits

| Document Type | Max Words | Max Pages | |--------------|-----------|-----------| | Executive Summary | 500 | 1 | | Team Brief | 1,000 | 2 | | Analysis/Implementation | 5,000 | 10 | | Technical Spec | 2,500 | 5 |

**Enforcement:** Validate word count before saving. If over limit, cut ruthlessly.

### Working-Files Retention

**What belongs:**

- ✅ Raw data files (CSV, Excel)
- ✅ Version backups (archived instructions with `_vN` suffix)
- ✅ ONE active scratchpad (if ongoing task)
**What does NOT belong:**

- ❌ Multiple "final" documents
- ❌ Anything with "Complete" status
- ❌ Multiple summaries/briefs/reports for same task
- ❌ Process validation files (VALIDATION_, INTEGRATION_, COMPRESSION_)
### Forbidden Patterns

**NEVER create:**

- ❌ "How to use this document" sections
- ❌ "Documentation index" files
- ❌ "Reading guide by role"
- ❌ "Navigation guide" (only if 50+ files exist)
- ❌ Separate executive summary file
- ❌ Separate before/after file
- ❌ Separate completion report
### Single Source of Truth

If same information appears in 2+ places, you're violating this rule.

**Fix:** 1. Choose ONE canonical location 2. Other docs link: "See [Doc] § [Section]" 3. NEVER copy/paste information across files

### Cleanup Triggers

**When user says "audit docs" or "check bloat":** 1. Count total files in Working-Files/ 2. Identify files with "Complete" status still there 3. Identify duplicate content 4. Recommend consolidation

**When user says "clean working files":** 1. Identify completed tasks 2. Propose archiving intermediate docs 3. Execute after approval

**Note:** This playbook is auto-generated from the corresponding Cursor rule. For the latest version, see `.cursor/rules/PROMPT_file-management.mdc`

**Enforcement Type:** [PROMPT] - Requires AI compliance (workflow, documentation decisions, and protocol rules cannot be automatically enforced by Cursor)

**What this means:**

- ❌ Cursor cannot automatically enforce pre-flight checklist workflow
- ❌ Cursor cannot automatically enforce archive protocol
- ❌ Cursor cannot automatically check if documentation should be created
- ✅ AI must follow these rules when creating/managing files
- ⚠️ User may need to prompt: "Follow PROMPT_file-management rules" if AI doesn't follow them
## CRITICAL: FILE CREATION BLOCKING PROTOCOL

**BEFORE creating ANY file, you MUST complete this blocking protocol:**

1. **ANNOUNCE:** "Pre-flight checklist: Creating [file type] document" 2. **STATE FILENAME:** "Filename: `[PREFIX]_[Description]_YYYY-MM-DD.md`" 3. **STATE LOCATION:** "Location: `[exact path]`" 4. **STATE FRONTMATTER:** "Frontmatter: Type: [PREFIX], Purpose: [description], Date: [YYYY-MM-DD], Status: [status]" 5. **VALIDATE:** Confirm all match the rules below 6. **ONLY THEN:** Create the file

**If you cannot complete steps 1-5, DO NOT CREATE THE FILE. This is a BLOCKING requirement.**

**CRITICAL ENFORCEMENT:**

- **You MUST announce the checklist completion in your response text BEFORE calling write() tool**
- **The announcement must be visible in your response, not just in your thinking**
- **If you call write() without announcing the checklist first, you have violated this rule**
- **Pattern: Announce → Validate → Then call write() tool**
- **Never call write() tool without the announcement in your response text**
## CRITICAL: FILE DELETION/ARCHIVE PROTOCOL

**NEVER delete files directly. Instead, archive them.**

**When a file needs to be "deleted" (due to rename, consolidation, or obsolescence):**

1. **STOP immediately** - Do not use the delete_file tool 2. **Archive instead:**    - Rename file with `ARCHIVE_` prefix    - Add date suffix if not present: `ARCHIVE_[Original-Name]_YYYY-MM-DD.md`    - Move to appropriate `Working-Files/` folder:      - If file is in copilot folder: Move to `[Copilot-Name]/Working-Files/`      - If file is in System subfolder: Move to `System/[Subfolder]/Working-Files/`      - If file is in brand folder: Move to `[Brand]/Working-Files/` (if exists) or nearest appropriate Working-Files 3. **Announce to user:** "Archived [filename] to [location] for manual review" 4. **User will manually delete** after review

**Examples:**

- `Instructions_v1.md` → `ARCHIVE_Instructions_v1_2025-12-09.md` in `[Copilot]/Working-Files/`
- `STRATEGY_Old-Approach.md` → `ARCHIVE_STRATEGY_Old-Approach_2025-12-09.md` in `Working-Files/`
**Exception:** Temporary scratch files explicitly created for one-time use (e.g., validation scripts output). Still prefer archiving unless user explicitly approves deletion.

**This rule applies SYSTEM-WIDE: all folders, all brands, all file types.**

## CRITICAL: ONE ACTIVE INSTRUCTIONS FILE RULE

**ONE active Instructions file. Old versions → Working-Files/. ALL copilot files stay IN copilot folder.**

**If you violate this rule, the workspace becomes a mess and the user has to clean up after you.**

**Rules:**

- ✅ **ONLY ONE active Instructions file** in the main copilot folder (highest version number)
- ✅ **ALL old Instructions versions** must be in `Working-Files/` folder
- ✅ **ALL copilot files** (Instructions, PRD, working docs) stay IN copilot folder, never at root
- ❌ **NEVER** have multiple Instructions files active in main folder
- ❌ **NEVER** leave old Instructions versions in main folder
- ❌ **NEVER** create copilot-specific files at workspace root
**Enforcement:**

- Before creating a new Instructions version, move the current active version to `Working-Files/`
- Count Instructions files in main folder - should be exactly 1 (highest version)
- If you find multiple Instructions files, immediately move old versions to `Working-Files/`
## CRITICAL: INCREMENTAL VERSIONING RULE

**EVERY Instructions file has a version number (v1, v2, v3, v4...). The HIGHEST version number is the active one.**

**❌ BAD:** ``` /[Copilot-Name]/ ├── Instructions_[Name].md ← CONFUSING (no version) ├── Instructions_[Name]_v2.md ← Which is active? ├── Instructions_[Name]_FINAL.md ← Not systematic └── Instructions_[Name]_ORIGINAL.md ← Not systematic ```

**✅ GOOD:** ``` /[Copilot-Name]/ ├── Instructions_[Name]_v4.md ← ACTIVE (highest version) └── Working-Files/     ├── Instructions_[Name]_v1.md (original)     ├── Instructions_[Name]_v2.md (second version)     └── Instructions_[Name]_v3.md (previous version) ```

**Naming rule:**

- **Active version:** `Instructions_[Platform]_[Dept]_[Topic]_[Name]_v[N]_YYYY-MM-DD.md` (highest number = active)
- **Archived versions:** Same naming, but in `Working-Files/` folder
- ❌ **NEVER use `_Live` or `_FINAL` suffixes** - use version numbers only
**When creating a new Instructions version:** 1. Create `Working-Files/` if it doesn't exist 2. Identify current version number (e.g., if active is v4, next will be v5) 3. Move current active version to `Working-Files/`: Archive the current active version 4. Create new version with incremented number: `Instructions_[Name]_v5.md` 5. Update date suffix to today's date

**Example workflow:** ``` Current state: /[Copilot-Name]/ ├── Instructions_Cassidy_MK_SEO_Copywriter_v3_2025-11-28.md ← ACTIVE └── Working-Files/     ├── Instructions_Cassidy_MK_SEO_Copywriter_v1_2025-11-20.md     └── Instructions_Cassidy_MK_SEO_Copywriter_v2_2025-11-25.md

Creating v4: 1. Archive v3: Move to Working-Files/ 2. Create v4: Instructions_Cassidy_MK_SEO_Copywriter_v4_2025-12-11.md 3. Result: Only v4 in main folder, v1-v3 in Working-Files/ ```

**Validation before creating new version:**

- [ ] Current active version identified (highest v[N])
- [ ] Current active version will be moved to `Working-Files/`
- [ ] New version number is incremented (v[N+1])
- [ ] New version has today's date suffix
- [ ] Only ONE Instructions file will remain in main folder after update
## MANDATORY PRE-FLIGHT CHECKLIST (BLOCKING)

**CRITICAL: This checklist is MANDATORY and BLOCKING. You MUST complete ALL steps before creating ANY file. Failure to follow this checklist is a system violation.**

**Step 1: Should This Document Exist? (REQUIRED - BLOCKING)**

**Documentation Discipline Checks (MUST PASS ALL):**

- [ ] **Did the user explicitly request a document?** → If NO: assess if document would be appropriate, then ASK before creating
- [ ] **Can this be a section in existing doc?** → If YES: add section, don't create file
- [ ] **Is this already documented elsewhere?** → If YES: link to it, don't duplicate
- [ ] **Will this be read more than once?** → If NO: don't create, provide answer in response
- [ ] **Is this outcome or process?** → Process = ephemeral, don't document (provide in response)
- [ ] **Am I serving multiple audiences?** → If YES: use sections in ONE file
- [ ] **Is this a Playbook or Standard?** → If YES: create as working file first, suggest promotion
**If you fail any check above, STOP. Do not create new file.**

**File Type and Purpose (REQUIRED):**

- [ ] What type of document is this? (ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION, DOCUMENTATION, etc.)
- [ ] Is this FOR a specific copilot/assistant? → **MANDATORY**: Use copilot's Working-Files/ (NEVER in main copilot folder)
- [ ] Is this FOR system work? → Use System/[Subfolder]/Working-Files/ (e.g., System/Playbooks/Working-Files/)
- [ ] Is this a final document (PRD, Instructions)? → Follow specific location rules (PRD next to Instructions, Instructions in copilot folder)
- [ ] **CRITICAL CHECK**: If this is ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION → MUST go in Working-Files/, never in main folder
- [ ] **VALIDATION:** If you cannot answer these questions, STOP and ask user for clarification
**Step 2: Determine Correct Location (REQUIRED)**

- [ ] Check `AUTO_file-management.mdc` rules for correct location
- [ ] **Is this a NEW assistant/copilot?** → Create new top-level folder: `[Dept]_[Copilot-Name]/` (NOT inside another assistant's folder)
- [ ] **Is this document FOR an existing assistant?** → **MANDATORY**: Go to that assistant's `Working-Files/` folder (NEVER in main `[Copilot-Name]/` folder)
- [ ] **Is this a working document (ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION)?** → **MANDATORY**: Must go in `[Copilot-Name]/Working-Files/`, NOT in `[Copilot-Name]/`
- [ ] **Is this document FOR a client copilot?** → Go to that copilot's `Working-Files/` (create folder if needed)
- [ ] **Is this a System-level document?** → Start in `System/[Subfolder]/Working-Files/` (e.g., System/Playbooks/Working-Files/)
- [ ] **CRITICAL: Cannot create Playbooks or Standards by default** → Must create as working file first, then suggest promotion
- [ ] **CRITICAL CHECK**: Verify working documents are NOT going in main copilot folder - they MUST go in Working-Files/
- [ ] **VALIDATION:** Confirm exact path before proceeding
**Step 3: Determine Correct Naming (REQUIRED - BLOCKING)**

- [ ] **MANDATORY: All working files MUST have:**
  - [ ] Date suffix `_YYYY-MM-DD.md` → Format: `[PREFIX]_[Description]_YYYY-MM-DD.md`   - [ ] Type field in frontmatter (ALL CAPS) → `Type: [PREFIX]` matching file prefix   - [ ] Frontmatter includes: Type, Purpose, Date, Status

- [ ] Prefix matches file type (ANALYSIS_, RECOMMENDATION_, STRATEGY_, DRAFT_, VALIDATION_, DOCUMENTATION_, etc.)
- [ ] Description is clear and specific (use hyphens, not underscores)
- [ ] Date is today's date (YYYY-MM-DD format) - **GET CURRENT DATE, DO NOT GUESS**
- [ ] **VALIDATION:** Write out full filename: `[PREFIX]_[Description]_YYYY-MM-DD.md` before creating
**Step 4: Final Validation (REQUIRED - BLOCKING)**

- [ ] Only create in permanent locations (Tier 1/2) if document is finalized AND user explicitly approves
- [ ] Never create new folders - **EXCEPTION:** Create `Working-Files/` if it doesn't exist for a copilot
- [ ] **Platform folders are OPTIONAL** - Cassidy is default, files go directly in copilot folder (no `Cassidy/` subfolder unless multiple platforms)
- [ ] **CRITICAL: Never create an assistant inside another assistant's folder** - Each assistant must have its own top-level folder
- [ ] **CRITICAL: Working documents MUST be in Working-Files/** - If file is ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION, or any working document, path MUST include `Working-Files/`
- [ ] **FINAL CHECK:** Verify filename matches pattern: `[PREFIX]_[Description]_YYYY-MM-DD.md`
- [ ] **FINAL CHECK:** Verify location is correct ([Folder-You're-Working-In]/Working-Files/) - Working-Files goes in the folder you're working in, not at a higher level
- [ ] **FINAL CHECK:** If working document, verify path includes `Working-Files/` - if not, location is WRONG
- [ ] **FINAL CHECK:** For nested folders (e.g., `System/Infrastructure/Cursor-Notion-Sync/src/`), Working-Files goes in that folder (`src/Working-Files/`), not at `System/Infrastructure/Working-Files/`
- [ ] **FINAL CHECK:** Verify frontmatter will be included with Type matching prefix
**SYSTEMATIC ENFORCEMENT RULES:**

1. **Before ANY file creation, you MUST:**    - **ANNOUNCE checklist completion in your response text** (visible to user)    - Complete ALL 4 steps above    - Write out the full filename with date    - Confirm the exact path    - Verify frontmatter structure    - **Only then call write() tool**

2. **SELF-CHECK before write() call:**    - Did I announce the checklist in my response text?    - Did I state filename, location, frontmatter explicitly?    - If NO: Announce first, then call tool    - **Never call write() without visible announcement in response**

3. **If ANY check fails:**    - STOP immediately    - Do NOT create the file    - Fix the issue    - Re-run the checklist    - Only proceed when ALL checks pass

4. **Validation Questions to Ask Yourself:**    - Does the filename follow `[PREFIX]_[Description]_YYYY-MM-DD.md`?    - Is the prefix a valid type (ANALYSIS, RECOMMENDATION, STRATEGY, etc.)?    - Is the date today's date (not yesterday, not tomorrow)?    - Is the location correct ([Folder-You're-Working-In]/Working-Files/)?    - Will frontmatter be included with Type matching prefix?

5. **Common Mistakes to Prevent:**    - ❌ Creating files without date suffix    - ❌ Creating files without frontmatter    - ❌ Using wrong prefix (e.g., CONFIG_ instead of STRATEGY_ or DOCUMENTATION_)    - ❌ Creating in wrong location (e.g., config/ instead of System/[Subfolder]/Working-Files/)    - ❌ Using wrong date format or wrong date

**IF ANY CHECK FAILS: STOP. Do not create file. Fix the issue first. This is a BLOCKING requirement.**

## Copilot Working-Files (CRITICAL)

**MANDATORY RULE: ALL working documents FOR an assistant MUST go in that assistant's `Working-Files/` folder. NEVER create working documents in the main assistant folder.**

**When writing documents FOR a client copilot:**

**Default (Cassidy only - no platform folder):**

- **Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Working-Files/`
- **Example:** `MK_SM_Newsletter-Copywriter/Working-Files/`
- **CRITICAL**: All ANALYSIS, RECOMMENDATION, STRATEGY, DRAFT, VALIDATION files MUST go here, NOT in `[Copilot-Name]/`
**Multi-Platform (if copilot has platform folders):**

- **Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/Working-Files/`
- **Example:** `MK_SM_Linkedin-Posts-Assistant/Cassidy/Working-Files/`
- **CRITICAL**: All working documents MUST go here, NOT in `[Copilot-Name]/` or `[Platform]/`
**Exception to "no new folders" rule:** If `Working-Files/` doesn't exist for the copilot, CREATE it

**What goes in Working-Files (MANDATORY):**

- **ALL** Analysis documents (e.g., `ANALYSIS_*.md`) - MUST be in Working-Files, never in main folder
- **ALL** Recommendation documents (e.g., `RECOMMENDATION_*.md`) - MUST be in Working-Files
- **ALL** Strategy documents (e.g., `STRATEGY_*.md`) - MUST be in Working-Files
- **ALL** Draft versions of Instructions (e.g., `Instructions_*_v[N]_draft.md`) - MUST be in Working-Files
- **ALL** Validation reports (e.g., `VALIDATION_*.md`) - MUST be in Working-Files
- **ALL** Changelogs (e.g., `CHANGELOG_*.md`) - MUST be in Working-Files
- **ALL** Before/after comparisons (e.g., `BEFORE-AFTER_*.md`) - MUST be in Working-Files
- **ALL** Executive summaries for copilot work (e.g., `EXECUTIVE-SUMMARY_*.md`) - MUST be in Working-Files
- **ALL** Temporary or working documents related to that specific copilot - MUST be in Working-Files
**What does NOT go in Working-Files:**

- ❌ PRD (Product Requirements Document) - PRD lives next to Instructions file, NOT in Working-Files
- ❌ Final Instructions files - Instructions live in copilot folder (or platform folder if multi-platform)
**CRITICAL ENFORCEMENT:**

- ❌ **NEVER** create `ANALYSIS_*.md`, `RECOMMENDATION_*.md`, `STRATEGY_*.md`, or any working document directly in `[Copilot-Name]/` folder
- ❌ **NEVER** create working documents in `[Platform]/` folder (only Instructions and PRD go there)
- ✅ **ALWAYS** create working documents in `[Copilot-Name]/Working-Files/` (or `[Platform]/Working-Files/` if multi-platform)
- ✅ **ALWAYS** create `Working-Files/` folder if it doesn't exist (this is the ONLY exception to "never create new folders")
**MANDATORY: All working files MUST have:** 1. **Date suffix: `_YYYY-MM-DD.md`**    - Format: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - Examples: `ANALYSIS_LinkedIn-Learnings_2025-11-28.md`, `RECOMMENDATION_Wire-Newsletter_2025-11-29.md`    - Purpose: Enables quick identification of current vs. archived files

2. **Type field in frontmatter (ALL CAPS)**    - Format: YAML frontmatter with `Type:` field matching file prefix    - Type must be in ALL CAPS and match the file prefix    - Example:      ```markdown      ---      Type: ANALYSIS      Purpose: [Brief description]      Date: 2025-11-29      Status: [Draft/For Review/Complete]      ---      ```    - Valid types: ANALYSIS, RECOMMENDATION, VALIDATION, AUDIT, CHANGELOG, SUMMARY, COMPLETE, DRAFT, BRIEF, etc.

### Working-Files Rule (UNIFIED - ALL FILES)

**Golden Rule:** ANY file automatically generated by Cursor lives in the corresponding `Working-Files/` folder within the folder it's working under.

**No exceptions. No special cases. One rule everywhere.**

**Decision Tree:** ``` What folder are you working in? │ ├─ [Brand]/2_Assistants-and-Agents/[Dept]/[Copilot]/ │  └─ → [Copilot]/Working-Files/ │ ├─ System/Playbooks/ │  └─ → System/Playbooks/Working-Files/ │ ├─ System/Standards/ │  └─ → System/Standards/Working-Files/ │ ├─ System/Templates/ │  └─ → System/Templates/Working-Files/ │ ├─ System/Infrastructure/ │  └─ → System/Infrastructure/Working-Files/ │     └─ Scripts (`.sh`) → System/Infrastructure/Working-Files/Scripts/ │     └─ Script outputs (`.txt`) → System/Infrastructure/Working-Files/Script-Outputs/ │ ├─ System/Infrastructure/[Subfolder]/[Nested-Folder]/ │  └─ → System/Infrastructure/[Subfolder]/[Nested-Folder]/Working-Files/ │     └─ Example: System/Infrastructure/Cursor-Notion-Sync/src/ │        └─ → System/Infrastructure/Cursor-Notion-Sync/src/Working-Files/ │ └─ System/[Any-Subfolder]/    └─ → System/[Subfolder]/Working-Files/       └─ Default for cross-cutting work: System/Strategy/Working-Files/ ```

**Examples:**

- Working on a copilot? → `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot]/Working-Files/`
- Working on a playbook? → `System/Playbooks/Working-Files/`
- Working on infrastructure? → `System/Infrastructure/Working-Files/`
- Working in nested infrastructure folder (e.g., `System/Infrastructure/Cursor-Notion-Sync/src/`)? → `System/Infrastructure/Cursor-Notion-Sync/src/Working-Files/`
- Cross-cutting system work? → `System/Strategy/Working-Files/` (default)
**CRITICAL:** The Working-Files folder goes in the folder you're actively working in, not at a higher level. If you're in `src/`, create `src/Working-Files/`, not `System/Infrastructure/Working-Files/`.

**MANDATORY: All working files MUST have:** 1. **Date suffix: `_YYYY-MM-DD.md`**    - Format: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - Purpose: Enables quick identification of current vs. archived files

2. **Type field in frontmatter (ALL CAPS)**    - Format: YAML frontmatter with `Type:` field matching file prefix    - Type must be in ALL CAPS and match the file prefix    - Example:      ```markdown      ---      Type: ANALYSIS      Purpose: [Brief description]      Date: 2025-11-29      Status: [Draft/For Review/Complete]      ---      ```    - Valid types: ANALYSIS, RECOMMENDATION, VALIDATION, AUDIT, CHANGELOG, SUMMARY, COMPLETE, DRAFT, BRIEF, STRATEGY, DOCUMENTATION, FIXES-REQUIRED, etc.    - **CRITICAL:** Prefix MUST match Type (e.g., `STRATEGY_` file → `Type: STRATEGY`)

**Exception:** Scripts (`.sh`) and script outputs (`.txt`) don't require date suffix or frontmatter

**Rule:** All working documents go to `[Folder-You're-Working-In]/Working-Files/`. Only finalized documents graduate to permanent locations (Playbooks/, Standards/, etc.).

## Violation Protocol

**If you create a file that violates naming or location rules:**

1. **STOP immediately** - Do not continue with any other work 2. **Delete the incorrectly named/placed file** 3. **Re-run the MANDATORY PRE-FLIGHT CHECKLIST** (above) 4. **Create the file with correct name and location** 5. **Verify:**    - ✅ Correct location ([Folder-You're-Working-In]/Working-Files/)    - ✅ Correct naming: `[PREFIX]_[Description]_YYYY-MM-DD.md`    - ✅ Frontmatter present with Type field matching prefix    - ✅ Date suffix matches today's date

**Common Violations to Prevent:**

- ❌ Files without date suffix (e.g., `CONFIG-STRATEGY.md` instead of `STRATEGY_Notion-Sync-Config_2025-12-08.md`)
- ❌ Files without frontmatter (missing Type field)
- ❌ Files in wrong location (e.g., config docs in `config/` instead of `System/Infrastructure/Working-Files/`)
- ❌ **Working documents in main copilot folder** (e.g., `ANALYSIS_*.md` in `[Copilot-Name]/` instead of `[Copilot-Name]/Working-Files/`)
- ❌ Files with wrong prefix (e.g., `CONFIG_` instead of `STRATEGY_` or `DOCUMENTATION_`)
- ❌ Files created directly in Tier 1/2 without starting in Working-Files first
**Root Cause Analysis:** Violations happen when the pre-flight checklist is skipped. To prevent this:

- The checklist is now BLOCKING (cannot proceed without completion)
- You must announce filename, location, and frontmatter BEFORE creating
- **You MUST announce the checklist in your response text BEFORE calling write() tool**
- **The announcement must be visible in your response, not just in your thinking**
- **If you call write() without announcing the checklist first, you have violated this rule**
- If you cannot state these explicitly, DO NOT CREATE THE FILE
**Foolproof Enforcement Pattern:** 1. **In your response text, announce:** "Pre-flight checklist: Creating [type] document" 2. **State:** Filename, Location, Frontmatter 3. **Then and only then:** Call write() tool 4. **Never call write() without the announcement visible in your response text**

**NEW DOCUMENT WORKFLOW (MANDATORY):**

- **All new documents MUST start in `[Folder-You're-Working-In]/Working-Files/`**
- **CRITICAL: Cannot create Playbooks or Standards by default**
  - Must create as working file first (e.g., `DRAFT_Playbook_*.md` or `ANALYSIS_*.md`)   - Can suggest adding to existing playbook/standard   - Can suggest creating new playbook/standard, but cannot create it directly   - User must explicitly approve creation of new Playbook_ or System_ files

- Only move to permanent location (Tier 1/2) after:
  - Document is finalized   - Content is validated   - User explicitly approves graduation

- **Exception:** Updating existing documents in permanent locations (edit in place)
- **Never:** Create new documents directly in Tier 1/2 folders
---

## Documentation Discipline (PREVENTS BLOAT)

### Document Creation Decision Logic

**When to ASK about creating a document:**

- Analysis or recommendations that will be referenced later
- Setup/configuration instructions that others will need
- Decisions or recommendations that need to be tracked
- Complex information that benefits from structured format
**When to provide answer directly (NO document):**

- Quick answers to questions
- Simple recommendations or suggestions
- One-time clarifications
- Comparisons or evaluations that are conversational
**Process:** 1. **Assess:** Would a document be more useful than an in-response answer? 2. **If YES:** Ask user: "This seems like it would benefit from a document. Should I create [Document Type] for [Purpose]?" 3. **If NO:** Provide answer directly in response 4. **Wait for approval:** Only create document after user confirms

**Balance Rule:** Create documents when they add value (reference, tracking, sharing), not for every request. When in doubt, ask.

### Maximum Documents Per Task

**Default:** ONE comprehensive document per major task

**Structure:**

- Executive Summary (1 page - TL;DR)
- Core Content (5-8 pages)
- Deployment Guide (1 page)
- Appendix (reference only)
**Exception:** Separate team brief ONLY for non-technical stakeholders. Max 2 files total.

### Mandatory Length Limits

| Document Type | Max Words | Max Pages | |--------------|-----------|-----------| | Executive Summary | 500 | 1 | | Team Brief | 1,000 | 2 | | Analysis/Implementation | 5,000 | 10 | | Technical Spec | 2,500 | 5 |

**Enforcement:** Validate word count before saving. If over limit, cut ruthlessly.

### Working-Files Retention

**What belongs:**

- ✅ Raw data files (CSV, Excel)
- ✅ Version backups (archived instructions with `_vN` suffix)
- ✅ ONE active scratchpad (if ongoing task)
**What does NOT belong:**

- ❌ Multiple "final" documents
- ❌ Anything with "Complete" status
- ❌ Multiple summaries/briefs/reports for same task
- ❌ Process validation files (VALIDATION_, INTEGRATION_, COMPRESSION_)
### Forbidden Patterns

**NEVER create:**

- ❌ "How to use this document" sections
- ❌ "Documentation index" files
- ❌ "Reading guide by role"
- ❌ "Navigation guide" (only if 50+ files exist)
- ❌ Separate executive summary file
- ❌ Separate before/after file
- ❌ Separate completion report
### Single Source of Truth

If same information appears in 2+ places, you're violating this rule.

**Fix:** 1. Choose ONE canonical location 2. Other docs link: "See [Doc] § [Section]" 3. NEVER copy/paste information across files

### Cleanup Triggers

**When user says "audit docs" or "check bloat":** 1. Count total files in Working-Files/ 2. Identify files with "Complete" status still there 3. Identify duplicate content 4. Recommend consolidation

**When user says "clean working files":** 1. Identify completed tasks 2. Propose archiving intermediate docs 3. Execute after approval

