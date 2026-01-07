# HR People & Culture Assistant - Cassidy Port Decisions

**Date:** 2025-11-25  
**Owner:** Chloe (HR)  
**Status:** Complete

---

## Source

- **CustomGPT/Gemini Instructions:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot_Live.md`
- **Cassidy Instructions:** `XBTO/Cassidy (Agents-Workflows)/HR-People-Culture/Instructions_HR_People-Culture_Cassidy_Live.md`

---

## Key Changes from CustomGPT to Cassidy

### 1. System Dependencies
- **Before:** `Inherits all tone, behavior, and formatting rules from System-Standards.md`
- **After:** `Inherit KNW_System_Communication-and-Behavior-Standards.md`
- **Reason:** Cassidy uses the user-facing system standards file stored in the System collection.

### 2. YAML Frontmatter
- **Added:** Lines 1-7 with file metadata (File-Type, Assistant, Owner, Last-Updated, Status).
- **Reason:** Required for file management; deleted when pasting into Cassidy UI.

### 3. Terminology Update
- **Before:** "People & Culture Copilot"
- **After:** "People & Culture Assistant"
- **Reason:** Cassidy uses "Assistant" terminology; playbook updated accordingly.

### 4. Knowledge Base Structure
- **Added:** Full list of 11 knowledge files with `KNW_HR_` prefix.
- **Added:** Reference to `KNW_HR_Master-Retrieval-People-Culture` for routing logic.
- **Added:** Explicit guidance on when to route to other assistants (Brand, CS, BD, Risk & Compliance).
- **Reason:** Cassidy can access all collections; clearer routing improves performance.

### 5. Routing to Other Assistants
- **Before:** Hardcoded Gemini URLs (e.g., `https://gemini.google.com/gems/edit/c350e13d08f8`).
- **After:** Generic references to "Business & Brand Assistant", "Risk & Compliance Assistant", etc.
- **Reason:** Platform-agnostic routing; users will access assistants through Cassidy's native interface.

### 6. Link Embedding
- **Before:** Included Notion URLs in examples (e.g., `https://www.notion.so/xbto/...`).
- **After:** Removed specific URLs; kept link text descriptive (e.g., "Team Directory").
- **Reason:** Links in knowledge files will be live in Notion/Cassidy sync; assistant references them dynamically.

### 7. Welcome Template
- **No major changes:** Preserved the strong "80% upfront" philosophy and Day 1 checklist.
- **Refinement:** Clarified that "Resources" section should reference knowledge files dynamically.

### 8. Response Protocol
- **No major changes:** Kept the jurisdiction-specific handling logic (global rule first, then ask location).
- **Refinement:** Bolded key anchors for scannability.

### 9. Tone & Style
- **No changes:** Preserved existing tone guidance (warm, clear, professional, proactive).

### 10. Markdown Formatting
- **Improved:** Consistent use of proper markdown bullets (`-` for lists).
- **Improved:** Single blank line between major `##` sections.
- **Improved:** Removed excessive blank lines within sections.
- **Reason:** Follows Cassidy formatting guidelines from `Playbook_Instructions.md`.

---

## Knowledge Base Configuration (Cassidy)

### Collections to Attach
1. **System** – Contains `KNW_System_Communication-and-Behavior-Standards.md`.
2. **HR_People** – Contains all 11 HR knowledge files listed above.
3. **BU_Business** – For company overview, products, messaging (routing fallback).

### Smart Search
- **Enabled:** Yes (default).
- **Reason:** Assistant should search knowledge base automatically for employee questions.

### Timeframe Limit
- **Not applicable** – HR policies and onboarding materials are evergreen content.

---

## Model Selection

### Recommended Model: **GPT-4o**

**Reasoning:**
- Task profile: Fast Q&A, policy lookup, onboarding navigation (not creative writing).
- Knowledge retrieval > reasoning or creativity.
- Speed and cost-effectiveness prioritized over advanced reasoning.
- HR policies are factual; no compliance risk from model choice.

**Alternative:** Claude 4.5 Sonnet if testing reveals GPT-4o lacks tone warmth or context handling.

**Testing Plan:** Build with GPT-4o; run 10-15 real employee questions; assess response quality. If insufficient, test Claude 4.5 Sonnet side-by-side.

---

## Tools & Workflows

### Current State
- **No tools required** – Pure knowledge retrieval and routing assistant.
- **No workflows required** – All tasks are conversational (no automation triggers).

### Future Considerations
- **HubSpot integration:** Not applicable (HR doesn't use HubSpot for employee data).
- **Freshservice integration:** Could pull IT ticket status if Cassidy supports it (low priority).

---

## Validation Checklist

### Pre-Launch Tests
1. **New employee onboarding flow:** Test "I'm new" prompt → verify Day 1 checklist appears.
2. **Jurisdiction-specific questions:** Test PTO rollover, handbook, benefits → verify it asks for location.
3. **Link embedding:** Verify responses include 1-3 direct links to knowledge files.
4. **Routing logic:** Test compliance question → verify it routes to Risk & Compliance Assistant.
5. **Gap handling:** Ask about something not in knowledge base → verify it routes to HR@xbto.com.

### Character/Token Count
- **Cassidy limit:** ≤24K tokens.
- **Current file:** ~1,100 words ≈ 1,500 tokens (well under limit).

---

## Deployment Notes

### Deployment Channels
- **Primary:** Cassidy chat interface.
- **Future:** Slack integration (HR channel), website embed (employee portal).

### Permissions
- **Company-wide access** – All employees can use this assistant.
- **Knowledge base permissions:** System + HR_People collections visible to all employees.

### Registry Entry
- **Name:** HR People & Culture Assistant.
- **Owner:** Chloe (HR).
- **Collections:** System, HR_People, BU_Business.
- **Model:** GPT-4o.
- **Status:** Live.

---

## Next Steps

1. Paste instructions (from line 8 onwards) into Cassidy assistant builder.
2. Attach collections: System, HR_People, BU_Business.
3. Set model to GPT-4o.
4. Run validation tests (see checklist above).
5. Update `XBTO/Cassidy (Agents-Workflows)/README_Cassidy-Agent-Registry.md`.
6. Share with HR team for internal testing before company-wide rollout.

