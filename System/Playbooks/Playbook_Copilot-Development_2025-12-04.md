- **No:** → Single platform, no platform folder needed
**Remember:** The formula gives you a starting structure. You'll customize it based on your copilot's unique requirements.

### Phase 2: Create Project Structure

#### Step 1: Create Copilot Folder

**Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/`

**Naming Convention:** `[Dept]_[Copilot-Name]`

- Department prefix FIRST (e.g., `MK_`, `BD_`, `CS_`, `HR_`)
- Copilot name follows (e.g., `SM_Linkedin-Posts-Assistant`, `Newsletter-Copywriter`)
- Use underscores to separate dept prefix, hyphens within copilot name
**Examples:**

- ✅ `MK_SM_Linkedin-Posts-Assistant`
- ✅ `MK_SM_Newsletter-Copywriter`
- ✅ `BD_Sales-Trainee`
- ❌ `Newsletter-Wire` (missing dept prefix)
**See:** `Playbook_File-Management.md` for complete folder structure rules.

#### Step 2: Create Subfolders

**Required:**

- `Working-Files/` - For analysis, recommendations, drafts (create if doesn't exist)
**Optional (based on formula):**

- `Product-Docs/` - For PRDs, briefs, strategic docs
- `Knowledge/` - For copilot-specific knowledge files
- `[Platform]/` - Only if copilot exists on multiple platforms (Cassidy, CustomGPT)
**Note:** Platform folders are OPTIONAL. Cassidy is default - files go directly in copilot folder unless multiple platforms exist.

### Phase 3: Build Instructions File

#### Step 1: Start from System-Level Requirements

**MANDATORY:** Include System Dependencies header at top of Instructions file (after frontmatter)

**For Cassidy:**

- Reference: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
- Upload `KNW_System_Communication-and-Behavior-Standards.md` to **System** collection in Cassidy Knowledge Base
- Attach **System** collection to assistant
**For CustomGPT/Gemini:**

- Reference: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
- Upload `System_XBTO-Copilot-Standards.md` to Knowledge
#### Step 2: Select Baseline Based on Formula

**Formula 1 (Simple Retrieval):**

- Baseline: Brand Copilot
- Pattern: Pure retrieval, simple queries
- Customize: Knowledge structure, output format
**Formula 2 (Complex Retrieval):**

- Baseline: CS Onboarding Copilot
- Pattern: Retrieval with routing, complex workflows
- Customize: Routing logic, handoff instructions, knowledge organization
**Formula 3 (Action-Based):**

- Baseline: Next Actions Copilot
- Pattern: External integrations, automations
- Customize: API schemas, action definitions, integration logic
**Formula 4 (Hybrid):**

- Start with Formula 2, then add Formula 3 components
- Combine retrieval patterns with action capabilities
#### Step 3: Customize for Unique Requirements

**Adapt freely based on copilot's needs:**

- Customize routing logic if needed
- Adjust output format for specific use cases
- Modify knowledge structure as required
- Extend beyond baseline when necessary
**Remember:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

#### Step 4: Build Complete Instructions File Structure (CRITICAL)

**MANDATORY ORDER (after frontmatter):** 1. **System Dependencies** (MUST be first section)    - Cassidy: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`    - CustomGPT/Gemini: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` 2. **Your Role** (1-2 sentences: What is this copilot? Who is it for?) 3. **Core Philosophy** (2-4 sentences: The big idea that drives behavior) 4. **Knowledge Base Structure** (REQUIRED - list all knowledge files with 1-line descriptions) 5. **Response Protocol** (REQUIRED - define how copilot responds in different scenarios) 6. **What You DON'T Do (Critical)** (REQUIRED - "Never Invent" rule) 7. **Tone & Style** (REQUIRED) 8. **Example Responses** (REQUIRED - 2-3 SHORT examples, not 5+ long examples) 9. **Routing/Handoff Logic** (if applicable)

**Character Limits (CRITICAL):**

- Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum
- Cassidy: ≤ 24,000 tokens (check in Cassidy UI)
- Always check character count: `wc -c Instructions_*.md`
**Elements to AVOID:**

- ❌ Key Contacts List (move to Knowledge file)
- ❌ Detailed Policy Information (summarize in Instructions, full policies in Knowledge)
- ❌ Long Examples Section (5+ full Q&A examples → use 2-3 short examples)
- ❌ Special Scenarios Section (integrate into Response Protocol)
**See:** `Playbook_Instructions_(General-and-Cassidy).md` for complete instructions file structure, character limits, and mandatory elements.

### Phase 4: Build Knowledge Files

#### Step 1: Create Knowledge Structure

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**File Naming:**

- `KNW_[Dept]_[Topic].md` - Core knowledge files
- `REF_[Dept]_[Topic].pdf` - Reference files (PDFs)
**Master Retrieval File (PLATFORM-SPECIFIC):**

**For CustomGPT/Gemini (file uploads):**

- `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md` - Routing brain for knowledge retrieval
- **MANDATORY if 3+ knowledge files**
- **CRITICAL for copilots with 8+ knowledge files** (e.g., HR, CS, RC)
- Must be uploaded as file #1 (Gemini) or file #2 (ChatGPT) for optimal routing
- Speeds up retrieval, improves accuracy, reduces hallucination
- See `Playbook_Knowledge.md` for complete Master Retrieval structure (11 required sections)
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- No Master Retrieval file required
- Focus on organizing knowledge into logical collections instead
#### Step 2: Organize by Priority

1. **Core knowledge** - Essential for copilot function 2. **Reference knowledge** - Supporting materials 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

#### Step 3: Create Master Retrieval File (PLATFORM-SPECIFIC)

**For CustomGPT/Gemini (file uploads):**

- **MANDATORY if 3+ knowledge files, CRITICAL if 8+ knowledge files**
**File Naming:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Required Sections (11 total):** 1. Purpose 2. Canonical Knowledge Files (Exact Names) 3. Retrieval Folder Order (Priority Logic) 4. Retrieval Logic (Step-by-Step) 5. High-Value Anchors (Quick-Jump References) 6. Intent Shortcuts (Common Queries → Routes) 7. Guardrails (Apply in Every Response) 8. Escalation Contacts 9. Fitness-for-Use Notes 10. Maintenance Tips 11. Change Log

**Upload Priority:**

- Gemini: File #1 (most important)
- ChatGPT: File #2 (after System-Standards.md)
**When Most Critical:**

- ✅ Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- ✅ Copilots with complex routing logic
- ✅ Copilots with jurisdiction-specific nuances
- ✅ Copilots where speed matters
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- Focus on organizing knowledge into logical collections (System, Department, etc.)
- No Master Retrieval file required
**See:** `Playbook_Knowledge.md` for complete Master Retrieval structure and examples.

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure and formatting.

### Phase 5: Testing & Validation

#### Step 1: Validate System Requirements

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform:
  - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`   - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`

- ✅ System behavioral rules enforced
- ✅ Consistency with similar copilots
#### Step 2: Validate Instructions File

- ✅ Character limits respected:
  - Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum   - Cassidy: ≤ 24,000 tokens (check in Cassidy UI)

- ✅ System Dependencies header at top (after frontmatter)
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
- ✅ "Never Invent" rule included (critical guardrail)
- ✅ Knowledge Base Structure section lists all files
- ✅ Response Protocol defined for different scenarios
- ✅ 2-3 SHORT example responses (not 5+ long examples)
#### Step 3: Validate Knowledge Files

- ✅ All knowledge files properly formatted:
  - Frontmatter with File-Type, Department, Topic, Description   - No H1 titles (start at H2)   - Bold 1-2 word anchors for scannability   - Paragraphs 3-5 lines max   - Quick Links section (for company-wide copilots)   - Reference Documents section (if PDFs referenced)

- ✅ Master Retrieval file created (if 3+ knowledge files):
  - 11 required sections (Purpose, Canonical Files, Retrieval Logic, etc.)   - High-Value Anchors with section references   - Intent Shortcuts table   - Upload as file #1 (Gemini) or file #2 (ChatGPT)

- ✅ Knowledge sources cited
- ✅ Archive folders excluded from indexing (`Working-Files/`, `Z_Inputs/`)
#### Step 4: Test Logic (Cursor)

**Before deploying, test in Cursor:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test scenarios:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
#### Step 5: Deploy and Validate

**Deploy to platform:**

- Cassidy (default)
- CustomGPT (if applicable)
- Gemini (if applicable)
**Final validation:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

---

### Phase 6: Create PRD (Product Requirements Document) (MANDATORY)

**Purpose:** Create the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide. The PRD is the single source of truth for what the assistant does and how it's configured.

**When:** After assistant Instructions file is created, validated, and deployed (Step 9 in copilot development workflow)

**Location:** Same folder as Instructions file (NOT in Working-Files)

- **Single Platform (Cassidy only):** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Multi-Platform:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
#### Step 1: Create PRD from Template

**Template Reference:** `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md`

**Note:** The recommendation document is the working document (iterative back-and-forth in chat). The PRD is the final output that captures everything.

**Required Sections (MANDATORY):**

- Executive Summary
- Objective
- Problem Statement
- Solution
- Workflow (with diagram and step-by-step breakdown)
- Knowledge Base (NEW vs EXISTING files documented)
- Requirements
- Architecture
- Key Features
- Anti-Patterns
- Suggested Automation
**Last Updated:** November 29, 2025

**Purpose:** How to develop, edit, and maintain copilots following system standards

**Governs:** Copilot creation workflow, editing procedures, knowledge management, testing

**Builds:** Complete copilots from initial brief to deployment

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every copilot must follow:**

- **SIMPLE** - No unnecessary complexity, clear structure
- **PREDICTABLE** - Consistent patterns, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, automated checks
**This playbook enforces the golden rule through:**

- Systematic step-by-step process
- Clear decision trees
- Automated validation checkpoints
- Standardized file structures
- Predictable naming conventions
- Platform-specific guidance (Cassidy vs CustomGPT/Gemini)
---

## Standards Pre-Flight (RUN BEFORE ANY WORK - SYSTEMATIC)

Reference: `System-Standards_Enforcement-Protocol.md`

**Pre-Flight Checklist (MANDATORY):** 1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers 2. Load system-level requirements from `System/1_Governance/Standards/` 3. Load this playbook plus `Playbook_Instructions_(General-and-Cassidy).md` and `Playbook_Knowledge.md` 4. Confirm "full file return" + metadata update plan 5. Identify which formula/pattern applies (use decision tree in Phase 1) 6. Confirm platform selection (use decision tree in Phase 1) 7. Verify golden rule compliance: SIMPLE, PREDICTABLE, SYSTEMATIC

*Do not begin drafting until all seven checks above are green.*

**This systematic approach ensures:**

- ✅ No missed steps (checklist prevents errors)
- ✅ Consistent quality (same process every time)
- ✅ Predictable outcomes (clear decision trees)
- ✅ Product-grade results (systematic validation)
---

## Cursor Rules vs Playbooks (CLARITY)

**Relationship:**

- **Playbooks:** Comprehensive source of truth, detailed guidance, all platforms, reference documents
- **Cursor Rules:** Lightweight enforcement, critical elements, automatic application, quick reference
**When to Use:**

- **Playbook:** Reference for complete workflow, detailed guidance, platform-specific setup, comprehensive understanding
- **Cursor Rule:** Automatic enforcement when creating/editing assistants in Cursor, ensures critical elements are included
**Key Distinction:**

- **Playbook** = Comprehensive guide (read for understanding, complete workflow, all platforms)
- **Cursor Rule** = Automatic enforcement (applies when working in Cursor, ensures critical elements like regulatory compliance, PRD, naming conventions)
**Cursor Rule Location:**

- `.cursor/rules/assistant-development.mdc` - Applies automatically to all files when creating/editing assistants in Cursor
**What This Means:**

- When working in Cursor, the rule automatically enforces critical elements (regulatory compliance, PRD, naming conventions)
- When you need detailed guidance or platform-specific setup, reference this playbook
- The rule ensures you never skip critical elements; the playbook provides comprehensive workflow details
---

## System-Level Requirements (MANDATORY)

**All copilots must inherit from system-level standards:**

### Required System Standards

**For Cassidy/end-user copilots:**

- **File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Location:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`
- **Implementation:** Upload to **System** collection in Cassidy Knowledge Base, attach to every assistant
- **Reference in Instructions:** `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
**For CustomGPT/Gemini:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing rules)
- **Implementation:** Upload to Knowledge
- **Reference in Instructions:** `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**For Cursor/development:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
- **Location:** `System/1_Governance/Standards/`
### Inheritance Rules

