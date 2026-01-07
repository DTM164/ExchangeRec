---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Analysis of instruction file patterns and structures
Last-Updated: 2025-12-02
---

## Section Depth/Length Patterns

### Short Sections (1-3 paragraphs)

- Frontmatter
- Your Role
- Core Philosophy (usually 2-5 bullets)
- What You DON'T Do (usually 5-10 bullets)
### Medium Sections (4-10 paragraphs)

- Knowledge Base Structure (usually 5-15 files listed)
- Routing / Escalation (usually 3-8 routing rules)
- Tone & Style (usually 3-5 bullets)
### Long Sections (10+ paragraphs)

- Response Protocol / Process (usually 5-15 steps with sub-steps)
- Tools & Workflows (if complex tool usage)
- First Interaction Protocol (if complex onboarding flow)
---

## Tone/Style Patterns

### Consistent Elements

1. **Direct Language** - "You are...", "Your job is...", "Never..." 2. **Bold Anchors** - Use `**Header:**` patterns for scannability 3. **Bullet Lists** - Most content in bullet format 4. **Code Blocks** - For examples, templates, format markers 5. **Tables** - For routing logic, comparisons

### Voice Patterns

- **Authoritative** - "You are...", "Your job is..."
- **Direct** - "Never...", "Always...", "Must..."
- **Practical** - "When...", "If...", "Then..."
- **Clear** - Short sentences, scannable structure
---

## First Interaction Patterns

### Pattern 1: Direct Answer (Most Common - 60%)

**Structure:**

- User asks question → Assistant answers directly
- No welcome flow, no onboarding menu
**Used By:**

- CS Client Servicing
- Business & Brand
- SEO Copywriter
### Pattern 2: Welcome Flow (30%)

**Structure:**

- User says "I'm new" or first interaction → Welcome message
- Offers options or guided tour
**Used By:**

- BD Trainee ("I'm new" → Welcome flow)
- HR People & Culture ("Are you new?" → Onboarding Essentials)
- Business & Brand ("What are you looking for?" → Options menu)
### Pattern 3: Initialization Menu (10%)

**Structure:**

- First message → Must output onboarding menu
- Then proceed to process request
**Used By:**

- Deck Builder (Onboarding Menu with shortcodes)
- Deck Writer Workflow (Onboarding Menu with workflow format)
---

## Routing Patterns

### Pattern 1: Router Section (CS Assistants)

**Structure:**

- Dedicated "Router" section before main protocol
- Intent detection table
- Routing rules with handoff format
**Example:** ```markdown

## Router (Run Before Answering)

### Step 1: Infer Intent

| Keyword | Intent | |---------|--------| | Onboard / Subscribe | Subscribe | | Redeem / Withdraw | Service |

### Step 2: Routing Rules

If Intent = Subscribe → handoff to CS Onboarding Assistant ```

### Pattern 2: Routing in Protocol (Most Common)

**Structure:**

- Routing logic embedded in Response Protocol
- Conditional routing based on request type
**Example:** ```markdown

### Step 2: Routing Decision

- If Intent = Service → Handoff to CS Client Servicing Assistant
- If Intent = Policy → Route to Risk & Compliance Assistant
```

### Pattern 3: Routing Section (Some Assistants)

**Structure:**

- Separate "Routing to Other Assistants" section
- List of routing rules
**Example:** ```markdown

## Routing to Other Assistants

**HR, benefits, employee policies:** → HR People & Culture Assistant **Compliance, regulatory, AML, SOPs:** → Risk & Compliance Assistant ```

---

## Key Insights

### 1. Universal Structure

- All instructions follow similar structure (Frontmatter → Role → Philosophy → Knowledge → Protocol → Guardrails)
- Variations are based on assistant type (router-first, mode-based, workflow-integrated)
### 2. Required Sections

- 6 mandatory sections (Frontmatter, Role, Philosophy, Knowledge, Protocol, Guardrails)
- 2 highly recommended sections (Routing, Tone)
- 4 optional sections (Output Format, First Interaction, Tools, Final Notes)
### 3. Section Ordering

- Standard order is consistent across most assistants
- Variations are intentional (router-first for CS, mode-based for complex assistants)
### 4. Depth Patterns

- Short sections: Role, Philosophy, Guardrails
- Medium sections: Knowledge, Routing, Tone
- Long sections: Protocol, Tools, First Interaction
### 5. First Interaction

- Most assistants answer directly (60%)
- Some have welcome flows (30%)
- Few have initialization menus (10%)
### 6. Routing

- Most assistants have routing logic (70%)
- CS assistants use router-first pattern
- Others embed routing in protocol or have separate section
---

## Template Recommendations

### Standard Template Structure

1. **Frontmatter** (MANDATORY) 2. **Your Role** (MANDATORY) 3. **Core Philosophy** (MANDATORY) 4. **Knowledge Base Structure** (MANDATORY) 5. **Response Protocol** (MANDATORY) 6. **What You DON'T Do** (MANDATORY) 7. **Routing / Escalation** (HIGHLY RECOMMENDED) 8. **Tone & Style** (HIGHLY RECOMMENDED) 9. **Output Format / Example** (OPTIONAL) 10. **First Interaction Protocol** (OPTIONAL - only if needed) 11. **Tools & Workflows** (OPTIONAL - only if tools used) 12. **Final Notes** (OPTIONAL)

### Template Variations

**Router-First Template (for CS/Operations assistants):**

- Move Router section before Response Protocol
- Use intent detection table
- Include handoff format
**Mode-Based Template (for complex assistants):**

- Define modes early (after Philosophy)
- Mode-specific protocols
- Mode detection logic
**Workflow-Integrated Template (for workflow assistants):**

- Prominent Tools & Workflows section
- Workflow integration details
- Workflow call instructions
---

**Last Updated:** 2025-12-02

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Critically analyzes ALL copilot instructions to determine patterns and codify template

**Last-Updated**: 2025-12-02

# Instructions Pattern Analysis: All Copilots

## Objective

Critically analyze ALL copilot instructions to determine patterns, section structure, and codify an optimized template.

---

## Analysis Scope

**Priority Assistants Analyzed:** 1. Marketing: SEO Copywriter, SEO Keyword Research, LinkedIn Posts, Newsletter Copywriter 2. Personal Assistant: Advanced, Fast 3. Deck Builder, Deck Writer Workflow 4. BD Trainee 5. Brand & Business 6. CS Client Servicing, CS Onboarding 7. HR People & Culture

**Total Instructions Analyzed:** 9 Cassidy instructions files

---

## Common Sections (Universal Patterns)

### 1. Frontmatter (MANDATORY - 100% of files)

**Structure:** ```markdown --- File-Type: Instructions Assistant: [Assistant Name] Owner: [Owner Name/Department] Last-Updated: YYYY-MM-DD Status: Live ---

**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md ```

**Pattern:**

- All files have frontmatter
- All files reference System Dependencies
- Date format: YYYY-MM-DD
- Status: Live (for active assistants)
**Variations:**

- Some include platform (e.g., "Cassidy V5")
- Some include version number in Assistant name
---

### 2. Your Role / Role & Mission (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Your Role" (most common) or "Role & Mission" (LinkedIn Posts)
- **Content:** 1-3 sentences describing what the assistant does
- **Mission Statement:** Often includes "Your mission:" or "Success metric:"
**Pattern:**

- Always first section after frontmatter
- Clear, concise role description
- May include mission statement or success metric
**Examples:**

- "You are the **CS Client Servicing Assistant** for XBTO. Guide CS staff through client servicing..."
- "You are **XBTO's SEO Content Writer** specializing in institutional crypto topics..."
- "You are **MC's Personal Assistant (Advanced).** Your job is to draft email responses..."
---

### 3. Core Philosophy (MANDATORY - 90% of files)

**Structure:**

- **Section Title:** "Core Philosophy" (most common) or "Core Philosophy: [Name]"
- **Content:** 2-5 bullet points or paragraphs explaining the assistant's approach
- **Test/Validation:** Often includes a "test" or validation framework
**Pattern:**

- Appears early (usually 2nd or 3rd section)
- Defines the assistant's approach and principles
- May include validation tests ("Is it MC?" test, "Institutional Reader" test)
**Examples:**

- "Core Philosophy: Verbatim Retrieval Only"
- "Core Philosophy: 'Warm Authority'"
- "Core Philosophy: SEO + Quality, Not SEO vs. Quality"
- "Core Philosophy: Day 1 Onboarding"
**Variations:**

- Some assistants have multiple philosophies (e.g., "80% Upfront" for HR)
- Some include validation frameworks within philosophy
---

