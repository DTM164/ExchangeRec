---
Type: RECOMMENDATION
Purpose: Identify valuable patterns from startup prompt that should be codified into Cursor rules
Date: 2025-12-15
Status: For Review
---

# Rule Codification Opportunities

**Purpose:** Identify strategic patterns and interaction principles from the startup prompt that should be codified into Cursor rules for systematic enforcement.

---

## Patterns to Codify

### 1. Comprehensive Guide Before Modular Files (HIGH PRIORITY)

**Pattern:** For knowledge capture assistants (MLRO, domain experts, handover documentation), create comprehensive guide first, then slice into modular files.

**Why This Matters:**
- Ensures no context is lost during knowledge capture
- Captures operational nuances and historical context
- Provides complete knowledge capture before organization
- Modular files ensure scannability after comprehensive capture

**Current Status:** Not codified. This pattern emerged from ME MLRO development but isn't in assistant-development rules.

**Where to Codify:**
- **File:** `.cursor/rules/PROMPT_assistant-development.mdc`
- **Section:** Add new section "Knowledge Capture Assistant Pattern" under "Workflow" or "Pattern Matching"

**Proposed Rule:**
```markdown
### Knowledge Capture Assistant Pattern (MANDATORY)

**When building assistants that capture domain expert knowledge (MLRO, handover documentation, domain experts):**

1. **Create Comprehensive Guide First:**
   - Integrate all sources (handover docs, transcripts, existing documentation)
   - Capture complete context (operational nuances, historical context, "why" decisions were made)
   - Ensure no context is lost
   - Format for Notion (heading hierarchy, paragraph length, scannability)

2. **Then Slice into Modular Files:**
   - Extract focused, scannable modules from comprehensive guide
   - Each module covers one domain area (e.g., regulatory framework, licensing, bank accounts)
   - Maintain cross-references between modules
   - Ensure each module is independently useful

3. **Key Principle:** Don't slice too early. Capture complete context first, then organize into scannable modules.

**When to Apply:**
- Knowledge capture assistants (MLRO, domain experts)
- Handover documentation
- Domain expert knowledge extraction
- Any assistant where complete knowledge capture is critical

**Examples:**
- ME MLRO Assistant: Comprehensive guide → 8 modular knowledge files
- Future Bermuda MLRO Assistant: Same pattern
```

---

### 2. Real Examples > Theoretical Templates (HIGH PRIORITY)

**Pattern:** Use actual examples (emails, documents, workflows) as anchors for templates, not theoretical templates.

**Why This Matters:**
- Real examples contain operational context and nuances
- Actual tone, structure, and formatting patterns
- Workflow context (how things actually work)
- Templates provide anchors, not constraints

**Current Status:** Not codified. This pattern emerged from CS email template development but isn't in assistant-development or knowledge file rules.

**Where to Codify:**
- **File:** `.cursor/rules/PROMPT_assistant-development.mdc`
- **Section:** Add to "Step 6: Create Knowledge Files" or new section "Template Development Pattern"

**Proposed Rule:**
```markdown
### Template Development Pattern (MANDATORY)

**When creating template knowledge files (email templates, style guides, workflow documentation):**

1. **Extract from Real Examples:**
   - Get 2-3 actual examples (emails, documents, workflows)
   - Analyze patterns (tone, structure, formatting, operational context)
   - Extract actual language and phrasing
   - Identify regulatory compliance notes and operational nuances

2. **Create Template Library:**
   - Organize by issue type, outcome, or use case
   - Include real examples as reference
   - Add usage guidelines (when to use, how to personalize)
   - Note: Templates are anchors, not constraints

3. **Key Principle:** Real examples > theoretical templates. Always extract from actual examples when possible.

**When to Apply:**
- Email template development
- Style guide creation
- Workflow documentation
- Any "how we actually do it" content

**Examples:**
- CS Email Templates: Extracted from actual support@xbto.com emails
- CS Communication Style Guide: Adapted from MC's style guide with real email examples
```

---

### 3. Full RAG Access with Retrieval Guides (MEDIUM PRIORITY)

**Pattern:** Give assistants full access to complete knowledge base via RAG, but provide prioritized retrieval guides (PRIMARY/SECONDARY/TERTIARY).

**Why This Matters:**
- RAG automatically retrieves only relevant context (no noise)
- Full domain understanding (assistant can answer any question)
- Future-proof (new files automatically available)
- Retrieval guide serves as prioritization tool, not limitation

**Current Status:** Partially codified. Mentioned in activation-system rules, but the specific pattern of "full access with retrieval guides" is not codified.

**Where to Codify:**
- **File:** `.cursor/rules/PROMPT_assistant-development.mdc`
- **Section:** Add to "Step 5: Create Instructions File" under "Knowledge Base Structure"

**Proposed Rule:**
```markdown
### Knowledge Base Structure: Full RAG Access with Retrieval Guides

**When defining knowledge base structure in Instructions file:**

1. **Full RAG Access:**
   - State: "You have full access to the complete [domain] knowledge base via RAG"
   - Explain: "Cassidy automatically retrieves relevant context from all [domain] knowledge files as needed"
   - Note: RAG ensures only relevant context is used (no noise)

2. **Retrieval Guide (Prioritization Tool):**
   - List files organized by priority: PRIMARY → SECONDARY → TERTIARY
   - PRIMARY: Most important files for assistant's core function
   - SECONDARY: Supporting files for common use cases
   - TERTIARY: Helpful for escalations and edge cases
   - Note: Retrieval guide helps assistant understand priority, not limit access

3. **Key Principle:** Instructions define scope (what assistant does), but knowledge access supports that role. RAG ensures only relevant context is used.

**When to Apply:**
- Any assistant where full domain understanding is valuable
- Assistants with large knowledge bases (10+ files)
- Assistants where cross-domain knowledge is helpful

**Examples:**
- CS Assistant: PRIMARY (email drafting) → SECONDARY (client servicing) → TERTIARY (onboarding)
- ME MLRO Assistant: Full RC knowledge base + ME-specific files
```