- ✅ **ALWAYS include** System Dependencies header at top of Instructions file (after frontmatter)
- ✅ **ALWAYS reference** correct system standards file for platform
- ✅ **ALWAYS maintain** consistency with system behavioral rules
- ✅ **ALWAYS adapt** for copilot's unique requirements (flexibility principle)
**Key Distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
---

## When Editing an Existing Copilot

### Pre-Edit Checklist

1. **Check system-level dependencies are included**    - Verify System Dependencies header is present at top of Instructions file (after frontmatter)    - Confirm correct system standards file is referenced for platform:      - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`      - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`    - Check for any missing system requirements

2. **Verify System Dependencies header is at top**    - Must be first section after frontmatter    - Format: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` (Cassidy)    - Format: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` (CustomGPT/Gemini)

3. **Review similar copilots for patterns**    - Check copilots in same department    - Review copilots with similar functionality    - Identify proven patterns to maintain consistency

4. **Maintain consistency with tone and behavioral rules**    - Follow system standards    - Keep tone consistent across copilots    - Ensure behavioral rules are enforced

5. **Adapt freely for unique requirements**    - Customize routing logic if needed    - Adjust output format for specific use cases    - Extend beyond baseline when required

### Editing Workflow

``` 1. Load copilot Instructions file 2. Check system-level dependencies (System Dependencies header present?) 3. Verify System Dependencies header at top (after frontmatter) 4. Review similar copilots for patterns 5. Make edits while maintaining system standards 6. Test changes 7. Deploy when ready ```

---

## When Creating a New Copilot

### Phase 0: Knowledge Capture (30-60 minutes)

**Purpose:** Systematically identify, gather, and structure knowledge before building the copilot.

**See:** `Template_Copilot-Creation-Workflow.md` for detailed methodology.

#### Step 1: Identify Knowledge Sources

**What to Capture:**

- **SOPs and procedures** - How work gets done
- **Policy documents** - Rules and regulations
- **Reference materials** - FAQs, guides, templates
- **Workflow documentation** - Step-by-step processes
- **Common scenarios** - Typical use cases and edge cases
- **Escalation paths** - Who to contact when knowledge gaps exist
**Where to Find It:**

- Existing documentation (SharePoint, Notion, Google Drive)
- Subject matter experts (interviews, walkthroughs)
- Current processes (observe workflows)
- Historical cases (past examples, tickets)
#### Step 2: Categorize Knowledge

**Structure by Priority:** 1. **Core knowledge** - Essential for copilot function (Hub_ files) 2. **Reference knowledge** - Supporting materials (REF_ files) 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure.

### Phase 1: Select Formula (Starting Point - DECISION TREE)

**Important:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

**Formula Selection Decision Tree (SYSTEMATIC):**

**Question 1: Knowledge base size?**

- **Small (1-5 files):** → Formula 1: Simple Retrieval
- **Large (6+ files):** → Continue to Question 2
**Question 2: Need routing/complex workflows?**

- **Yes:** → Formula 2: Complex Retrieval
- **No:** → Continue to Question 3
**Question 3: Need external integrations/actions?**

- **Yes:** → Formula 3: Action-Based
- **No:** → Formula 1: Simple Retrieval
**Question 4: Need both retrieval AND actions?**

- **Yes:** → Formula 4: Hybrid (combine Formula 2 + 3)
**Formula Reference Table:**

| Formula | Use Case | Example | Platform | |---------|----------|---------|----------| | **Formula 1: Simple Retrieval** | Small knowledge base (1-5 files), simple queries | Brand Copilot | Any | | **Formula 2: Complex Retrieval** | Large knowledge base (6+ files), complex workflows, routing | CS Onboarding | Any | | **Formula 3: Action-Based** | External integrations, automations | Next Actions | Any | | **Formula 4: Hybrid** | Research + Actions (combine retrieval + integrations) | TBD | Any |

**Platform Selection Decision Tree (SYSTEMATIC):**

**Question 1: Primary use case?**

- **Internal team use, RAG knowledge base:** → Cassidy (default)
- **External client-facing, file uploads:** → Continue to Question 2
**Question 2: File count?**

- **≤10 files:** → Gemini
- **11-20 files:** → ChatGPT
- **>20 files:** → Cassidy (RAG, no file limit)
**Question 3: Need multiple platforms?**

- **Yes:** → Create platform folders, maintain separate Instructions files
- **No:** → Single platform, no platform folder needed
**Remember:** The formula gives you a starting structure. You'll customize it based on your copilot's unique requirements.

### Phase 2: Create Project Structure

#### Step 1: Create Copilot Folder

**Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/`

**Naming Convention:** `[Dept]_[Copilot-Name]`

- Department prefix FIRST (e.g., `MK_`, `BD_`, `CS_`, `HR_`)
- Copilot name follows (e.g., `SM_Linkedin-Posts-Assistant`, `Newsletter-Copywriter`)
- Use underscores to separate dept prefix, hyphens within copilot name
**Examples:**

- ✅ `MK_SM_Linkedin-Posts-Assistant`
- ✅ `MK_SM_Newsletter-Copywriter`
- ✅ `BD_Sales-Trainee`
- ❌ `Newsletter-Wire` (missing dept prefix)
**See:** `Playbook_File-Management.md` for complete folder structure rules.

#### Step 2: Create Subfolders

**Required:**

- `Working-Files/` - For analysis, recommendations, drafts (create if doesn't exist)
**Optional (based on formula):**

- `Product-Docs/` - For PRDs, briefs, strategic docs
- `Knowledge/` - For copilot-specific knowledge files
- `[Platform]/` - Only if copilot exists on multiple platforms (Cassidy, CustomGPT)
**Note:** Platform folders are OPTIONAL. Cassidy is default - files go directly in copilot folder unless multiple platforms exist.

### Phase 3: Build Instructions File

#### Step 1: Start from System-Level Requirements

**MANDATORY:** Include System Dependencies header at top of Instructions file (after frontmatter)

**For Cassidy:**

- Reference: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
- Upload `KNW_System_Communication-and-Behavior-Standards.md` to **System** collection in Cassidy Knowledge Base
- Attach **System** collection to assistant
**For CustomGPT/Gemini:**

- Reference: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
- Upload `System_XBTO-Copilot-Standards.md` to Knowledge
#### Step 2: Select Baseline Based on Formula

**Formula 1 (Simple Retrieval):**

- Baseline: Brand Copilot
- Pattern: Pure retrieval, simple queries
- Customize: Knowledge structure, output format
**Formula 2 (Complex Retrieval):**

- Baseline: CS Onboarding Copilot
- Pattern: Retrieval with routing, complex workflows
- Customize: Routing logic, handoff instructions, knowledge organization
**Formula 3 (Action-Based):**

- Baseline: Next Actions Copilot
- Pattern: External integrations, automations
- Customize: API schemas, action definitions, integration logic
**Formula 4 (Hybrid):**

- Start with Formula 2, then add Formula 3 components
- Combine retrieval patterns with action capabilities
#### Step 3: Customize for Unique Requirements

**Adapt freely based on copilot's needs:**

- Customize routing logic if needed
- Adjust output format for specific use cases
- Modify knowledge structure as required
- Extend beyond baseline when necessary
**Remember:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

#### Step 4: Build Complete Instructions File Structure (CRITICAL)

**MANDATORY ORDER (after frontmatter):** 1. **System Dependencies** (MUST be first section)    - Cassidy: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`    - CustomGPT/Gemini: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` 2. **Your Role** (1-2 sentences: What is this copilot? Who is it for?) 3. **Core Philosophy** (2-4 sentences: The big idea that drives behavior) 4. **Knowledge Base Structure** (REQUIRED - list all knowledge files with 1-line descriptions) 5. **Response Protocol** (REQUIRED - define how copilot responds in different scenarios) 6. **What You DON'T Do (Critical)** (REQUIRED - "Never Invent" rule) 7. **Tone & Style** (REQUIRED) 8. **Example Responses** (REQUIRED - 2-3 SHORT examples, not 5+ long examples) 9. **Routing/Handoff Logic** (if applicable)

**Character Limits (CRITICAL):**

- Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum
- Cassidy: ≤ 24,000 tokens (check in Cassidy UI)
- Always check character count: `wc -c Instructions_*.md`
**Elements to AVOID:**

- ❌ Key Contacts List (move to Knowledge file)
- ❌ Detailed Policy Information (summarize in Instructions, full policies in Knowledge)
- ❌ Long Examples Section (5+ full Q&A examples → use 2-3 short examples)
- ❌ Special Scenarios Section (integrate into Response Protocol)
**See:** `Playbook_Instructions_(General-and-Cassidy).md` for complete instructions file structure, character limits, and mandatory elements.

### Phase 4: Build Knowledge Files

#### Step 1: Create Knowledge Structure

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**File Naming:**

- `KNW_[Dept]_[Topic].md` - Core knowledge files
- `REF_[Dept]_[Topic].pdf` - Reference files (PDFs)
**Master Retrieval File (PLATFORM-SPECIFIC):**

**For CustomGPT/Gemini (file uploads):**

- `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md` - Routing brain for knowledge retrieval
- **MANDATORY if 3+ knowledge files**
- **CRITICAL for copilots with 8+ knowledge files** (e.g., HR, CS, RC)
- Must be uploaded as file #1 (Gemini) or file #2 (ChatGPT) for optimal routing
- Speeds up retrieval, improves accuracy, reduces hallucination
- See `Playbook_Knowledge.md` for complete Master Retrieval structure (11 required sections)
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- No Master Retrieval file required
- Focus on organizing knowledge into logical collections instead
#### Step 2: Organize by Priority

1. **Core knowledge** - Essential for copilot function 2. **Reference knowledge** - Supporting materials 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

#### Step 3: Create Master Retrieval File (PLATFORM-SPECIFIC)

**For CustomGPT/Gemini (file uploads):**

- **MANDATORY if 3+ knowledge files, CRITICAL if 8+ knowledge files**
**File Naming:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Required Sections (11 total):** 1. Purpose 2. Canonical Knowledge Files (Exact Names) 3. Retrieval Folder Order (Priority Logic) 4. Retrieval Logic (Step-by-Step) 5. High-Value Anchors (Quick-Jump References) 6. Intent Shortcuts (Common Queries → Routes) 7. Guardrails (Apply in Every Response) 8. Escalation Contacts 9. Fitness-for-Use Notes 10. Maintenance Tips 11. Change Log

**Upload Priority:**

- Gemini: File #1 (most important)
- ChatGPT: File #2 (after System-Standards.md)
**When Most Critical:**

- ✅ Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- ✅ Copilots with complex routing logic
- ✅ Copilots with jurisdiction-specific nuances
- ✅ Copilots where speed matters
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- Focus on organizing knowledge into logical collections (System, Department, etc.)
- No Master Retrieval file required
**See:** `Playbook_Knowledge.md` for complete Master Retrieval structure and examples.

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure and formatting.

### Phase 5: Testing & Validation

#### Step 1: Validate System Requirements

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform:
  - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`   - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`

- ✅ System behavioral rules enforced
- ✅ Consistency with similar copilots
#### Step 2: Validate Instructions File

- ✅ Character limits respected:
  - Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum   - Cassidy: ≤ 24,000 tokens (check in Cassidy UI)

- ✅ System Dependencies header at top (after frontmatter)
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
- ✅ "Never Invent" rule included (critical guardrail)
- ✅ Knowledge Base Structure section lists all files
- ✅ Response Protocol defined for different scenarios
- ✅ 2-3 SHORT example responses (not 5+ long examples)
#### Step 3: Validate Knowledge Files

- ✅ All knowledge files properly formatted:
  - Frontmatter with File-Type, Department, Topic, Description   - No H1 titles (start at H2)   - Bold 1-2 word anchors for scannability   - Paragraphs 3-5 lines max   - Quick Links section (for company-wide copilots)   - Reference Documents section (if PDFs referenced)

- ✅ Master Retrieval file created (if 3+ knowledge files):
  - 11 required sections (Purpose, Canonical Files, Retrieval Logic, etc.)   - High-Value Anchors with section references   - Intent Shortcuts table   - Upload as file #1 (Gemini) or file #2 (ChatGPT)

- ✅ Knowledge sources cited
- ✅ Archive folders excluded from indexing (`Working-Files/`, `Z_Inputs/`)
#### Step 4: Test Logic (Cursor)

**Before deploying, test in Cursor:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test scenarios:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
#### Step 5: Deploy and Validate

**Deploy to platform:**

- Cassidy (default)
- CustomGPT (if applicable)
- Gemini (if applicable)
**Final validation:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

---

### Phase 6: Create PRD (Product Requirements Document) (MANDATORY)

**Purpose:** Create the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide. The PRD is the single source of truth for what the assistant does and how it's configured.

**When:** After assistant Instructions file is created, validated, and deployed (Step 9 in copilot development workflow)

**Location:** Same folder as Instructions file (NOT in Working-Files)

- **Single Platform (Cassidy only):** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Multi-Platform:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
#### Step 1: Create PRD from Template

**Template Reference:** `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md`

**Note:** The recommendation document is the working document (iterative back-and-forth in chat). The PRD is the final output that captures everything.

**Required Sections (MANDATORY):**

- Executive Summary
- Objective
- Problem Statement
- Solution
- Workflow (with diagram and step-by-step breakdown)
- Knowledge Base (NEW vs EXISTING files documented)
- Requirements
- Architecture
- Key Features
- Anti-Patterns
- Suggested Automation
- Expected Impact
- Success Metrics
- Cassidy Setup Guide (embedded in PRD)
#### Step 2: Document Knowledge Base Structure

**MANDATORY: Knowledge Base Section**

The PRD must include a Knowledge Base section that distinguishes:

- **NEW knowledge files created** for this assistant (traceability)
- **EXISTING knowledge files consulted** (reusability)
**Format:** ```markdown

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