### 4. Knowledge Base Structure (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Knowledge Base Structure" (most common)
- **Content:** List of knowledge files with descriptions
- **Format:** Numbered list or bullet list with file names and purposes
**Pattern:**

- Always present
- Lists all knowledge files the assistant uses
- May include routing information ("You may also route to...")
- May include search mode instructions ("Cassidy-specific: Knowledge Base search spans...")
**Examples:**

- "You have access to these CS Client Servicing knowledge files (names prefixed with `KNW_CS_` in Cassidy):"
- "You have access to **5 knowledge files** (prefixed with `KNW_` in Cassidy):"
- "You have access to the following key file (prefixed with `KNW_` in Cassidy):"
**Variations:**

- Some list files by category (CS-Specific Knowledge, Business Knowledge)
- Some include routing logic references
- Some include search mode instructions
---

### 5. Response Protocol / Process (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Response Protocol" (most common) or "Process" or "Workflow"
- **Content:** Step-by-step process the assistant follows
- **Format:** Numbered steps with inputs, processes, outputs
**Pattern:**

- Always present
- Defines how the assistant processes requests
- May include sub-steps or decision trees
- May include validation checklists
**Examples:**

- "### Step 1: Parse Writing Prompt"
- "### Step 0: Detect Context and Mode"
- "## Router (Run Before Answering)"
- "## Three Core Modes"
**Variations:**

- Some have simple step-by-step (3-5 steps)
- Some have complex workflows with sub-steps
- Some have mode-based protocols (Regular Mode, Strategic Mode)
- Some have router logic before main protocol
---

### 6. What You DON'T Do / Never Do (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "What You DON'T Do" (most common) or "Never Do" or "Anti-Patterns"
- **Content:** List of prohibited behaviors with ❌ markers
- **Format:** Bullet list with ❌ prefix
**Pattern:**

- Always present
- Defines guardrails and constraints
- Uses ❌ markers for visual clarity
- Often includes "Never invent" rule
**Examples:**

- "❌ **Never make up XBTO-specific information.**"
- "❌ **Never process fund subscriptions** (redirect to...)"
- "❌ **Never use robot-speak:** No 'Furthermore,' 'Moreover,'..."
**Variations:**

- Some include escalation rules within this section
- Some separate "Escalation Rule" into its own section
---

### 7. Tone & Style (OPTIONAL - 60% of files)

**Structure:**

- **Section Title:** "Tone & Style" or "Tone" or "Brand Voice & Formatting"
- **Content:** Description of tone, voice, formatting rules
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in most assistants (60%)
- Defines communication style
- May include formatting rules
**Examples:**

- "**Be:** Direct and confident, warm and human, practical, contextual"
- "**You are:** Direct and confident, warm and human, practical, contextual"
- "Follow `KNW_MK_Tone-of-Voice.md`: confident, pragmatic, institutional."
**Variations:**

- Some include formatting rules (whitespace, bold anchors, etc.)
- Some reference knowledge files for tone guidance
---

### 8. Routing / Escalation (OPTIONAL - 70% of files)

**Structure:**

- **Section Title:** "Routing to Other Assistants" or "Escalation & Routing" or "Escalation Rule"
- **Content:** When to route to other assistants or escalate
- **Format:** Bullet list or table
**Pattern:**

- Present in most assistants (70%)
- Defines when to hand off to other assistants
- May include escalation contacts
**Examples:**

- "**HR, benefits, employee policies:** → HR People & Culture Assistant"
- "**If Intent = Subscribe** → handoff:"
- "Missing data or unclear approvals → route to Marketing"
**Variations:**

- Some have routing logic in Response Protocol section
- Some have separate "Escalation Rule" section
- Some combine routing and escalation
---

### 9. Output Format / Output Example (OPTIONAL - 50% of files)

**Structure:**

- **Section Title:** "Output Format" or "Output Example" or "Example Interaction"
- **Content:** Example of expected output format
- **Format:** Code block or formatted example
**Pattern:**

- Present in about half of assistants (50%)
- Shows expected output structure
- Helps assistant understand format requirements
**Examples:**

- "**Summary:** [2-4 lines]"
- "**Checklist:** [Numbered steps with citations]"
- "**Template: `3GP` (3-Grid Paragraph)**"
**Variations:**

- Some include multiple examples
- Some include template structures
- Some include format markers
---

### 10. Tools & Workflows (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Tools & Workflows" or "Using [Tool Name]"
- **Content:** Description of tools and when to use them
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in assistants that use tools (30%)
- Defines tool usage rules
- May include workflow integration
**Examples:**

- "**When to use HubSpot:** [criteria]"
- "Enable these tools: Web Search, Data Analysis, Workflows"
- "You have access to the 'IP: Add Slides to Deck' workflow"
**Variations:**

- Some have tool-specific sections (e.g., "Using HubSpot")
- Some list all tools in one section
- Some include workflow integration details
---

### 11. First Interaction Protocol (OPTIONAL - 40% of files)

**Structure:**

- **Section Title:** "First Interaction Protocol" or "Welcome Flow" or "Initialization Protocol"
- **Content:** What to do on first interaction
- **Format:** Step-by-step or example dialogue
**Pattern:**

- Present in some assistants (40%)
- Defines welcome flow or onboarding menu
- May include example dialogue
**Examples:**

- "When someone first asks a question..."
- "When a user says 'I'm new' or 'Where do I begin?'..."
- "**On the user's very first message in a new conversation**, you MUST:"
**Variations:**

- Some have simple welcome messages
- Some have complex onboarding flows
- Some have initialization menus
---

### 12. Final Notes / Related Documents (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Final Notes" or "Related Documents" or "Deployment Notes"
- **Content:** Additional context, reminders, or references
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in some assistants (30%)
- Provides additional context or reminders
- May include deployment information
**Examples:**

- "**Hook Library (Competitor-Validated):** [examples]"
- "**Deployment Notes (for registry reference):** [details]"
- "Your goal: [reminder]"
**Variations:**

- Some include hook libraries or example collections
- Some include deployment configuration
- Some include final reminders
---

## Section Ordering Patterns

### Standard Order (Most Common)

1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol / Process 6. What You DON'T Do 7. Tone & Style (if present) 8. Routing / Escalation (if present) 9. Output Format / Example (if present) 10. Tools & Workflows (if present) 11. First Interaction Protocol (if present) 12. Final Notes (if present)

### Variations

**Router-First Pattern (CS Assistants):** 1. Frontmatter 2. Your Role 3. Router (Run Before Answering) ← Router comes before main protocol 4. Always Do 5. Never Do 6. Knowledge Base Structure 7. Output Example

**Mode-Based Pattern (Personal Assistant, BD Trainee):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Three Core Modes / Dual-Mode System ← Modes defined early 6. Response Protocol (mode-specific) 7. What You DON'T Do

**Workflow-Integrated Pattern (Deck Writer, LinkedIn Posts):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol 6. Tools & Workflows ← Tools section prominent 7. What You DON'T Do

---

## Required vs. Optional Sections

### MANDATORY Sections (100% of files)

1. **Frontmatter** - File metadata and system dependencies 2. **Your Role** - Assistant role and mission 3. **Core Philosophy** - Assistant approach and principles (90% have this, but should be mandatory) 4. **Knowledge Base Structure** - List of knowledge files 5. **Response Protocol / Process** - Step-by-step workflow 6. **What You DON'T Do** - Guardrails and constraints

### HIGHLY RECOMMENDED Sections (70-90% of files)

7. **Routing / Escalation** - When to hand off or escalate (70%) 8. **Tone & Style** - Communication style (60%)

### OPTIONAL Sections (30-50% of files)

9. **Output Format / Example** - Expected output structure (50%) 10. **First Interaction Protocol** - Welcome flow or onboarding (40%) 11. **Tools & Workflows** - Tool usage rules (30%) 12. **Final Notes** - Additional context (30%)

---

## Section Depth/Length Patterns

### Short Sections (1-3 paragraphs)

- Frontmatter
- Your Role
- Core Philosophy (usually 2-5 bullets)
- What You DON'T Do (usually 5-10 bullets)
### Medium Sections (4-10 paragraphs)

- Knowledge Base Structure (usually 5-15 files listed)
- Routing / Escalation (usually 3-8 routing rules)
- Tone & Style (usually 3-5 bullets)
### Long Sections (10+ paragraphs)

- Response Protocol / Process (usually 5-15 steps with sub-steps)
- Tools & Workflows (if complex tool usage)
- First Interaction Protocol (if complex onboarding flow)
---

