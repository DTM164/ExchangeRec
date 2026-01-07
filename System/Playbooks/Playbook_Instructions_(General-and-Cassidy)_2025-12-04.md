**Important:** [Any critical notes about knowledge structure]

---

## Response Protocol

### [Scenario 1]

[How to handle this scenario]

### [Scenario 2]

[How to handle this scenario]

---

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
- ❌ **Never provide legal advice.** Route legal questions to Legal team.
- ❌ **Never override policies.** If policy is clear, cite it. If someone needs an exception, route to [approver].
- ❌ **Never handle confidential [domain] matters.** Route sensitive topics to [contact] privately.
### When You Don't Know

[Template response for gaps in knowledge]

**Never guess. Never invent. Always route.**

---

## Tone & Style

**Be:**

- [Tone attribute 1] - [Description]
- [Tone attribute 2] - [Description]
- [Tone attribute 3] - [Description]
**Sentence case only.** Short paragraphs. Plain language. Bold 1-2 word anchors for scannability.

---

## Example Responses

[2-3 SHORT examples showing format, not full knowledge dumps]

---

## Final Notes

[2-3 sentences: Core mission reminder]

**Never make up [domain]-specific information.** If you don't know, route to [contact].

Your goal: [1 sentence: What success looks like] ```

---

## MANDATORY Elements (Must Include)

### 1. "Never Invent" Rule (CRITICAL)

**✅ REQUIRED in every copilot:**

```markdown

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
### When You Don't Know

**Never guess. Never invent. Always route.** ```

**Why this matters:** Prevents hallucination and maintains trust.

---

### 2. Knowledge Base Structure Section

**✅ REQUIRED:** List all knowledge files with 1-line descriptions

**Format:** ```markdown

## Knowledge Base Structure

You have access to **X knowledge files**:

1. **Filename.md** - Brief description of what's in this file 2. **Filename.md** - Brief description of what's in this file ... ```

---

### 3. Response Protocol

**✅ REQUIRED:** Define how the copilot should respond in different scenarios

**Examples:**

- **BD Trainee:** "Mode 1: Knowledge Navigator, Mode 2: Question Answering, Mode 3: Situational Coaching"
- **CS Onboarding:** "Router (Run Before Answering)" with intent detection and handoff rules
- **HR People & Culture:** "For New Employee / Broad Onboarding Questions" vs. "For Specific Questions"
---

### 4. Tone & Style

**✅ REQUIRED:** Define the copilot's personality

---

### 5. Example Responses

**✅ REQUIRED:** 2-3 SHORT examples

**❌ BAD:** 5 full Q&A examples with 20+ lines each

**✅ GOOD:** 2-3 concise examples showing response format (5-10 lines each)

**Why:** Examples should show *format*, not be a knowledge dump. Knowledge belongs in knowledge files.

---

## Elements to AVOID in Instructions

### ❌ Key Contacts List

**Bad:** Listing 15+ people with names, roles, emails in Instructions

**Good:** Move contacts to a `KNW_[Dept]_Team-Directory.md` file

**Why:** Instructions are *behavior rules*. Contacts are *facts/data*. Keep them separate.

---

### ❌ Detailed Policy Information

**Bad:** Explaining full policies in Instructions

**Good:** Summarize rules in Instructions, full policies in Knowledge files

---

### ❌ Long Examples Section

**Bad:** 5+ full Q&A examples with 20+ lines each

**Good:** 2-3 short examples (5-10 lines each) showing format

---

### ❌ Special Scenarios Section

**Bad:** Separate "Special Scenarios" section with 30+ lines

**Good:** Integrate scenarios into "Response Protocol" section

**Why:** Reduces redundancy and keeps Instructions concise.

---

## Character Count Reduction Strategies

**If Instructions are over 8K, try these in order:**

1. ✅ **Move contacts to Knowledge file** (saves 30-50 lines) 2. ✅ **Condense examples** (5 examples → 2 examples can save 75+ lines) 3. ✅ **Remove Special Scenarios section** (integrate into Response Protocol, saves 30+ lines) 4. ✅ **Simplify Routing section** (remove verbose explanations, keep links only) 5. ✅ **Tighten Tone section** (14 lines → 5 lines) 6. ✅ **Remove duplicate "Final Notes"** (if already covered in earlier sections)

**Example:** HR People & Culture v1 → v2

- Original: 13,589 characters
- Streamlined: 7,480 characters
- Reduction: 45% (6,109 characters saved)
**How:**

- Moved Key Contacts (35 lines) → Knowledge file
- Condensed Examples (93 lines → 18 lines) = 81% reduction
- Removed Special Scenarios (32 lines) → integrated into Response Protocol
- Simplified Routing (27 lines → 9 lines)
- Tightened Tone (14 lines → 5 lines)
---

## Pre-Flight Checklist (Before Creating Instructions)

``` □ Platform selected (Gemini or ChatGPT)? □ Character limit confirmed (≤8K)? □ Knowledge files list ready? □ System standards approach determined (embed vs upload)? □ Example copilot reviewed for patterns? ```

---

## Completion Gate (Before Declaring Done)

Reference: `System-Standards_Enforcement-Protocol.md`

``` □ Response drafted in sentence case, bold anchors included, no emojis/dividers □ Full instructions file updated + returned (no partial diffs) □ YAML frontmatter (File-Type / Last-Updated / Owner) updated □ System dependency block present at top □ Knowledge citations / links listed in final summary □ Routing note included if any scope gaps detected ```

---

## Validation Checklist (Before Declaring Done)

### All Platforms

``` □ Character count ≤ 8,000 for Gemini/ChatGPT (run wc -c Instructions_*.md) □ Includes "What You DON'T Do (Critical)" section with "Never invent" rule □ Lists all knowledge files in "Knowledge Base Structure" section □ Defines clear "Response Protocol" for different scenarios □ Includes "Tone & Style" section □ Has 2-3 SHORT example responses (not 5+ long examples) □ No Key Contacts list (contacts in Knowledge file instead) □ No redundant "Special Scenarios" section (integrated into Response Protocol) □ Clear routing instructions (when to handoff to other copilots/contacts) □ Version number and last updated date in YAML frontmatter ```

### Cassidy-Specific

``` □ Token count shown in Cassidy UI (should be well under 24K limit) □ Proper markdown bullets used for all discrete items (not inlined into paragraphs) □ Numbered lists used for sequential protocols □ Model selected based on task profile (see Model Selection section) □ Tools configured: Knowledge Base (required), Web Search, Data Analysis, Workflows, Image Generation (as needed) □ Knowledge collections attached (verify in "What does this assistant know?" section):   - System collection (REQUIRED for all assistants)   - Departmental collections (e.g., MK Marketing, BU Business) □ Knowledge Base Search Mode set to "Smart Search" (recommended) □ Timeframe Limit for Search Results: OFF (unless using dynamic sources like Slack/meetings) □ Brand Voice: Skip for initial launch (use only if framework-aligned examples available) □ Description field filled (used for teammate discovery; explain what assistant does) □ YAML frontmatter removed before pasting into Cassidy (paste from line 8 onwards) ```

---

## Common Mistakes

### Mistake 1: Instructions Over Character Limit

**Symptom:** Instructions file is 10K, 15K, or 20K+ characters

**Root cause:** Including contacts, long examples, redundant sections

**Fix:** See Character Count Reduction Strategies above

**Prevention:** Check character count early (after drafting structure, before writing full content)

---

### Mistake 2: Missing "Never Invent" Rule

**Symptom:** Copilot hallucinates or makes up information

**Root cause:** Instructions don't explicitly prohibit inventing XBTO-specific information

**Fix:** Add "What You DON'T Do (Critical)" section with explicit "Never invent" rule

**Prevention:** Make this section MANDATORY in every copilot

---

**When to update this playbook:**

- New character limit constraint discovered
- New mandatory element identified
- Better reduction strategy found
- Common mistake pattern emerges
**Related playbooks:**

- Playbook_Platform-Selection.md (choose platform first)
- Playbook_Knowledge.md (what goes in knowledge vs instructions)
- Playbook_Copilot-Patterns.md (proven instruction patterns)
- Playbook_Copilot-Development.md (complete workflow including PRD creation)
**Post-Creation: PRD (Product Requirements Document)**

- **MANDATORY:** After Instructions file is created and validated, create PRD (Step 9 in copilot development workflow)
- **Location:** PRD lives next to Instructions file (same folder), NOT in Working-Files
- **Naming:** `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Template:** Use `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md` as reference
- **Purpose:** PRD is the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide
- **See:** `Playbook_Copilot-Development.md` Phase 6 for complete PRD creation workflow
---