- `KNW_[Dept]_[Topic]_[Name].md` - [Purpose, why created for this assistant]
**Existing Knowledge Files Consulted:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- [Other existing files]
**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section. ```

#### Step 3: Validate PRD Completeness

**PRD Validation Checklist:**

- ✅ All required sections present (see Step 1)
- ✅ Knowledge Base section distinguishes NEW vs EXISTING files
- ✅ Workflow section has diagram + step-by-step breakdown
- ✅ Setup Guide is complete (model, temperature, knowledge collections, tools, deployments)
- ✅ Naming convention correct: `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- ✅ Location correct (next to Instructions file, NOT in Working-Files)
- ✅ File includes frontmatter (File-Type, Source-Type, Last-Updated, Owner, Status)
**Reference Examples:**

- `PRD_MK_SEO_Copywriter_v1_2025-12-02.md`
- `PRD_MK_SM_Newsletter-Copywriter_v1_2025-12-02.md`
- `PRD_MK_SEO_Keyword-Research-Assistant_v1_2025-12-02.md`
- `PRD_MK_SM_LinkedIn-Posts-Assistant_v1_2025-12-02.md`
**See:** `.cursor/rules/file-management.mdc` for complete PRD rules and naming conventions.

---

## Flexibility Principle

### Core Principle

**Formulas are starting points, not rigid templates.**

### What Formulas Provide

- ✅ Proven patterns to start from
- ✅ Common components to consider
- ✅ Baseline structure to adapt
### What Formulas Do NOT Do

- ❌ Dictate exact structure (adapt as needed)
- ❌ Force rigid compliance (customize for your needs)
- ❌ Replace judgment (use your expertise)
### When to Deviate

- If your copilot needs unique routing logic → add it
- If your output format needs customization → adapt it
- If your knowledge structure is different → modify it
- If obvious requirements aren't covered → extend it
### The Goal

Use formulas to speed up creation, not constrain creativity. Adapt freely based on your copilot's unique requirements.

---

## Knowledge Base Management

### Knowledge File Locations

**Retrieval Sources:**

- `[Brand]/1_Knowledge Base/[Dept]/` - Department knowledge files
- `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Knowledge/` - Copilot-specific knowledge
**Excluded from Indexing:**

- `Working-Files/` folders (archive, drafts)
- `Z_Inputs/` folders (raw input materials)
- Any folder with `Archive` or `Z_` prefix
### Knowledge File Naming

**Format:** `[Prefix]_[Dept]_[Topic].md`

**Prefixes:**

- `KNW_` = Knowledge file (core content)
- `REF_` = Reference file (supporting docs, often PDFs)
- `Hub_` = Hub/master retrieval file (index of knowledge)
**Examples:**

- ✅ `KNW_HR_Benefits-and-Compensation.md`
- ✅ `REF_HR_ADGM-Data-Protection-Regulations-2021.pdf`
- ✅ `KNW_BD_Master-Retrieval-BD-Trainee.md`
### Citing Knowledge Sources

**MANDATORY:** Always cite knowledge sources when referencing SOPs or procedures.

**Format:** ```markdown See: `KNW_[Dept]_[Topic].md` for [description] ```

**Example:** ```markdown See: `KNW_HR_Benefits-and-Compensation.md` for complete benefits policy details. ```

**See:** `Playbook_Knowledge.md` for complete knowledge file structure and formatting rules.

---

## Testing & Validation

### Pre-Deployment Testing

#### 1. System Requirements Validation

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform
- ✅ System behavioral rules enforced
#### 2. Instructions File Validation

- ✅ Character limits respected
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
#### 3. Knowledge File Validation

- ✅ All knowledge files properly formatted
- ✅ Master retrieval file complete
- ✅ Knowledge sources cited
- ✅ Archive folders excluded
#### 4. Logic Testing (Cursor)

**Test scenarios in Cursor before deploying:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
### Deployment Validation

**After deploying to platform:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

### OpenAPI Schema Validation

**If action-based copilot (Formula 3):**

- ✅ Validate OpenAPI schemas before suggesting changes
- ✅ Test API endpoints
- ✅ Verify action definitions
- ✅ Check integration logic
### Routing Logic Validation

**If complex retrieval copilot (Formula 2):**

- ✅ Check for proper routing logic
- ✅ Verify handoff instructions are clear and actionable
- ✅ Test escalation paths
- ✅ Confirm knowledge gaps handled properly
---

## Context Awareness

### Always Reference System Files

**When editing any copilot:**

- Always reference system-level files in `System/1_Governance/`
- When modifying copilot instructions, ensure inheritance from system requirements
- Maintain consistency with existing copilot patterns
### System Files to Reference

1. **System Standards Files:**    - **For Cassidy/end-user:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`    - **For CustomGPT/Gemini:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`    - **For Cursor/development:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`

2. **`System/1_Governance/Playbooks/`**    - `Playbook_File-Management.md` (folder structure, naming)    - `Playbook_Instructions_(General-and-Cassidy).md` (instructions structure)    - `Playbook_Knowledge.md` (knowledge file structure)    - `Playbook_Deployment-Validation.md` (validation checklist)

3. **`System/1_Governance/References/`**    - `REFERENCE_Complete-Folder-Taxonomy_2025-11-27.md` (folder structure reference)

### Maintaining Consistency

**When editing:**

- Review similar copilots for patterns
- Maintain consistency with tone and behavioral rules
- Adapt freely for unique requirements
- Extend beyond baseline when required
**When creating:**

- Start from system-level requirements
- Select formula as starting point
- Include System Dependencies header at top of Instructions file
- Follow existing folder structure
- Customize for copilot's unique specificities
---

## Quick Reference: Cursor Workflow

### Essential Commands

**Working on a Copilot:** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files:** ``` @Knowledge Create KNW_[Dept]_[Topic].md based on [sources] ```

**Building Master Retrieval:** ``` @Knowledge Create KNW_[Dept]_Master-Retrieval-[Copilot].md following Brand Copilot pattern ```

**Testing Logic:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **Platform = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 platform iterations)
- **New**: 1.5-3 hours per copilot (Cursor development)
- **Savings**: 50-60% faster
### When to Use What

**Use Cursor For:**

- Creating/editing instructions
- Building knowledge files
- Creating master retrieval files
- Writing/updating schemas
- Testing logic and scenarios
- Iterating on improvements
**Use Platform For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

## Related Playbooks

- `Playbook_File-Management.md` - Folder structure, naming conventions
- `Playbook_Instructions_(General-and-Cassidy).md` - Instructions file structure
- `Playbook_Knowledge.md` - Knowledge file structure and formatting
- `Playbook_Deployment-Validation.md` - Validation checklist
- `Playbook_Platform-Selection.md` - Platform selection guidance
---

## Templates

**Starter prompts** available in `/System/2_Assets/Templates/Starter-Prompts/`:

- `Template_Starter-Prompt_BD-Trainee-Copilot.md`
- `Template_Starter-Prompt_General-Onboarding-Copilot.md`
**Workflow templates:**

- `Template_Copilot-Creation-Workflow.md` - Complete workflow guide
- `Template_Copilot-Product-Workflow-Guide.md` - Product workflow (Brief → PRD → Spec)
- `Template_Copilot-Folder-Structure-Standard.md` - Folder structure reference
---

**This playbook aligns with `.cursor/rules/copilot-development.mdc` for AI enforcement.**

**Last Updated:** November 29, 2025

**Purpose:** How to develop, edit, and maintain copilots following system standards

**Governs:** Copilot creation workflow, editing procedures, knowledge management, testing

**Builds:** Complete copilots from initial brief to deployment

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every copilot must follow:**

- **SIMPLE** - No unnecessary complexity, clear structure
- **PREDICTABLE** - Consistent patterns, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, automated checks
**This playbook enforces the golden rule through:**

- Systematic step-by-step process
- Clear decision trees
- Automated validation checkpoints
- Standardized file structures
- Predictable naming conventions
- Platform-specific guidance (Cassidy vs CustomGPT/Gemini)
---

## Standards Pre-Flight (RUN BEFORE ANY WORK - SYSTEMATIC)

Reference: `System-Standards_Enforcement-Protocol.md`

**Pre-Flight Checklist (MANDATORY):** 1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers 2. Load system-level requirements from `System/1_Governance/Standards/` 3. Load this playbook plus `Playbook_Instructions_(General-and-Cassidy).md` and `Playbook_Knowledge.md` 4. Confirm "full file return" + metadata update plan 5. Identify which formula/pattern applies (use decision tree in Phase 1) 6. Confirm platform selection (use decision tree in Phase 1) 7. Verify golden rule compliance: SIMPLE, PREDICTABLE, SYSTEMATIC

*Do not begin drafting until all seven checks above are green.*

**This systematic approach ensures:**

- ✅ No missed steps (checklist prevents errors)
- ✅ Consistent quality (same process every time)
- ✅ Predictable outcomes (clear decision trees)
- ✅ Product-grade results (systematic validation)
---

## Cursor Rules vs Playbooks (CLARITY)

**Relationship:**

- **Playbooks:** Comprehensive source of truth, detailed guidance, all platforms, reference documents
- **Cursor Rules:** Lightweight enforcement, critical elements, automatic application, quick reference
**When to Use:**

- **Playbook:** Reference for complete workflow, detailed guidance, platform-specific setup, comprehensive understanding
- **Cursor Rule:** Automatic enforcement when creating/editing assistants in Cursor, ensures critical elements are included
**Key Distinction:**

- **Playbook** = Comprehensive guide (read for understanding, complete workflow, all platforms)
- **Cursor Rule** = Automatic enforcement (applies when working in Cursor, ensures critical elements like regulatory compliance, PRD, naming conventions)
**Cursor Rule Location:**

- `.cursor/rules/assistant-development.mdc` - Applies automatically to all files when creating/editing assistants in Cursor
**What This Means:**

- When working in Cursor, the rule automatically enforces critical elements (regulatory compliance, PRD, naming conventions)
- When you need detailed guidance or platform-specific setup, reference this playbook
- The rule ensures you never skip critical elements; the playbook provides comprehensive workflow details
---

## System-Level Requirements (MANDATORY)

**All copilots must inherit from system-level standards:**

### Required System Standards

**For Cassidy/end-user copilots:**

- **File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Location:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`
- **Implementation:** Upload to **System** collection in Cassidy Knowledge Base, attach to every assistant
- **Reference in Instructions:** `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
**For CustomGPT/Gemini:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing rules)
- **Implementation:** Upload to Knowledge
- **Reference in Instructions:** `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**For Cursor/development:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
- **Location:** `System/1_Governance/Standards/`
### Inheritance Rules