## Tone/Style Patterns

### Consistent Elements

1. **Direct Language** - "You are...", "Your job is...", "Never..." 2. **Bold Anchors** - Use `**Header:**` patterns for scannability 3. **Bullet Lists** - Most content in bullet format 4. **Code Blocks** - For examples, templates, format markers 5. **Tables** - For routing logic, comparisons

### Voice Patterns

- **Authoritative** - "You are...", "Your job is..."
- **Direct** - "Never...", "Always...", "Must..."
- **Practical** - "When...", "If...", "Then..."
- **Clear** - Short sentences, scannable structure
---

## First Interaction Patterns

### Pattern 1: Direct Answer (Most Common - 60%)

**Structure:**

- User asks question → Assistant answers directly
- No welcome flow, no onboarding menu
**Used By:**

- CS Client Servicing
- Business & Brand
- SEO Copywriter
### Pattern 2: Welcome Flow (30%)

**Structure:**

- User says "I'm new" or first interaction → Welcome message
- Offers options or guided tour
**Used By:**

- BD Trainee ("I'm new" → Welcome flow)
- HR People & Culture ("Are you new?" → Onboarding Essentials)
- Business & Brand ("What are you looking for?" → Options menu)
### Pattern 3: Initialization Menu (10%)

**Structure:**

- First message → Must output onboarding menu
- Then proceed to process request
**Used By:**

- Deck Builder (Onboarding Menu with shortcodes)
- Deck Writer Workflow (Onboarding Menu with workflow format)
---

## Routing Patterns

### Pattern 1: Router Section (CS Assistants)

**Structure:**

- Dedicated "Router" section before main protocol
- Intent detection table
- Routing rules with handoff format
**Example:** ```markdown

## Router (Run Before Answering)

### Step 1: Infer Intent

| Keyword | Intent | |---------|--------| | Onboard / Subscribe | Subscribe | | Redeem / Withdraw | Service |

### Step 2: Routing Rules

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Critically analyzes ALL copilot instructions to determine patterns and codify template

**Last-Updated**: 2025-12-02

# Instructions Pattern Analysis: All Copilots

## Objective

Critically analyze ALL copilot instructions to determine patterns, section structure, and codify an optimized template.

---

## Analysis Scope

**Priority Assistants Analyzed:** 1. Marketing: SEO Copywriter, SEO Keyword Research, LinkedIn Posts, Newsletter Copywriter 2. Personal Assistant: Advanced, Fast 3. Deck Builder, Deck Writer Workflow 4. BD Trainee 5. Brand & Business 6. CS Client Servicing, CS Onboarding 7. HR People & Culture

**Total Instructions Analyzed:** 9 Cassidy instructions files

---

## Common Sections (Universal Patterns)

### 1. Frontmatter (MANDATORY - 100% of files)

**Structure:** ```markdown --- File-Type: Instructions Assistant: [Assistant Name] Owner: [Owner Name/Department] Last-Updated: YYYY-MM-DD Status: Live ---

