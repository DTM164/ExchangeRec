**Purpose:** Reference library of proven copilot approaches

**Use:** When choosing how to structure a new copilot

## Why Patterns Matter

**Patterns are not templates.** They're proven approaches that solve specific problems.

**When to reference this playbook:**

- Starting a new copilot build
- Choosing between different interaction models
- Deciding on knowledge structure
- Determining response format
**Rule:** Adapt patterns to your copilot's unique needs. Don't force-fit.

---

## Pattern 1: BD Trainee - "80% Upfront" Onboarding

**Use case:** Onboarding new employees to a department

**Character count:** 22,488 (needs rebuild to fit ≤8K limit)

**Core philosophy:** Give them everything upfront on Day 1, let them choose their path

**Key features:**

- One comprehensive curriculum file (`KNW_BD-Onboarding-Curriculum.md`)
- "Day 1 Onboarding" section with clear reading plan
- Time estimates for each section
- Three interaction modes:
  - **Mode 1:** Knowledge Navigator (guide to files)   - **Mode 2:** Question Answering (direct answers)   - **Mode 3:** Situational Coaching (advice for scenarios)

- Cross-copilot references (Brand, CS Onboarding, CS Servicing)
- "Never make up XBTO-specific information" rule (line 306)
**Knowledge structure:**

- 1 curriculum file (80% of what they need)
- 6 topic files for deep dives:
  - Role and KPIs   - Professional Standards   - HubSpot Pipeline Guide   - Sales Collateral Library   - Team and Collaboration   - Quick Reference FAQs

**What to replicate:**

- ✅ 80% upfront philosophy (comprehensive curriculum/essentials file)
- ✅ Clear reading plan with time estimates
- ✅ "Never invent" rule from the start
- ✅ Multiple interaction modes for different user needs
- ✅ Cross-copilot routing (know when to hand off)
**What to improve:**

- ⚠️ Reduce character count (currently 3x over limit)
- ⚠️ Move Key Contacts to knowledge file (not in Instructions)
- ⚠️ Condense examples (keep them short, show format not content)
**Best for:**

- Department onboarding copilots
- Training new team members
- When users need "everything upfront" then can dive deeper
---

## Pattern 2: HR People & Culture - "Guided Onboarding" (Gemini)

**Use case:** Company-wide HR copilot for all employees

**Character count:** 7,480 (under 8K ✅)

**Core philosophy:** Point to Onboarding Essentials first, then answer specific questions

**Key features:**

- Welcome template that provides immediate roadmap
- Two learning paths:
  - **Option 1:** Ask Me Anything (interactive)   - **Option 2:** Read Knowledge Base (Onboarding Essentials)

- "Day 1 Reading List" with time estimates
- 10 knowledge files (fits Gemini 10-file limit)
- Quick Links embedded in all files (no separate file)
- "Never make up XBTO-specific information" rule (line 85)
- Routing to other copilots (Business & Brand, Risk & Compliance, Departmental)
- Short examples (18 lines total, showing format not content)
**Knowledge structure:**

- **Onboarding Essentials** (comprehensive 80% guide)
- 9 topic files for deep dives:
  - Benefits and Compensation   - Time Off and Holidays   - Travel and Expenses   - Employee Handbooks (USA, UK, UAE, BDA)   - IT, Security & Vendors   - Culture & Values   - Team Directory and Offices   - Recruiting, Onboarding & Offboarding

**What to replicate:**

- ✅ Welcome template with clear roadmap
- ✅ 80% upfront in Onboarding Essentials
- ✅ Quick Links embedded in files (Gemini 10-file optimization)
- ✅ Clear routing to other copilots
- ✅ Short, concise examples (format over content)
- ✅ Character count discipline (45% reduction from v1)
**What worked well:**

- ✅ Moving Key Contacts to knowledge file (saved 35 lines)
- ✅ Condensing examples (93 lines → 18 lines, 81% reduction)
- ✅ Removing Special Scenarios section (integrated into Response Protocol)
**Best for:**

- Company-wide copilots (everyone needs access)
- HR, Benefits, General information
- Gemini platform (free access for all employees)
- ≤10 knowledge files
---

## Pattern 3: Business & Brand - "Verbatim Retrieval Engine"

**Use case:** Brand guidelines, compliance docs where accuracy is critical

**Character count:** 8,235 (slightly over 8K - acceptable)