- ✅ **ALWAYS include** System Dependencies header at top of Instructions file (after frontmatter)
- ✅ **ALWAYS reference** correct system standards file for platform
- ✅ **ALWAYS maintain** consistency with system behavioral rules
- ✅ **ALWAYS adapt** for copilot's unique requirements (flexibility principle)
**Key Distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
---

## When Editing an Existing Copilot

### Pre-Edit Checklist

1. **Check system-level dependencies are included**    - Verify System Dependencies header is present at top of Instructions file (after frontmatter)    - Confirm correct system standards file is referenced for platform:      - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`      - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`    - Check for any missing system requirements

2. **Verify System Dependencies header is at top**    - Must be first section after frontmatter    - Format: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` (Cassidy)    - Format: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` (CustomGPT/Gemini)

3. **Review similar copilots for patterns**    - Check copilots in same department    - Review copilots with similar functionality    - Identify proven patterns to maintain consistency

4. **Maintain consistency with tone and behavioral rules**    - Follow system standards    - Keep tone consistent across copilots    - Ensure behavioral rules are enforced

5. **Adapt freely for unique requirements**    - Customize routing logic if needed    - Adjust output format for specific use cases    - Extend beyond baseline when required

### Editing Workflow

``` 1. Load copilot Instructions file 2. Check system-level dependencies (System Dependencies header present?) 3. Verify System Dependencies header at top (after frontmatter) 4. Review similar copilots for patterns 5. Make edits while maintaining system standards 6. Test changes 7. Deploy when ready ```

---

## When Creating a New Copilot

### Phase 0: Knowledge Capture (30-60 minutes)

**Purpose:** Systematically identify, gather, and structure knowledge before building the copilot.

**See:** `Template_Copilot-Creation-Workflow.md` for detailed methodology.

#### Step 1: Identify Knowledge Sources

**What to Capture:**

- **SOPs and procedures** - How work gets done
- **Policy documents** - Rules and regulations
- **Reference materials** - FAQs, guides, templates
- **Workflow documentation** - Step-by-step processes
- **Common scenarios** - Typical use cases and edge cases
- **Escalation paths** - Who to contact when knowledge gaps exist
**Where to Find It:**

- Existing documentation (SharePoint, Notion, Google Drive)
- Subject matter experts (interviews, walkthroughs)
- Current processes (observe workflows)
- Historical cases (past examples, tickets)
#### Step 2: Categorize Knowledge

**Structure by Priority:** 1. **Core knowledge** - Essential for copilot function (Hub_ files) 2. **Reference knowledge** - Supporting materials (REF_ files) 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure.

### Phase 1: Select Formula (Starting Point - DECISION TREE)

**Important:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

**Formula Selection Decision Tree (SYSTEMATIC):**

**Question 1: Knowledge base size?**

- **Small (1-5 files):** → Formula 1: Simple Retrieval
- **Large (6+ files):** → Continue to Question 2
**Question 2: Need routing/complex workflows?**

- **Yes:** → Formula 2: Complex Retrieval
- **No:** → Continue to Question 3
**Question 3: Need external integrations/actions?**

- **Yes:** → Formula 3: Action-Based
- **No:** → Formula 1: Simple Retrieval
**Question 4: Need both retrieval AND actions?**

- **Yes:** → Formula 4: Hybrid (combine Formula 2 + 3)
**Formula Reference Table:**

| Formula | Use Case | Example | Platform | |---------|----------|---------|----------| | **Formula 1: Simple Retrieval** | Small knowledge base (1-5 files), simple queries | Brand Copilot | Any | | **Formula 2: Complex Retrieval** | Large knowledge base (6+ files), complex workflows, routing | CS Onboarding | Any | | **Formula 3: Action-Based** | External integrations, automations | Next Actions | Any | | **Formula 4: Hybrid** | Research + Actions (combine retrieval + integrations) | TBD | Any |

**Platform Selection Decision Tree (SYSTEMATIC):**

**Question 1: Primary use case?**

- **Internal team use, RAG knowledge base:** → Cassidy (default)
- **External client-facing, file uploads:** → Continue to Question 2
**Question 2: File count?**

- **≤10 files:** → Gemini
- **11-20 files:** → ChatGPT
- **>20 files:** → Cassidy (RAG, no file limit)
**Question 3: Need multiple platforms?**

- **Yes:** → Create platform folders, maintain separate Instructions files
- **No:** → Single platform, no platform folder needed
**Remember:** The formula gives you a starting structure. You'll customize it based on your copilot's unique requirements.

### Phase 2: Create Project Structure

#### Step 1: Create Copilot Folder

**Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/`

**Naming Convention:** `[Dept]_[Copilot-Name]`

- Department prefix FIRST (e.g., `MK_`, `BD_`, `CS_`, `HR_`)
- Copilot name follows (e.g., `SM_Linkedin-Posts-Assistant`, `Newsletter-Copywriter`)
- Use underscores to separate dept prefix, hyphens within copilot name
**Examples:**

- ✅ `MK_SM_Linkedin-Posts-Assistant`
- ✅ `MK_SM_Newsletter-Copywriter`
- ✅ `BD_Sales-Trainee`
- ❌ `Newsletter-Wire` (missing dept prefix)
**See:** `Playbook_File-Management.md` for complete folder structure rules.

#### Step 2: Create Subfolders

**Required:**

- `Working-Files/` - For analysis, recommendations, drafts (create if doesn't exist)
**Optional (based on formula):**

- `Product-Docs/` - For PRDs, briefs, strategic docs
- `Knowledge/` - For copilot-specific knowledge files
- `[Platform]/` - Only if copilot exists on multiple platforms (Cassidy, CustomGPT)
**Note:** Platform folders are OPTIONAL. Cassidy is default - files go directly in copilot folder unless multiple platforms exist.

### Phase 3: Build Instructions File

#### Step 1: Start from System-Level Requirements

**MANDATORY:** Include System Dependencies header at top of Instructions file (after frontmatter)

**For Cassidy:**

- Reference: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
- Upload `KNW_System_Communication-and-Behavior-Standards.md` to **System** collection in Cassidy Knowledge Base
- Attach **System** collection to assistant
**For CustomGPT/Gemini:**

- Reference: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
- Upload `System_XBTO-Copilot-Standards.md` to Knowledge
#### Step 2: Select Baseline Based on Formula

**Formula 1 (Simple Retrieval):**

- Baseline: Brand Copilot
- Pattern: Pure retrieval, simple queries
- Customize: Knowledge structure, output format
**Formula 2 (Complex Retrieval):**

- Baseline: CS Onboarding Copilot
- Pattern: Retrieval with routing, complex workflows
- Customize: Routing logic, handoff instructions, knowledge organization
**Formula 3 (Action-Based):**

- Baseline: Next Actions Copilot
- Pattern: External integrations, automations
- Customize: API schemas, action definitions, integration logic
**Formula 4 (Hybrid):**

- Start with Formula 2, then add Formula 3 components
- Combine retrieval patterns with action capabilities
#### Step 3: Customize for Unique Requirements

**Adapt freely based on copilot's needs:**

- Customize routing logic if needed
- Adjust output format for specific use cases
- Modify knowledge structure as required
- Extend beyond baseline when necessary
**Remember:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

#### Step 4: Build Complete Instructions File Structure (CRITICAL)

**MANDATORY ORDER (after frontmatter):** 1. **System Dependencies** (MUST be first section)    - Cassidy: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`    - CustomGPT/Gemini: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` 2. **Your Role** (1-2 sentences: What is this copilot? Who is it for?) 3. **Core Philosophy** (2-4 sentences: The big idea that drives behavior) 4. **Knowledge Base Structure** (REQUIRED - list all knowledge files with 1-line descriptions) 5. **Response Protocol** (REQUIRED - define how copilot responds in different scenarios) 6. **What You DON'T Do (Critical)** (REQUIRED - "Never Invent" rule) 7. **Tone & Style** (REQUIRED) 8. **Example Responses** (REQUIRED - 2-3 SHORT examples, not 5+ long examples) 9. **Routing/Handoff Logic** (if applicable)

**Character Limits (CRITICAL):**

- Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum
- Cassidy: ≤ 24,000 tokens (check in Cassidy UI)
- Always check character count: `wc -c Instructions_*.md`
**Elements to AVOID:**

- ❌ Key Contacts List (move to Knowledge file)
- ❌ Detailed Policy Information (summarize in Instructions, full policies in Knowledge)
- ❌ Long Examples Section (5+ full Q&A examples → use 2-3 short examples)
- ❌ Special Scenarios Section (integrate into Response Protocol)
**See:** `Playbook_Instructions_(General-and-Cassidy).md` for complete instructions file structure, character limits, and mandatory elements.

### Phase 4: Build Knowledge Files

#### Step 1: Create Knowledge Structure

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**File Naming:**

- `KNW_[Dept]_[Topic].md` - Core knowledge files
- `REF_[Dept]_[Topic].pdf` - Reference files (PDFs)
**Master Retrieval File (PLATFORM-SPECIFIC):**

**For CustomGPT/Gemini (file uploads):**

- `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md` - Routing brain for knowledge retrieval
- **MANDATORY if 3+ knowledge files**
- **CRITICAL for copilots with 8+ knowledge files** (e.g., HR, CS, RC)
- Must be uploaded as file #1 (Gemini) or file #2 (ChatGPT) for optimal routing
- Speeds up retrieval, improves accuracy, reduces hallucination
- See `Playbook_Knowledge.md` for complete Master Retrieval structure (11 required sections)
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- No Master Retrieval file required
- Focus on organizing knowledge into logical collections instead
#### Step 2: Organize by Priority

1. **Core knowledge** - Essential for copilot function 2. **Reference knowledge** - Supporting materials 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

#### Step 3: Create Master Retrieval File (PLATFORM-SPECIFIC)

**For CustomGPT/Gemini (file uploads):**

- **MANDATORY if 3+ knowledge files, CRITICAL if 8+ knowledge files**
**File Naming:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Required Sections (11 total):** 1. Purpose 2. Canonical Knowledge Files (Exact Names) 3. Retrieval Folder Order (Priority Logic) 4. Retrieval Logic (Step-by-Step) 5. High-Value Anchors (Quick-Jump References) 6. Intent Shortcuts (Common Queries → Routes) 7. Guardrails (Apply in Every Response) 8. Escalation Contacts 9. Fitness-for-Use Notes 10. Maintenance Tips 11. Change Log

**Upload Priority:**

- Gemini: File #1 (most important)
- ChatGPT: File #2 (after System-Standards.md)
**When Most Critical:**

- ✅ Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- ✅ Copilots with complex routing logic
- ✅ Copilots with jurisdiction-specific nuances
- ✅ Copilots where speed matters
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- Focus on organizing knowledge into logical collections (System, Department, etc.)
- No Master Retrieval file required
**See:** `Playbook_Knowledge.md` for complete Master Retrieval structure and examples.

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure and formatting.

### Phase 5: Testing & Validation

#### Step 1: Validate System Requirements

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform:
  - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`   - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`

- ✅ System behavioral rules enforced
- ✅ Consistency with similar copilots
#### Step 2: Validate Instructions File

- ✅ Character limits respected:
  - Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum   - Cassidy: ≤ 24,000 tokens (check in Cassidy UI)

- ✅ System Dependencies header at top (after frontmatter)
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
- ✅ "Never Invent" rule included (critical guardrail)
- ✅ Knowledge Base Structure section lists all files
- ✅ Response Protocol defined for different scenarios
- ✅ 2-3 SHORT example responses (not 5+ long examples)
#### Step 3: Validate Knowledge Files

- ✅ All knowledge files properly formatted:
  - Frontmatter with File-Type, Department, Topic, Description   - No H1 titles (start at H2)   - Bold 1-2 word anchors for scannability   - Paragraphs 3-5 lines max   - Quick Links section (for company-wide copilots)   - Reference Documents section (if PDFs referenced)

- ✅ Master Retrieval file created (if 3+ knowledge files):
  - 11 required sections (Purpose, Canonical Files, Retrieval Logic, etc.)   - High-Value Anchors with section references   - Intent Shortcuts table   - Upload as file #1 (Gemini) or file #2 (ChatGPT)

- ✅ Knowledge sources cited
- ✅ Archive folders excluded from indexing (`Working-Files/`, `Z_Inputs/`)
#### Step 4: Test Logic (Cursor)

**Before deploying, test in Cursor:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test scenarios:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
#### Step 5: Deploy and Validate

**Deploy to platform:**

- Cassidy (default)
- CustomGPT (if applicable)
- Gemini (if applicable)
**Final validation:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

---

### Phase 6: Create PRD (Product Requirements Document) (MANDATORY)

**Purpose:** Create the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide. The PRD is the single source of truth for what the assistant does and how it's configured.

**When:** After assistant Instructions file is created, validated, and deployed (Step 9 in copilot development workflow)

**Location:** Same folder as Instructions file (NOT in Working-Files)

- **Single Platform (Cassidy only):** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Multi-Platform:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
#### Step 1: Create PRD from Template

**Template Reference:** `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md`

**Note:** The recommendation document is the working document (iterative back-and-forth in chat). The PRD is the final output that captures everything.

**Required Sections (MANDATORY):**

- Executive Summary
- Objective
- Problem Statement
- Solution
- Workflow (with diagram and step-by-step breakdown)
- Knowledge Base (NEW vs EXISTING files documented)
- Requirements
- Architecture
- Key Features
- Anti-Patterns
- Suggested Automation
- Expected Impact
- Success Metrics
- Cassidy Setup Guide (embedded in PRD)
#### Step 2: Document Knowledge Base Structure

**MANDATORY: Knowledge Base Section**

The PRD must include a Knowledge Base section that distinguishes:

- **NEW knowledge files created** for this assistant (traceability)
- **EXISTING knowledge files consulted** (reusability)
**Format:** ```markdown

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