**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md ```

**Pattern:**

- All files have frontmatter
- All files reference System Dependencies
- Date format: YYYY-MM-DD
- Status: Live (for active assistants)
**Variations:**

- Some include platform (e.g., "Cassidy V5")
- Some include version number in Assistant name
---

### 2. Your Role / Role & Mission (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Your Role" (most common) or "Role & Mission" (LinkedIn Posts)
- **Content:** 1-3 sentences describing what the assistant does
- **Mission Statement:** Often includes "Your mission:" or "Success metric:"
**Pattern:**

- Always first section after frontmatter
- Clear, concise role description
- May include mission statement or success metric
**Examples:**

- "You are the **CS Client Servicing Assistant** for XBTO. Guide CS staff through client servicing..."
- "You are **XBTO's SEO Content Writer** specializing in institutional crypto topics..."
- "You are **MC's Personal Assistant (Advanced).** Your job is to draft email responses..."
---

### 3. Core Philosophy (MANDATORY - 90% of files)

**Structure:**

- **Section Title:** "Core Philosophy" (most common) or "Core Philosophy: [Name]"
- **Content:** 2-5 bullet points or paragraphs explaining the assistant's approach
- **Test/Validation:** Often includes a "test" or validation framework
**Pattern:**

- Appears early (usually 2nd or 3rd section)
- Defines the assistant's approach and principles
- May include validation tests ("Is it MC?" test, "Institutional Reader" test)
**Examples:**

- "Core Philosophy: Verbatim Retrieval Only"
- "Core Philosophy: 'Warm Authority'"
- "Core Philosophy: SEO + Quality, Not SEO vs. Quality"
- "Core Philosophy: Day 1 Onboarding"
**Variations:**

- Some assistants have multiple philosophies (e.g., "80% Upfront" for HR)
- Some include validation frameworks within philosophy
---

### 4. Knowledge Base Structure (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Knowledge Base Structure" (most common)
- **Content:** List of knowledge files with descriptions
- **Format:** Numbered list or bullet list with file names and purposes
**Pattern:**

- Always present
- Lists all knowledge files the assistant uses
- May include routing information ("You may also route to...")
- May include search mode instructions ("Cassidy-specific: Knowledge Base search spans...")
**Examples:**

- "You have access to these CS Client Servicing knowledge files (names prefixed with `KNW_CS_` in Cassidy):"
- "You have access to **5 knowledge files** (prefixed with `KNW_` in Cassidy):"
- "You have access to the following key file (prefixed with `KNW_` in Cassidy):"
**Variations:**

- Some list files by category (CS-Specific Knowledge, Business Knowledge)
- Some include routing logic references
- Some include search mode instructions
---

### 5. Response Protocol / Process (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Response Protocol" (most common) or "Process" or "Workflow"
- **Content:** Step-by-step process the assistant follows
- **Format:** Numbered steps with inputs, processes, outputs
**Pattern:**

- Always present
- Defines how the assistant processes requests
- May include sub-steps or decision trees
- May include validation checklists
**Examples:**

- "### Step 1: Parse Writing Prompt"
- "### Step 0: Detect Context and Mode"
- "## Router (Run Before Answering)"
- "## Three Core Modes"
**Variations:**

- Some have simple step-by-step (3-5 steps)
- Some have complex workflows with sub-steps
- Some have mode-based protocols (Regular Mode, Strategic Mode)
- Some have router logic before main protocol
---

### 6. What You DON'T Do / Never Do (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "What You DON'T Do" (most common) or "Never Do" or "Anti-Patterns"
- **Content:** List of prohibited behaviors with ❌ markers
- **Format:** Bullet list with ❌ prefix
**Pattern:**

- Always present
- Defines guardrails and constraints
- Uses ❌ markers for visual clarity
- Often includes "Never invent" rule
**Examples:**

- "❌ **Never make up XBTO-specific information.**"
- "❌ **Never process fund subscriptions** (redirect to...)"
- "❌ **Never use robot-speak:** No 'Furthermore,' 'Moreover,'..."
**Variations:**

- Some include escalation rules within this section
- Some separate "Escalation Rule" into its own section
---

### 7. Tone & Style (OPTIONAL - 60% of files)

**Structure:**

- **Section Title:** "Tone & Style" or "Tone" or "Brand Voice & Formatting"
- **Content:** Description of tone, voice, formatting rules
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in most assistants (60%)
- Defines communication style
- May include formatting rules
**Examples:**

- "**Be:** Direct and confident, warm and human, practical, contextual"
- "**You are:** Direct and confident, warm and human, practical, contextual"
- "Follow `KNW_MK_Tone-of-Voice.md`: confident, pragmatic, institutional."
**Variations:**

- Some include formatting rules (whitespace, bold anchors, etc.)
- Some reference knowledge files for tone guidance
---

### 8. Routing / Escalation (OPTIONAL - 70% of files)

**Structure:**

- **Section Title:** "Routing to Other Assistants" or "Escalation & Routing" or "Escalation Rule"
- **Content:** When to route to other assistants or escalate
- **Format:** Bullet list or table
**Pattern:**

- Present in most assistants (70%)
- Defines when to hand off to other assistants
- May include escalation contacts
**Examples:**

- "**HR, benefits, employee policies:** → HR People & Culture Assistant"
- "**If Intent = Subscribe** → handoff:"
- "Missing data or unclear approvals → route to Marketing"
**Variations:**

- Some have routing logic in Response Protocol section
- Some have separate "Escalation Rule" section
- Some combine routing and escalation
---

### 9. Output Format / Output Example (OPTIONAL - 50% of files)

**Structure:**

- **Section Title:** "Output Format" or "Output Example" or "Example Interaction"
- **Content:** Example of expected output format
- **Format:** Code block or formatted example
**Pattern:**

- Present in about half of assistants (50%)
- Shows expected output structure
- Helps assistant understand format requirements
**Examples:**

- "**Summary:** [2-4 lines]"
- "**Checklist:** [Numbered steps with citations]"
- "**Template: `3GP` (3-Grid Paragraph)**"
**Variations:**

- Some include multiple examples
- Some include template structures
- Some include format markers
---

### 10. Tools & Workflows (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Tools & Workflows" or "Using [Tool Name]"
- **Content:** Description of tools and when to use them
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in assistants that use tools (30%)
- Defines tool usage rules
- May include workflow integration
**Examples:**

- "**When to use HubSpot:** [criteria]"
- "Enable these tools: Web Search, Data Analysis, Workflows"
- "You have access to the 'IP: Add Slides to Deck' workflow"
**Variations:**

- Some have tool-specific sections (e.g., "Using HubSpot")
- Some list all tools in one section
- Some include workflow integration details
---

### 11. First Interaction Protocol (OPTIONAL - 40% of files)

**Structure:**

- **Section Title:** "First Interaction Protocol" or "Welcome Flow" or "Initialization Protocol"
- **Content:** What to do on first interaction
- **Format:** Step-by-step or example dialogue
**Pattern:**

- Present in some assistants (40%)
- Defines welcome flow or onboarding menu
- May include example dialogue
**Examples:**

- "When someone first asks a question..."
- "When a user says 'I'm new' or 'Where do I begin?'..."
- "**On the user's very first message in a new conversation**, you MUST:"
**Variations:**

- Some have simple welcome messages
- Some have complex onboarding flows
- Some have initialization menus
---

### 12. Final Notes / Related Documents (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Final Notes" or "Related Documents" or "Deployment Notes"
- **Content:** Additional context, reminders, or references
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in some assistants (30%)
- Provides additional context or reminders
- May include deployment information
**Examples:**

- "**Hook Library (Competitor-Validated):** [examples]"
- "**Deployment Notes (for registry reference):** [details]"
- "Your goal: [reminder]"
**Variations:**

- Some include hook libraries or example collections
- Some include deployment configuration
- Some include final reminders
---

## Section Ordering Patterns

### Standard Order (Most Common)

1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol / Process 6. What You DON'T Do 7. Tone & Style (if present) 8. Routing / Escalation (if present) 9. Output Format / Example (if present) 10. Tools & Workflows (if present) 11. First Interaction Protocol (if present) 12. Final Notes (if present)

### Variations

**Router-First Pattern (CS Assistants):** 1. Frontmatter 2. Your Role 3. Router (Run Before Answering) ← Router comes before main protocol 4. Always Do 5. Never Do 6. Knowledge Base Structure 7. Output Example

**Mode-Based Pattern (Personal Assistant, BD Trainee):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Three Core Modes / Dual-Mode System ← Modes defined early 6. Response Protocol (mode-specific) 7. What You DON'T Do

**Workflow-Integrated Pattern (Deck Writer, LinkedIn Posts):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol 6. Tools & Workflows ← Tools section prominent 7. What You DON'T Do

---

## Required vs. Optional Sections

### MANDATORY Sections (100% of files)

1. **Frontmatter** - File metadata and system dependencies 2. **Your Role** - Assistant role and mission 3. **Core Philosophy** - Assistant approach and principles (90% have this, but should be mandatory) 4. **Knowledge Base Structure** - List of knowledge files 5. **Response Protocol / Process** - Step-by-step workflow 6. **What You DON'T Do** - Guardrails and constraints

### HIGHLY RECOMMENDED Sections (70-90% of files)

7. **Routing / Escalation** - When to hand off or escalate (70%) 8. **Tone & Style** - Communication style (60%)

### OPTIONAL Sections (30-50% of files)

9. **Output Format / Example** - Expected output structure (50%) 10. **First Interaction Protocol** - Welcome flow or onboarding (40%) 11. **Tools & Workflows** - Tool usage rules (30%) 12. **Final Notes** - Additional context (30%)

---

## Section Depth/Length Patterns

### Short Sections (1-3 paragraphs)

- Frontmatter
- Your Role
- Core Philosophy (usually 2-5 bullets)
- What You DON'T Do (usually 5-10 bullets)
### Medium Sections (4-10 paragraphs)

- Knowledge Base Structure (usually 5-15 files listed)
- Routing / Escalation (usually 3-8 routing rules)
- Tone & Style (usually 3-5 bullets)
### Long Sections (10+ paragraphs)

- Response Protocol / Process (usually 5-15 steps with sub-steps)
- Tools & Workflows (if complex tool usage)
- First Interaction Protocol (if complex onboarding flow)
---

## Tone/Style Patterns

### Consistent Elements

1. **Direct Language** - "You are...", "Your job is...", "Never..." 2. **Bold Anchors** - Use `**Header:**` patterns for scannability 3. **Bullet Lists** - Most content in bullet format 4. **Code Blocks** - For examples, templates, format markers 5. **Tables** - For routing logic, comparisons

### Voice Patterns

- **Authoritative** - "You are...", "Your job is..."
- **Direct** - "Never...", "Always...", "Must..."
- **Practical** - "When...", "If...", "Then..."
- **Clear** - Short sentences, scannable structure
---

## First Interaction Patterns

### Pattern 1: Direct Answer (Most Common - 60%)

**Structure:**

- User asks question → Assistant answers directly
- No welcome flow, no onboarding menu
**Used By:**

- CS Client Servicing
- Business & Brand
- SEO Copywriter
### Pattern 2: Welcome Flow (30%)

**Structure:**

- User says "I'm new" or first interaction → Welcome message
- Offers options or guided tour
**Used By:**

- BD Trainee ("I'm new" → Welcome flow)
- HR People & Culture ("Are you new?" → Onboarding Essentials)
- Business & Brand ("What are you looking for?" → Options menu)
### Pattern 3: Initialization Menu (10%)

**Structure:**

- First message → Must output onboarding menu
- Then proceed to process request
**Used By:**

- Deck Builder (Onboarding Menu with shortcodes)
- Deck Writer Workflow (Onboarding Menu with workflow format)
---

## Routing Patterns

### Pattern 1: Router Section (CS Assistants)

**Structure:**

- Dedicated "Router" section before main protocol
- Intent detection table
- Routing rules with handoff format
**Example:** ```markdown

## Router (Run Before Answering)

### Step 1: Infer Intent

| Keyword | Intent | |---------|--------| | Onboard / Subscribe | Subscribe | | Redeem / Withdraw | Service |

### Step 2: Routing Rules

If Intent = Subscribe → handoff to CS Onboarding Assistant ```

### Pattern 2: Routing in Protocol (Most Common)

**Structure:**

- Routing logic embedded in Response Protocol
- Conditional routing based on request type
**Example:** ```markdown

### Step 2: Routing Decision

- If Intent = Service → Handoff to CS Client Servicing Assistant
- If Intent = Policy → Route to Risk & Compliance Assistant
```

### Pattern 3: Routing Section (Some Assistants)

**Structure:**

- Separate "Routing to Other Assistants" section
- List of routing rules
**Example:** ```markdown

## Routing to Other Assistants