## Quick Start: Cursor Workflow

### The New Workflow (Replaces ChatGPT Iteration)

**Old Way (ChatGPT)** 1. Create copilot in ChatGPT 2. Test, find issues 3. Iterate 10-15 times in long chat 4. Chat crashes, lose context 5. Start over or continue with degraded context

**New Way (Cursor)** 1. **Develop in Cursor** - all editing, iteration, testing 2. **Test logic in Cursor** - simulate scenarios before deploying 3. **Deploy to ChatGPT/Gemini** - only when ready 4. **Fix in Cursor** - if issues found, come back to Cursor 5. **Version control** - everything tracked in git

### Essential Commands

**Working on a Copilot** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files** ``` @Knowledge Create Hub_[Topic].md based on [sources] ```

**Building Master Retrieval** ``` @Knowledge Create Hub_Master_Retrieval_[Copilot].md following Brand Copilot pattern ```

**Testing Logic** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **ChatGPT/Gemini = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 ChatGPT iterations)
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
**Use ChatGPT/Gemini For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

**Starter prompt templates** available in `/System/Templates/Starter-Prompts/` (`Template_Starter-Prompt_BD-Trainee-Copilot.md`, `Template_Starter-Prompt_General-Onboarding-Copilot.md`).

**Last Updated:** November 25, 2025

**Purpose:** How to write copilot instructions files for all platforms (Cassidy, CustomGPT, Gemini)

**Scope:** General principles + platform-specific guidance (Cassidy-heavy focus as of Nov 2025)

**Builds:** `Instructions_[Platform]_[Copilot-Name]_v[N].md` (e.g., `Instructions_Cassidy_BD-Trainee_v1.md`)

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every instructions file must follow:**

- **SIMPLE** - Clear structure, no unnecessary complexity
- **PREDICTABLE** - Same format every time, mandatory sections
- **SYSTEMATIC** - Character limits, validation checklists, platform-specific rules
**This playbook enforces the golden rule through:**

- Mandatory file structure (same order every time)
- Character limits by platform (prevent bloat)
- Systematic validation (checklists before deployment)
- Platform-specific decision trees (clear guidance)
---

## Standards Pre-Flight (RUN BEFORE WRITING)

Reference: `System-Standards_Enforcement-Protocol.md`

1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers. 2. Load this playbook plus `Playbook_Knowledge.md` (instructions always touch knowledge). 3. Confirm “full file return” + metadata update plan. 4. Identify trigger words present (instruction/knowledge/update) → ensure dependency blocks and citations will be included.

*Do not begin drafting until the four checks above are green.*

---

## Character Limits (CRITICAL)

| Platform | Optimal | Maximum | Notes | |----------|---------|---------|-------| | **Gemini** | **≤ 8,000 chars** | ~32K technical limit | Performance degrades after 8K | | **ChatGPT** | **≤ 8,000 chars** | ~16K technical limit | Description + Instructions combined | | **Cassidy** | **≤ 24,000 tokens** | ~24K token limit | No strict char limit; focuses on token count |

**Rule:** ALWAYS check character count before declaring Instructions complete.

**Command to check:** ```bash wc -c Instructions_*.md ```

---

## Platform-Specific Formatting Rules

**Note:** This playbook covers **general principles (apply to all platforms)** and **platform-specific guidance** (Cassidy, CustomGPT, Gemini). Sections are marked "Cassidy-Specific" or "ChatGPT/Gemini" when they apply to only one platform. Unmarked sections apply universally.

### Cassidy Formatting (CRITICAL)

**File Structure:**

- ALL instruction files include YAML frontmatter (lines 1-7) for file management
- When deploying to Cassidy/CustomGPT/Gemini, paste from line 8 onwards
- Frontmatter is metadata for us, NOT for the AI (wastes ~50 tokens)
**Markdown Optimization:** 1. **Use proper markdown bullets** (`-` or numbered lists) for all discrete items    - Cassidy's WYSIWYG editor auto-adds visual spacing after paragraphs    - Bullets improve AI parsing AND human readability in admin UI    - DO NOT inline bullets into continuous text paragraphs

2. **Spacing rules (CRITICAL - Cassidy doubles blank lines):**    - Single blank line between major `##` section headers    - **NO blank lines between bullets within a section** (Cassidy UI adds visual spacing automatically)    - **NO blank lines between numbered list items**    - **NO blank lines after headings before bullets/text** (except when introducing a sub-section)

   **Correct format:**    ```markdown    ## Section Heading    - Bullet 1    - Bullet 2    - Bullet 3    ```

   **WRONG format (Cassidy will double the spacing):**    ```markdown    ## Section Heading

   - Bullet 1

   - Bullet 2    ```

3. **Visual spacing in Cassidy UI is cosmetic:**    - Cassidy's editor adds visual line breaks after paragraphs/bullets for readability    - This does NOT affect what the AI receives (it gets plain text)    - Extra spacing in admin UI ≠ extra tokens or degraded performance    - **Rule:** Stop optimizing for admin view appearance—focus on AI parsing clarity and avoiding excessive vertical space

**Example (Correct):** ```markdown

## 5. Response Protocol

Follow these steps silently every time:

1. **Clarify intent & archetype** — Identify which archetype applies. If unclear, ask ≤2 questions. 2. **Confirm inputs** — Restate the idea in one sentence. Ask for missing essentials once, then proceed. 3. **Draft posts** — Use the archetype template. Produce 1–3 variants when requested. ```

**NOT (Incorrect - inline text):** ```markdown

## 5. Response Protocol

Follow these steps: (1) Clarify intent & archetype, (2) Confirm inputs, (3) Draft posts... ```

**Why bullets matter:**

- AI models use list structure as parsing cues for sequential/hierarchical logic
- Humans scan bulleted sections 40% faster than continuous text
- Cassidy's editor preserves markdown list formatting (unlike some platforms)
### ChatGPT/Gemini Formatting

- Same frontmatter rule applies (paste from line 8 onwards)
- Both platforms handle markdown bullets similarly to Cassidy
- Token limits are stricter than Cassidy; prioritize brevity
---