- `KNW_[Dept]_[Topic]_[Name].md` - [Purpose, why created for this assistant]
**Existing Knowledge Files Consulted:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- [Other existing files]
**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section. ```

#### Step 3: Validate PRD Completeness

**PRD Validation Checklist:**

- ✅ All required sections present (see Step 1)
- ✅ Knowledge Base section distinguishes NEW vs EXISTING files
- ✅ Workflow section has diagram + step-by-step breakdown
- ✅ Setup Guide is complete (Step 1: Create Blank Assistant, Step 2: Basic Settings with Assistant Name and Description, model, temperature, knowledge collections, tools, deployments)
- ✅ Naming convention correct: `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- ✅ Location correct (next to Instructions file, NOT in Working-Files)
- ✅ File includes frontmatter (File-Type, Source-Type, Last-Updated, Owner, Status)
**Cassidy Setup Guide Must Include:**

- ✅ Step 1: Create Blank Assistant (navigate to Cassidy, select "Create a blank assistant (advanced)")
- ✅ Step 2: Basic Settings (Assistant Name, Assistant Description - short and punchy, Assistant Icon, Base Model, Advanced Model Settings)
- ✅ Model Selection (model choice + rationale + alternatives considered)
- ✅ Temperature (setting + rationale)
- ✅ Knowledge Base Collections (list of collections + key files + why required)
- ✅ Tools (active tools + purpose + why required/optional)
- ✅ External Deployments (current status + available options + future considerations)
**Reference Examples:**

- `PRD_MK_SEO_Copywriter_v1_2025-12-02.md`
- `PRD_MK_SM_Newsletter-Copywriter_v1_2025-12-02.md`
- `PRD_MK_SEO_Keyword-Research-Assistant_v1_2025-12-02.md`
- `PRD_MK_SM_LinkedIn-Posts-Assistant_v1_2025-12-02.md`
**See:** `.cursor/rules/file-management.mdc` for complete PRD rules and naming conventions.

---

## Flexibility Principle

### Core Principle

**Formulas are starting points, not rigid templates.**

### What Formulas Provide

- ✅ Proven patterns to start from
- ✅ Common components to consider
- ✅ Baseline structure to adapt
### What Formulas Do NOT Do

- ❌ Dictate exact structure (adapt as needed)
- ❌ Force rigid compliance (customize for your needs)
- ❌ Replace judgment (use your expertise)
### When to Deviate

- If your copilot needs unique routing logic → add it
- If your output format needs customization → adapt it
- If your knowledge structure is different → modify it
- If obvious requirements aren't covered → extend it
### The Goal

Use formulas to speed up creation, not constrain creativity. Adapt freely based on your copilot's unique requirements.

---

## Knowledge Base Management

### Knowledge File Locations

**Retrieval Sources:**

- `[Brand]/1_Knowledge Base/[Dept]/` - Department knowledge files
- `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Knowledge/` - Copilot-specific knowledge
**Excluded from Indexing:**

- `Working-Files/` folders (archive, drafts)
- `Z_Inputs/` folders (raw input materials)
- Any folder with `Archive` or `Z_` prefix
### Knowledge File Naming

**Format:** `[Prefix]_[Dept]_[Topic].md`

**Prefixes:**

- `KNW_` = Knowledge file (core content)
- `REF_` = Reference file (supporting docs, often PDFs)
- `Hub_` = Hub/master retrieval file (index of knowledge)
**Examples:**

- ✅ `KNW_HR_Benefits-and-Compensation.md`
- ✅ `REF_HR_ADGM-Data-Protection-Regulations-2021.pdf`
- ✅ `KNW_BD_Master-Retrieval-BD-Trainee.md`
### Citing Knowledge Sources

**MANDATORY:** Always cite knowledge sources when referencing SOPs or procedures.

**Format:** ```markdown See: `KNW_[Dept]_[Topic].md` for [description] ```

**Example:** ```markdown See: `KNW_HR_Benefits-and-Compensation.md` for complete benefits policy details. ```

**See:** `Playbook_Knowledge.md` for complete knowledge file structure and formatting rules.

---

## Testing & Validation

### Pre-Deployment Testing

#### 1. System Requirements Validation

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform
- ✅ System behavioral rules enforced
#### 2. Instructions File Validation

- ✅ Character limits respected
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
#### 3. Knowledge File Validation

- ✅ All knowledge files properly formatted
- ✅ Master retrieval file complete
- ✅ Knowledge sources cited
- ✅ Archive folders excluded
#### 4. Logic Testing (Cursor)

**Test scenarios in Cursor before deploying:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
### Deployment Validation

**After deploying to platform:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

### OpenAPI Schema Validation

**If action-based copilot (Formula 3):**

- ✅ Validate OpenAPI schemas before suggesting changes
- ✅ Test API endpoints
- ✅ Verify action definitions
- ✅ Check integration logic
### Routing Logic Validation

**If complex retrieval copilot (Formula 2):**

- ✅ Check for proper routing logic
- ✅ Verify handoff instructions are clear and actionable
- ✅ Test escalation paths
- ✅ Confirm knowledge gaps handled properly
---

## Context Awareness

### Always Reference System Files

**When editing any copilot:**

- Always reference system-level files in `System/1_Governance/`
- When modifying copilot instructions, ensure inheritance from system requirements
- Maintain consistency with existing copilot patterns
### System Files to Reference

1. **System Standards Files:**    - **For Cassidy/end-user:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`    - **For CustomGPT/Gemini:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`    - **For Cursor/development:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`

2. **`System/1_Governance/Playbooks/`**    - `Playbook_File-Management.md` (folder structure, naming)    - `Playbook_Instructions_(General-and-Cassidy).md` (instructions structure)    - `Playbook_Knowledge.md` (knowledge file structure)    - `Playbook_Deployment-Validation.md` (validation checklist)

3. **`System/1_Governance/References/`**    - `REFERENCE_Complete-Folder-Taxonomy_2025-11-27.md` (folder structure reference)

### Maintaining Consistency

**When editing:**

- Review similar copilots for patterns
- Maintain consistency with tone and behavioral rules
- Adapt freely for unique requirements
- Extend beyond baseline when required
**When creating:**

- Start from system-level requirements
- Select formula as starting point
- Include System Dependencies header at top of Instructions file
- Follow existing folder structure
- Customize for copilot's unique specificities
---

## Quick Reference: Cursor Workflow

### Essential Commands

**Working on a Copilot:** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files:** ``` @Knowledge Create KNW_[Dept]_[Topic].md based on [sources] ```

**Building Master Retrieval:** ``` @Knowledge Create KNW_[Dept]_Master-Retrieval-[Copilot].md following Brand Copilot pattern ```

**Testing Logic:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **Platform = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 platform iterations)
- **New**: 1.5-3 hours per copilot (Cursor development)
- **Savings**: 50-60% faster
### When to Use What

**Use Cursor For:**

- Creating/editing instructions
- Building knowledge files
- Creating master retrieval files
- Writing/updating schemas
- Testing logic and scenarios
- Iterating on improvements
**Use Platform For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

## Related Playbooks

- `Playbook_File-Management.md` - Folder structure, naming conventions
- `Playbook_Instructions_(General-and-Cassidy).md` - Instructions file structure
- `Playbook_Knowledge.md` - Knowledge file structure and formatting
- `Playbook_Deployment-Validation.md` - Validation checklist
- `Playbook_Platform-Selection.md` - Platform selection guidance
---

## Templates

**Starter prompts** available in `/System/2_Assets/Templates/Starter-Prompts/`:

- `Template_Starter-Prompt_BD-Trainee-Copilot.md`
- `Template_Starter-Prompt_General-Onboarding-Copilot.md`
**Workflow templates:**

- `Template_Copilot-Creation-Workflow.md` - Complete workflow guide
- `Template_Copilot-Product-Workflow-Guide.md` - Product workflow (Brief → PRD → Spec)
- `Template_Copilot-Folder-Structure-Standard.md` - Folder structure reference
---

**This playbook aligns with `.cursor/rules/copilot-development.mdc` for AI enforcement.**

**Last Updated:** November 29, 2025

**Purpose:** How to develop, edit, and maintain copilots following system standards

**Governs:** Copilot creation workflow, editing procedures, knowledge management, testing

**Builds:** Complete copilots from initial brief to deployment

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every copilot must follow:**

- **SIMPLE** - No unnecessary complexity, clear structure
- **PREDICTABLE** - Consistent patterns, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, automated checks
**This playbook enforces the golden rule through:**

- Systematic step-by-step process
- Clear decision trees
- Automated validation checkpoints
- Standardized file structures
- Predictable naming conventions
- Platform-specific guidance (Cassidy vs CustomGPT/Gemini)
---

## Standards Pre-Flight (RUN BEFORE ANY WORK - SYSTEMATIC)

Reference: `System-Standards_Enforcement-Protocol.md`

**Pre-Flight Checklist (MANDATORY):** 1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers 2. Load system-level requirements from `System/1_Governance/Standards/` 3. Load this playbook plus `Playbook_Instructions_(General-and-Cassidy).md` and `Playbook_Knowledge.md` 4. Confirm "full file return" + metadata update plan 5. Identify which formula/pattern applies (use decision tree in Phase 1) 6. Confirm platform selection (use decision tree in Phase 1) 7. Verify golden rule compliance: SIMPLE, PREDICTABLE, SYSTEMATIC

*Do not begin drafting until all seven checks above are green.*

**This systematic approach ensures:**

- ✅ No missed steps (checklist prevents errors)
- ✅ Consistent quality (same process every time)
- ✅ Predictable outcomes (clear decision trees)
- ✅ Product-grade results (systematic validation)
---

## Cursor Rules vs Playbooks (CLARITY)

**Relationship:**

- **Playbooks:** Comprehensive source of truth, detailed guidance, all platforms, reference documents
- **Cursor Rules:** Lightweight enforcement, critical elements, automatic application, quick reference
**When to Use:**

- **Playbook:** Reference for complete workflow, detailed guidance, platform-specific setup, comprehensive understanding
- **Cursor Rule:** Automatic enforcement when creating/editing assistants in Cursor, ensures critical elements are included
**Key Distinction:**

- **Playbook** = Comprehensive guide (read for understanding, complete workflow, all platforms)
- **Cursor Rule** = Automatic enforcement (applies when working in Cursor, ensures critical elements like regulatory compliance, PRD, naming conventions)
**Cursor Rule Location:**

- `.cursor/rules/assistant-development.mdc` - Applies automatically to all files when creating/editing assistants in Cursor
**What This Means:**

- When working in Cursor, the rule automatically enforces critical elements (regulatory compliance, PRD, naming conventions)
- When you need detailed guidance or platform-specific setup, reference this playbook
- The rule ensures you never skip critical elements; the playbook provides comprehensive workflow details
---

## System-Level Requirements (MANDATORY)

**All copilots must inherit from system-level standards:**

### Required System Standards

**For Cassidy/end-user copilots:**

- **File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Location:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`
- **Implementation:** Upload to **System** collection in Cassidy Knowledge Base, attach to every assistant
- **Reference in Instructions:** `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
**For CustomGPT/Gemini:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing rules)
- **Implementation:** Upload to Knowledge
- **Reference in Instructions:** `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**For Cursor/development:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
- **Location:** `System/1_Governance/Standards/`
### Inheritance Rules