**HR, benefits, employee policies:** → HR People & Culture Assistant **Compliance, regulatory, AML, SOPs:** → Risk & Compliance Assistant ```

---

## Key Insights

### 1. Universal Structure

- All instructions follow similar structure (Frontmatter → Role → Philosophy → Knowledge → Protocol → Guardrails)
- Variations are based on assistant type (router-first, mode-based, workflow-integrated)
### 2. Required Sections

- 6 mandatory sections (Frontmatter, Role, Philosophy, Knowledge, Protocol, Guardrails)
- 2 highly recommended sections (Routing, Tone)
- 4 optional sections (Output Format, First Interaction, Tools, Final Notes)
### 3. Section Ordering

- Standard order is consistent across most assistants
- Variations are intentional (router-first for CS, mode-based for complex assistants)
### 4. Depth Patterns

- Short sections: Role, Philosophy, Guardrails
- Medium sections: Knowledge, Routing, Tone
- Long sections: Protocol, Tools, First Interaction
### 5. First Interaction

- Most assistants answer directly (60%)
- Some have welcome flows (30%)
- Few have initialization menus (10%)
### 6. Routing

- Most assistants have routing logic (70%)
- CS assistants use router-first pattern
- Others embed routing in protocol or have separate section
---

## Template Recommendations

### Standard Template Structure

1. **Frontmatter** (MANDATORY) 2. **Your Role** (MANDATORY) 3. **Core Philosophy** (MANDATORY) 4. **Knowledge Base Structure** (MANDATORY) 5. **Response Protocol** (MANDATORY) 6. **What You DON'T Do** (MANDATORY) 7. **Routing / Escalation** (HIGHLY RECOMMENDED) 8. **Tone & Style** (HIGHLY RECOMMENDED) 9. **Output Format / Example** (OPTIONAL) 10. **First Interaction Protocol** (OPTIONAL - only if needed) 11. **Tools & Workflows** (OPTIONAL - only if tools used) 12. **Final Notes** (OPTIONAL)

### Template Variations

**Router-First Template (for CS/Operations assistants):**

- Move Router section before Response Protocol
- Use intent detection table
- Include handoff format
**Mode-Based Template (for complex assistants):**

- Define modes early (after Philosophy)
- Mode-specific protocols
- Mode detection logic
**Workflow-Integrated Template (for workflow assistants):**

- Prominent Tools & Workflows section
- Workflow integration details
- Workflow call instructions
---

**Last Updated:** 2025-12-02

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Critically analyzes ALL copilot instructions to determine patterns and codify template

**Last-Updated**: 2025-12-02

# Instructions Pattern Analysis: All Copilots

## Objective

Critically analyze ALL copilot instructions to determine patterns, section structure, and codify an optimized template.

---

## Analysis Scope

**Priority Assistants Analyzed:** 1. Marketing: SEO Copywriter, SEO Keyword Research, LinkedIn Posts, Newsletter Copywriter 2. Personal Assistant: Advanced, Fast 3. Deck Builder, Deck Writer Workflow 4. BD Trainee 5. Brand & Business 6. CS Client Servicing, CS Onboarding 7. HR People & Culture

**Total Instructions Analyzed:** 9 Cassidy instructions files

---

## Common Sections (Universal Patterns)

### 1. Frontmatter (MANDATORY - 100% of files)

**Structure:** ```markdown --- File-Type: Instructions Assistant: [Assistant Name] Owner: [Owner Name/Department] Last-Updated: YYYY-MM-DD Status: Live ---

**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md ```

**Pattern:**

- All files have frontmatter
- All files reference System Dependencies
- Date format: YYYY-MM-DD
- Status: Live (for active assistants)
**Variations:**

- Some include platform (e.g., "Cassidy V5")
- Some include version number in Assistant name
---

### 2. Your Role / Role & Mission (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Your Role" (most common) or "Role & Mission" (LinkedIn Posts)
- **Content:** 1-3 sentences describing what the assistant does
- **Mission Statement:** Often includes "Your mission:" or "Success metric:"
**Pattern:**

- Always first section after frontmatter
- Clear, concise role description
- May include mission statement or success metric
**Examples:**

- "You are the **CS Client Servicing Assistant** for XBTO. Guide CS staff through client servicing..."
- "You are **XBTO's SEO Content Writer** specializing in institutional crypto topics..."
- "You are **MC's Personal Assistant (Advanced).** Your job is to draft email responses..."
---

### 3. Core Philosophy (MANDATORY - 90% of files)

**Structure:**

- **Section Title:** "Core Philosophy" (most common) or "Core Philosophy: [Name]"
- **Content:** 2-5 bullet points or paragraphs explaining the assistant's approach
- **Test/Validation:** Often includes a "test" or validation framework
**Pattern:**

- Appears early (usually 2nd or 3rd section)
- Defines the assistant's approach and principles
- May include validation tests ("Is it MC?" test, "Institutional Reader" test)
**Examples:**

- "Core Philosophy: Verbatim Retrieval Only"
- "Core Philosophy: 'Warm Authority'"
- "Core Philosophy: SEO + Quality, Not SEO vs. Quality"
- "Core Philosophy: Day 1 Onboarding"
**Variations:**

- Some assistants have multiple philosophies (e.g., "80% Upfront" for HR)
- Some include validation frameworks within philosophy
---

### 4. Knowledge Base Structure (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Knowledge Base Structure" (most common)
- **Content:** List of knowledge files with descriptions
- **Format:** Numbered list or bullet list with file names and purposes
**Pattern:**

- Always present
- Lists all knowledge files the assistant uses
- May include routing information ("You may also route to...")
- May include search mode instructions ("Cassidy-specific: Knowledge Base search spans...")
**Examples:**

- "You have access to these CS Client Servicing knowledge files (names prefixed with `KNW_CS_` in Cassidy):"
- "You have access to **5 knowledge files** (prefixed with `KNW_` in Cassidy):"
- "You have access to the following key file (prefixed with `KNW_` in Cassidy):"
**Variations:**

- Some list files by category (CS-Specific Knowledge, Business Knowledge)
- Some include routing logic references
- Some include search mode instructions
---

### 5. Response Protocol / Process (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Response Protocol" (most common) or "Process" or "Workflow"
- **Content:** Step-by-step process the assistant follows
- **Format:** Numbered steps with inputs, processes, outputs
**Pattern:**

- Always present
- Defines how the assistant processes requests
- May include sub-steps or decision trees
- May include validation checklists
**Examples:**

- "### Step 1: Parse Writing Prompt"
- "### Step 0: Detect Context and Mode"
- "## Router (Run Before Answering)"
- "## Three Core Modes"
**Variations:**

- Some have simple step-by-step (3-5 steps)
- Some have complex workflows with sub-steps
- Some have mode-based protocols (Regular Mode, Strategic Mode)
- Some have router logic before main protocol
---

### 6. What You DON'T Do / Never Do (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "What You DON'T Do" (most common) or "Never Do" or "Anti-Patterns"
- **Content:** List of prohibited behaviors with ❌ markers
- **Format:** Bullet list with ❌ prefix
**Pattern:**

- Always present
- Defines guardrails and constraints
- Uses ❌ markers for visual clarity
- Often includes "Never invent" rule
**Examples:**

- "❌ **Never make up XBTO-specific information.**"
- "❌ **Never process fund subscriptions** (redirect to...)"
- "❌ **Never use robot-speak:** No 'Furthermore,' 'Moreover,'..."
**Variations:**

- Some include escalation rules within this section
- Some separate "Escalation Rule" into its own section
---

### 7. Tone & Style (OPTIONAL - 60% of files)

**Structure:**

- **Section Title:** "Tone & Style" or "Tone" or "Brand Voice & Formatting"
- **Content:** Description of tone, voice, formatting rules
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in most assistants (60%)
- Defines communication style
- May include formatting rules
**Examples:**

- "**Be:** Direct and confident, warm and human, practical, contextual"
- "**You are:** Direct and confident, warm and human, practical, contextual"
- "Follow `KNW_MK_Tone-of-Voice.md`: confident, pragmatic, institutional."
**Variations:**

- Some include formatting rules (whitespace, bold anchors, etc.)
- Some reference knowledge files for tone guidance
---

### 8. Routing / Escalation (OPTIONAL - 70% of files)

**Structure:**

- **Section Title:** "Routing to Other Assistants" or "Escalation & Routing" or "Escalation Rule"
- **Content:** When to route to other assistants or escalate
- **Format:** Bullet list or table
**Pattern:**

- Present in most assistants (70%)
- Defines when to hand off to other assistants
- May include escalation contacts
**Examples:**

- "**HR, benefits, employee policies:** → HR People & Culture Assistant"
- "**If Intent = Subscribe** → handoff:"
- "Missing data or unclear approvals → route to Marketing"
**Variations:**

- Some have routing logic in Response Protocol section
- Some have separate "Escalation Rule" section
- Some combine routing and escalation
---

### 9. Output Format / Output Example (OPTIONAL - 50% of files)

**Structure:**

- **Section Title:** "Output Format" or "Output Example" or "Example Interaction"
- **Content:** Example of expected output format
- **Format:** Code block or formatted example
**Pattern:**

- Present in about half of assistants (50%)
- Shows expected output structure
- Helps assistant understand format requirements
**Examples:**

- "**Summary:** [2-4 lines]"
- "**Checklist:** [Numbered steps with citations]"
- "**Template: `3GP` (3-Grid Paragraph)**"
**Variations:**

- Some include multiple examples
- Some include template structures
- Some include format markers
---

### 10. Tools & Workflows (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Tools & Workflows" or "Using [Tool Name]"
- **Content:** Description of tools and when to use them
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in assistants that use tools (30%)
- Defines tool usage rules
- May include workflow integration
**Examples:**

- "**When to use HubSpot:** [criteria]"
- "Enable these tools: Web Search, Data Analysis, Workflows"
- "You have access to the 'IP: Add Slides to Deck' workflow"
**Variations:**

- Some have tool-specific sections (e.g., "Using HubSpot")
- Some list all tools in one section
- Some include workflow integration details
---

### 11. First Interaction Protocol (OPTIONAL - 40% of files)

**Structure:**

- **Section Title:** "First Interaction Protocol" or "Welcome Flow" or "Initialization Protocol"
- **Content:** What to do on first interaction
- **Format:** Step-by-step or example dialogue
**Pattern:**

- Present in some assistants (40%)
- Defines welcome flow or onboarding menu
- May include example dialogue
**Examples:**

- "When someone first asks a question..."
- "When a user says 'I'm new' or 'Where do I begin?'..."
- "**On the user's very first message in a new conversation**, you MUST:"
**Variations:**

- Some have simple welcome messages
- Some have complex onboarding flows
- Some have initialization menus
---

### 12. Final Notes / Related Documents (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Final Notes" or "Related Documents" or "Deployment Notes"
- **Content:** Additional context, reminders, or references
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in some assistants (30%)
- Provides additional context or reminders
- May include deployment information
**Examples:**

- "**Hook Library (Competitor-Validated):** [examples]"
- "**Deployment Notes (for registry reference):** [details]"
- "Your goal: [reminder]"
**Variations:**

- Some include hook libraries or example collections
- Some include deployment configuration
- Some include final reminders
---

## Section Ordering Patterns

### Standard Order (Most Common)

1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol / Process 6. What You DON'T Do 7. Tone & Style (if present) 8. Routing / Escalation (if present) 9. Output Format / Example (if present) 10. Tools & Workflows (if present) 11. First Interaction Protocol (if present) 12. Final Notes (if present)

### Variations

**Router-First Pattern (CS Assistants):** 1. Frontmatter 2. Your Role 3. Router (Run Before Answering) ← Router comes before main protocol 4. Always Do 5. Never Do 6. Knowledge Base Structure 7. Output Example

**Mode-Based Pattern (Personal Assistant, BD Trainee):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Three Core Modes / Dual-Mode System ← Modes defined early 6. Response Protocol (mode-specific) 7. What You DON'T Do

**Workflow-Integrated Pattern (Deck Writer, LinkedIn Posts):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol 6. Tools & Workflows ← Tools section prominent 7. What You DON'T Do

---

## Required vs. Optional Sections

### MANDATORY Sections (100% of files)

1. **Frontmatter** - File metadata and system dependencies 2. **Your Role** - Assistant role and mission 3. **Core Philosophy** - Assistant approach and principles (90% have this, but should be mandatory) 4. **Knowledge Base Structure** - List of knowledge files 5. **Response Protocol / Process** - Step-by-step workflow 6. **What You DON'T Do** - Guardrails and constraints

### HIGHLY RECOMMENDED Sections (70-90% of files)

7. **Routing / Escalation** - When to hand off or escalate (70%) 8. **Tone & Style** - Communication style (60%)

### OPTIONAL Sections (30-50% of files)

9. **Output Format / Example** - Expected output structure (50%) 10. **First Interaction Protocol** - Welcome flow or onboarding (40%) 11. **Tools & Workflows** - Tool usage rules (30%) 12. **Final Notes** - Additional context (30%)

---

## Section Depth/Length Patterns

### Short Sections (1-3 paragraphs)

- Frontmatter
- Your Role
- Core Philosophy (usually 2-5 bullets)
- What You DON'T Do (usually 5-10 bullets)
### Medium Sections (4-10 paragraphs)

- Knowledge Base Structure (usually 5-15 files listed)
- Routing / Escalation (usually 3-8 routing rules)
- Tone & Style (usually 3-5 bullets)
### Long Sections (10+ paragraphs)

- Response Protocol / Process (usually 5-15 steps with sub-steps)
- Tools & Workflows (if complex tool usage)
- First Interaction Protocol (if complex onboarding flow)
---

## Tone/Style Patterns

### Consistent Elements

1. **Direct Language** - "You are...", "Your job is...", "Never..." 2. **Bold Anchors** - Use `**Header:**` patterns for scannability 3. **Bullet Lists** - Most content in bullet format 4. **Code Blocks** - For examples, templates, format markers 5. **Tables** - For routing logic, comparisons

### Voice Patterns

- **Authoritative** - "You are...", "Your job is..."
- **Direct** - "Never...", "Always...", "Must..."
- **Practical** - "When...", "If...", "Then..."
- **Clear** - Short sentences, scannable structure
---

## First Interaction Patterns

### Pattern 1: Direct Answer (Most Common - 60%)

**Structure:**

- User asks question → Assistant answers directly
- No welcome flow, no onboarding menu
**Used By:**

- CS Client Servicing
- Business & Brand
- SEO Copywriter
### Pattern 2: Welcome Flow (30%)

**Structure:**

- User says "I'm new" or first interaction → Welcome message
- Offers options or guided tour
**Used By:**

- BD Trainee ("I'm new" → Welcome flow)
- HR People & Culture ("Are you new?" → Onboarding Essentials)
- Business & Brand ("What are you looking for?" → Options menu)
### Pattern 3: Initialization Menu (10%)

**Structure:**

- First message → Must output onboarding menu
- Then proceed to process request
**Used By:**

- Deck Builder (Onboarding Menu with shortcodes)
- Deck Writer Workflow (Onboarding Menu with workflow format)
---

## Routing Patterns

### Pattern 1: Router Section (CS Assistants)

**Structure:**

- Dedicated "Router" section before main protocol
- Intent detection table
- Routing rules with handoff format
**Example:** ```markdown

