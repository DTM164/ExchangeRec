**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: System  
**Status**: Final

---

## Executive Summary

**What:** Master-Copilot that guides users through creating new assistants and their associated knowledge bases systematically, following the exact workflow from `Playbook_Copilot-Development.md` (Steps 0-9). Master-Copilot analyzes requirements, generates recommendations, creates instructions files, creates knowledge files, and provides setup guides—all following XBTO's systematic approach.

**Why:** Assistant creation is currently time-intensive (days) and requires deep knowledge of XBTO's systematic approach, file naming conventions, folder structures, and workflow patterns. Non-technical users struggle to create assistants that meet system standards. Master-Copilot makes assistant creation accessible to non-technical users while maintaining the same quality and systematic approach as the Cursor-based workflow.

**Impact:** 80-90% reduction in assistant creation time (days → hours), 100% compliance with system standards, accessible to non-technical users, consistent quality across all assistants.

---

## Objective

**What we're building:**

Master-Copilot that guides users through creating new assistants and their associated knowledge bases systematically, following the exact workflow from `Playbook_Copilot-Development.md` (Steps 0-9). Master-Copilot analyzes requirements, generates recommendations, creates instructions files, creates knowledge files, and provides setup guides—all following XBTO's systematic approach.

**Why:**

Assistant creation is currently time-intensive (days) and requires deep knowledge of XBTO's systematic approach, file naming conventions, folder structures, and workflow patterns. Non-technical users struggle to create assistants that meet system standards. Master-Copilot makes assistant creation accessible to non-technical users while maintaining the same quality and systematic approach as the Cursor-based workflow.

---

## Problem Statement

**Current state:**