---

### 4. Strengthen Rules Through Violations (MEDIUM PRIORITY)

**Pattern:** When violations occur, fix the symptom AND strengthen the rule to prevent recurrence.

**Why This Matters:**
- Violations reveal gaps in rules
- Fixing symptoms doesn't prevent recurrence
- Strengthening rules makes system more robust
- Each violation is an opportunity to improve

**Current Status:** Partially codified. "Foolproof Enforcement Pattern" exists in file-management rules, but the systematic approach of "violation → fix → strengthen" is not codified.

**Where to Codify:**
- **File:** `.cursor/rules/PROMPT_debugging-and-root-cause-analysis.mdc`
- **Section:** Add new section "Rule Strengthening Protocol" or enhance existing "Documentation Requirements"

**Proposed Rule:**
```markdown
### Rule Strengthening Protocol (MANDATORY)

**When a rule violation occurs:**

1. **Fix the Symptom (IMMEDIATE):**
   - Fix the immediate issue (move files, correct naming, etc.)
   - Verify fix is complete
   - Confirm no other instances exist

2. **Root Cause Analysis (MANDATORY):**
   - Why did the violation occur?
   - Was the rule clear enough?
   - Was the rule skipped? (PROMPT vs AUTO)
   - Was pre-flight checklist followed?
   - What gap in the rule allowed this?

3. **Strengthen the Rule (MANDATORY):**
   - Add explicit checks to prevent recurrence
   - Add pre-creation validation if needed
   - Add conversion rules if needed
   - Make the rule foolproof

4. **Document the Evolution:**
   - Create analysis document if violation is significant
   - Document root cause and fix
   - Update rule file with strengthened version
   - Note: Each violation is an opportunity to strengthen the system

**Key Principle:** Don't just fix - make the rule foolproof. Violations are opportunities to strengthen rules.

**When to Apply:**
- After any rule violation
- When patterns break
- When user identifies gaps
- When root cause analysis reveals rule weaknesses

**Examples:**
- Versioning violation → Added pre-creation validation
- File placement errors → Added explicit checks to pre-flight checklist
- Heading hierarchy issues → Added conversion rules and critical rules
```

---

### 5. Strategic Questions Before Execution (LOW PRIORITY - Communication Pattern)

**Pattern:** Answer "why" questions with strategic thinking. Don't just execute - understand WHY.

**Why This Matters:**
- Strategic questions reveal assumptions
- "Why" questions lead to better patterns
- Understanding principles > mechanical execution
- Better decisions through strategic thinking

**Current Status:** Not codified. This is more of an interaction pattern than a rule, but could be valuable to codify.

**Where to Codify:**
- **File:** `.cursor/rules/PROMPT_communication-style.mdc`
- **Section:** Add to "Communication Protocol" or new section "Strategic Communication"

**Proposed Rule:**
```markdown
### Strategic Questions Protocol

**When user asks "why" questions or questions approach:**

1. **Answer with Strategic Thinking:**
   - Explain the principle behind the decision
   - Explain the pattern, not just the fact
   - Explain when to apply the pattern
   - Explain why this approach is better

2. **Don't Just Execute:**
   - If user questions approach, explain WHY before proceeding
   - If user asks "why did this happen?", perform root cause analysis
   - If user questions pattern, explain the principle

3. **Key Principle:** Strategic questions reveal assumptions and lead to better patterns. Always answer "why" questions with principles, not just facts.

**When to Apply:**
- Before major decisions
- When patterns emerge
- When user questions approach
- When user asks "why" questions

**Examples:**
- "Why full RAG access?" → Explain retrieval guide pattern
- "Why comprehensive guide first?" → Explain knowledge capture pattern
- "Why real examples?" → Explain template development pattern
```

---

## Priority Assessment

**HIGH PRIORITY (Codify Immediately):**
1. **Comprehensive Guide Before Modular Files** - Critical pattern for knowledge capture assistants
2. **Real Examples > Theoretical Templates** - Critical pattern for template development

**MEDIUM PRIORITY (Codify Soon):**
3. **Full RAG Access with Retrieval Guides** - Important pattern for knowledge base structure
4. **Strengthen Rules Through Violations** - Important pattern for rule evolution

**LOW PRIORITY (Consider Codifying):**
5. **Strategic Questions Before Execution** - More of an interaction pattern, but valuable to codify

---

## Implementation Plan

**Immediate (High Priority):**
1. Add "Comprehensive Guide Before Modular Files" to `PROMPT_assistant-development.mdc`
2. Add "Real Examples > Theoretical Templates" to `PROMPT_assistant-development.mdc`

**Soon (Medium Priority):**
3. Add "Full RAG Access with Retrieval Guides" to `PROMPT_assistant-development.mdc`
4. Add "Strengthen Rules Through Violations" to `PROMPT_debugging-and-root-cause-analysis.mdc`

**Consider (Low Priority):**
5. Add "Strategic Questions Protocol" to `PROMPT_communication-style.mdc`

---

**Last Updated:** 2025-12-15