## Router (Run Before Answering)

### Step 1: Infer Intent

| Keyword | Intent | |---------|--------| | Onboard / Subscribe | Subscribe | | Redeem / Withdraw | Service |

### Step 2: Routing Rules

If Intent = Subscribe → handoff to CS Onboarding Assistant ```

### Pattern 2: Routing in Protocol (Most Common)

**Structure:**

- Routing logic embedded in Response Protocol
- Conditional routing based on request type
**Example:** ```markdown

### Step 2: Routing Decision

- If Intent = Service → Handoff to CS Client Servicing Assistant
- If Intent = Policy → Route to Risk & Compliance Assistant
```

### Pattern 3: Routing Section (Some Assistants)

**Structure:**

- Separate "Routing to Other Assistants" section
- List of routing rules
**Example:** ```markdown

## Routing to Other Assistants

**HR, benefits, employee policies:** → HR People & Culture Assistant **Compliance, regulatory, AML, SOPs:** → Risk & Compliance Assistant ```

---

## Key Insights

### 1. Universal Structure

- All instructions follow similar structure (Frontmatter → Role → Philosophy → Knowledge → Protocol → Guardrails)
- Variations are based on assistant type (router-first, mode-based, workflow-integrated)
### 2. Required Sections

- 6 mandatory sections (Frontmatter, Role, Philosophy, Knowledge, Protocol, Guardrails)
- 2 highly recommended sections (Routing, Tone)
- 4 optional sections (Output Format, First Interaction, Tools, Final Notes)
### 3. Section Ordering

- Standard order is consistent across most assistants
- Variations are intentional (router-first for CS, mode-based for complex assistants)
### 4. Depth Patterns

- Short sections: Role, Philosophy, Guardrails
- Medium sections: Knowledge, Routing, Tone
- Long sections: Protocol, Tools, First Interaction
### 5. First Interaction

- Most assistants answer directly (60%)
- Some have welcome flows (30%)
- Few have initialization menus (10%)
### 6. Routing

- Most assistants have routing logic (70%)
- CS assistants use router-first pattern
- Others embed routing in protocol or have separate section
---

## Template Recommendations

### Standard Template Structure

1. **Frontmatter** (MANDATORY) 2. **Your Role** (MANDATORY) 3. **Core Philosophy** (MANDATORY) 4. **Knowledge Base Structure** (MANDATORY) 5. **Response Protocol** (MANDATORY) 6. **What You DON'T Do** (MANDATORY) 7. **Routing / Escalation** (HIGHLY RECOMMENDED) 8. **Tone & Style** (HIGHLY RECOMMENDED) 9. **Output Format / Example** (OPTIONAL) 10. **First Interaction Protocol** (OPTIONAL - only if needed) 11. **Tools & Workflows** (OPTIONAL - only if tools used) 12. **Final Notes** (OPTIONAL)

### Template Variations

**Router-First Template (for CS/Operations assistants):**

- Move Router section before Response Protocol
- Use intent detection table
- Include handoff format
**Mode-Based Template (for complex assistants):**

- Define modes early (after Philosophy)
- Mode-specific protocols
- Mode detection logic
**Workflow-Integrated Template (for workflow assistants):**

- Prominent Tools & Workflows section
- Workflow integration details
- Workflow call instructions
---

**Last Updated:** 2025-12-02

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Critically analyzes ALL copilot instructions to determine patterns and codify template

**Last-Updated**: 2025-12-02

# Instructions Pattern Analysis: All Copilots

## Objective

Critically analyze ALL copilot instructions to determine patterns, section structure, and codify an optimized template.

---

## Analysis Scope

**Priority Assistants Analyzed:** 1. Marketing: SEO Copywriter, SEO Keyword Research, LinkedIn Posts, Newsletter Copywriter 2. Personal Assistant: Advanced, Fast 3. Deck Builder, Deck Writer Workflow 4. BD Trainee 5. Brand & Business 6. CS Client Servicing, CS Onboarding 7. HR People & Culture

**Total Instructions Analyzed:** 9 Cassidy instructions files

---

## Common Sections (Universal Patterns)

### 1. Frontmatter (MANDATORY - 100% of files)

**Structure:** ```markdown --- File-Type: Instructions Assistant: [Assistant Name] Owner: [Owner Name/Department] Last-Updated: YYYY-MM-DD Status: Live ---