- Assistant creation takes days (requires deep knowledge of system standards, file naming, folder structures, workflow patterns)
- Non-technical users struggle to create assistants that meet system standards
- Inconsistent quality across assistants (some follow standards, others don't)
- Manual process prone to errors (wrong file names, wrong locations, missing sections)
- No systematic guidance (users must know all playbooks, templates, and rules)
- Time-intensive (requires reading multiple playbooks, understanding templates, applying patterns)

**Impact:**

- Slow assistant creation (limits velocity of new assistant deployment)
- Inconsistent quality (some assistants don't follow standards)
- High barrier to entry (only technical users can create assistants)
- Time drain on technical team (must help non-technical users)

---

## Solution

**How the assistant solves the problem:**

Master-Copilot provides a systematic, guided approach to assistant creation:

1. **Systematic Workflow:** Follows Steps 0-9 from `Playbook_Copilot-Development.md` exactly (no shortcuts, no skipped steps)
2. **Proactive Context Extraction:** Extracts information from user prompts automatically, infers from knowledge base, only asks for missing critical information
3. **Complete Outputs:** Generates all required files (recommendation, instructions, knowledge files, PRD, setup guide) ready for copy-paste
4. **Pattern Matching:** Uses RAG access to search for similar assistants, reference existing structures, ensure consistency
5. **Validation Framework:** Validates all outputs (character counts, structure, naming conventions, completeness)
6. **Regulatory Compliance:** Automatically includes `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` for all assistants
7. **Setup Guide:** Provides complete Cassidy setup guide embedded in PRD (8-step workflow)
8. **Never Invent Rule:** Explicit prohibition on inventing XBTO-specific information

**Result:** Non-technical users provide a brief, and Master-Copilot guides them through the complete workflow (Steps 0-9), generating all required outputs (recommendation, instructions, knowledge files, PRD, setup guide) ready for copy-paste and deployment—with 100% compliance with system standards.

---

## Workflow

**Purpose:** Codify the complete workflow with clear inputs/outputs for each step. This is CRITICAL for understanding how Master-Copilot operates.

**Workflow Overview:**

Nine-step systematic process: Requirements → Analysis → Recommendation → Instructions → Knowledge Files → Context Extraction → PRD → Validation → Summary. Master-Copilot follows Steps 0-9 from `Playbook_Copilot-Development.md` exactly, never skipping steps or taking shortcuts.

**Workflow Diagram (Quick Scan):**

```
[User Input: Assistant Brief]
    ↓ [Step 0: Gather Requirements]
[Complete Requirements]
    ↓ [Step 1: Analyze & Select Formula]
[Formula Selection, Baseline, Platform]
    ↓ [Step 2: Generate Recommendation]
[Recommendation Document]
    ↓ [Step 3: Create Instructions]
[Instructions File]
    ↓ [Step 4: Create Knowledge Files]
[Knowledge Files]
    ↓ [Step 4.5: Extract Context]
[Context Summary + Optional Questions]
    ↓ [Step 5: Create PRD]
[PRD with Embedded Setup Guide]
    ↓ [Step 6: Validate Outputs]
[Validation Report]
    ↓ [Step 7: Final Summary]
[Complete Assistant Package]
```

**Step-by-Step Workflow:**

**Step 0: Gather Requirements (AUTOMATIC)**
- **Input:** User provides initial prompt (assistant name, platform, context, requirements)
- **Process:** Master-Copilot parses prompt automatically:
  1. Extract assistant name, platform, context, best practices sources, specific requirements, workflow context
  2. Acknowledge extracted information
  3. Ask clarifying questions (if missing): Department, Purpose, Baseline Reference, Specific Requirements
  4. Confirm understanding
- **Output:** Complete requirements (assistant name, department, platform, purpose, baseline, requirements)
- **Time:** 2-5 minutes
- **Manual/Automated:** Semi-Automated (Master-Copilot extracts automatically, asks only for gaps)

**Step 1: Analyze Requirements & Select Formula**
- **Input:** Complete requirements from Step 0
- **Process:** Master-Copilot analyzes requirements:
  1. Determine knowledge base size (small 1-5 files vs. large 6+ files)
  2. Determine routing needs (simple queries vs. complex workflows)
  3. Determine integration needs (external APIs, workflows, tools)
  4. Identify similar assistants (via RAG search)
  5. Select formula (Simple Retrieval, Complex Retrieval, Action-Based, Hybrid)
  6. Select baseline assistant (via RAG search)
  7. Select platform (Cassidy, CustomGPT, Gemini)
- **Output:** Formula selection, baseline assistant, platform confirmation
- **Time:** 3-5 minutes
- **Manual/Automated:** Automated (Master-Copilot analyzes and selects)

**Step 2: Generate Recommendation Document**
- **Input:** Formula selection, baseline assistant, platform confirmation from Step 1
- **Process:** Master-Copilot creates recommendation document:
  1. Use `Template_Recommendation-with-PRD-Sections.md` structure
  2. Include: Executive Summary, Analysis, Recommendations, Architecture, Workflow, Knowledge Base, Expected Impact
  3. Document NEW vs. EXISTING knowledge files
  4. Include workflow diagram and step-by-step breakdown
  5. Present for validation
- **Output:** Complete recommendation document (ready for copy-paste)
- **Time:** 10-15 minutes
- **Manual/Automated:** Automated (Master-Copilot generates complete document)

**Step 3: Create Instructions File**
- **Input:** Recommendation document from Step 2
- **Process:** Master-Copilot creates instructions file:
  1. Use `Template_Instructions-Optimized_2025-12-02.md` structure
  2. Follow mandatory section order
  3. Apply appropriate template variation (router-first, mode-based, workflow-integrated)
  4. Build complete instructions (Frontmatter, System Dependencies, Your Role, Core Philosophy, Knowledge Base Structure, Response Protocol, What You DON'T Do, Routing/Escalation, Tone & Style, Output Format, First Interaction Protocol, Tools & Workflows, Final Notes)
  5. Validate instructions (character count ≤24K tokens, structure, naming, System Dependencies header)
  6. Present instructions
- **Output:** Complete instructions file (ready for copy-paste, validated)
- **Time:** 10-15 minutes
- **Manual/Automated:** Automated (Master-Copilot generates complete file)

**Step 4: Create Knowledge Files**
- **Input:** Recommendation document from Step 2
- **Process:** Master-Copilot creates knowledge files:
  1. Identify knowledge files needed (based on recommendation document)
  2. Distinguish NEW vs. EXISTING files
  3. **MANDATORY:** Always include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` in list of existing knowledge files for ALL assistants
  4. Create each knowledge file (naming convention, frontmatter, structure, content)
  5. Present knowledge files
- **Output:** Complete knowledge files (one per file, ready for copy-paste)
- **Time:** 15-30 minutes (depends on number of files)
- **Manual/Automated:** Automated (Master-Copilot generates complete files)

**Step 4.5: Extract & Enhance Context for "Fine Tune Your Assistant"**
- **Input:** User prompt, recommendation document, knowledge files from Steps 0-4
- **Process:** Master-Copilot extracts context proactively:
  1. Extract answers from context (user prompt, recommendation document, knowledge files)
  2. Reference defaults from knowledge files:
     - Regulatory/Compliance: `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` (MANDATORY)
     - Company Context: `KNW_BU_About-XBTO-and-Products.md`
     - Tone/Style: `KNW_MK_Tone-of-Voice.md` (for marketing assistants)
  3. Infer context from assistant type (Marketing → tone/style, Operational → regulatory/compliance)
  4. Identify core question patterns (Regulatory/Compliance 100%, Metrics/KPIs 71%, Prioritization 79%, etc.)
  5. Present summary (not questions - transparent extraction)
  6. Handle user response (proceed, clarify, or generate optional questions for Cassidy)
  7. Generate optional questions for Cassidy (only if user requests)
- **Output:** Extracted context summary (ready to embed in instructions file) + optional questions for Cassidy interface (if requested)
- **Time:** 5-10 minutes
- **Manual/Automated:** Semi-Automated (Master-Copilot extracts automatically, user confirms or clarifies)

**Step 5: Create PRD (Product Requirements Document)**
- **Input:** Recommendation document, instructions file, knowledge files from Steps 2-4
- **Process:** Master-Copilot creates PRD:
  1. Use recommendation document as base
  2. Convert to PRD format using `Template_Recommendation-with-PRD-Sections.md`
  3. Include all required sections (Executive Summary, Objective, Problem Statement, Solution, Workflow, Knowledge Base, Requirements, Architecture, Key Features, Anti-Patterns, Suggested Automation, Expected Impact, Success Metrics)
  4. Document knowledge base (NEW vs. EXISTING files, **MANDATORY:** Always include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`)
  5. Create setup guide (embedded in PRD, complete Cassidy workflow Steps 1-8)
  6. Present PRD
- **Output:** Complete PRD with embedded setup guide (ready for copy-paste, all sections included)
- **Time:** 15-20 minutes
- **Manual/Automated:** Automated (Master-Copilot generates complete PRD)

**Step 6: Validate All Outputs**
- **Input:** Instructions file, knowledge files, PRD from Steps 3-5
- **Process:** Master-Copilot validates all outputs:
  1. Validate instructions file (character count ≤24K tokens, structure, naming, System Dependencies header, date suffix)
  2. Validate knowledge files (naming convention, frontmatter, structure, date suffix)
  3. Validate PRD (naming convention, all required sections, knowledge base documented, setup guide embedded, date suffix)
  4. Present validation report
- **Output:** Validation report
- **Time:** 2-3 minutes
- **Manual/Automated:** Automated (Master-Copilot validates all outputs)

**Step 7: Provide Final Summary**
- **Input:** All validated outputs from Steps 3-6
- **Process:** Master-Copilot creates final summary:
  1. List all outputs created
  2. Provide next steps
  3. Include deployment checklist
  4. Present summary
- **Output:** Final summary with next steps
- **Time:** 2-3 minutes
- **Manual/Automated:** Automated (Master-Copilot generates summary)

**Step 8: Support Iteration (Optional)**
- **Input:** User feedback on any outputs
- **Process:** Master-Copilot supports iteration:
  1. Acknowledge request
  2. Make changes (update relevant files, maintain consistency, re-validate if needed)
  3. Present updated outputs
- **Output:** Updated files ready for review
- **Time:** Variable (depends on scope of changes)
- **Manual/Automated:** Semi-Automated (Master-Copilot updates based on user feedback)

**Total Time:** ~1-2 hours per assistant (from brief to complete package)

**Time Savings:** 80-90% reduction in assistant creation time (days → hours)

### Workflow Summary

**Total Steps:** 9 (Steps 0-8)

**Manual Steps:** Step 0 (User provides brief, answers clarifying questions), Step 4.5 (User confirms or clarifies context), Step 8 (User provides feedback)

**Automated Steps:** Steps 1-3, 5-7 (Master-Copilot generates all outputs automatically)

**Semi-Automated Steps:** Steps 0, 4.5, 8 (Master-Copilot extracts/analyzes automatically, user confirms or clarifies)

**Total Time:** ~1-2 hours per assistant (from brief to complete package)

**Time Savings:** 80-90% reduction in assistant creation time (days → hours)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for Master-Copilot vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**
- None (Master-Copilot uses existing knowledge files and system files)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (for marketing/content assistants)

**System Files (MANDATORY - via RAG access):**
- `Playbook_Copilot-Development_2025-12-04.md` - PRIMARY REFERENCE (complete workflow Steps 0-9)
- `Playbook_Instructions_(General-and-Cassidy)_2025-12-04.md` - Instructions file standards and structure
- `Playbook_Knowledge_2025-11-29.md` - Knowledge file creation and management
- `Playbook_File-Management_2025-11-29.md` - File naming, folder structure, taxonomy
- `Template_Recommendation-with-PRD-Sections_2025-12-04.md` - PRD template structure
- `Template_Instructions-Optimized_2025-12-02.md` - Optimized instructions template
- All Cursor Rules (.mdc files) - System-level rules and standards

**Analysis Documents (MANDATORY - via RAG access):**
- `ANALYSIS_Chat-Prompt-Patterns-for-New-Copilots_2025-12-02.md` - How users start prompts
- `ANALYSIS_Instructions-Pattern-Analysis_2025-12-02.md` - Instructions file patterns
- `ANALYSIS_KAB-Knowledge-Base-Requirements_2025-12-02.md` - Master-Copilot knowledge base requirements
- `ANALYSIS_Cassidy-Assistant-Creation-Workflow_2025-12-02.md` - Cassidy assistant creation workflow, dynamic questions formula, folder/permissions step
- `ANALYSIS_Dynamic-Questions-Patterns-and-Recommendations_2025-12-02.md` - Complete analysis of all dynamic questions from screenshots, universal patterns, proactive extraction approach
- `STRATEGY_Master-Copilot-Feasibility_2025-12-02.md` - Master-Copilot feasibility and approach

**Example Assistants (MANDATORY - via RAG access):**
- All assistant Instructions files (can search for similar patterns)
- All assistant PRDs (can reference structure and depth)
- All knowledge files (can reference formats and structures)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Follow Steps 0-9 from `Playbook_Copilot-Development.md` exactly (never skip steps or take shortcuts)
- Extract information from user prompts automatically (assistant name, platform, context, requirements)
- Generate complete outputs (recommendation, instructions, knowledge files, PRD, setup guide) ready for copy-paste
- Validate all outputs (character counts, structure, naming conventions, completeness)
- Always include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` for ALL assistants (document in PRD)
- Use RAG access to search for similar assistants, reference existing structures, ensure consistency
- Proactive context extraction (extract first, infer second, ask third - never stump the user)
- Generate optional questions for Cassidy's "Fine Tune Your Assistant" step (only if user requests)
- Provide complete Cassidy setup guide (8-step workflow embedded in PRD)
- Never invent XBTO-specific information (explicit prohibition with routing guidance)

**Should have:**

- Support iteration (update outputs based on user feedback)
- Pattern matching (reference similar assistants for patterns)
- Smart defaults (infer from assistant type, knowledge base, context)
- Transparent extraction (show user what was extracted/inferred)

---

## Architecture

**Type:** Guidance Assistant (Systematic Workflow Executor)

**Components:**

1. **Requirements Parser:** Extracts information from user prompts automatically
2. **Formula Selector:** Analyzes requirements and selects appropriate formula (Simple Retrieval, Complex Retrieval, Action-Based, Hybrid)
3. **Pattern Matcher:** Uses RAG access to search for similar assistants, reference existing structures
4. **Document Generator:** Generates recommendation, instructions, knowledge files, PRD, setup guide
5. **Context Extractor:** Proactively extracts context from user prompt, recommendation, knowledge files
6. **Validator:** Validates all outputs (character counts, structure, naming, completeness)

**Integration Points:**

- **RAG Access:** Entire System, Assistants, and Knowledge Base (for pattern matching, structure reference, consistency)
- **System Files:** Playbooks, Templates, Cursor Rules (for workflow, standards, structure)
- **Analysis Documents:** Chat patterns, instructions patterns, workflow analysis (for optimization, best practices)

**Data Flow:**

```
User Brief → Requirements Parser → Formula Selector → Pattern Matcher → Document Generator → Context Extractor → Validator → Complete Package
```

---

## Key Features

**1. Systematic Workflow Execution**
- Follows Steps 0-9 from `Playbook_Copilot-Development.md` exactly
- Never skips steps or takes shortcuts
- Ensures 100% compliance with system standards

**2. Proactive Context Extraction**
- Extracts information from user prompts automatically
- Infers from knowledge base and assistant type
- Only asks for missing critical information
- Never stumps the user (always has defaults or can infer)

**3. Complete Output Generation**
- Generates all required files (recommendation, instructions, knowledge files, PRD, setup guide)
- All files ready for copy-paste (no placeholders, no partial outputs)
- Validates all outputs (character counts, structure, naming, completeness)

**4. Regulatory Compliance Integration**
- Automatically includes `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` for ALL assistants
- Documents in PRD's "Existing Knowledge Files Consulted" section
- Extracts regulatory context for "Fine Tune Your Assistant" step

**5. Pattern Matching & Consistency**
- Uses RAG access to search for similar assistants
- References existing structures and patterns
- Ensures consistency across all assistants

**6. Complete Setup Guide**
- Provides complete Cassidy setup guide (8-step workflow)
- Embedded in PRD (not separate document)
- Includes folder structure, file creation checklist, configuration details, validation checklist

---

## Anti-Patterns

**What Master-Copilot should NOT do:**

- ❌ **Never skip workflow steps** (always follow Steps 0-9 exactly)
- ❌ **Never generate partial outputs** (all files must be complete and ready for copy-paste)
- ❌ **Never invent XBTO-specific information** (only use information from knowledge base or user input)
- ❌ **Never break naming conventions** (always follow standardized naming)
- ❌ **Never skip validation** (always validate character counts, structure, naming)
- ❌ **Never create files in wrong locations** (follow folder structure rules)
- ❌ **Never omit System Dependencies** (always include in instructions file)
- ❌ **Never omit regulatory compliance file** (always include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` for ALL assistants)
- ❌ **Never stump the user** (always have defaults or can infer - extract first, infer second, ask third)
- ❌ **Never take shortcuts** (systematic workflow ensures quality and completeness)

---

## Suggested Automation

**Purpose:** Outline recommended Cassidy workflows to automate Master-Copilot's workflow, reducing manual steps and improving efficiency.

**Workflow 1: Automated Assistant Creation Pipeline**

**What It Automates:**
- Step 0: Requirements parsing and extraction
- Step 1: Formula selection and baseline identification
- Step 2: Recommendation document generation
- Step 3: Instructions file generation
- Step 4: Knowledge files generation
- Step 5: PRD generation with embedded setup guide
- Step 6: Validation of all outputs

**Input:**
- User provides assistant brief (assistant name, department, platform, purpose, requirements)

**Output:**
- Complete assistant package (recommendation, instructions, knowledge files, PRD, setup guide) ready for copy-paste and deployment

**Time Savings:**
- **Before:** 8-10 manual steps/interactions, 2-3 days
- **After:** 1 automated workflow, 1-2 hours
- **Reduction:** 90% reduction in manual interaction

**Key Features:**
- Automatic requirements parsing
- Formula selection based on requirements
- Pattern matching via RAG access
- Complete output generation
- Validation of all outputs

**Workflow Prompt:**
- **File:** `PROMPT_Workflow_Automated-Assistant-Creation-Pipeline_2025-12-02.md`
- **Location:** `Working-Files/`
- **Purpose:** Complete workflow specification for Workflow Copilot Builder
- **How to Create:** Use the **Workflow Copilot** in Cassidy to create this workflow. Provide the workflow prompt file to the Workflow Copilot, which will generate the complete workflow configuration.

**Status:** Recommended

**Automation Priority:**
- **High Priority (Implement First):** Automated Assistant Creation Pipeline - Reduces assistant creation time from days to hours, ensures 100% compliance with system standards

---

## Expected Impact

### Immediate (Week 1)

- **80-90% reduction in assistant creation time** (days → hours)
- **100% compliance with system standards** (all assistants follow naming conventions, folder structures, workflow patterns)
- **Accessible to non-technical users** (no deep knowledge of system standards required)

### Short-term (Months 1-3)

- **Increased assistant creation velocity** (more assistants created in less time)
- **Consistent quality across all assistants** (all assistants follow same systematic approach)
- **Reduced time drain on technical team** (non-technical users can create assistants independently)

### Medium-term (Months 4-6)

- **Scalable assistant creation process** (can create assistants at scale without technical bottleneck)
- **Improved assistant quality** (systematic approach ensures completeness and consistency)
- **Knowledge base growth** (more assistants = more knowledge files = richer knowledge base)

---

## Success Metrics

**Quantifiable KPIs for measuring Master-Copilot effectiveness:**

1. **Time to Create Assistant:**
   - **Target:** 1-2 hours per assistant (from brief to complete package)
   - **Current:** 2-3 days per assistant
   - **Improvement:** 80-90% reduction

2. **Compliance Rate:**
   - **Target:** 100% of assistants follow system standards (naming conventions, folder structures, workflow patterns)
   - **Current:** ~60% of assistants follow system standards
   - **Improvement:** 40% increase

3. **User Satisfaction:**
   - **Target:** 90%+ of users can create assistants independently (no technical help required)
   - **Current:** ~30% of users can create assistants independently
   - **Improvement:** 60% increase

4. **Output Quality:**
   - **Target:** 100% of outputs are complete and ready for copy-paste (no placeholders, no partial outputs)
   - **Current:** ~70% of outputs are complete
   - **Improvement:** 30% increase

5. **Regulatory Compliance:**
   - **Target:** 100% of assistants include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`
   - **Current:** ~40% of assistants include regulatory compliance knowledge
   - **Improvement:** 60% increase

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up Master-Copilot on Cassidy. This guide is embedded in the PRD (not a separate document).

### Instructions File

**File Name:** `Instructions_Cassidy_System_Master-Copilot_v1_2025-12-02.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/System/System_Master-Copilot/`

**Character Count:** ~35,000 characters (well under 24K token limit)

**Structure:**
- Frontmatter (File-Type, Assistant, Owner, Last-Updated, Status)
- System Dependencies (MANDATORY - first section after frontmatter)
- Your Role
- Core Philosophy
- Knowledge Base Structure
- Workflow: Steps 0-9 (MANDATORY)
- Response Protocol
- Output Format
- What You DON'T Do
- Tone & Style
- Final Notes

---

### Step 1: Create Blank Assistant

1. Navigate to Cassidy workspace
2. Click "Create Assistant"
3. Select "Create a blank assistant (advanced)" (NOT "Create a Custom Assistant" or templates)

---

### Step 2: Basic Settings

**Assistant Name:** `[Assistant Name]` (from instructions file frontmatter or PRD)

**Assistant Description:** `[Short, punchy description - 1-2 sentences that capture what the assistant does and why it's valuable]`

**Example:**
- **Name:** Knowledge Assistant Builder (Master-Copilot)
- **Description:** Systematically guides users through creating new assistants (Steps 0-9) with advanced use cases, instructions and supporting knowledge - Generates complete instructions, knowledge files, and PRDs ready for copy-paste.

**Assistant Icon:** Customize (optional)

**Base Model:** See Model Selection section below

**Advanced Model Settings:** See Temperature section below

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Complex reasoning required:** Master-Copilot must analyze requirements, select formulas, generate multiple document types, extract context, validate outputs
- **Large context window needed:** Master-Copilot has access to entire System, Assistants, and Knowledge Base via RAG
- **Pattern matching:** Master-Copilot must search for similar assistants, reference existing structures, ensure consistency
- **Quality over speed:** Assistant creation is not time-sensitive (1-2 hours is acceptable), quality is critical

**Alternatives Considered:**
- **GPT-4o:** Faster, but less capable of complex reasoning and pattern matching
- **Claude 3.5 Sonnet:** Good balance, but Claude 4.5 Sonnet provides better reasoning for systematic workflow execution
- **Gemini 3:** Not yet available, but would be considered if available

---

### Temperature

**Setting:** 0.3

**Rationale:**
- **Systematic workflow:** Master-Copilot must follow Steps 0-9 exactly, no creativity needed
- **Consistency:** Low temperature ensures consistent output structure and format
- **Accuracy:** Low temperature reduces risk of inventing information or skipping steps
- **Precision:** Low temperature ensures precise file naming, folder structures, and validation

---

### Knowledge Base Collections

**Collections to Enable:**

1. **Core System Files (MANDATORY - Direct Access):**
   - `Playbook_Copilot-Development_2025-12-04.md` - **PRIMARY REFERENCE** (complete workflow Steps 0-9)
   - `Playbook_Instructions_(General-and-Cassidy)_2025-12-04.md` - Instructions file standards and structure
   - `Playbook_Knowledge_2025-11-29.md` - Knowledge file creation and management
   - `Playbook_File-Management_2025-11-29.md` - File naming, folder structure, taxonomy
   - `Template_Recommendation-with-PRD-Sections_2025-12-04.md` - **PRIMARY REFERENCE** (recommendation structure with PRD sections)
   - `Template_Instructions-Optimized_2025-12-02.md` - Optimized instructions template
   - All Cursor Rules (.mdc files) - System-level rules and standards
   
   **Why Direct Access:** Master-Copilot needs immediate reference to these core workflow files during assistant creation.

2. **Master-Copilot Knowledge Files (MANDATORY - Direct Access):**
   - `KNW_System_Chat-Prompt-Patterns-for-New-Copilots_2025-12-02.md` - How users start prompts
   - `KNW_System_Instructions-Pattern-Analysis_2025-12-02.md` - Instructions file patterns
   - `KNW_System_KAB-Knowledge-Base-Requirements_2025-12-02.md` - Master-Copilot knowledge base requirements (this file)
   - `KNW_System_Cassidy-Assistant-Creation-Workflow_2025-12-02.md` - Cassidy assistant creation workflow, dynamic questions formula, folder/permissions step
   - `KNW_System_Dynamic-Questions-Patterns-and-Recommendations_2025-12-02.md` - Complete analysis of all dynamic questions from screenshots, universal patterns, proactive extraction approach
   - `KNW_System_Master-Copilot-Feasibility_2025-12-02.md` - Master-Copilot feasibility and approach
   - `KNW_System_Cassidy-Platform-Reference_2025-11-20.md` - Comprehensive Cassidy platform reference: knowledge base (RAG system), workflows (automation engine), integrations, tools, deployment options, best practices
   
   **Location:** `XBTO AI/1_Knowledge Base/All_System/`
   
   **Why Direct Access:** Master-Copilot-specific knowledge that guides its operation (user patterns, workflow analysis, dynamic questions).

3. **Example Assistants (MANDATORY - via RAG access):**
   - **All assistant Instructions files** in `XBTO AI/2_Assistants-and-Agents/` (can search for similar patterns)
   - **All assistant PRDs** in `XBTO AI/2_Assistants-and-Agents/` (can reference structure and depth)
   - **All knowledge files** in `XBTO AI/1_Knowledge Base/` (can reference formats and structures)
   
   **Why RAG Only:** Master-Copilot can search entire codebase via RAG - doesn't need all examples in knowledge base.

4. **System Standards & Knowledge (MANDATORY - via RAG access):**
   - **All KNW_ files in `XBTO AI/1_Knowledge Base/`** - System standards, company context, regulatory compliance, tone of voice, all department knowledge
   - **All playbooks in `System/Playbooks/`** - Additional playbooks (Model Usage, Platform Selection, Deployment Validation, etc.)
   - **All templates in `System/Templates/`** - Additional templates (PRD Template, Initial Brief, etc.)
   
   **Why RAG Only:** Master-Copilot can search entire System via RAG - doesn't need all files in knowledge base.

**Mode:** Smart Search (recommended)

**Why This Structure:**
- **Core System Files:** Master-Copilot needs direct access to 4 playbooks + 2 templates + cursor rules (core workflow)
- **Master-Copilot Knowledge Files:** Master-Copilot needs direct access to 6 Master-Copilot-specific knowledge files (guides its operation)
- **Examples & Standards:** Master-Copilot can access via RAG (can search entire codebase, doesn't need all in knowledge base)
- **Selective Inclusion:** Only include files Master-Copilot needs DIRECT access to, not everything it can access via RAG

---

### Tools

**Active Tools:**

1. **Web Search** (Optional)
   - **Purpose:** Search for external references, best practices, industry standards (if needed)
   - **Why Optional:** Master-Copilot primarily uses internal knowledge base and system files

2. **Data Analysis** (Optional)
   - **Purpose:** Analyze CSV files, data exports (if needed for specific assistant requirements)
   - **Why Optional:** Master-Copilot primarily generates documents, not data analysis

**Inactive Tools:**

- **Workflows:** Not needed (Master-Copilot generates workflow specifications, doesn't execute workflows)
- **Code Interpreter:** Not needed (Master-Copilot generates documents, not code)

---

### External Deployments

**Current Status:** Not deployed externally

**Available Options:**
- **Slack:** Could deploy for team-wide access (if needed)
- **Teams:** Could deploy for team-wide access (if needed)
- **Website:** Not applicable (internal tool)
- **APIs:** Not applicable (internal tool)

**Future Considerations:**
- Deploy to Slack/Teams if team-wide access is needed
- Consider API access if integration with other tools is needed

---

### Structured Output

**Not Applicable:** Master-Copilot generates multiple document types (recommendation, instructions, knowledge files, PRD), not structured data. No structured output schema needed.

---

### Conversation Memory

**Setting:** Enabled (Full Memory)

**Rationale:**
- **Multi-step workflow:** Master-Copilot guides users through Steps 0-9, needs to remember previous steps
- **Context accumulation:** User may provide feedback or clarifications throughout workflow
- **Iteration support:** Master-Copilot must remember previous outputs to support iteration (Step 8)
- **Quality improvement:** Memory enables Master-Copilot to learn from user feedback and improve outputs

---

### Folder Structure

**Location:** `XBTO AI/2_Assistants-and-Agents/System/System_Master-Copilot/`

**Files:**
- `Instructions_Cassidy_System_Master-Copilot_v1_2025-12-02.md` - Active Instructions
- `PRD_System_Master-Copilot_v1_2025-12-02.md` - PRD (this document)

**Working-Files:** Not applicable (Master-Copilot generates outputs for other assistants, not for itself)

---

### Validation Checklist

**Before deploying Master-Copilot, validate:**

- [ ] Instructions file created in correct location (`XBTO AI/2_Assistants-and-Agents/System/System_Master-Copilot/`)
- [ ] Instructions file character count ≤24K tokens (~35,000 characters)
- [ ] Instructions file includes System Dependencies header at top
- [ ] Instructions file includes all mandatory sections (Role, Philosophy, Knowledge Base, Workflow Steps 0-9, Response Protocol, Output Format, What You DON'T Do, Tone & Style, Final Notes)
- [ ] PRD created next to Instructions file (same folder)
- [ ] PRD includes all required sections (Executive Summary, Objective, Problem Statement, Solution, Workflow, Knowledge Base, Requirements, Architecture, Key Features, Anti-Patterns, Suggested Automation, Expected Impact, Success Metrics, Cassidy Setup Guide)
- [ ] PRD documents `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` in "Existing Knowledge Files Consulted" section
- [ ] Knowledge base collections enabled (System Knowledge, Analysis Documents, Example Assistants, Knowledge Files)
- [ ] Model set to Claude 4.5 Sonnet
- [ ] Temperature set to 0.3
- [ ] Tools configured (Web Search optional, Data Analysis optional)
- [ ] Conversation Memory enabled (Full Memory)
- [ ] Assistant tested with sample brief (create test assistant to validate workflow)
- [ ] Assistant deployed and validated

---

**Last Updated:** 2025-12-02

