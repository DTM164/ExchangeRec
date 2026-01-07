---
Type: STARTUP-PROMPT
Purpose: Strategic insights, interaction patterns, and decision-making principles from extended development session
Date: 2025-12-15
Status: Reference
---

# Startup Prompt: Strategic Insights & Interaction Patterns

**Purpose:** This document captures the "real juice" from our extended conversation - the strategic thinking, interaction patterns, and decision-making principles that aren't in Cursor rules or standard files. This is about HOW we work together, WHY we made certain decisions, and WHAT patterns emerged through iteration.

**Focus:** Interaction patterns, strategic insights, rule evolution, and decision-making principles that make future work faster and better.

---

## Core Interaction Patterns (How We Work Together)

### Pattern 1: Iterative Discovery Through Real Use

**What Happened:**
- We discovered issues through actual use, not theoretical planning
- Each discovery led to rule strengthening, not just fixes
- Rules evolved through real-world violations, not abstract design

**Examples:**
- **Heading Hierarchy:** Discovered H1 was "wasted" on title → Fixed → Discovered H2→H3 skip → Fixed → Discovered bold headers under H2 → Fixed → Final rule
- **File Management:** Discovered 86 input files in knowledge base → Moved → Strengthened rule → Discovered working files in main folder → Fixed → Strengthened rule
- **Versioning:** Discovered v1/v2 not moved → Root cause analysis → Strengthened rule with pre-creation validation

**Key Insight:** Real use reveals issues that planning misses. Each fix should strengthen the rule, not just solve the immediate problem.

**When to Apply:** Always. Build iteratively, fix systematically, strengthen rules with each discovery.

---

### Pattern 2: Strategic Questions Before Execution

**What Happened:**
- User asked "why" questions that led to better decisions
- "Should assistant have full knowledge base access?" → Led to full RAG decision
- "Why comprehensive guide before modular files?" → Led to pattern clarification
- "Is this knowledge or input?" → Led to file organization principles

**Key Insight:** Strategic questions reveal assumptions and lead to better patterns. Don't just execute - understand WHY.

**When to Apply:** Before major decisions, when patterns emerge, when user questions approach.

---

### Pattern 3: Root Cause Analysis, Not Just Fixes

**What Happened:**
- Versioning violation → Root cause analysis → Discovered PROMPT rule requires activation
- File placement errors → Root cause analysis → Discovered rule was skipped
- Heading hierarchy issues → Root cause analysis → Discovered rule wasn't clear enough

**Key Insight:** Fix the symptom, but also find WHY it happened. Root cause analysis prevents recurrence and strengthens system.

**When to Apply:** When violations occur, when patterns break, when user questions "why did this happen?"

---

### Pattern 4: "Real Examples > Theoretical Templates"

**What Happened:**
- Email templates: User insisted on real emails, not theoretical templates
- Result: Templates captured actual tone, structure, and operational nuances
- Pattern: Always extract from real examples when possible

**Key Insight:** Real examples contain operational context, tone, and nuances that theoretical templates miss. Use real examples as anchors.

**When to Apply:** Template development, style guide creation, workflow documentation, any "how we actually do it" content.

---

### Pattern 5: Comprehensive Before Modular

**What Happened:**
- ME MLRO: User asked "should we create comprehensive guide first?" → Yes → Then slice into modules
- Result: No context lost, complete knowledge capture, then focused modules
- Pattern: Don't slice too early - capture complete context first

**Key Insight:** Comprehensive guides ensure no context is lost. Modular files ensure scannability. Do both, in that order.

**When to Apply:** Knowledge capture assistants, handover documentation, domain expert knowledge extraction.

---

### Pattern 6: PROMPT Rules Require Activation

**What Happened:**
- Versioning rule violation → Root cause: PROMPT rule, not activated
- File management errors → Root cause: PROMPT rule, not activated
- Solution: "activate Master-prompt" makes PROMPT rules mandatory

**Key Insight:** PROMPT rules (workflow, judgment, content quality) require AI compliance. AUTO rules (patterns, syntax) are always enforced. Know the difference.

**When to Apply:** Always activate Master-prompt for assistant development, file management, or when working with PROMPT rules.