- ✅ **ALWAYS include** System Dependencies header at top of Instructions file (after frontmatter)
- ✅ **ALWAYS reference** correct system standards file for platform
- ✅ **ALWAYS maintain** consistency with system behavioral rules
- ✅ **ALWAYS adapt** for copilot's unique requirements (flexibility principle)
**Key Distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
---

## When Editing an Existing Copilot

### Pre-Edit Checklist

1. **Check system-level dependencies are included**    - Verify System Dependencies header is present at top of Instructions file (after frontmatter)    - Confirm correct system standards file is referenced for platform:      - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`      - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`    - Check for any missing system requirements

2. **Verify System Dependencies header is at top**    - Must be first section after frontmatter    - Format: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` (Cassidy)    - Format: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` (CustomGPT/Gemini)

3. **Review similar copilots for patterns**    - Check copilots in same department    - Review copilots with similar functionality    - Identify proven patterns to maintain consistency

4. **Maintain consistency with tone and behavioral rules**    - Follow system standards    - Keep tone consistent across copilots    - Ensure behavioral rules are enforced

5. **Adapt freely for unique requirements**    - Customize routing logic if needed    - Adjust output format for specific use cases    - Extend beyond baseline when required

### Editing Workflow

``` 1. Load copilot Instructions file 2. Check system-level dependencies (System Dependencies header present?) 3. Verify System Dependencies header at top (after frontmatter) 4. Review similar copilots for patterns 5. Make edits while maintaining system standards 6. Test changes 7. Deploy when ready ```

---

## When Creating a New Copilot

### Phase 0: Knowledge Capture (30-60 minutes)

**Purpose:** Systematically identify, gather, and structure knowledge before building the copilot.

**See:** `Template_Copilot-Creation-Workflow.md` for detailed methodology.

#### Step 1: Identify Knowledge Sources

**What to Capture:**

- **SOPs and procedures** - How work gets done
- **Policy documents** - Rules and regulations
- **Reference materials** - FAQs, guides, templates
- **Workflow documentation** - Step-by-step processes
- **Common scenarios** - Typical use cases and edge cases
- **Escalation paths** - Who to contact when knowledge gaps exist
**Where to Find It:**

- Existing documentation (SharePoint, Notion, Google Drive)
- Subject matter experts (interviews, walkthroughs)
- Current processes (observe workflows)
- Historical cases (past examples, tickets)
#### Step 2: Categorize Knowledge

**Structure by Priority:** 1. **Core knowledge** - Essential for copilot function (Hub_ files) 2. **Reference knowledge** - Supporting materials (REF_ files) 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure.

**Last Updated:** November 29, 2025

**Purpose:** How to develop, edit, and maintain copilots following system standards

**Governs:** Copilot creation workflow, editing procedures, knowledge management, testing

**Builds:** Complete copilots from initial brief to deployment

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every copilot must follow:**

- **SIMPLE** - No unnecessary complexity, clear structure
- **PREDICTABLE** - Consistent patterns, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, automated checks
**This playbook enforces the golden rule through:**

- Systematic step-by-step process
- Clear decision trees
- Automated validation checkpoints
- Standardized file structures
- Predictable naming conventions
- Platform-specific guidance (Cassidy vs CustomGPT/Gemini)
---

## Standards Pre-Flight (RUN BEFORE ANY WORK - SYSTEMATIC)

Reference: `System-Standards_Enforcement-Protocol.md`

**Pre-Flight Checklist (MANDATORY):** 1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers 2. Load system-level requirements from `System/1_Governance/Standards/` 3. Load this playbook plus `Playbook_Instructions_(General-and-Cassidy).md` and `Playbook_Knowledge.md` 4. Confirm "full file return" + metadata update plan 5. Identify which formula/pattern applies (use decision tree in Phase 1) 6. Confirm platform selection (use decision tree in Phase 1) 7. Verify golden rule compliance: SIMPLE, PREDICTABLE, SYSTEMATIC

*Do not begin drafting until all seven checks above are green.*

**This systematic approach ensures:**

- ✅ No missed steps (checklist prevents errors)
- ✅ Consistent quality (same process every time)
- ✅ Predictable outcomes (clear decision trees)
- ✅ Product-grade results (systematic validation)
---

## Cursor Rules vs Playbooks (CLARITY)

**Relationship:**

- **Playbooks:** Comprehensive source of truth, detailed guidance, all platforms, reference documents
- **Cursor Rules:** Lightweight enforcement, critical elements, automatic application, quick reference
**When to Use:**

- **Playbook:** Reference for complete workflow, detailed guidance, platform-specific setup, comprehensive understanding
- **Cursor Rule:** Automatic enforcement when creating/editing assistants in Cursor, ensures critical elements are included
**Key Distinction:**

- **Playbook** = Comprehensive guide (read for understanding, complete workflow, all platforms)
- **Cursor Rule** = Automatic enforcement (applies when working in Cursor, ensures critical elements like regulatory compliance, PRD, naming conventions)
**Cursor Rule Location:**

- `.cursor/rules/assistant-development.mdc` - Applies automatically to all files when creating/editing assistants in Cursor
**What This Means:**

- When working in Cursor, the rule automatically enforces critical elements (regulatory compliance, PRD, naming conventions)
- When you need detailed guidance or platform-specific setup, reference this playbook
- The rule ensures you never skip critical elements; the playbook provides comprehensive workflow details
---

## System-Level Requirements (MANDATORY)

**All copilots must inherit from system-level standards:**

### Required System Standards

**For Cassidy/end-user copilots:**

- **File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Location:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`
- **Implementation:** Upload to **System** collection in Cassidy Knowledge Base, attach to every assistant
- **Reference in Instructions:** `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
**For CustomGPT/Gemini:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing rules)
- **Implementation:** Upload to Knowledge
- **Reference in Instructions:** `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**For Cursor/development:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
- **Location:** `System/1_Governance/Standards/`
### Inheritance Rules

- ✅ **ALWAYS include** System Dependencies header at top of Instructions file (after frontmatter)
- ✅ **ALWAYS reference** correct system standards file for platform
- ✅ **ALWAYS maintain** consistency with system behavioral rules
- ✅ **ALWAYS adapt** for copilot's unique requirements (flexibility principle)
**Key Distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
---

## When Editing an Existing Copilot

### Pre-Edit Checklist

1. **Check system-level dependencies are included**    - Verify System Dependencies header is present at top of Instructions file (after frontmatter)    - Confirm correct system standards file is referenced for platform:      - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`      - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`    - Check for any missing system requirements

2. **Verify System Dependencies header is at top**    - Must be first section after frontmatter    - Format: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` (Cassidy)    - Format: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` (CustomGPT/Gemini)

3. **Review similar copilots for patterns**    - Check copilots in same department    - Review copilots with similar functionality    - Identify proven patterns to maintain consistency

4. **Maintain consistency with tone and behavioral rules**    - Follow system standards    - Keep tone consistent across copilots    - Ensure behavioral rules are enforced

5. **Adapt freely for unique requirements**    - Customize routing logic if needed    - Adjust output format for specific use cases    - Extend beyond baseline when required

### Editing Workflow

``` 1. Load copilot Instructions file 2. Check system-level dependencies (System Dependencies header present?) 3. Verify System Dependencies header at top (after frontmatter) 4. Review similar copilots for patterns 5. Make edits while maintaining system standards 6. Test changes 7. Deploy when ready ```

---

## When Creating a New Copilot

### Phase 0: Knowledge Capture (30-60 minutes)

**Purpose:** Systematically identify, gather, and structure knowledge before building the copilot.

**See:** `Template_Copilot-Creation-Workflow.md` for detailed methodology.

#### Step 1: Identify Knowledge Sources

**What to Capture:**

- **SOPs and procedures** - How work gets done
- **Policy documents** - Rules and regulations
- **Reference materials** - FAQs, guides, templates
- **Workflow documentation** - Step-by-step processes
- **Common scenarios** - Typical use cases and edge cases
- **Escalation paths** - Who to contact when knowledge gaps exist
**Where to Find It:**

- Existing documentation (SharePoint, Notion, Google Drive)
- Subject matter experts (interviews, walkthroughs)
- Current processes (observe workflows)
- Historical cases (past examples, tickets)
#### Step 2: Categorize Knowledge

**Structure by Priority:** 1. **Core knowledge** - Essential for copilot function (Hub_ files) 2. **Reference knowledge** - Supporting materials (REF_ files) 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure.

**Last Updated:** November 29, 2025

**Purpose:** How to develop, edit, and maintain copilots following system standards

**Governs:** Copilot creation workflow, editing procedures, knowledge management, testing

**Builds:** Complete copilots from initial brief to deployment

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every copilot must follow:**

- **SIMPLE** - No unnecessary complexity, clear structure
- **PREDICTABLE** - Consistent patterns, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, automated checks
**This playbook enforces the golden rule through:**

- Systematic step-by-step process
- Clear decision trees
- Automated validation checkpoints
- Standardized file structures
- Predictable naming conventions
- Platform-specific guidance (Cassidy vs CustomGPT/Gemini)
---

## Standards Pre-Flight (RUN BEFORE ANY WORK - SYSTEMATIC)

Reference: `System-Standards_Enforcement-Protocol.md`

**Pre-Flight Checklist (MANDATORY):** 1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers 2. Load system-level requirements from `System/1_Governance/Standards/` 3. Load this playbook plus `Playbook_Instructions_(General-and-Cassidy).md` and `Playbook_Knowledge.md` 4. Confirm "full file return" + metadata update plan 5. Identify which formula/pattern applies (use decision tree in Phase 1) 6. Confirm platform selection (use decision tree in Phase 1) 7. Verify golden rule compliance: SIMPLE, PREDICTABLE, SYSTEMATIC

*Do not begin drafting until all seven checks above are green.*

**This systematic approach ensures:**

- ✅ No missed steps (checklist prevents errors)
- ✅ Consistent quality (same process every time)
- ✅ Predictable outcomes (clear decision trees)
- ✅ Product-grade results (systematic validation)
---

## Cursor Rules vs Playbooks (CLARITY)

**Relationship:**

- **Playbooks:** Comprehensive source of truth, detailed guidance, all platforms, reference documents
- **Cursor Rules:** Lightweight enforcement, critical elements, automatic application, quick reference
**When to Use:**

- **Playbook:** Reference for complete workflow, detailed guidance, platform-specific setup, comprehensive understanding
- **Cursor Rule:** Automatic enforcement when creating/editing assistants in Cursor, ensures critical elements are included
**Key Distinction:**

- **Playbook** = Comprehensive guide (read for understanding, complete workflow, all platforms)
- **Cursor Rule** = Automatic enforcement (applies when working in Cursor, ensures critical elements like regulatory compliance, PRD, naming conventions)
**Cursor Rule Location:**

- `.cursor/rules/assistant-development.mdc` - Applies automatically to all files when creating/editing assistants in Cursor
**What This Means:**

- When working in Cursor, the rule automatically enforces critical elements (regulatory compliance, PRD, naming conventions)
- When you need detailed guidance or platform-specific setup, reference this playbook
- The rule ensures you never skip critical elements; the playbook provides comprehensive workflow details
---

## System-Level Requirements (MANDATORY)

**All copilots must inherit from system-level standards:**

### Required System Standards

**For Cassidy/end-user copilots:**

- **File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Location:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`
- **Implementation:** Upload to **System** collection in Cassidy Knowledge Base, attach to every assistant
- **Reference in Instructions:** `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
**For CustomGPT/Gemini:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing rules)
- **Implementation:** Upload to Knowledge
- **Reference in Instructions:** `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**For Cursor/development:**