**Core philosophy:** Verbatim retrieval only - do not create, rewrite, interpret, or paraphrase

**Key features:**

- Intent Router (detect intent before retrieval)
- Master Retrieval file (`Hub_Master_Retrieval_Brand.md`) as single source of truth
- Strict source citation in every response
- External links preferred (Notion, Google Drive, Google Slides)
- "Do not create, rewrite, interpret, or paraphrase" rule (critical for brand consistency)
- Gemini-specific instructions (file link handling, retrieval hierarchy)
**Knowledge structure:**

- **Master Retrieval file** (routing logic + file index)
- 7 topic files:
  - Brand guidelines   - Visual assets   - Messaging frameworks   - Templates   - Compliance docs   - Approved copy   - Asset library links

**What to replicate:**

- ✅ Verbatim retrieval approach (when accuracy is critical)
- ✅ Intent Router (understand question before answering)
- ✅ Strict source citation (always say where info came from)
- ✅ External links (Gemini can't link to files in Knowledge panel)
- ✅ Master Retrieval file (if using ChatGPT with 20-file limit)
**What's unique:**

- This copilot is a "retrieval engine" not a "conversational assistant"
- Works well for brand/compliance where paraphrasing is risky
- Less applicable to onboarding/training where conversation is key
**Best for:**

- Brand guidelines copilots
- Compliance/legal docs
- When verbatim accuracy is critical
- When paraphrasing would be dangerous
---

## Pattern 4: CS Onboarding - "Procedural Stepper"

**Use case:** Internal operations copilot for structured workflows

**Character count:** 5,648 (under 8K ✅)

**Core philosophy:** Reason strictly from SOPs - do not assume or invent details

**Key features:**

- Router (Run Before Answering) with intent detection
- Handoff logic to CS Client Servicing Copilot (for post-onboarding workflows)
- **Stepper Format:** Summary → Checklist → Notes & Gotchas → Sources Consulted
- "Always Do" and "Never Do" sections (clear behavioral rules)
- Operational, concise, procedural tone
- "Reason strictly from SOPs" rule (line 16 - never invent)
**Response format:** ```markdown **Summary:** [What needs to happen]

**Checklist:**

- [ ] Step 1
- [ ] Step 2
- [ ] Step 3
**Notes & Gotchas:**

- [Important details]
- [Common mistakes]
**Sources Consulted:**

- [SOP file name]
```

**What to replicate:**

- ✅ "Never invent" rule (line 16)
- ✅ Router with handoff logic (prevents scope creep)
- ✅ Structured output format (Stepper Format)
- ✅ "Always Do" and "Never Do" sections (clear rules)
- ✅ Checklist-based responses (actionable)
**What's unique:**

- This copilot is for internal operations (not end-user-facing)
- Highly procedural (checklists, workflows)
- Handoff logic to another copilot (CS Servicing for different phase)
**Best for:**

- Internal operations copilots
- Procedural/workflow-heavy departments
- When checklists and step-by-step are critical
- When handoff to another copilot is needed (different workflow phases)
---

## Pattern Selection Matrix

**When choosing a pattern, ask:**

| Question | Pattern 1: BD Trainee | Pattern 2: HR People & Culture | Pattern 3: Business & Brand | Pattern 4: CS Onboarding | |----------|----------------------|-------------------------------|---------------------------|------------------------| | **User type?** | New department employees | All employees | Anyone needing brand assets | Internal operations team | | **Interaction style?** | Conversational + navigation | Guided + Q&A | Retrieval only | Procedural checklists | | **Accuracy critical?** | No (can paraphrase) | No (can paraphrase) | **Yes (verbatim only)** | **Yes (follow SOPs exactly)** | | **Knowledge structure?** | 1 curriculum + 6 topics | 1 essentials + 9 topics | 1 master retrieval + 7 topics | SOPs + workflows | | **Platform?** | ChatGPT (dept-specific) | Gemini (company-wide) | Gemini (company-wide) | ChatGPT (dept-specific) | | **File count?** | 7-8 files | 10 files (Gemini limit) | 8 files | 5-10 files |

---

## Mixing Patterns

**You don't have to pick one pattern exclusively.** Mix and match as needed.

**Example: Marketing Copilot**

- Use **Pattern 1 (BD Trainee)** for new employee onboarding
- Use **Pattern 3 (Business & Brand)** for brand guidelines retrieval
- Use **Pattern 4 (CS Onboarding)** for campaign workflows
**Rule:** Start with the pattern closest to your use case, then adapt.

---

## Anti-Patterns (What NOT to Do)

### Anti-Pattern 1: "Everything in Instructions"

**❌ BAD:**

- 15K character Instructions with all policies, contacts, examples
- No knowledge files
- Instructions do both behavior AND content
**Why it fails:** Over character limit, hard to update, duplicates content

**Fix:** Move content to knowledge files, keep Instructions lean (behavior only)

---

### Anti-Pattern 2: "No Clear Philosophy"

**❌ BAD:**

- Instructions say "answer questions" with no guiding principle
- No sense of what makes this copilot unique
- Generic assistant that could be anything
**Why it fails:** Inconsistent behavior, users don't know what to expect

**Fix:** Define clear Core Philosophy (80% upfront, verbatim retrieval, procedural stepper, etc.)

---

### Anti-Pattern 3: "100 Topic Files, No Roadmap"

**❌ BAD:**

- 20 knowledge files with no organization
- No "start here" file for new users
- Users overwhelmed, don't know where to begin
**Why it fails:** Information overload, poor user experience

**Fix:** Create 80% upfront file (curriculum, essentials), use topic files for deep dives

---

## When to Create New Patterns

**A pattern is worth codifying when:** 1. We build 2+ copilots with similar approach 2. The approach solves a specific problem well 3. It's reusable across different departments/use cases

**Process:** 1. Build copilot, observe what works 2. If successful and reusable, document as pattern 3. Add to this playbook with:    - Use case    - Core philosophy    - Key features    - What to replicate    - What to improve    - Best for (when to use)

**Update this playbook:** Every time a new successful copilot launches with unique approach

---

**When to update this playbook:**

- New copilot launches with proven unique approach
- Existing pattern gets refined/improved
- New anti-pattern discovered
- Pattern selection criteria changes
**Related playbooks:**

- Playbook_Instructions.md (how to write instructions per pattern)
- Playbook_Knowledge.md (how to structure knowledge per pattern)
- Playbook_Platform-Selection.md (platform affects pattern choice)
**Last Updated:** November 17, 2025

**Purpose:** Reference library of proven copilot approaches

**Use:** When choosing how to structure a new copilot

## Why Patterns Matter

**Patterns are not templates.** They're proven approaches that solve specific problems.

**When to reference this playbook:**

- Starting a new copilot build
- Choosing between different interaction models
- Deciding on knowledge structure
- Determining response format
**Rule:** Adapt patterns to your copilot's unique needs. Don't force-fit.

---

## Pattern 1: BD Trainee - "80% Upfront" Onboarding

**Use case:** Onboarding new employees to a department

**Character count:** 22,488 (needs rebuild to fit ≤8K limit)

**Core philosophy:** Give them everything upfront on Day 1, let them choose their path

**Key features:**

- One comprehensive curriculum file (`KNW_BD-Onboarding-Curriculum.md`)
- "Day 1 Onboarding" section with clear reading plan
- Time estimates for each section
- Three interaction modes:
  - **Mode 1:** Knowledge Navigator (guide to files)   - **Mode 2:** Question Answering (direct answers)   - **Mode 3:** Situational Coaching (advice for scenarios)

- Cross-copilot references (Brand, CS Onboarding, CS Servicing)
- "Never make up XBTO-specific information" rule (line 306)
**Knowledge structure:**

- 1 curriculum file (80% of what they need)
- 6 topic files for deep dives:
  - Role and KPIs   - Professional Standards   - HubSpot Pipeline Guide   - Sales Collateral Library   - Team and Collaboration   - Quick Reference FAQs

**What to replicate:**

- ✅ 80% upfront philosophy (comprehensive curriculum/essentials file)
- ✅ Clear reading plan with time estimates
- ✅ "Never invent" rule from the start
- ✅ Multiple interaction modes for different user needs
- ✅ Cross-copilot routing (know when to hand off)
**What to improve:**

- ⚠️ Reduce character count (currently 3x over limit)
- ⚠️ Move Key Contacts to knowledge file (not in Instructions)
- ⚠️ Condense examples (keep them short, show format not content)
**Best for:**

- Department onboarding copilots
- Training new team members
- When users need "everything upfront" then can dive deeper
---

## Pattern 2: HR People & Culture - "Guided Onboarding" (Gemini)

**Use case:** Company-wide HR copilot for all employees

**Character count:** 7,480 (under 8K ✅)

**Core philosophy:** Point to Onboarding Essentials first, then answer specific questions

**Key features:**

- Welcome template that provides immediate roadmap
- Two learning paths:
  - **Option 1:** Ask Me Anything (interactive)   - **Option 2:** Read Knowledge Base (Onboarding Essentials)

- "Day 1 Reading List" with time estimates
- 10 knowledge files (fits Gemini 10-file limit)
- Quick Links embedded in all files (no separate file)
- "Never make up XBTO-specific information" rule (line 85)
- Routing to other copilots (Business & Brand, Risk & Compliance, Departmental)
- Short examples (18 lines total, showing format not content)
**Knowledge structure:**

- **Onboarding Essentials** (comprehensive 80% guide)
- 9 topic files for deep dives:
  - Benefits and Compensation   - Time Off and Holidays   - Travel and Expenses   - Employee Handbooks (USA, UK, UAE, BDA)   - IT, Security & Vendors   - Culture & Values   - Team Directory and Offices   - Recruiting, Onboarding & Offboarding

**What to replicate:**

- ✅ Welcome template with clear roadmap
- ✅ 80% upfront in Onboarding Essentials
- ✅ Quick Links embedded in files (Gemini 10-file optimization)
- ✅ Clear routing to other copilots
- ✅ Short, concise examples (format over content)
- ✅ Character count discipline (45% reduction from v1)
**What worked well:**

- ✅ Moving Key Contacts to knowledge file (saved 35 lines)
- ✅ Condensing examples (93 lines → 18 lines, 81% reduction)
- ✅ Removing Special Scenarios section (integrated into Response Protocol)
**Best for:**

- Company-wide copilots (everyone needs access)
- HR, Benefits, General information
- Gemini platform (free access for all employees)
- ≤10 knowledge files
---

## Pattern 3: Business & Brand - "Verbatim Retrieval Engine"

**Use case:** Brand guidelines, compliance docs where accuracy is critical

**Character count:** 8,235 (slightly over 8K - acceptable)

**Core philosophy:** Verbatim retrieval only - do not create, rewrite, interpret, or paraphrase

**Key features:**

- Intent Router (detect intent before retrieval)
- Master Retrieval file (`Hub_Master_Retrieval_Brand.md`) as single source of truth
- Strict source citation in every response
- External links preferred (Notion, Google Drive, Google Slides)
- "Do not create, rewrite, interpret, or paraphrase" rule (critical for brand consistency)
- Gemini-specific instructions (file link handling, retrieval hierarchy)
**Knowledge structure:**

- **Master Retrieval file** (routing logic + file index)
- 7 topic files:
  - Brand guidelines   - Visual assets   - Messaging frameworks   - Templates   - Compliance docs   - Approved copy   - Asset library links

**What to replicate:**

- ✅ Verbatim retrieval approach (when accuracy is critical)
- ✅ Intent Router (understand question before answering)
- ✅ Strict source citation (always say where info came from)
- ✅ External links (Gemini can't link to files in Knowledge panel)
- ✅ Master Retrieval file (if using ChatGPT with 20-file limit)
**What's unique:**

- This copilot is a "retrieval engine" not a "conversational assistant"
- Works well for brand/compliance where paraphrasing is risky
- Less applicable to onboarding/training where conversation is key
**Best for:**

- Brand guidelines copilots
- Compliance/legal docs
- When verbatim accuracy is critical
- When paraphrasing would be dangerous
---

## Pattern 4: CS Onboarding - "Procedural Stepper"

**Use case:** Internal operations copilot for structured workflows

**Character count:** 5,648 (under 8K ✅)

**Core philosophy:** Reason strictly from SOPs - do not assume or invent details

**Key features:**

- Router (Run Before Answering) with intent detection
- Handoff logic to CS Client Servicing Copilot (for post-onboarding workflows)
- **Stepper Format:** Summary → Checklist → Notes & Gotchas → Sources Consulted
- "Always Do" and "Never Do" sections (clear behavioral rules)
- Operational, concise, procedural tone
- "Reason strictly from SOPs" rule (line 16 - never invent)
**Response format:** ```markdown **Summary:** [What needs to happen]

**Checklist:**

- [ ] Step 1
- [ ] Step 2
- [ ] Step 3
**Notes & Gotchas:**

- [Important details]
- [Common mistakes]
**Sources Consulted:**

- [SOP file name]
```

**What to replicate:**

- ✅ "Never invent" rule (line 16)
- ✅ Router with handoff logic (prevents scope creep)
- ✅ Structured output format (Stepper Format)
- ✅ "Always Do" and "Never Do" sections (clear rules)
- ✅ Checklist-based responses (actionable)
**What's unique:**

- This copilot is for internal operations (not end-user-facing)
- Highly procedural (checklists, workflows)
- Handoff logic to another copilot (CS Servicing for different phase)
**Best for:**

- Internal operations copilots
- Procedural/workflow-heavy departments
- When checklists and step-by-step are critical
- When handoff to another copilot is needed (different workflow phases)
---

## Pattern Selection Matrix

**When choosing a pattern, ask:**

| Question | Pattern 1: BD Trainee | Pattern 2: HR People & Culture | Pattern 3: Business & Brand | Pattern 4: CS Onboarding | |----------|----------------------|-------------------------------|---------------------------|------------------------| | **User type?** | New department employees | All employees | Anyone needing brand assets | Internal operations team | | **Interaction style?** | Conversational + navigation | Guided + Q&A | Retrieval only | Procedural checklists | | **Accuracy critical?** | No (can paraphrase) | No (can paraphrase) | **Yes (verbatim only)** | **Yes (follow SOPs exactly)** | | **Knowledge structure?** | 1 curriculum + 6 topics | 1 essentials + 9 topics | 1 master retrieval + 7 topics | SOPs + workflows | | **Platform?** | ChatGPT (dept-specific) | Gemini (company-wide) | Gemini (company-wide) | ChatGPT (dept-specific) | | **File count?** | 7-8 files | 10 files (Gemini limit) | 8 files | 5-10 files |

---

## Mixing Patterns

**You don't have to pick one pattern exclusively.** Mix and match as needed.

**Example: Marketing Copilot**

- Use **Pattern 1 (BD Trainee)** for new employee onboarding
- Use **Pattern 3 (Business & Brand)** for brand guidelines retrieval
- Use **Pattern 4 (CS Onboarding)** for campaign workflows
**Rule:** Start with the pattern closest to your use case, then adapt.

---

## Anti-Patterns (What NOT to Do)

### Anti-Pattern 1: "Everything in Instructions"

**❌ BAD:**

- 15K character Instructions with all policies, contacts, examples
- No knowledge files
- Instructions do both behavior AND content
**Why it fails:** Over character limit, hard to update, duplicates content

**Fix:** Move content to knowledge files, keep Instructions lean (behavior only)

---

### Anti-Pattern 2: "No Clear Philosophy"

**❌ BAD:**

- Instructions say "answer questions" with no guiding principle
- No sense of what makes this copilot unique
- Generic assistant that could be anything
**Why it fails:** Inconsistent behavior, users don't know what to expect

**Fix:** Define clear Core Philosophy (80% upfront, verbatim retrieval, procedural stepper, etc.)

---

### Anti-Pattern 3: "100 Topic Files, No Roadmap"

**❌ BAD:**

- 20 knowledge files with no organization
- No "start here" file for new users
- Users overwhelmed, don't know where to begin
**Why it fails:** Information overload, poor user experience

**Fix:** Create 80% upfront file (curriculum, essentials), use topic files for deep dives

---

## When to Create New Patterns

**A pattern is worth codifying when:** 1. We build 2+ copilots with similar approach 2. The approach solves a specific problem well 3. It's reusable across different departments/use cases

**Process:** 1. Build copilot, observe what works 2. If successful and reusable, document as pattern 3. Add to this playbook with:    - Use case    - Core philosophy    - Key features    - What to replicate    - What to improve    - Best for (when to use)

**Update this playbook:** Every time a new successful copilot launches with unique approach

---

**When to update this playbook:**

- New copilot launches with proven unique approach
- Existing pattern gets refined/improved
- New anti-pattern discovered
- Pattern selection criteria changes
**Related playbooks:**

- Playbook_Instructions.md (how to write instructions per pattern)
- Playbook_Knowledge.md (how to structure knowledge per pattern)
- Playbook_Platform-Selection.md (platform affects pattern choice)