---

### Pattern 7: Strengthen Rules Through Violations

**What Happened:**
- Each violation led to rule strengthening, not just fixes
- Versioning violation → Added pre-creation validation
- File placement errors → Added explicit checks to pre-flight checklist
- Heading hierarchy issues → Added conversion rules and critical rules

**Key Insight:** Violations are opportunities to strengthen rules. Don't just fix - make the rule foolproof.

**When to Apply:** After any violation, when patterns break, when user identifies gaps.

---

### Pattern 8: "Why" Questions Lead to Better Patterns

**What Happened:**
- "Why full RAG access?" → Led to retrieval guide pattern
- "Why comprehensive guide first?" → Led to knowledge capture pattern
- "Why real examples?" → Led to template development pattern
- "Why PROMPT rules?" → Led to activation understanding

**Key Insight:** "Why" questions reveal assumptions and lead to better patterns. Always ask "why" when patterns emerge.

**When to Apply:** When patterns emerge, when user questions approach, when making strategic decisions.

---

## Strategic Decision-Making Principles

### Principle 1: Full RAG Access with Retrieval Guides

**Decision:** Give assistants full access to complete knowledge base via RAG, but provide prioritized retrieval guides.

**Why:**
- RAG automatically retrieves only relevant context (no noise)
- Full domain understanding (assistant can answer any question)
- Future-proof (new files automatically available)
- Retrieval guide serves as prioritization tool, not limitation

**When to Apply:** Any assistant where full domain understanding is valuable. Use retrieval guides to help assistant understand priority, not to limit access.

**Key Insight:** Instructions define scope (what assistant does), but knowledge access supports that role. RAG ensures only relevant context is used.

---

### Principle 2: Comprehensive Guide Before Modular Files

**Decision:** Create complete guide that integrates all context, then slice into focused modules.

**Why:**
- Ensures no context is lost
- Captures operational nuances and historical context
- Provides complete knowledge capture before organization
- Modular files ensure scannability after comprehensive capture

**When to Apply:** Knowledge capture assistants, handover documentation, domain expert knowledge extraction.

**Key Insight:** Don't slice too early. Capture complete context first, then organize into scannable modules.

---

### Principle 3: Real Examples as Anchors

**Decision:** Use actual examples (emails, documents, workflows) as anchors, not theoretical templates.

**Why:**
- Real examples contain operational context and nuances
- Actual tone, structure, and formatting patterns
- Workflow context (how things actually work)
- Templates provide anchors, not constraints

**When to Apply:** Template development, style guide creation, workflow documentation.

**Key Insight:** Templates as anchors, not constraints. Assistant can draft anything, but templates provide strong starting points for known situations.

---

### Principle 4: Production-Ready Specifications

**Decision:** Create detailed, production-ready workflow specifications, not just PRD descriptions.

**Why:**
- Ready for Cassidy import (no additional work)
- Complete prompts, not placeholders
- Error handling with graceful failure
- Test scenarios with expected results

**When to Apply:** Workflow development, automation specifications, integration requirements.

**Key Insight:** Workflow files are source of truth for implementation. PRD references workflow file, not the other way around.

---

### Principle 5: Knowledge vs Input vs Working

**Decision:** Clear distinction between knowledge files (final, referenceable), input files (raw materials), and working files (analysis, drafts).

**Why:**
- Prevents knowledge base bloat
- Clear organization and purpose
- Input files don't confuse assistants
- Working files don't pollute knowledge base

**When to Apply:** Always. Before creating any file, ask: "Is this knowledge, input, or working?"

**Key Insight:** If file was used to CREATE a knowledge file, it's an input file. If it's the final knowledge file, it's a knowledge file.

---

## Rule Evolution Patterns

### Pattern: Discover → Fix → Strengthen

**How Rules Evolved:**

1. **Heading Hierarchy:**
   - Discovered: H1 wasted on title
   - Fixed: Bold title, H1 for first content section
   - Discovered: H1→H3 skip
   - Fixed: Always use H2 between H1 and H3
   - Discovered: Bold headers under H2
   - Fixed: Convert bold headers under H2 to H3
   - Strengthened: Added conversion rules and critical rules to playbook