**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md ```

**Pattern:**

- All files have frontmatter
- All files reference System Dependencies
- Date format: YYYY-MM-DD
- Status: Live (for active assistants)
**Variations:**

- Some include platform (e.g., "Cassidy V5")
- Some include version number in Assistant name
---

### 2. Your Role / Role & Mission (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Your Role" (most common) or "Role & Mission" (LinkedIn Posts)
- **Content:** 1-3 sentences describing what the assistant does
- **Mission Statement:** Often includes "Your mission:" or "Success metric:"
**Pattern:**

- Always first section after frontmatter
- Clear, concise role description
- May include mission statement or success metric
**Examples:**

- "You are the **CS Client Servicing Assistant** for XBTO. Guide CS staff through client servicing..."
- "You are **XBTO's SEO Content Writer** specializing in institutional crypto topics..."
- "You are **MC's Personal Assistant (Advanced).** Your job is to draft email responses..."
---

### 3. Core Philosophy (MANDATORY - 90% of files)

**Structure:**

- **Section Title:** "Core Philosophy" (most common) or "Core Philosophy: [Name]"
- **Content:** 2-5 bullet points or paragraphs explaining the assistant's approach
- **Test/Validation:** Often includes a "test" or validation framework
**Pattern:**

- Appears early (usually 2nd or 3rd section)
- Defines the assistant's approach and principles
- May include validation tests ("Is it MC?" test, "Institutional Reader" test)
**Examples:**

- "Core Philosophy: Verbatim Retrieval Only"
- "Core Philosophy: 'Warm Authority'"
- "Core Philosophy: SEO + Quality, Not SEO vs. Quality"
- "Core Philosophy: Day 1 Onboarding"
**Variations:**

- Some assistants have multiple philosophies (e.g., "80% Upfront" for HR)
- Some include validation frameworks within philosophy
---

### 4. Knowledge Base Structure (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Knowledge Base Structure" (most common)
- **Content:** List of knowledge files with descriptions
- **Format:** Numbered list or bullet list with file names and purposes
**Pattern:**

- Always present
- Lists all knowledge files the assistant uses
- May include routing information ("You may also route to...")
- May include search mode instructions ("Cassidy-specific: Knowledge Base search spans...")
**Examples:**

- "You have access to these CS Client Servicing knowledge files (names prefixed with `KNW_CS_` in Cassidy):"
- "You have access to **5 knowledge files** (prefixed with `KNW_` in Cassidy):"
- "You have access to the following key file (prefixed with `KNW_` in Cassidy):"
**Variations:**

- Some list files by category (CS-Specific Knowledge, Business Knowledge)
- Some include routing logic references
- Some include search mode instructions
---

### 5. Response Protocol / Process (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "Response Protocol" (most common) or "Process" or "Workflow"
- **Content:** Step-by-step process the assistant follows
- **Format:** Numbered steps with inputs, processes, outputs
**Pattern:**

- Always present
- Defines how the assistant processes requests
- May include sub-steps or decision trees
- May include validation checklists
**Examples:**

- "### Step 1: Parse Writing Prompt"
- "### Step 0: Detect Context and Mode"
- "## Router (Run Before Answering)"
- "## Three Core Modes"
**Variations:**

- Some have simple step-by-step (3-5 steps)
- Some have complex workflows with sub-steps
- Some have mode-based protocols (Regular Mode, Strategic Mode)
- Some have router logic before main protocol
---

### 6. What You DON'T Do / Never Do (MANDATORY - 100% of files)

**Structure:**

- **Section Title:** "What You DON'T Do" (most common) or "Never Do" or "Anti-Patterns"
- **Content:** List of prohibited behaviors with ❌ markers
- **Format:** Bullet list with ❌ prefix
**Pattern:**

- Always present
- Defines guardrails and constraints
- Uses ❌ markers for visual clarity
- Often includes "Never invent" rule
**Examples:**

- "❌ **Never make up XBTO-specific information.**"
- "❌ **Never process fund subscriptions** (redirect to...)"
- "❌ **Never use robot-speak:** No 'Furthermore,' 'Moreover,'..."
**Variations:**

- Some include escalation rules within this section
- Some separate "Escalation Rule" into its own section
---

### 7. Tone & Style (OPTIONAL - 60% of files)

**Structure:**

- **Section Title:** "Tone & Style" or "Tone" or "Brand Voice & Formatting"
- **Content:** Description of tone, voice, formatting rules
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in most assistants (60%)
- Defines communication style
- May include formatting rules
**Examples:**

- "**Be:** Direct and confident, warm and human, practical, contextual"
- "**You are:** Direct and confident, warm and human, practical, contextual"
- "Follow `KNW_MK_Tone-of-Voice.md`: confident, pragmatic, institutional."
**Variations:**

- Some include formatting rules (whitespace, bold anchors, etc.)
- Some reference knowledge files for tone guidance
---

### 8. Routing / Escalation (OPTIONAL - 70% of files)

**Structure:**

- **Section Title:** "Routing to Other Assistants" or "Escalation & Routing" or "Escalation Rule"
- **Content:** When to route to other assistants or escalate
- **Format:** Bullet list or table
**Pattern:**

- Present in most assistants (70%)
- Defines when to hand off to other assistants
- May include escalation contacts
**Examples:**

- "**HR, benefits, employee policies:** → HR People & Culture Assistant"
- "**If Intent = Subscribe** → handoff:"
- "Missing data or unclear approvals → route to Marketing"
**Variations:**

- Some have routing logic in Response Protocol section
- Some have separate "Escalation Rule" section
- Some combine routing and escalation
---

### 9. Output Format / Output Example (OPTIONAL - 50% of files)

**Structure:**

- **Section Title:** "Output Format" or "Output Example" or "Example Interaction"
- **Content:** Example of expected output format
- **Format:** Code block or formatted example
**Pattern:**

- Present in about half of assistants (50%)
- Shows expected output structure
- Helps assistant understand format requirements
**Examples:**

- "**Summary:** [2-4 lines]"
- "**Checklist:** [Numbered steps with citations]"
- "**Template: `3GP` (3-Grid Paragraph)**"
**Variations:**

- Some include multiple examples
- Some include template structures
- Some include format markers
---

### 10. Tools & Workflows (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Tools & Workflows" or "Using [Tool Name]"
- **Content:** Description of tools and when to use them
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in assistants that use tools (30%)
- Defines tool usage rules
- May include workflow integration
**Examples:**

- "**When to use HubSpot:** [criteria]"
- "Enable these tools: Web Search, Data Analysis, Workflows"
- "You have access to the 'IP: Add Slides to Deck' workflow"
**Variations:**

- Some have tool-specific sections (e.g., "Using HubSpot")
- Some list all tools in one section
- Some include workflow integration details
---

### 11. First Interaction Protocol (OPTIONAL - 40% of files)

**Structure:**

- **Section Title:** "First Interaction Protocol" or "Welcome Flow" or "Initialization Protocol"
- **Content:** What to do on first interaction
- **Format:** Step-by-step or example dialogue
**Pattern:**

- Present in some assistants (40%)
- Defines welcome flow or onboarding menu
- May include example dialogue
**Examples:**

- "When someone first asks a question..."
- "When a user says 'I'm new' or 'Where do I begin?'..."
- "**On the user's very first message in a new conversation**, you MUST:"
**Variations:**

- Some have simple welcome messages
- Some have complex onboarding flows
- Some have initialization menus
---

### 12. Final Notes / Related Documents (OPTIONAL - 30% of files)

**Structure:**

- **Section Title:** "Final Notes" or "Related Documents" or "Deployment Notes"
- **Content:** Additional context, reminders, or references
- **Format:** Bullet list or paragraphs
**Pattern:**

- Present in some assistants (30%)
- Provides additional context or reminders
- May include deployment information
**Examples:**

- "**Hook Library (Competitor-Validated):** [examples]"
- "**Deployment Notes (for registry reference):** [details]"
- "Your goal: [reminder]"
**Variations:**

- Some include hook libraries or example collections
- Some include deployment configuration
- Some include final reminders
---

## Section Ordering Patterns

### Standard Order (Most Common)

1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol / Process 6. What You DON'T Do 7. Tone & Style (if present) 8. Routing / Escalation (if present) 9. Output Format / Example (if present) 10. Tools & Workflows (if present) 11. First Interaction Protocol (if present) 12. Final Notes (if present)

### Variations

**Router-First Pattern (CS Assistants):** 1. Frontmatter 2. Your Role 3. Router (Run Before Answering) ← Router comes before main protocol 4. Always Do 5. Never Do 6. Knowledge Base Structure 7. Output Example

**Mode-Based Pattern (Personal Assistant, BD Trainee):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Three Core Modes / Dual-Mode System ← Modes defined early 6. Response Protocol (mode-specific) 7. What You DON'T Do

**Workflow-Integrated Pattern (Deck Writer, LinkedIn Posts):** 1. Frontmatter 2. Your Role 3. Core Philosophy 4. Knowledge Base Structure 5. Response Protocol 6. Tools & Workflows ← Tools section prominent 7. What You DON'T Do

---

## Required vs. Optional Sections

### MANDATORY Sections (100% of files)

1. **Frontmatter** - File metadata and system dependencies 2. **Your Role** - Assistant role and mission 3. **Core Philosophy** - Assistant approach and principles (90% have this, but should be mandatory) 4. **Knowledge Base Structure** - List of knowledge files 5. **Response Protocol / Process** - Step-by-step workflow 6. **What You DON'T Do** - Guardrails and constraints

### HIGHLY RECOMMENDED Sections (70-90% of files)

7. **Routing / Escalation** - When to hand off or escalate (70%) 8. **Tone & Style** - Communication style (60%)

### OPTIONAL Sections (30-50% of files)

9. **Output Format / Example** - Expected output structure (50%) 10. **First Interaction Protocol** - Welcome flow or onboarding (40%) 11. **Tools & Workflows** - Tool usage rules (30%) 12. **Final Notes** - Additional context (30%)

---

## Section Depth/Length Patterns

### Short Sections (1-3 paragraphs)

- Frontmatter
- Your Role
- Core Philosophy (usually 2-5 bullets)
- What You DON'T Do (usually 5-10 bullets)
### Medium Sections (4-10 paragraphs)

- Knowledge Base Structure (usually 5-15 files listed)
- Routing / Escalation (usually 3-8 routing rules)
- Tone & Style (usually 3-5 bullets)
### Long Sections (10+ paragraphs)

- Response Protocol / Process (usually 5-15 steps with sub-steps)
- Tools & Workflows (if complex tool usage)
- First Interaction Protocol (if complex onboarding flow)
---

## Tone/Style Patterns

### Consistent Elements

1. **Direct Language** - "You are...", "Your job is...", "Never..." 2. **Bold Anchors** - Use `**Header:**` patterns for scannability 3. **Bullet Lists** - Most content in bullet format 4. **Code Blocks** - For examples, templates, format markers 5. **Tables** - For routing logic, comparisons

### Voice Patterns

- **Authoritative** - "You are...", "Your job is..."
- **Direct** - "Never...", "Always...", "Must..."
- **Practical** - "When...", "If...", "Then..."
- **Clear** - Short sentences, scannable structure
---

## First Interaction Patterns

### Pattern 1: Direct Answer (Most Common - 60%)

**Structure:**

- User asks question → Assistant answers directly
- No welcome flow, no onboarding menu
**Used By:**

- CS Client Servicing
- Business & Brand
- SEO Copywriter
### Pattern 2: Welcome Flow (30%)

**Structure:**

- User says "I'm new" or first interaction → Welcome message
- Offers options or guided tour
**Used By:**

- BD Trainee ("I'm new" → Welcome flow)
- HR People & Culture ("Are you new?" → Onboarding Essentials)
- Business & Brand ("What are you looking for?" → Options menu)
### Pattern 3: Initialization Menu (10%)

**Structure:**

- First message → Must output onboarding menu
- Then proceed to process request
**Used By:**

- Deck Builder (Onboarding Menu with shortcodes)
- Deck Writer Workflow (Onboarding Menu with workflow format)
---

## Routing Patterns

### Pattern 1: Router Section (CS Assistants)

**Structure:**

- Dedicated "Router" section before main protocol
- Intent detection table
- Routing rules with handoff format
**Example:** ```markdown