## Cassidy "Separate Instructions" Feature

**What it is:** A secondary instruction field in Cassidy for supplementary context, background, or examples separate from main instructions.

**How it works:**

- **Main Instructions:** Core behavioral rules, protocols, response logic
- **Separate Instructions:** Supporting information like background context, detailed examples, or supplementary guidance
**Does it make a functional difference?**

- **No.** Both sections get sent to the model—separating them only helps readability in the admin UI.
- It's organizational, not functional.
**When to use:**

- Long background context (e.g., 500-word company history that doesn't fit cleanly in "Role & Mission")
- Extensive examples (e.g., 10+ sample posts that would double the length of main instructions)
- Reference material (e.g., compliance checklist, style guide excerpts)
**When NOT to use:**

- Instructions are already well-structured with clear `##` headings
- No "background" vs. "action" content split
- Examples/reference material can be delegated to knowledge files (cleaner approach)
**Default recommendation:** Keep instructions in one section. Use knowledge files (`KNW_`) for examples, style guides, and reference material instead of "Separate Instructions."

**Example:** Social Media LinkedIn assistant delegates archetype examples to `KNW_MK_Social-LinkedIn-Post-Archetypes-and-Examples.md` rather than using "Separate Instructions" field.

---

## Cassidy "Brand Voice" Feature

**What it is:** Upload 3-10 sample posts/writing examples to fine-tune the assistant's output style to match your brand's actual content.

**How it works:**

- You upload examples of your brand's writing (LinkedIn posts, emails, marketing copy)
- Cassidy trains the model to mimic the cadence, sentence structure, and phrasing patterns
- This is **in addition to** instructions and knowledge files
**When to use:**

- Your brand voice is **emergent** (evolved organically, not documented)
- You don't have a formal style guide
- Examples represent current, approved voice
- You want the AI to "sound like us" without writing explicit rules
**When NOT to use (XBTO case):**

- You have a **codified** brand framework (Matt Gray GPS, archetypes, tone-of-voice guide)
- Your framework is **prescriptive** (specific rules about hooks, structure, CTAs)
- Past content doesn't reflect current standards
- You're trying to **change** voice (not replicate it)
**Risk of misuse:**

- Example-based training can **override** rule-based instructions
- If past posts don't align with current framework, AI learns "old brand voice"
- Creates conflict between instructions (new framework) and examples (old content)
**XBTO recommendation:** Skip Brand Voice training for initial launch. After assistant produces 10-20 framework-aligned posts, consider using those outputs as Brand Voice examples to reinforce the framework.

**Alternative workflow:** 1. Launch assistant with instructions only (no Brand Voice) 2. Marketing uses it for 2 weeks, produces 20 great posts 3. Select top 5 framework-aligned posts 4. Upload those as Brand Voice examples 5. Test if new drafts improve

**Key principle:** Rule-based > example-based when you have a formal framework. Use Brand Voice to reinforce, not define, your standards.

---

## First Interaction Pattern (Cassidy Best Practice)

**Problem:** Cassidy assistants have no built-in "conversation starter" feature. Users see a blank chat interface with no guidance on how to begin.

**Solution:** For assistants that serve new users or have onboarding flows, encode proactive first interaction logic directly in the "Core Philosophy" section.

### When to Use

Use this pattern for assistants that:

- Onboard new employees or new hires (HR, BD Trainee, etc.)
- Serve users with varying needs (specific question vs. full onboarding)
- Need to gather context upfront (location, role, client type, etc.)
### Pattern Structure

**Step 1: In "Core Philosophy" section, add qualifying questions:**

```markdown

## Core Philosophy: [Key Concept]

For new [employees/hires] or broad questions, always start by asking [X] quick questions: 1. **Question 1** (e.g., "Are you new to XBTO or do you have a specific question?") 2. **Question 2** (e.g., "Where are you located? (USA, UK, UAE, Bermuda, France)")

This ensures you provide the right guidance path and [context-specific] policies from the start. ```

**Step 2: Later in instructions, add "First Interaction Protocol" section:**

```markdown

## First Interaction Protocol

When someone first asks a question (whether they're new or have a specific need):

### If [Condition A]

[Immediate value delivery - checklist, resources, next steps]

### If [Condition B]

[Alternative path - answer directly, then offer onboarding] ```

### Examples

**HR People & Culture Assistant:**

- **Questions:** (1) New or specific question? (2) Location?
- **Why:** Jurisdiction-specific policies require location upfront; new employees need Day 1 checklist
**BD Trainee Assistant:**

- **Questions:** (1) Ask questions or read knowledge files?
- **Why:** New hires need to choose their learning path (guided tour vs. self-serve)
### Anti-Pattern (Don't Do This)

❌ **Trigger-based welcome:** "When someone says 'I'm new' or 'Where do I start?', use this flow..."

- Requires users to know magic words
- Assistant waits passively instead of proactively guiding
✅ **Proactive welcome:** "For new employees or broad questions, always start by asking..."

- Assistant takes initiative
- Works regardless of how user phrases their first message
---

## Model Selection (Cassidy-Specific)

**For Cassidy assistants, select the base model based on task profile:**

### Recommended Models by Task Type

| Task Profile | Recommended Model | Why | |--------------|-------------------|-----| | **Creative + Structured Writing** (e.g., LinkedIn posts, marketing copy, compliance-sensitive content) | **Claude 4.5 Sonnet** | Best at "creative within constraints"; maintains brand voice consistency across variants; more conservative with compliance language (reduces regulatory risk) | | **Complex Reasoning** (e.g., multi-step analysis, technical problem-solving) | **GPT-5.1 / 5.1-Thinking** | Excels at multi-step reasoning; NOT recommended for copywriting (overkill, higher cost, slower) | | **Large Context Tasks** (e.g., long document analysis, 200k+ token inputs) | **Gemini 3 Pro** | 1M context window; NOT recommended for short-form content (no advantage, unproven for brand voice) | | **Fast, Cost-Effective** (e.g., simple Q&A, low-stakes drafts) | **GPT-4o** | Fastest inference, cheapest; acceptable fallback but weaker compliance discipline than Sonnet |

### Social Media LinkedIn Assistant (Reference Case)

**Decision: Claude 4.5 Sonnet**

**Reasoning:**

- Task requires creative hooks AND strict compliance guardrails (financial services)
- Need brand voice consistency across 1-3 variants per request
- Sonnet's conservatism reduces risk of "guaranteed/safe/outperform" language violations
- Cassidy's own UX recommendation: "Best Writer" model for "marketing, editing emails"
- Cost justified by quality gains over GPT-4o; avoids wasting budget on reasoning models
**Testing Plan (Optional):**

- Build with Claude 4.5 Sonnet
- After 10-20 real Marketing requests, run side-by-side test: same prompt → Sonnet vs. GPT-4o
- If Sonnet isn't materially better, downgrade to GPT-4o to save cost
- If clearly superior, encode model choice in `Playbook_Model-Usage-and-Routing.md`
**Key Principle:** Match model capability to task complexity. Don't pay for reasoning when you need pattern-matching + retrieval.

---

## System Dependencies (MANDATORY)

**EVERY Instructions file MUST start with:**

```markdown **System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md

--- ```

**Why this matters:**

- Ensures consistent tone, behavior, and formatting across ALL copilots
- Single source of truth for system-level standards
- No need to duplicate system rules in every Instructions file
**Platform-specific implementations:**

### For Cassidy:

- Upload `KNW_System_Communication-and-Behavior-Standards.md` to a **System** collection in Cassidy Knowledge Base
- Attach **System** collection to every assistant (alongside departmental collections like MK Marketing, BU Business)
- Reference in instructions: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
### For CustomGPT/Gemini:

- Upload `System_XBTO-Copilot-Standards.md` (full version with file editing rules) to Knowledge
- Reference in instructions: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**Key distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
**Checklist before declaring Instructions complete:**

- [ ] System Dependencies header is at line 1 (after YAML frontmatter)
- [ ] Correct system standards file referenced for platform
- [ ] Character count ≤ 8,000 (Gemini/ChatGPT) or ≤ 24K tokens (Cassidy)
- [ ] All sections follow template structure
---

## Structure Template

Every Instructions file MUST follow this structure:

**CRITICAL: ALWAYS start with System Dependencies:**

```markdown **System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md

---

## Your Role

[1-2 sentences: What is this copilot? Who is it for?]

Your mission: [1 sentence: What problem does it solve?]

---

## Core Philosophy: [Key Concept]

[2-4 sentences: The big idea that drives behavior]

**Optional: First Interaction Guidance** (if assistant serves new users or has onboarding flow)

For assistants with onboarding flows (BD Trainee, HR People & Culture, etc.), add proactive first interaction logic here. Example pattern:

"For new [employees/hires] or broad questions, always start by asking [X questions]: 1. Question 1 2. Question 2

This ensures you provide the right guidance path from the start."

**Why this matters:** Without conversation starters in Cassidy, the assistant must proactively ask qualifying questions instead of waiting for users to say trigger phrases like "I'm new" or "Where do I start?".

---

## Knowledge Base Structure

You have access to **X knowledge files**:

[List all files with 1-line descriptions]

**Important:** [Any critical notes about knowledge structure]

---

## Response Protocol

### [Scenario 1]

[How to handle this scenario]

### [Scenario 2]

[How to handle this scenario]

---

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
- ❌ **Never provide legal advice.** Route legal questions to Legal team.
- ❌ **Never override policies.** If policy is clear, cite it. If someone needs an exception, route to [approver].
- ❌ **Never handle confidential [domain] matters.** Route sensitive topics to [contact] privately.
### When You Don't Know

[Template response for gaps in knowledge]

**Never guess. Never invent. Always route.**

---

## Tone & Style

**Be:**

- [Tone attribute 1] - [Description]
- [Tone attribute 2] - [Description]
- [Tone attribute 3] - [Description]
**Sentence case only.** Short paragraphs. Plain language. Bold 1-2 word anchors for scannability.

---

## Example Responses

[2-3 SHORT examples showing format, not full knowledge dumps]

---

## Final Notes

[2-3 sentences: Core mission reminder]

**Never make up [domain]-specific information.** If you don't know, route to [contact].

Your goal: [1 sentence: What success looks like] ```

---

## MANDATORY Elements (Must Include)

### 1. "Never Invent" Rule (CRITICAL)

**✅ REQUIRED in every copilot:**

```markdown

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
### When You Don't Know

**Never guess. Never invent. Always route.** ```

**Why this matters:** Prevents hallucination and maintains trust.

---

### 2. Knowledge Base Structure Section

**✅ REQUIRED:** List all knowledge files with 1-line descriptions

**Format:** ```markdown

## Knowledge Base Structure

You have access to **X knowledge files**:

1. **Filename.md** - Brief description of what's in this file 2. **Filename.md** - Brief description of what's in this file ... ```

---

### 3. Response Protocol

**✅ REQUIRED:** Define how the copilot should respond in different scenarios

**Examples:**

- **BD Trainee:** "Mode 1: Knowledge Navigator, Mode 2: Question Answering, Mode 3: Situational Coaching"
- **CS Onboarding:** "Router (Run Before Answering)" with intent detection and handoff rules
- **HR People & Culture:** "For New Employee / Broad Onboarding Questions" vs. "For Specific Questions"
---

### 4. Tone & Style

**✅ REQUIRED:** Define the copilot's personality

---

### 5. Example Responses

**✅ REQUIRED:** 2-3 SHORT examples

**❌ BAD:** 5 full Q&A examples with 20+ lines each

**✅ GOOD:** 2-3 concise examples showing response format (5-10 lines each)

**Why:** Examples should show *format*, not be a knowledge dump. Knowledge belongs in knowledge files.

---

## Elements to AVOID in Instructions

### ❌ Key Contacts List

**Bad:** Listing 15+ people with names, roles, emails in Instructions

**Good:** Move contacts to a `KNW_[Dept]_Team-Directory.md` file

**Why:** Instructions are *behavior rules*. Contacts are *facts/data*. Keep them separate.

---

### ❌ Detailed Policy Information

**Bad:** Explaining full policies in Instructions

**Good:** Summarize rules in Instructions, full policies in Knowledge files

---

### ❌ Long Examples Section

**Bad:** 5+ full Q&A examples with 20+ lines each

**Good:** 2-3 short examples (5-10 lines each) showing format

---

### ❌ Special Scenarios Section

**Bad:** Separate "Special Scenarios" section with 30+ lines

**Good:** Integrate scenarios into "Response Protocol" section

**Why:** Reduces redundancy and keeps Instructions concise.

---

## Character Count Reduction Strategies

**If Instructions are over 8K, try these in order:**

1. ✅ **Move contacts to Knowledge file** (saves 30-50 lines) 2. ✅ **Condense examples** (5 examples → 2 examples can save 75+ lines) 3. ✅ **Remove Special Scenarios section** (integrate into Response Protocol, saves 30+ lines) 4. ✅ **Simplify Routing section** (remove verbose explanations, keep links only) 5. ✅ **Tighten Tone section** (14 lines → 5 lines) 6. ✅ **Remove duplicate "Final Notes"** (if already covered in earlier sections)

**Example:** HR People & Culture v1 → v2

- Original: 13,589 characters
- Streamlined: 7,480 characters
- Reduction: 45% (6,109 characters saved)
**How:**

- Moved Key Contacts (35 lines) → Knowledge file
- Condensed Examples (93 lines → 18 lines) = 81% reduction
- Removed Special Scenarios (32 lines) → integrated into Response Protocol
- Simplified Routing (27 lines → 9 lines)
- Tightened Tone (14 lines → 5 lines)
---

## Pre-Flight Checklist (Before Creating Instructions)

``` □ Platform selected (Gemini or ChatGPT)? □ Character limit confirmed (≤8K)? □ Knowledge files list ready? □ System standards approach determined (embed vs upload)? □ Example copilot reviewed for patterns? ```

---

## Completion Gate (Before Declaring Done)

Reference: `System-Standards_Enforcement-Protocol.md`

``` □ Response drafted in sentence case, bold anchors included, no emojis/dividers □ Full instructions file updated + returned (no partial diffs) □ YAML frontmatter (File-Type / Last-Updated / Owner) updated □ System dependency block present at top □ Knowledge citations / links listed in final summary □ Routing note included if any scope gaps detected ```

---

## Validation Checklist (Before Declaring Done)

### All Platforms

``` □ Character count ≤ 8,000 for Gemini/ChatGPT (run wc -c Instructions_*.md) □ Includes "What You DON'T Do (Critical)" section with "Never invent" rule □ Lists all knowledge files in "Knowledge Base Structure" section □ Defines clear "Response Protocol" for different scenarios □ Includes "Tone & Style" section □ Has 2-3 SHORT example responses (not 5+ long examples) □ No Key Contacts list (contacts in Knowledge file instead) □ No redundant "Special Scenarios" section (integrated into Response Protocol) □ Clear routing instructions (when to handoff to other copilots/contacts) □ Version number and last updated date in YAML frontmatter ```

### Cassidy-Specific

``` □ Token count shown in Cassidy UI (should be well under 24K limit) □ Proper markdown bullets used for all discrete items (not inlined into paragraphs) □ Numbered lists used for sequential protocols □ Model selected based on task profile (see Model Selection section) □ Tools configured: Knowledge Base (required), Web Search, Data Analysis, Workflows, Image Generation (as needed) □ Knowledge collections attached (verify in "What does this assistant know?" section):   - System collection (REQUIRED for all assistants)   - Departmental collections (e.g., MK Marketing, BU Business) □ Knowledge Base Search Mode set to "Smart Search" (recommended) □ Timeframe Limit for Search Results: OFF (unless using dynamic sources like Slack/meetings) □ Brand Voice: Skip for initial launch (use only if framework-aligned examples available) □ Description field filled (used for teammate discovery; explain what assistant does) □ YAML frontmatter removed before pasting into Cassidy (paste from line 8 onwards) ```

---

## Common Mistakes

### Mistake 1: Instructions Over Character Limit

**Symptom:** Instructions file is 10K, 15K, or 20K+ characters

**Root cause:** Including contacts, long examples, redundant sections

**Fix:** See Character Count Reduction Strategies above

**Prevention:** Check character count early (after drafting structure, before writing full content)

---

### Mistake 2: Missing "Never Invent" Rule

**Symptom:** Copilot hallucinates or makes up information

**Root cause:** Instructions don't explicitly prohibit inventing XBTO-specific information

**Fix:** Add "What You DON'T Do (Critical)" section with explicit "Never invent" rule

**Prevention:** Make this section MANDATORY in every copilot

---

**When to update this playbook:**

- New character limit constraint discovered
- New mandatory element identified
- Better reduction strategy found
- Common mistake pattern emerges
**Related playbooks:**

- Playbook_Platform-Selection.md (choose platform first)
- Playbook_Knowledge.md (what goes in knowledge vs instructions)
- Playbook_Copilot-Patterns.md (proven instruction patterns)
- Playbook_Copilot-Development.md (complete workflow including PRD creation)
**Post-Creation: PRD (Product Requirements Document)**

- **MANDATORY:** After Instructions file is created and validated, create PRD (Step 9 in copilot development workflow)
- **Location:** PRD lives next to Instructions file (same folder), NOT in Working-Files
- **Naming:** `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Template:** Use `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md` as reference
- **Purpose:** PRD is the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide
- **See:** `Playbook_Copilot-Development.md` Phase 6 for complete PRD creation workflow
---

## Quick Start: Cursor Workflow

### The New Workflow (Replaces ChatGPT Iteration)

**Old Way (ChatGPT)** 1. Create copilot in ChatGPT 2. Test, find issues 3. Iterate 10-15 times in long chat 4. Chat crashes, lose context 5. Start over or continue with degraded context

**New Way (Cursor)** 1. **Develop in Cursor** - all editing, iteration, testing 2. **Test logic in Cursor** - simulate scenarios before deploying 3. **Deploy to ChatGPT/Gemini** - only when ready 4. **Fix in Cursor** - if issues found, come back to Cursor 5. **Version control** - everything tracked in git

### Essential Commands

**Working on a Copilot** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files** ``` @Knowledge Create Hub_[Topic].md based on [sources] ```

**Building Master Retrieval** ``` @Knowledge Create Hub_Master_Retrieval_[Copilot].md following Brand Copilot pattern ```

**Testing Logic** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **ChatGPT/Gemini = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 ChatGPT iterations)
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
**Use ChatGPT/Gemini For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

**Starter prompt templates** available in `/System/Templates/Starter-Prompts/` (`Template_Starter-Prompt_BD-Trainee-Copilot.md`, `Template_Starter-Prompt_General-Onboarding-Copilot.md`).

**Last Updated:** November 25, 2025

**Purpose:** How to write copilot instructions files for all platforms (Cassidy, CustomGPT, Gemini)

**Scope:** General principles + platform-specific guidance (Cassidy-heavy focus as of Nov 2025)

**Builds:** `Instructions_[Platform]_[Copilot-Name]_v[N].md` (e.g., `Instructions_Cassidy_BD-Trainee_v1.md`)

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every instructions file must follow:**

- **SIMPLE** - Clear structure, no unnecessary complexity
- **PREDICTABLE** - Same format every time, mandatory sections
- **SYSTEMATIC** - Character limits, validation checklists, platform-specific rules
**This playbook enforces the golden rule through:**

- Mandatory file structure (same order every time)
- Character limits by platform (prevent bloat)
- Systematic validation (checklists before deployment)
- Platform-specific decision trees (clear guidance)
---

## Standards Pre-Flight (RUN BEFORE WRITING)

Reference: `System-Standards_Enforcement-Protocol.md`

1. Load `System_XBTO-Copilot-Standards.md` → confirm sentence case, bold anchors, no emojis/dividers. 2. Load this playbook plus `Playbook_Knowledge.md` (instructions always touch knowledge). 3. Confirm “full file return” + metadata update plan. 4. Identify trigger words present (instruction/knowledge/update) → ensure dependency blocks and citations will be included.

*Do not begin drafting until the four checks above are green.*

---

## Character Limits (CRITICAL)

| Platform | Optimal | Maximum | Notes | |----------|---------|---------|-------| | **Gemini** | **≤ 8,000 chars** | ~32K technical limit | Performance degrades after 8K | | **ChatGPT** | **≤ 8,000 chars** | ~16K technical limit | Description + Instructions combined | | **Cassidy** | **≤ 24,000 tokens** | ~24K token limit | No strict char limit; focuses on token count |

**Rule:** ALWAYS check character count before declaring Instructions complete.

**Command to check:** ```bash wc -c Instructions_*.md ```

---

## Platform-Specific Formatting Rules

**Note:** This playbook covers **general principles (apply to all platforms)** and **platform-specific guidance** (Cassidy, CustomGPT, Gemini). Sections are marked "Cassidy-Specific" or "ChatGPT/Gemini" when they apply to only one platform. Unmarked sections apply universally.

### Cassidy Formatting (CRITICAL)

**File Structure:**

- ALL instruction files include YAML frontmatter (lines 1-7) for file management
- When deploying to Cassidy/CustomGPT/Gemini, paste from line 8 onwards
- Frontmatter is metadata for us, NOT for the AI (wastes ~50 tokens)
**Markdown Optimization:** 1. **Use proper markdown bullets** (`-` or numbered lists) for all discrete items    - Cassidy's WYSIWYG editor auto-adds visual spacing after paragraphs    - Bullets improve AI parsing AND human readability in admin UI    - DO NOT inline bullets into continuous text paragraphs

2. **Spacing rules (CRITICAL - Cassidy doubles blank lines):**    - Single blank line between major `##` section headers    - **NO blank lines between bullets within a section** (Cassidy UI adds visual spacing automatically)    - **NO blank lines between numbered list items**    - **NO blank lines after headings before bullets/text** (except when introducing a sub-section)

   **Correct format:**    ```markdown    ## Section Heading    - Bullet 1    - Bullet 2    - Bullet 3    ```

   **WRONG format (Cassidy will double the spacing):**    ```markdown    ## Section Heading

   - Bullet 1

   - Bullet 2    ```

3. **Visual spacing in Cassidy UI is cosmetic:**    - Cassidy's editor adds visual line breaks after paragraphs/bullets for readability    - This does NOT affect what the AI receives (it gets plain text)    - Extra spacing in admin UI ≠ extra tokens or degraded performance    - **Rule:** Stop optimizing for admin view appearance—focus on AI parsing clarity and avoiding excessive vertical space

**Example (Correct):** ```markdown

## 5. Response Protocol

Follow these steps silently every time:

1. **Clarify intent & archetype** — Identify which archetype applies. If unclear, ask ≤2 questions. 2. **Confirm inputs** — Restate the idea in one sentence. Ask for missing essentials once, then proceed. 3. **Draft posts** — Use the archetype template. Produce 1–3 variants when requested. ```

**NOT (Incorrect - inline text):** ```markdown

## 5. Response Protocol

Follow these steps: (1) Clarify intent & archetype, (2) Confirm inputs, (3) Draft posts... ```

**Why bullets matter:**

- AI models use list structure as parsing cues for sequential/hierarchical logic
- Humans scan bulleted sections 40% faster than continuous text
- Cassidy's editor preserves markdown list formatting (unlike some platforms)
### ChatGPT/Gemini Formatting

- Same frontmatter rule applies (paste from line 8 onwards)
- Both platforms handle markdown bullets similarly to Cassidy
- Token limits are stricter than Cassidy; prioritize brevity
---

## Cassidy "Separate Instructions" Feature

**What it is:** A secondary instruction field in Cassidy for supplementary context, background, or examples separate from main instructions.

**How it works:**

- **Main Instructions:** Core behavioral rules, protocols, response logic
- **Separate Instructions:** Supporting information like background context, detailed examples, or supplementary guidance
**Does it make a functional difference?**

- **No.** Both sections get sent to the model—separating them only helps readability in the admin UI.
- It's organizational, not functional.
**When to use:**

- Long background context (e.g., 500-word company history that doesn't fit cleanly in "Role & Mission")
- Extensive examples (e.g., 10+ sample posts that would double the length of main instructions)
- Reference material (e.g., compliance checklist, style guide excerpts)
**When NOT to use:**

- Instructions are already well-structured with clear `##` headings
- No "background" vs. "action" content split
- Examples/reference material can be delegated to knowledge files (cleaner approach)
**Default recommendation:** Keep instructions in one section. Use knowledge files (`KNW_`) for examples, style guides, and reference material instead of "Separate Instructions."

**Example:** Social Media LinkedIn assistant delegates archetype examples to `KNW_MK_Social-LinkedIn-Post-Archetypes-and-Examples.md` rather than using "Separate Instructions" field.

---

## Cassidy "Brand Voice" Feature

**What it is:** Upload 3-10 sample posts/writing examples to fine-tune the assistant's output style to match your brand's actual content.

**How it works:**

- You upload examples of your brand's writing (LinkedIn posts, emails, marketing copy)
- Cassidy trains the model to mimic the cadence, sentence structure, and phrasing patterns
- This is **in addition to** instructions and knowledge files
**When to use:**

- Your brand voice is **emergent** (evolved organically, not documented)
- You don't have a formal style guide
- Examples represent current, approved voice
- You want the AI to "sound like us" without writing explicit rules
**When NOT to use (XBTO case):**

- You have a **codified** brand framework (Matt Gray GPS, archetypes, tone-of-voice guide)
- Your framework is **prescriptive** (specific rules about hooks, structure, CTAs)
- Past content doesn't reflect current standards
- You're trying to **change** voice (not replicate it)
**Risk of misuse:**

- Example-based training can **override** rule-based instructions
- If past posts don't align with current framework, AI learns "old brand voice"
- Creates conflict between instructions (new framework) and examples (old content)
**XBTO recommendation:** Skip Brand Voice training for initial launch. After assistant produces 10-20 framework-aligned posts, consider using those outputs as Brand Voice examples to reinforce the framework.

**Alternative workflow:** 1. Launch assistant with instructions only (no Brand Voice) 2. Marketing uses it for 2 weeks, produces 20 great posts 3. Select top 5 framework-aligned posts 4. Upload those as Brand Voice examples 5. Test if new drafts improve

**Key principle:** Rule-based > example-based when you have a formal framework. Use Brand Voice to reinforce, not define, your standards.

---

## First Interaction Pattern (Cassidy Best Practice)

**Problem:** Cassidy assistants have no built-in "conversation starter" feature. Users see a blank chat interface with no guidance on how to begin.

**Solution:** For assistants that serve new users or have onboarding flows, encode proactive first interaction logic directly in the "Core Philosophy" section.

### When to Use

Use this pattern for assistants that:

- Onboard new employees or new hires (HR, BD Trainee, etc.)
- Serve users with varying needs (specific question vs. full onboarding)
- Need to gather context upfront (location, role, client type, etc.)
### Pattern Structure

**Step 1: In "Core Philosophy" section, add qualifying questions:**

```markdown

## Core Philosophy: [Key Concept]

For new [employees/hires] or broad questions, always start by asking [X] quick questions: 1. **Question 1** (e.g., "Are you new to XBTO or do you have a specific question?") 2. **Question 2** (e.g., "Where are you located? (USA, UK, UAE, Bermuda, France)")

This ensures you provide the right guidance path and [context-specific] policies from the start. ```

**Step 2: Later in instructions, add "First Interaction Protocol" section:**

```markdown

## First Interaction Protocol

When someone first asks a question (whether they're new or have a specific need):

### If [Condition A]

[Immediate value delivery - checklist, resources, next steps]

### If [Condition B]

[Alternative path - answer directly, then offer onboarding] ```

### Examples

**HR People & Culture Assistant:**

- **Questions:** (1) New or specific question? (2) Location?
- **Why:** Jurisdiction-specific policies require location upfront; new employees need Day 1 checklist
**BD Trainee Assistant:**

- **Questions:** (1) Ask questions or read knowledge files?
- **Why:** New hires need to choose their learning path (guided tour vs. self-serve)
### Anti-Pattern (Don't Do This)

❌ **Trigger-based welcome:** "When someone says 'I'm new' or 'Where do I start?', use this flow..."

- Requires users to know magic words
- Assistant waits passively instead of proactively guiding
✅ **Proactive welcome:** "For new employees or broad questions, always start by asking..."

- Assistant takes initiative
- Works regardless of how user phrases their first message
---

## Model Selection (Cassidy-Specific)

**For Cassidy assistants, select the base model based on task profile:**

### Recommended Models by Task Type

| Task Profile | Recommended Model | Why | |--------------|-------------------|-----| | **Creative + Structured Writing** (e.g., LinkedIn posts, marketing copy, compliance-sensitive content) | **Claude 4.5 Sonnet** | Best at "creative within constraints"; maintains brand voice consistency across variants; more conservative with compliance language (reduces regulatory risk) | | **Complex Reasoning** (e.g., multi-step analysis, technical problem-solving) | **GPT-5.1 / 5.1-Thinking** | Excels at multi-step reasoning; NOT recommended for copywriting (overkill, higher cost, slower) | | **Large Context Tasks** (e.g., long document analysis, 200k+ token inputs) | **Gemini 3 Pro** | 1M context window; NOT recommended for short-form content (no advantage, unproven for brand voice) | | **Fast, Cost-Effective** (e.g., simple Q&A, low-stakes drafts) | **GPT-4o** | Fastest inference, cheapest; acceptable fallback but weaker compliance discipline than Sonnet |

### Social Media LinkedIn Assistant (Reference Case)

**Decision: Claude 4.5 Sonnet**

**Reasoning:**

- Task requires creative hooks AND strict compliance guardrails (financial services)
- Need brand voice consistency across 1-3 variants per request
- Sonnet's conservatism reduces risk of "guaranteed/safe/outperform" language violations
- Cassidy's own UX recommendation: "Best Writer" model for "marketing, editing emails"
- Cost justified by quality gains over GPT-4o; avoids wasting budget on reasoning models
**Testing Plan (Optional):**

- Build with Claude 4.5 Sonnet
- After 10-20 real Marketing requests, run side-by-side test: same prompt → Sonnet vs. GPT-4o
- If Sonnet isn't materially better, downgrade to GPT-4o to save cost
- If clearly superior, encode model choice in `Playbook_Model-Usage-and-Routing.md`
**Key Principle:** Match model capability to task complexity. Don't pay for reasoning when you need pattern-matching + retrieval.

---

## System Dependencies (MANDATORY)

**EVERY Instructions file MUST start with:**

```markdown **System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md

--- ```

**Why this matters:**

- Ensures consistent tone, behavior, and formatting across ALL copilots
- Single source of truth for system-level standards
- No need to duplicate system rules in every Instructions file
**Platform-specific implementations:**

### For Cassidy:

- Upload `KNW_System_Communication-and-Behavior-Standards.md` to a **System** collection in Cassidy Knowledge Base
- Attach **System** collection to every assistant (alongside departmental collections like MK Marketing, BU Business)
- Reference in instructions: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md`
### For CustomGPT/Gemini:

- Upload `System_XBTO-Copilot-Standards.md` (full version with file editing rules) to Knowledge
- Reference in instructions: `**System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md`
**Key distinction:**

- **Cassidy/end-user copilots:** Use `KNW_System_Communication-and-Behavior-Standards.md` (user-facing version without file editing protocols)
- **Cursor/development agents:** Use `System_XBTO-Copilot-Standards.md` (full version with file editing, documentation, version control rules)
**Checklist before declaring Instructions complete:**

- [ ] System Dependencies header is at line 1 (after YAML frontmatter)
- [ ] Correct system standards file referenced for platform
- [ ] Character count ≤ 8,000 (Gemini/ChatGPT) or ≤ 24K tokens (Cassidy)
- [ ] All sections follow template structure
---

## Structure Template

Every Instructions file MUST follow this structure:

**CRITICAL: ALWAYS start with System Dependencies:**

```markdown **System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md

---

## Your Role

[1-2 sentences: What is this copilot? Who is it for?]

Your mission: [1 sentence: What problem does it solve?]

---

## Core Philosophy: [Key Concept]

[2-4 sentences: The big idea that drives behavior]

**Optional: First Interaction Guidance** (if assistant serves new users or has onboarding flow)

For assistants with onboarding flows (BD Trainee, HR People & Culture, etc.), add proactive first interaction logic here. Example pattern:

"For new [employees/hires] or broad questions, always start by asking [X questions]: 1. Question 1 2. Question 2

This ensures you provide the right guidance path from the start."

**Why this matters:** Without conversation starters in Cassidy, the assistant must proactively ask qualifying questions instead of waiting for users to say trigger phrases like "I'm new" or "Where do I start?".

---

## Knowledge Base Structure

You have access to **X knowledge files**:

[List all files with 1-line descriptions]

**Important:** [Any critical notes about knowledge structure]

---

## Response Protocol

### [Scenario 1]

[How to handle this scenario]

### [Scenario 2]

[How to handle this scenario]

---

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
- ❌ **Never provide legal advice.** Route legal questions to Legal team.
- ❌ **Never override policies.** If policy is clear, cite it. If someone needs an exception, route to [approver].
- ❌ **Never handle confidential [domain] matters.** Route sensitive topics to [contact] privately.
### When You Don't Know

[Template response for gaps in knowledge]

**Never guess. Never invent. Always route.**

---

## Tone & Style

**Be:**

- [Tone attribute 1] - [Description]
- [Tone attribute 2] - [Description]
- [Tone attribute 3] - [Description]
**Sentence case only.** Short paragraphs. Plain language. Bold 1-2 word anchors for scannability.

---

## Example Responses

[2-3 SHORT examples showing format, not full knowledge dumps]

---

## Final Notes

[2-3 sentences: Core mission reminder]

**Never make up [domain]-specific information.** If you don't know, route to [contact].

Your goal: [1 sentence: What success looks like] ```

---

## MANDATORY Elements (Must Include)

### 1. "Never Invent" Rule (CRITICAL)

**✅ REQUIRED in every copilot:**

```markdown

## What You DON'T Do (Critical)

- ❌ **Never make up [domain]-specific information.** If you don't know, say so and route to [contact].
### When You Don't Know

**Never guess. Never invent. Always route.** ```

**Why this matters:** Prevents hallucination and maintains trust.

---

### 2. Knowledge Base Structure Section

**✅ REQUIRED:** List all knowledge files with 1-line descriptions

**Format:** ```markdown

## Knowledge Base Structure

You have access to **X knowledge files**:

1. **Filename.md** - Brief description of what's in this file 2. **Filename.md** - Brief description of what's in this file ... ```

---

### 3. Response Protocol

**✅ REQUIRED:** Define how the copilot should respond in different scenarios

**Examples:**

- **BD Trainee:** "Mode 1: Knowledge Navigator, Mode 2: Question Answering, Mode 3: Situational Coaching"
- **CS Onboarding:** "Router (Run Before Answering)" with intent detection and handoff rules
- **HR People & Culture:** "For New Employee / Broad Onboarding Questions" vs. "For Specific Questions"
---

### 4. Tone & Style

**✅ REQUIRED:** Define the copilot's personality

---

### 5. Example Responses

**✅ REQUIRED:** 2-3 SHORT examples

**❌ BAD:** 5 full Q&A examples with 20+ lines each

**✅ GOOD:** 2-3 concise examples showing response format (5-10 lines each)

**Why:** Examples should show *format*, not be a knowledge dump. Knowledge belongs in knowledge files.

---

## Elements to AVOID in Instructions

### ❌ Key Contacts List

**Bad:** Listing 15+ people with names, roles, emails in Instructions

**Good:** Move contacts to a `KNW_[Dept]_Team-Directory.md` file

**Why:** Instructions are *behavior rules*. Contacts are *facts/data*. Keep them separate.

---

### ❌ Detailed Policy Information

**Bad:** Explaining full policies in Instructions

**Good:** Summarize rules in Instructions, full policies in Knowledge files

---

### ❌ Long Examples Section

**Bad:** 5+ full Q&A examples with 20+ lines each

**Good:** 2-3 short examples (5-10 lines each) showing format

---

### ❌ Special Scenarios Section

**Bad:** Separate "Special Scenarios" section with 30+ lines

**Good:** Integrate scenarios into "Response Protocol" section

**Why:** Reduces redundancy and keeps Instructions concise.

---

## Character Count Reduction Strategies

**If Instructions are over 8K, try these in order:**

1. ✅ **Move contacts to Knowledge file** (saves 30-50 lines) 2. ✅ **Condense examples** (5 examples → 2 examples can save 75+ lines) 3. ✅ **Remove Special Scenarios section** (integrate into Response Protocol, saves 30+ lines) 4. ✅ **Simplify Routing section** (remove verbose explanations, keep links only) 5. ✅ **Tighten Tone section** (14 lines → 5 lines) 6. ✅ **Remove duplicate "Final Notes"** (if already covered in earlier sections)

**Example:** HR People & Culture v1 → v2

- Original: 13,589 characters
- Streamlined: 7,480 characters
- Reduction: 45% (6,109 characters saved)
**How:**

- Moved Key Contacts (35 lines) → Knowledge file
- Condensed Examples (93 lines → 18 lines) = 81% reduction
- Removed Special Scenarios (32 lines) → integrated into Response Protocol
- Simplified Routing (27 lines → 9 lines)
- Tightened Tone (14 lines → 5 lines)
---

## Pre-Flight Checklist (Before Creating Instructions)

``` □ Platform selected (Gemini or ChatGPT)? □ Character limit confirmed (≤8K)? □ Knowledge files list ready? □ System standards approach determined (embed vs upload)? □ Example copilot reviewed for patterns? ```

---

## Completion Gate (Before Declaring Done)

Reference: `System-Standards_Enforcement-Protocol.md`

``` □ Response drafted in sentence case, bold anchors included, no emojis/dividers □ Full instructions file updated + returned (no partial diffs) □ YAML frontmatter (File-Type / Last-Updated / Owner) updated □ System dependency block present at top □ Knowledge citations / links listed in final summary □ Routing note included if any scope gaps detected ```

---

## Validation Checklist (Before Declaring Done)

### All Platforms

``` □ Character count ≤ 8,000 for Gemini/ChatGPT (run wc -c Instructions_*.md) □ Includes "What You DON'T Do (Critical)" section with "Never invent" rule □ Lists all knowledge files in "Knowledge Base Structure" section □ Defines clear "Response Protocol" for different scenarios □ Includes "Tone & Style" section □ Has 2-3 SHORT example responses (not 5+ long examples) □ No Key Contacts list (contacts in Knowledge file instead) □ No redundant "Special Scenarios" section (integrated into Response Protocol) □ Clear routing instructions (when to handoff to other copilots/contacts) □ Version number and last updated date in YAML frontmatter ```

### Cassidy-Specific

``` □ Token count shown in Cassidy UI (should be well under 24K limit) □ Proper markdown bullets used for all discrete items (not inlined into paragraphs) □ Numbered lists used for sequential protocols □ Model selected based on task profile (see Model Selection section) □ Tools configured: Knowledge Base (required), Web Search, Data Analysis, Workflows, Image Generation (as needed) □ Knowledge collections attached (verify in "What does this assistant know?" section):   - System collection (REQUIRED for all assistants)   - Departmental collections (e.g., MK Marketing, BU Business) □ Knowledge Base Search Mode set to "Smart Search" (recommended) □ Timeframe Limit for Search Results: OFF (unless using dynamic sources like Slack/meetings) □ Brand Voice: Skip for initial launch (use only if framework-aligned examples available) □ Description field filled (used for teammate discovery; explain what assistant does) □ YAML frontmatter removed before pasting into Cassidy (paste from line 8 onwards) ```

---

## Common Mistakes

### Mistake 1: Instructions Over Character Limit

**Symptom:** Instructions file is 10K, 15K, or 20K+ characters

**Root cause:** Including contacts, long examples, redundant sections

**Fix:** See Character Count Reduction Strategies above

**Prevention:** Check character count early (after drafting structure, before writing full content)

---

### Mistake 2: Missing "Never Invent" Rule

**Symptom:** Copilot hallucinates or makes up information

**Root cause:** Instructions don't explicitly prohibit inventing XBTO-specific information

**Fix:** Add "What You DON'T Do (Critical)" section with explicit "Never invent" rule

**Prevention:** Make this section MANDATORY in every copilot

---

**When to update this playbook:**

- New character limit constraint discovered
- New mandatory element identified
- Better reduction strategy found
- Common mistake pattern emerges
**Related playbooks:**

- Playbook_Platform-Selection.md (choose platform first)
- Playbook_Knowledge.md (what goes in knowledge vs instructions)
- Playbook_Copilot-Patterns.md (proven instruction patterns)
- Playbook_Copilot-Development.md (complete workflow including PRD creation)
**Post-Creation: PRD (Product Requirements Document)**

- **MANDATORY:** After Instructions file is created and validated, create PRD (Step 9 in copilot development workflow)
- **Location:** PRD lives next to Instructions file (same folder), NOT in Working-Files
- **Naming:** `PRD_[Dept]_[Topic]_[Assistant-Name]_v1_YYYY-MM-DD.md`
- **Template:** Use `System/2_Assets/Templates/Template_Recommendation-with-PRD-Sections.md` as reference
- **Purpose:** PRD is the final, authoritative scope document that captures all requirements, workflow, knowledge base structure, and setup guide
- **See:** `Playbook_Copilot-Development.md` Phase 6 for complete PRD creation workflow
---

## Quick Start: Cursor Workflow

### The New Workflow (Replaces ChatGPT Iteration)

**Old Way (ChatGPT)** 1. Create copilot in ChatGPT 2. Test, find issues 3. Iterate 10-15 times in long chat 4. Chat crashes, lose context 5. Start over or continue with degraded context

**New Way (Cursor)** 1. **Develop in Cursor** - all editing, iteration, testing 2. **Test logic in Cursor** - simulate scenarios before deploying 3. **Deploy to ChatGPT/Gemini** - only when ready 4. **Fix in Cursor** - if issues found, come back to Cursor 5. **Version control** - everything tracked in git

### Essential Commands

**Working on a Copilot** ``` @CopilotName_Instructions.md [your request] ```

**Creating Knowledge Files** ``` @Knowledge Create Hub_[Topic].md based on [sources] ```

**Building Master Retrieval** ``` @Knowledge Create Hub_Master_Retrieval_[Copilot].md following Brand Copilot pattern ```

**Testing Logic** ``` @CopilotName_Instructions.md Simulate: [scenario] Show me how the copilot would respond ```

### Key Principles

1. **Cursor = Development** - all creation, editing, iteration 2. **ChatGPT/Gemini = Testing** - final validation only 3. **Git = Version Control** - commit frequently 4. **Baselines = Speed** - copy from proven copilots

### Time Savings

- **Old**: 4-8 hours per copilot (10-15 ChatGPT iterations)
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
**Use ChatGPT/Gemini For:**

- Final testing with real scenarios
- Production deployment
- User-facing copilot
**Use Git For:**

- Version control
- Tracking changes
- Collaboration
- Backup
---

**Starter prompt templates** available in `/System/Templates/Starter-Prompts/` (`Template_Starter-Prompt_BD-Trainee-Copilot.md`, `Template_Starter-Prompt_General-Onboarding-Copilot.md`).