2. **File Management:**
   - Discovered: 86 input files in knowledge base
   - Fixed: Moved to Z_Inputs
   - Discovered: Working files in main folder
   - Fixed: Moved to Working-Files
   - Strengthened: Added explicit checks to pre-flight checklist

3. **Versioning:**
   - Discovered: v1/v2 not moved to Working-Files
   - Fixed: Moved files
   - Root cause: PROMPT rule, not activated
   - Strengthened: Added pre-creation validation, mandatory checks

**Key Insight:** Each discovery strengthens the rule. Don't just fix - make it foolproof.

---

## Communication Patterns

### Pattern 1: Strategic Questions Before Execution

**What User Does:**
- Asks "why" questions that reveal assumptions
- Questions approach before execution
- Validates patterns before scaling

**What I Should Do:**
- Answer "why" questions with strategic thinking
- Explain patterns and principles
- Validate approach before execution

**Key Insight:** Strategic questions lead to better patterns. Always answer "why" questions with principles, not just facts.

---

### Pattern 2: Root Cause Analysis, Not Just Fixes

**What User Does:**
- Asks "why did this happen?" after violations
- Requests root cause analysis
- Wants to understand system, not just fix symptoms

**What I Should Do:**
- Perform root cause analysis
- Identify why rule was skipped/violated
- Strengthen rule to prevent recurrence

**Key Insight:** Fix symptoms, but also find root causes. Root cause analysis prevents recurrence and strengthens system.

---

### Pattern 3: Iterative Refinement Through Feedback

**What User Does:**
- Provides specific feedback on issues
- Identifies patterns in violations
- Requests rule strengthening

**What I Should Do:**
- Fix immediate issue
- Identify pattern
- Strengthen rule
- Apply pattern to similar situations

**Key Insight:** Feedback is opportunity to strengthen system. Don't just fix - identify patterns and strengthen rules.

---

## Key Learnings (What We Discovered)

### Learning 1: Real Use Reveals Issues Planning Misses

**Why:** Theoretical planning can't anticipate all real-world scenarios. Actual use reveals edge cases, violations, and gaps.

**When to Apply:** Always. Build iteratively, test with real use, strengthen rules through discovery.

---

### Learning 2: Strategic Questions Lead to Better Patterns

**Why:** "Why" questions reveal assumptions and lead to better decisions. Strategic thinking > mechanical execution.

**When to Apply:** Before major decisions, when patterns emerge, when user questions approach.

---

### Learning 3: Root Cause Analysis Prevents Recurrence

**Why:** Fixing symptoms doesn't prevent recurrence. Root cause analysis identifies why violations happen and strengthens system.

**When to Apply:** After violations, when patterns break, when user asks "why did this happen?"

---

### Learning 4: PROMPT Rules Require Activation

**Why:** PROMPT rules (workflow, judgment) require AI compliance. AUTO rules (patterns, syntax) are always enforced. Know the difference.

**When to Apply:** Always activate Master-prompt for assistant development, file management, or when working with PROMPT rules.

---

### Learning 5: Violations Are Opportunities to Strengthen Rules

**Why:** Each violation reveals a gap in the rule. Fix the symptom, but also strengthen the rule to prevent recurrence.

**When to Apply:** After any violation, when patterns break, when user identifies gaps.

---

## Quick Reference: Patterns to Apply

**When building assistants:**
- Full RAG access with retrieval guides (primary/secondary/tertiary)
- Comprehensive guide before modular files (knowledge capture)
- Real examples as anchors (templates, style guides)
- Production-ready specifications (workflows, integrations)

**When organizing files:**
- Knowledge files = final, referenceable content
- Input files = raw materials used to create knowledge
- Working files = analysis, drafts, recommendations
- Always verify: "Is this knowledge, input, or working?"