- **File:** `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
- **Location:** `System/1_Governance/Standards/`
### Inheritance Rules

- ✅ **ALWAYS include** System Dependencies header at top of Instructions file (after frontmatter)
- ✅ **ALWAYS reference** correct system standards file for platform
- ✅ **ALWAYS maintain** consistency with system behavioral rules
- ✅ **ALWAYS adapt** for copilot's unique requirements (flexibility principle)
**Key Distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
---

## When Editing an Existing Copilot

### Pre-Edit Checklist

1. **Check system-level dependencies are included**    - Verify System Dependencies header is present at top of Instructions file (after frontmatter)    - Confirm correct system standards file is referenced for platform:      - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`      - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`    - Check for any missing system requirements

2. **Verify System Dependencies header is at top**    - Must be first section after frontmatter    - Format: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` (Cassidy)    - Format: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` (CustomGPT/Gemini)

3. **Review similar copilots for patterns**    - Check copilots in same department    - Review copilots with similar functionality    - Identify proven patterns to maintain consistency

4. **Maintain consistency with tone and behavioral rules**    - Follow system standards    - Keep tone consistent across copilots    - Ensure behavioral rules are enforced

5. **Adapt freely for unique requirements**    - Customize routing logic if needed    - Adjust output format for specific use cases    - Extend beyond baseline when required

### Editing Workflow

``` 1. Load copilot Instructions file 2. Check system-level dependencies (System Dependencies header present?) 3. Verify System Dependencies header at top (after frontmatter) 4. Review similar copilots for patterns 5. Make edits while maintaining system standards 6. Test changes 7. Deploy when ready ```

---

## When Creating a New Copilot

### Phase 0: Knowledge Capture (30-60 minutes)

**Purpose:** Systematically identify, gather, and structure knowledge before building the copilot.

**See:** `Template_Copilot-Creation-Workflow.md` for detailed methodology.

#### Step 1: Identify Knowledge Sources

**What to Capture:**

- **SOPs and procedures** - How work gets done
- **Policy documents** - Rules and regulations
- **Reference materials** - FAQs, guides, templates
- **Workflow documentation** - Step-by-step processes
- **Common scenarios** - Typical use cases and edge cases
- **Escalation paths** - Who to contact when knowledge gaps exist
**Where to Find It:**

- Existing documentation (SharePoint, Notion, Google Drive)
- Subject matter experts (interviews, walkthroughs)
- Current processes (observe workflows)
- Historical cases (past examples, tickets)
#### Step 2: Categorize Knowledge

**Structure by Priority:** 1. **Core knowledge** - Essential for copilot function (Hub_ files) 2. **Reference knowledge** - Supporting materials (REF_ files) 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure.

### Phase 1: Select Formula (Starting Point - DECISION TREE)

**Important:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

**Formula Selection Decision Tree (SYSTEMATIC):**

**Question 1: Knowledge base size?**

- **Small (1-5 files):** → Formula 1: Simple Retrieval
- **Large (6+ files):** → Continue to Question 2
**Question 2: Need routing/complex workflows?**

- **Yes:** → Formula 2: Complex Retrieval
- **No:** → Continue to Question 3
**Question 3: Need external integrations/actions?**

- **Yes:** → Formula 3: Action-Based
- **No:** → Formula 1: Simple Retrieval
**Question 4: Need both retrieval AND actions?**

- **Yes:** → Formula 4: Hybrid (combine Formula 2 + 3)
**Formula Reference Table:**

| Formula | Use Case | Example | Platform | |---------|----------|---------|----------| | **Formula 1: Simple Retrieval** | Small knowledge base (1-5 files), simple queries | Brand Copilot | Any | | **Formula 2: Complex Retrieval** | Large knowledge base (6+ files), complex workflows, routing | CS Onboarding | Any | | **Formula 3: Action-Based** | External integrations, automations | Next Actions | Any | | **Formula 4: Hybrid** | Research + Actions (combine retrieval + integrations) | TBD | Any |

**Platform Selection Decision Tree (SYSTEMATIC):**

**Question 1: Primary use case?**

- **Internal team use, RAG knowledge base:** → Cassidy (default)
- **External client-facing, file uploads:** → Continue to Question 2
**Question 2: File count?**

- **≤10 files:** → Gemini
- **11-20 files:** → ChatGPT
- **>20 files:** → Cassidy (RAG, no file limit)
**Question 3: Need multiple platforms?**

- **Yes:** → Create platform folders, maintain separate Instructions files
- **No:** → Single platform, no platform folder needed
**Remember:** The formula gives you a starting structure. You'll customize it based on your copilot's unique requirements.

### Phase 2: Create Project Structure

#### Step 1: Create Copilot Folder

**Location:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/`

**Naming Convention:** `[Dept]_[Copilot-Name]`

- Department prefix FIRST (e.g., `MK_`, `BD_`, `CS_`, `HR_`)
- Copilot name follows (e.g., `SM_Linkedin-Posts-Assistant`, `Newsletter-Copywriter`)
- Use underscores to separate dept prefix, hyphens within copilot name
**Examples:**

- ✅ `MK_SM_Linkedin-Posts-Assistant`
- ✅ `MK_SM_Newsletter-Copywriter`
- ✅ `BD_Sales-Trainee`
- ❌ `Newsletter-Wire` (missing dept prefix)
**See:** `Playbook_File-Management.md` for complete folder structure rules.

#### Step 2: Create Subfolders

**Required:**