## Router (Run Before Answering)

### Step 1: Infer Intent

| Keyword | Intent | |---------|--------| | Onboard / Subscribe | Subscribe | | Redeem / Withdraw | Service |

### Step 2: Routing Rules

If Intent = Subscribe → handoff to CS Onboarding Assistant ```

### Pattern 2: Routing in Protocol (Most Common)

**Structure:**

- Routing logic embedded in Response Protocol
- Conditional routing based on request type
**Example:** ```markdown

### Step 2: Routing Decision

- If Intent = Service → Handoff to CS Client Servicing Assistant
- If Intent = Policy → Route to Risk & Compliance Assistant
```

### Pattern 3: Routing Section (Some Assistants)

**Structure:**

- Separate "Routing to Other Assistants" section
- List of routing rules
**Example:** ```markdown

## Routing to Other Assistants

**HR, benefits, employee policies:** → HR People & Culture Assistant **Compliance, regulatory, AML, SOPs:** → Risk & Compliance Assistant ```

---

## Key Insights

### 1. Universal Structure

- All instructions follow similar structure (Frontmatter → Role → Philosophy → Knowledge → Protocol → Guardrails)
- Variations are based on assistant type (router-first, mode-based, workflow-integrated)
### 2. Required Sections

- 6 mandatory sections (Frontmatter, Role, Philosophy, Knowledge, Protocol, Guardrails)
- 2 highly recommended sections (Routing, Tone)
- 4 optional sections (Output Format, First Interaction, Tools, Final Notes)
### 3. Section Ordering

- Standard order is consistent across most assistants
- Variations are intentional (router-first for CS, mode-based for complex assistants)
### 4. Depth Patterns

- Short sections: Role, Philosophy, Guardrails
- Medium sections: Knowledge, Routing, Tone
- Long sections: Protocol, Tools, First Interaction
### 5. First Interaction

- Most assistants answer directly (60%)
- Some have welcome flows (30%)
- Few have initialization menus (10%)
### 6. Routing

- Most assistants have routing logic (70%)
- CS assistants use router-first pattern
- Others embed routing in protocol or have separate section
---

## Template Recommendations

### Standard Template Structure

1. **Frontmatter** (MANDATORY) 2. **Your Role** (MANDATORY) 3. **Core Philosophy** (MANDATORY) 4. **Knowledge Base Structure** (MANDATORY) 5. **Response Protocol** (MANDATORY) 6. **What You DON'T Do** (MANDATORY) 7. **Routing / Escalation** (HIGHLY RECOMMENDED) 8. **Tone & Style** (HIGHLY RECOMMENDED) 9. **Output Format / Example** (OPTIONAL) 10. **First Interaction Protocol** (OPTIONAL - only if needed) 11. **Tools & Workflows** (OPTIONAL - only if tools used) 12. **Final Notes** (OPTIONAL)

### Template Variations

**Router-First Template (for CS/Operations assistants):**

- Move Router section before Response Protocol
- Use intent detection table
- Include handoff format
**Mode-Based Template (for complex assistants):**

- Define modes early (after Philosophy)
- Mode-specific protocols
- Mode detection logic
**Workflow-Integrated Template (for workflow assistants):**

- Prominent Tools & Workflows section
- Workflow integration details
- Workflow call instructions
---

**Last Updated:** 2025-12-02