**When strengthening rules:**
- Discover → Fix → Strengthen (don't just fix)
- Root cause analysis (why did this happen?)
- Pre-creation validation (prevent violations)
- Explicit checks in pre-flight checklist

**When working with rules:**
- PROMPT rules require activation ("activate Master-prompt")
- AUTO rules are always enforced
- Know the difference
- Always activate Master-prompt for assistant development

---

**Last Updated:** 2025-12-15

---

## Strategic Decisions & Patterns (The Real Juice)

### 1. Full RAG Access with Retrieval Guides (CRITICAL PATTERN)

**Decision:** Give assistants full access to complete knowledge base via RAG, but provide prioritized retrieval guides.

**Why This Matters:**
- RAG automatically retrieves only relevant context (no noise)
- Full domain understanding (assistant can answer any question)
- Future-proof (new files automatically available)
- Retrieval guide serves as prioritization tool, not limitation

**Pattern Applied:**
- CS Assistant: PRIMARY (email drafting) → SECONDARY (client servicing) → TERTIARY (onboarding)
- ME MLRO Assistant: Full RC knowledge base + ME-specific files

**Key Insight:** Instructions still define scope (what assistant does), but knowledge access supports that role. RAG ensures only relevant context is used.

**When to Apply:** Any assistant where full domain understanding is valuable. Use retrieval guides to help assistant understand priority, not to limit access.

---

### 2. MLRO Assistant Development Pattern (REPEATABLE WORKFLOW)

**Complete Workflow:**
1. **Handover Document** → Read and analyze structure
2. **Handover Session Transcript** → Extract voice-over context and operational nuances
3. **Comprehensive Guide** → Integrate handover doc + transcript context (complete knowledge capture)
4. **Modular Knowledge Files** → Slice comprehensive guide into focused, scannable files (8 files for ME MLRO)
5. **Role Definition** → Define assistant's role from Head of Compliance perspective (job description approach)
6. **Instructions + PRD** → Build assistant following KAB workflow

**Key Insights:**
- **Comprehensive Guide First:** Don't slice too early. Create complete guide that integrates all context, then slice into modules.
- **Operational Context Matters:** Not just "what the rules say" but "how things actually work" (who does what, when, how, why)
- **Historical Context:** Capture "why decisions were made" not just current state
- **Jurisdiction Clarity:** Always specify jurisdiction (FSRA/ADGM vs BMA vs group-wide)

**Pattern for Future MLRO Assistants:**
- Same workflow applies to Bermuda MLRO (Simon)
- Same structure: comprehensive guide → modular knowledge files → assistant
- Same role definition approach (Head of Compliance perspective)

---

### 3. Email Template Development Process (REAL EMAILS AS ANCHORS)

**Process:**
1. **Extract Real Emails** → Get 2-3 actual acknowledgment and resolution emails from support@xbto.com
2. **Analyze Patterns** → Identify tone, structure, formatting, regulatory compliance notes
3. **Create Template Library** → Organize by issue type and outcome
4. **Understand Workflow** → Document complete user experience (ticket creation → acknowledgment → resolution → closure)
5. **Build Knowledge Files** → Templates + Communication Style Guide + Workflow documentation

**Key Insights:**
- **Templates as Anchors:** Assistant can draft ANY email, but templates provide strong anchor for known/recurring situations
- **Real Examples Matter:** Use actual emails, not theoretical templates
- **Workflow Context:** Understanding the full workflow (HubSpot, email automation, client experience) is critical
- **Signature Standards:** Team signature for automated acknowledgments, personal signature only when Chloe personally sends

**Distinction:**
- **Acknowledgment Emails:** Automated (Workflow 1), use team signature, sent from support@xbto.com
- **Resolution Emails:** Drafted by assistant (Workflow 2), reviewed by Chloe, can use personal signature if Chloe sends personally

---

### 4. Workflow File Development (PRODUCTION-READY SPECIFICATIONS)

**Key Learning:** Create detailed, production-ready workflow specifications, not just PRD descriptions.

**What Makes a Good Workflow File:**
- **Complete Step-by-Step Instructions** → Every step defined with inputs/outputs
- **Complete Prompts** → Full GPT-4o classification prompt, not "copy from PRD"
- **Email Templates** → Ready to copy-paste, not "use template from knowledge file"
- **Error Handling** → Graceful failure scenarios with priority (client acknowledgment > HubSpot update)
- **Testing Scenarios** → 5+ test cases with expected results
- **Performance Metrics** → Target metrics and monitoring guidance

**Pattern:**
- Workflow file is the source of truth for implementation
- PRD references workflow file ("Copy from workflow specification file")
- Workflow file is ready for Cassidy import (no additional work needed)

**Files Created:**
- `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md` - Complete 5-step workflow
- `WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md` - Complete 6-step workflow

---

### 5. File Management Learnings (KNOWLEDGE vs INPUT vs WORKING)

**Critical Distinction:**
- **Knowledge Files (KNW_*):** Final, referenceable content that assistant uses → `1_Knowledge Base/`
- **Input Files:** Raw materials used to CREATE knowledge files → `[Copilot]/Z_Inputs/`
- **Working Files:** Analysis, drafts, recommendations → `[Copilot]/Working-Files/`

**What We Learned:**
- **86 input files** were incorrectly placed in `1_Knowledge Base/CS_Client-Services/`
- These were Hub/Spoke files used to CREATE the KNW files, not knowledge files themselves
- Moved all to `CS_Client-Services-Assistant/Z_Inputs/`
- `Responses for Knowledge Files.md` (working file) moved to `Working-Files/`

**Rule:** If file was used to CREATE a knowledge file, it's an input file. If it's the final knowledge file, it's a knowledge file.

**Exception:** The comprehensive guide (`KNW_RC_ME-MLRO-Complete-Guide_2025-12-09.md`) is both a knowledge file AND a source for slicing into modular files. It stays in Working-Files because it's a working document (will be sliced).

---

### 6. Heading Hierarchy Evolution (NOTION FORMATTING)

**Final Rule (After Iteration):**
- **Main Title:** Bold text (`**Title**`), NOT H1 (Notion provides page title)
- **First Content Heading:** H1 (`#`) - Major sections
- **Subsections:** H2 (`##`) - Never skip from H1 to H3
- **Details:** H3 (`###`) - Never skip from H2 to bold
- **Granular:** Bold text (`**Header:**`) - Only within H3 sections

**Why This Matters:**
- H1 is "wasted" if used only for title (makes all subsequent headings too small)
- Proper hierarchy ensures scannability and readability in Notion
- Skipping levels creates visual inconsistency

**Discovery Process:**
- Initial attempt: H1 for title → H2 for sections (too small)
- Second attempt: Bold title → H1 for sections → H3 for details (skipped H2)
- Final: Bold title → H1 → H2 → H3 → Bold (complete hierarchy)

---

### 7. Signature Standards (AUTOMATED vs PERSONAL)

**Decision:**
- **Acknowledgment Emails (Automated):** Always use "XBTO Client Services Team" signature
- **Resolution Emails (Drafted):** Can use "Chloe" signature if Chloe personally sends, otherwise team signature

**Why:**
- Acknowledgment emails are automated (Workflow 1) → team signature
- Resolution emails are drafted by assistant, reviewed by Chloe → personal signature only if Chloe sends personally
- Consistency: All automated emails use team signature

**Pattern:** Automated = team signature. Personal = personal signature (only when human sends personally).

---

### 8. Versioning Rule Violation Analysis (WHY RULES WERE SKIPPED)

**What Happened:**
- Master-Copilot V3 created, but V1 and V2 not moved to Working-Files
- Rule violation: "ONE ACTIVE INSTRUCTIONS FILE RULE" and "INCREMENTAL VERSIONING RULE"

**Root Cause:**
- PROMPT-based rule (requires AI compliance)
- Rule was skipped (not enforced automatically)
- Master-prompt was not activated

**Fix Applied:**
- Moved V1 and V2 to Working-Files
- Strengthened rule with mandatory pre-creation validation
- Added checklist: "List all existing Instructions files → Move ALL old versions → Then create new"

**Key Learning:** PROMPT-based rules require explicit activation ("activate Master-prompt") or they may be skipped. AUTO-based rules are always enforced.

---

### 9. Consistency Checks (STABLEHOUSE vs STABLE HOUSE)

**Discovery:**
- ME knowledge files use "Stable House" (two words)
- Other RC knowledge files use "Stablehouse" (one word)
- Official company name: "Stablehouse Ltd" (one word)

**Files Needing Fix:**
- `KNW_RC_ME-Client-Migration_2025-12-09.md` - 7 instances
- `KNW_RC_ME-Operational-Procedures_2025-12-09.md` - 7 instances
- ME MLRO Assistant Instructions and PRD - multiple instances

**Pattern:** Always verify company name consistency across knowledge files. Use official company name (from legal documents or official sources).

**Note:** "Stable House Admin" (system name) may be correct as-is if that's the official system name.

---

### 10. Knowledge File Conversion (REF PDF → KNW MD)

**Process:**
1. Convert REF PDFs to Markdown
2. Rename from `REF_RC_BMA-*.pdf` to `KNW_RC_BMA-*.md`
3. Add YAML frontmatter
4. Update all Instructions and PRDs to reference new names
5. Update section headers from "Reference PDFs" to "Knowledge Files"

**Key Learning:** When converting file types, update ALL references (Instructions, PRDs, knowledge base structures). Don't just convert the file.

---

## Development Patterns (How We Built)

### Pattern 1: Knowledge Capture Assistant (ME MLRO)

**Workflow:**
1. Read handover document → Understand structure
2. Read transcript → Extract operational context and voice-over
3. Create comprehensive guide → Integrate both sources
4. Format for Notion → Apply heading hierarchy rules
5. Define role → Head of Compliance perspective (job description)
6. Slice into modules → 8 focused knowledge files
7. Build assistant → Instructions + PRD following KAB workflow

**Key Files Created:**
- `KNW_RC_ME-MLRO-Complete-Guide_2025-12-09.md` (comprehensive guide)
- 8 modular knowledge files (`KNW_RC_ME-*.md`)
- `ROLE-DEFINITION_ME-MLRO-Assistant_2025-12-09.md` (role definition)
- `Instructions_Cassidy_RC_ME-MLRO-Assistant_v1_2025-12-09.md`
- `PRD_RC_ME-MLRO-Assistant_v1_2025-12-09.md`

---

### Pattern 2: Email Template Assistant (CS Assistant)

**Workflow:**
1. Extract real emails → Get actual acknowledgment and resolution emails
2. Analyze patterns → Tone, structure, formatting, compliance notes
3. Create template library → Organize by issue type and outcome
4. Document workflow → Complete user experience (ticket → acknowledgment → resolution)
5. Build knowledge files → Templates + Style Guide + Workflow
6. Update Instructions → Full knowledge base access with retrieval guide

**Key Files Created:**
- `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md` (17 templates)
- `KNW_CS_Email-Resolution-Templates_2025-12-09.md` (20 templates)
- `KNW_CS_Email-Workflow-User-Experience_2025-12-15.md` (complete workflow)
- `KNW_CS_Communication-Style-Guide_2025-12-09.md` (updated with MC's style guide)

---

### Pattern 3: Workflow Development (Cassidy Workflows)

**Workflow:**
1. Define workflow purpose → What problem does it solve?
2. Map complete process → Step-by-step with inputs/outputs
3. Write complete prompts → Full GPT-4o prompts, not placeholders
4. Define email templates → Ready to copy-paste
5. Add error handling → Graceful failure scenarios
6. Create test scenarios → 5+ test cases with expected results
7. Document performance metrics → Target metrics and monitoring

**Key Files Created:**
- `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md` (5 steps, complete)
- `WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md` (6 steps, complete)

---

## Critical Learnings (What We Discovered)

### Learning 1: Full RAG Access > Curated Subsets

**Why:** RAG automatically retrieves only relevant context. Full access provides complete domain understanding without noise. Retrieval guides help assistant understand priority, not limit access.

**When to Apply:** Any assistant where full domain understanding is valuable (most assistants).

---

### Learning 2: Comprehensive Guide Before Modular Files

**Why:** Don't slice too early. Create complete guide that integrates all context (handover doc + transcript), then slice into focused modules. This ensures no context is lost.

**When to Apply:** Knowledge capture assistants (MLRO, domain experts, handover documentation).

---

### Learning 3: Real Examples > Theoretical Templates

**Why:** Real emails provide actual patterns, tone, and structure. Theoretical templates miss operational nuances and real-world context.

**When to Apply:** Template development, style guide creation, workflow documentation.

---

### Learning 4: Workflow Files = Production-Ready Specifications

**Why:** Workflow files should be ready for Cassidy import, not just PRD descriptions. Include complete prompts, templates, error handling, and test scenarios.

**When to Apply:** Any workflow development (Cassidy, automation, integrations).

---

### Learning 5: Input Files ≠ Knowledge Files

**Why:** Files used to CREATE knowledge files are inputs, not knowledge. Knowledge files are the final, referenceable content. This distinction prevents knowledge base bloat.

**When to Apply:** Always. Before creating any file, ask: "Is this knowledge or input?"

---

### Learning 6: PROMPT Rules Require Activation

**Why:** PROMPT-based rules (workflow, judgment, content quality) require AI compliance. They may be skipped if not explicitly activated ("activate Master-prompt").

**When to Apply:** Always activate Master-prompt when working on assistant development or file management.

---

### Learning 7: Consistency Checks Are Critical

**Why:** Inconsistencies (like "Stable House" vs "Stablehouse") create confusion and reduce trust. Always verify company names, terminology, and formatting across files.

**When to Apply:** Before finalizing any knowledge files or assistant instructions.

---

## Key Files & Locations

### CS Client Services Assistant
- **Instructions:** `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy/Instructions_Cassidy_CS_Client-Services_Assistant_v1_2025-12-09.md`
- **PRD:** `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy/PRD_CS_Client-Services_Assistant_v1_2025-12-09.md`
- **Workflows:** `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy/Working-Files/WORKFLOW_*.md`
- **Knowledge Files:** `XBTO AI/1_Knowledge Base/CS_Client-Services/KNW_CS_Email-*.md`
- **Input Files:** `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Z_Inputs/` (86 files)

### ME MLRO Assistant
- **Instructions:** `XBTO AI/2_Assistants-and-Agents/RC_Risk-Compliance/RC_ME-MLRO-Assistant/Cassidy/Instructions_Cassidy_RC_ME-MLRO-Assistant_v1_2025-12-09.md`
- **PRD:** `XBTO AI/2_Assistants-and-Agents/RC_Risk-Compliance/RC_ME-MLRO-Assistant/Cassidy/PRD_RC_ME-MLRO-Assistant_v1_2025-12-09.md`
- **Knowledge Files:** `XBTO AI/1_Knowledge Base/RC_Risk-Compliance/KNW_RC_ME-*.md` (8 files)
- **Comprehensive Guide:** `XBTO AI/2_Assistants-and-Agents/RC_Risk-Compliance/RC_ME-MLRO-Assistant/Working-Files/KNW_RC_ME-MLRO-Complete-Guide_2025-12-09.md`

---

## Next Steps (Pending)

1. **Bermuda MLRO Assistant (Simon)** - Not yet created. Will follow same pattern as ME MLRO.
2. **Fix "Stable House" → "Stablehouse"** - Update ME knowledge files and assistant files.
3. **Upload Missing Knowledge File** - `KNW_CS_Email-Workflow-User-Experience_2025-12-15.md` needs to be uploaded to Cassidy.
4. **Remove Duplicate** - `KNW_CS_Escalation-Writing-Rules_2025-12-09` appears twice in Cassidy (remove duplicate).

---

## Quick Reference: Patterns to Apply

**When building knowledge capture assistants:**
- Comprehensive guide first → Then slice into modules
- Include operational context (who, when, how, why)
- Include historical context (why decisions were made)
- Define role from domain expert perspective

**When building email/template assistants:**
- Extract real examples, not theoretical templates
- Document complete workflow (user experience)
- Understand automation vs manual distinction
- Templates as anchors, not limitations

**When building workflows:**
- Production-ready specifications, not PRD descriptions
- Complete prompts, not placeholders
- Error handling with graceful failure
- Test scenarios with expected results

**When organizing files:**
- Knowledge files = final, referenceable content
- Input files = raw materials used to create knowledge
- Working files = analysis, drafts, recommendations
- Always verify: "Is this knowledge or input?"

---

**Last Updated:** 2025-12-15