- `Working-Files/` - For analysis, recommendations, drafts (create if doesn't exist)
**Optional (based on formula):**

- `Product-Docs/` - For PRDs, briefs, strategic docs
- `Knowledge/` - For copilot-specific knowledge files
- `[Platform]/` - Only if copilot exists on multiple platforms (Cassidy, CustomGPT)
**Note:** Platform folders are OPTIONAL. Cassidy is default - files go directly in copilot folder unless multiple platforms exist.

### Phase 3: Build Instructions File

#### Step 1: Start from System-Level Requirements

**MANDATORY:** Include System Dependencies header at top of Instructions file (after frontmatter)

**For Cassidy:**

- Reference: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
- Upload `KNW_System_Communication-and-Behavior-Standards.md` to **System** collection in Cassidy Knowledge Base
- Attach **System** collection to assistant
**For CustomGPT/Gemini:**

- Reference: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
- Upload `System_XBTO-Copilot-Standards.md` to Knowledge
#### Step 2: Select Baseline Based on Formula

**Formula 1 (Simple Retrieval):**

- Baseline: Brand Copilot
- Pattern: Pure retrieval, simple queries
- Customize: Knowledge structure, output format
**Formula 2 (Complex Retrieval):**

- Baseline: CS Onboarding Copilot
- Pattern: Retrieval with routing, complex workflows
- Customize: Routing logic, handoff instructions, knowledge organization
**Formula 3 (Action-Based):**

- Baseline: Next Actions Copilot
- Pattern: External integrations, automations
- Customize: API schemas, action definitions, integration logic
**Formula 4 (Hybrid):**

- Start with Formula 2, then add Formula 3 components
- Combine retrieval patterns with action capabilities
#### Step 3: Customize for Unique Requirements

**Adapt freely based on copilot's needs:**

- Customize routing logic if needed
- Adjust output format for specific use cases
- Modify knowledge structure as required
- Extend beyond baseline when necessary
**Remember:** Formulas are starting points, not rigid templates. Every copilot will have unique specificities.

#### Step 4: Build Complete Instructions File Structure (CRITICAL)

**MANDATORY ORDER (after frontmatter):** 1. **System Dependencies** (MUST be first section)    - Cassidy: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`    - CustomGPT/Gemini: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md` 2. **Your Role** (1-2 sentences: What is this copilot? Who is it for?) 3. **Core Philosophy** (2-4 sentences: The big idea that drives behavior) 4. **Knowledge Base Structure** (REQUIRED - list all knowledge files with 1-line descriptions) 5. **Response Protocol** (REQUIRED - define how copilot responds in different scenarios) 6. **What You DON'T Do (Critical)** (REQUIRED - "Never Invent" rule) 7. **Tone & Style** (REQUIRED) 8. **Example Responses** (REQUIRED - 2-3 SHORT examples, not 5+ long examples) 9. **Routing/Handoff Logic** (if applicable)

**Character Limits (CRITICAL):**

- Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum
- Cassidy: ≤ 24,000 tokens (check in Cassidy UI)
- Always check character count: `wc -c Instructions_*.md`
**Elements to AVOID:**

- ❌ Key Contacts List (move to Knowledge file)
- ❌ Detailed Policy Information (summarize in Instructions, full policies in Knowledge)
- ❌ Long Examples Section (5+ full Q&A examples → use 2-3 short examples)
- ❌ Special Scenarios Section (integrate into Response Protocol)
**See:** `Playbook_Instructions_(General-and-Cassidy).md` for complete instructions file structure, character limits, and mandatory elements.

### Phase 4: Build Knowledge Files

#### Step 1: Create Knowledge Structure

**Location:** `[Brand]/1_Knowledge Base/[Dept]/`

**File Naming:**

- `KNW_[Dept]_[Topic].md` - Core knowledge files
- `REF_[Dept]_[Topic].pdf` - Reference files (PDFs)
**Master Retrieval File (PLATFORM-SPECIFIC):**

**For CustomGPT/Gemini (file uploads):**

- `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md` - Routing brain for knowledge retrieval
- **MANDATORY if 3+ knowledge files**
- **CRITICAL for copilots with 8+ knowledge files** (e.g., HR, CS, RC)
- Must be uploaded as file #1 (Gemini) or file #2 (ChatGPT) for optimal routing
- Speeds up retrieval, improves accuracy, reduces hallucination
- See `Playbook_Knowledge.md` for complete Master Retrieval structure (11 required sections)
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- No Master Retrieval file required
- Focus on organizing knowledge into logical collections instead
#### Step 2: Organize by Priority

1. **Core knowledge** - Essential for copilot function 2. **Reference knowledge** - Supporting materials 3. **Procedural knowledge** - Step-by-step workflows 4. **Edge case knowledge** - Uncommon scenarios

#### Step 3: Create Master Retrieval File (PLATFORM-SPECIFIC)

**For CustomGPT/Gemini (file uploads):**

- **MANDATORY if 3+ knowledge files, CRITICAL if 8+ knowledge files**
**File Naming:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Required Sections (11 total):** 1. Purpose 2. Canonical Knowledge Files (Exact Names) 3. Retrieval Folder Order (Priority Logic) 4. Retrieval Logic (Step-by-Step) 5. High-Value Anchors (Quick-Jump References) 6. Intent Shortcuts (Common Queries → Routes) 7. Guardrails (Apply in Every Response) 8. Escalation Contacts 9. Fitness-for-Use Notes 10. Maintenance Tips 11. Change Log

**Upload Priority:**

- Gemini: File #1 (most important)
- ChatGPT: File #2 (after System-Standards.md)
**When Most Critical:**

- ✅ Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- ✅ Copilots with complex routing logic
- ✅ Copilots with jurisdiction-specific nuances
- ✅ Copilots where speed matters
**For Cassidy (RAG knowledge base):**

- **NOT NEEDED** - Cassidy uses RAG with knowledge collections
- Knowledge is automatically indexed and searchable
- Focus on organizing knowledge into logical collections (System, Department, etc.)
- No Master Retrieval file required
**See:** `Playbook_Knowledge.md` for complete Master Retrieval structure and examples.

**See:** `Playbook_Knowledge.md` for detailed knowledge file structure and formatting.

### Phase 5: Testing & Validation

#### Step 1: Validate System Requirements

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform:
  - Cassidy: `KNW_System_Communication-and-Behavior-Standards.md`   - CustomGPT/Gemini: `System_XBTO-Copilot-Standards.md`

- ✅ System behavioral rules enforced
- ✅ Consistency with similar copilots
#### Step 2: Validate Instructions File

- ✅ Character limits respected:
  - Gemini/ChatGPT: ≤ 8,000 characters (optimal), ~16-32K maximum   - Cassidy: ≤ 24,000 tokens (check in Cassidy UI)

- ✅ System Dependencies header at top (after frontmatter)
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
- ✅ "Never Invent" rule included (critical guardrail)
- ✅ Knowledge Base Structure section lists all files
- ✅ Response Protocol defined for different scenarios
- ✅ 2-3 SHORT example responses (not 5+ long examples)
#### Step 3: Validate Knowledge Files

- ✅ All knowledge files properly formatted:
  - Frontmatter with File-Type, Department, Topic, Description   - No H1 titles (start at H2)   - Bold 1-2 word anchors for scannability   - Paragraphs 3-5 lines max   - Quick Links section (for company-wide copilots)   - Reference Documents section (if PDFs referenced)

- ✅ Master Retrieval file created (if 3+ knowledge files):
  - 11 required sections (Purpose, Canonical Files, Retrieval Logic, etc.)   - High-Value Anchors with section references   - Intent Shortcuts table   - Upload as file #1 (Gemini) or file #2 (ChatGPT)

- ✅ Knowledge sources cited
- ✅ Archive folders excluded from indexing (`Working-Files/`, `Z_Inputs/`)
#### Step 4: Test Logic (Cursor)

**Before deploying, test in Cursor:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test scenarios:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
#### Step 5: Deploy and Validate

**Deploy to platform:**

- Cassidy (default)
- CustomGPT (if applicable)
- Gemini (if applicable)
**Final validation:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

---

### Phase 6: Create PRD (Product Requirements Document) (MANDATORY)

**Purpose:** Create the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide. The PRD is the single source of truth for what the assistant does and how it's configured.

**When:** After assistant Instructions file is created, validated, and deployed (Step 9 in copilot development workflow)

**Location:** Same folder as Instructions file (NOT in Working-Files)

- **Single Platform (Cassidy only):** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Multi-Platform:** `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/[Platform]/PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
#### Step 1: Create PRD from Template

**Template Reference:** `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md`

**Note:** The recommendation document is the working document (iterative back-and-forth in chat). The PRD is the final output that captures everything.

**Required Sections (MANDATORY):**

- Executive Summary
- Objective
- Problem Statement
- Solution
- Workflow (with diagram and step-by-step breakdown)
- Knowledge Base (NEW vs EXISTING files documented)
- Requirements
- Architecture
- Key Features
- Anti-Patterns
- Suggested Automation
- Expected Impact
- Success Metrics
- Cassidy Setup Guide (embedded in PRD)
#### Step 2: Document Knowledge Base Structure

**MANDATORY: Knowledge Base Section**

The PRD must include a Knowledge Base section that distinguishes:

- **NEW knowledge files created** for this assistant (traceability)
- **EXISTING knowledge files consulted** (reusability)
**Format:** ```markdown

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

- `KNW_[Dept]_[Topic]_[Name].md` - [Purpose, why created for this assistant]
**Existing Knowledge Files Consulted:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- [Other existing files]
**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section. ```

#### Step 3: Validate PRD Completeness

**PRD Validation Checklist:**

- ✅ All required sections present (see Step 1)
- ✅ Knowledge Base section distinguishes NEW vs EXISTING files
- ✅ Workflow section has diagram + step-by-step breakdown
- ✅ Setup Guide is complete (Step 1: Create Blank Assistant, Step 2: Basic Settings with Assistant Name and Description, model, temperature, knowledge collections, tools, deployments)
- ✅ Naming convention correct: `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- ✅ Location correct (next to Instructions file, NOT in Working-Files)
- ✅ File includes frontmatter (File-Type, Source-Type, Last-Updated, Owner, Status)
**Cassidy Setup Guide Must Include:**

- ✅ Step 1: Create Blank Assistant (navigate to Cassidy, select "Create a blank assistant (advanced)")
- ✅ Step 2: Basic Settings (Assistant Name, Assistant Description - short and punchy, Assistant Icon, Base Model, Advanced Model Settings)
- ✅ Model Selection (model choice + rationale + alternatives considered)
- ✅ Temperature (setting + rationale)
- ✅ Knowledge Base Collections (list of collections + key files + why required)
- ✅ Tools (active tools + purpose + why required/optional)
- ✅ External Deployments (current status + available options + future considerations)
**Reference Examples:**

- `PRD_MK_SEO_Copywriter_v1_2025-12-02.md`
- `PRD_MK_SM_Newsletter-Copywriter_v1_2025-12-02.md`
- `PRD_MK_SEO_Keyword-Research-Assistant_v1_2025-12-02.md`
- `PRD_MK_SM_LinkedIn-Posts-Assistant_v1_2025-12-02.md`
**See:** `.cursor/rules/file-management.mdc` for complete PRD rules and naming conventions.

---

## Flexibility Principle

### Core Principle

**Formulas are starting points, not rigid templates.**

### What Formulas Provide

- ✅ Proven patterns to start from
- ✅ Common components to consider
- ✅ Baseline structure to adapt
### What Formulas Do NOT Do

- ❌ Dictate exact structure (adapt as needed)
- ❌ Force rigid compliance (customize for your needs)
- ❌ Replace judgment (use your expertise)
### When to Deviate

- If your copilot needs unique routing logic → add it
- If your output format needs customization → adapt it
- If your knowledge structure is different → modify it
- If obvious requirements aren't covered → extend it
### The Goal

Use formulas to speed up creation, not constrain creativity. Adapt freely based on your copilot's unique requirements.

---

## Knowledge Base Management

### Knowledge File Locations

**Retrieval Sources:**

- `[Brand]/1_Knowledge Base/[Dept]/` - Department knowledge files
- `[Brand]/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Knowledge/` - Copilot-specific knowledge
**Excluded from Indexing:**

- `Working-Files/` folders (archive, drafts)
- `Z_Inputs/` folders (raw input materials)
- Any folder with `Archive` or `Z_` prefix
### Knowledge File Naming

**Format:** `[Prefix]_[Dept]_[Topic].md`

**Prefixes:**

- `KNW_` = Knowledge file (core content)
- `REF_` = Reference file (supporting docs, often PDFs)
- `Hub_` = Hub/master retrieval file (index of knowledge)
**Examples:**

- ✅ `KNW_HR_Benefits-and-Compensation.md`
- ✅ `REF_HR_ADGM-Data-Protection-Regulations-2021.pdf`
- ✅ `KNW_BD_Master-Retrieval-BD-Trainee.md`
### Citing Knowledge Sources

**MANDATORY:** Always cite knowledge sources when referencing SOPs or procedures.

**Format:** ```markdown See: `KNW_[Dept]_[Topic].md` for [description] ```

**Example:** ```markdown See: `KNW_HR_Benefits-and-Compensation.md` for complete benefits policy details. ```

**See:** `Playbook_Knowledge.md` for complete knowledge file structure and formatting rules.

---

## Testing & Validation

### Pre-Deployment Testing

#### 1. System Requirements Validation

- ✅ System Dependencies header at top of Instructions file (after frontmatter)
- ✅ Correct system standards file referenced for platform
- ✅ System behavioral rules enforced
#### 2. Instructions File Validation

- ✅ Character limits respected
- ✅ Proper routing logic (if applicable)
- ✅ Clear handoff instructions (if applicable)
- ✅ Knowledge file references correct
#### 3. Knowledge File Validation

- ✅ All knowledge files properly formatted
- ✅ Master retrieval file complete
- ✅ Knowledge sources cited
- ✅ Archive folders excluded
#### 4. Logic Testing (Cursor)

**Test scenarios in Cursor before deploying:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

**Test:**

- Typical use cases
- Edge cases
- Routing logic (if applicable)
- Handoff instructions (if applicable)
### Deployment Validation

**After deploying to platform:**

- Test with real scenarios
- Verify routing works (if applicable)
- Confirm handoff instructions clear (if applicable)
- Check knowledge retrieval works
**See:** `Playbook_Deployment-Validation.md` for complete validation checklist.

### OpenAPI Schema Validation

**If action-based copilot (Formula 3):**

- ✅ Validate OpenAPI schemas before suggesting changes
- ✅ Test API endpoints
- ✅ Verify action definitions
- ✅ Check integration logic
### Routing Logic Validation

**If complex retrieval copilot (Formula 2):**

- ✅ Check for proper routing logic
- ✅ Verify handoff instructions are clear and actionable
- ✅ Test escalation paths
- ✅ Confirm knowledge gaps handled properly
---

## Context Awareness

### Always Reference System Files

**When editing any copilot:**

- Always reference system-level files in `System/1_Governance/`
- When modifying copilot instructions, ensure inheritance from system requirements
- Maintain consistency with existing copilot patterns
### System Files to Reference

1. **System Standards Files:**    - **For Cassidy/end-user:** `[Brand]/1_Knowledge Base/All_System/KNW_System_Communication-and-Behavior-Standards.md`    - **For CustomGPT/Gemini:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`    - **For Cursor/development:** `System/1_Governance/Standards/System_XBTO-Copilot-Standards.md`

2. **`System/1_Governance/Playbooks/`**    - `Playbook_File-Management.md` (folder structure, naming)    - `Playbook_Instructions_(General-and-Cassidy).md` (instructions structure)    - `Playbook_Knowledge.md` (knowledge file structure)    - `Playbook_Deployment-Validation.md` (validation checklist)

3. **`System/1_Governance/References/`**    - `REFERENCE_Complete-Folder-Taxonomy_2025-11-27.md` (folder structure reference)

### Maintaining Consistency

**When editing:**

- Review similar copilots for patterns
- Maintain consistency with tone and behavioral rules
- Adapt freely for unique requirements
- Extend beyond baseline when required
**When creating:**

- Start from system-level requirements
- Select formula as starting point
- Include System Dependencies header at top of Instructions file
- Follow existing folder structure
- Customize for copilot's unique specificities
---

## Quick Reference: Cursor Workflow

### Essential Commands

**Working on a Copilot:** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files:** ``` @Knowledge Create KNW_[Dept]_[Topic].md based on [sources] ```

**Building Master Retrieval:** ``` @Knowledge Create KNW_[Dept]_Master-Retrieval-[Copilot].md following Brand Copilot pattern ```

**Testing Logic:** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **Platform = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 platform iterations)
- **New**: 1.5-3 hours per copilot (Cursor development)
- **Savings**: 50-60% faster
### When to Use What

**Use Cursor For:**

- Creating/editing instructions
- Building knowledge files
- Creating master retrieval files
- Writing/updating schemas
- Testing logic and scenarios
- Iterating on improvements
**Use Platform For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

## Related Playbooks

- `Playbook_File-Management.md` - Folder structure, naming conventions
- `Playbook_Instructions_(General-and-Cassidy).md` - Instructions file structure
- `Playbook_Knowledge.md` - Knowledge file structure and formatting
- `Playbook_Deployment-Validation.md` - Validation checklist
- `Playbook_Platform-Selection.md` - Platform selection guidance
---

## Templates

**Starter prompts** available in `/System/2_Assets/Templates/Starter-Prompts/`:

- `Template_Starter-Prompt_BD-Trainee-Copilot.md`
- `Template_Starter-Prompt_General-Onboarding-Copilot.md`
**Workflow templates:**

- `Template_Copilot-Creation-Workflow.md` - Complete workflow guide
- `Template_Copilot-Product-Workflow-Guide.md` - Product workflow (Brief → PRD → Spec)
- `Template_Copilot-Folder-Structure-Standard.md` - Folder structure reference
---

**This playbook aligns with `.cursor/rules/copilot-development.mdc` for AI enforcement.**

