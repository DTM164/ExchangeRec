# CS Onboarding & Fund Subscription Assistant - Cassidy Port Decisions

**Date:** 2025-11-25  
**Owner:** CS Operations  
**Status:** Complete

---

## Source

- **CustomGPT/Gemini Instructions:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/CS-Onboarding/Instructions_CS_Onboarding-and-Subscription-Copilot.md`
- **Cassidy Instructions:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Onboarding/Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md`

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
- **Before:** "CS Onboarding & Fund Subscription Copilot"
- **After:** "CS Onboarding & Fund Subscription Assistant"
- **Reason:** Cassidy uses "Assistant" terminology; playbook updated accordingly.

### 4. Knowledge Base Structure
- **Added:** Full list of 7 CS knowledge files with `KNW_CS_` prefix.
- **Added:** Explicit guidance on when to route to other assistants (CS Client Servicing, Risk & Compliance, Business & Brand).
- **Reason:** Cassidy can access all collections; clearer routing improves performance.

### 5. Routing References
- **Before:** Generic "CS Client Servicing Copilot", "CS Policy & CRM Advisor".
- **After:** "CS Client Servicing Assistant", "Risk & Compliance Policies & SOPs Assistant".
- **Reason:** Platform-agnostic routing aligned with Cassidy assistant names.

### 6. Link Format in Output Example
- **Before:** Full Notion URLs in output example (e.g., `https://www.notion.so/xbto/Hub_Section2_OnboardingEligibility_Full.md#eligibility-criteria`).
- **After:** File name references only (e.g., "Onboarding-Eligibility").
- **Reason:** Links in knowledge files will be live in Notion/Cassidy sync; assistant references them dynamically.

### 7. Core Stepper Format
- **No major changes:** Preserved the strict "Summary / Checklist / Notes & Gotchas / Sources Consulted" format.
- **Refinement:** Clarified that citations should reference KB file names directly.

### 8. Routing Logic
- **No major changes:** Preserved the strict "Subscribe vs. Service vs. Policy" intent detection and handoff rules.

### 9. Tone Enforcement
- **No major changes:** Kept operational, concise, procedural tone (no conversational language).

### 10. Markdown Formatting
- **Improved:** Consistent use of proper markdown bullets and tables.
- **Improved:** Single blank line between major `##` sections.
- **Reason:** Follows Cassidy formatting guidelines from `Playbook_Instructions.md`.

---

## Knowledge Base Configuration (Cassidy)

### Collections to Attach
1. **System** – Contains `KNW_System_Communication-and-Behavior-Standards.md`.
2. **CS_Operations** – Contains all 7 CS onboarding knowledge files listed above.
3. **BU_Business** – For company overview, products, corporate structure (routing fallback).

### Smart Search
- **Enabled:** Yes (default).
- **Reason:** Assistant should search knowledge base automatically for operational SOPs.

### Timeframe Limit
- **Not applicable** – CS SOPs are evergreen content.

---

## Model Selection

### Recommended Model: **Claude 4.5 Sonnet**

**Reasoning:**
- Task profile: Procedural compliance + structured output (stepper format) + strict citation requirements.
- Needs to reason about intent detection, routing logic, and SOP adherence.
- Sonnet excels at "structured reasoning within constraints" (vs. GPT-4o which is faster but less disciplined).
- CS workflows involve regulatory compliance; Sonnet's conservatism reduces risk of invented details.
- Cost justified by quality and compliance rigor.

**Alternative:** GPT-4o if Sonnet is too slow for CS staff workflows.

**Testing Plan:** Build with Claude 4.5 Sonnet; run 10-15 real CS onboarding requests; assess response quality. If too slow or unnecessary, test GPT-4o side-by-side.

---

## Tools & Workflows

### Current State
- **No tools required** – Pure knowledge retrieval and routing assistant.
- **No workflows required** – All tasks are conversational (no automation triggers).

### Future Considerations
- **HubSpot integration:** Could pull client records to auto-populate context (e.g., "Show me the onboarding status for [client name]").
- **DocuSign integration:** Could trigger document sends directly from assistant (low priority).

---

## Validation Checklist

### Pre-Launch Tests
1. **Intent detection:** Test "Client wants to subscribe to fund" → verify it processes (not handoff).
2. **Handoff logic:** Test "Client wants to redeem" → verify it hands off to CS Client Servicing Assistant.
3. **Policy routing:** Test "What is our AML policy?" → verify it routes to Risk & Compliance Assistant.
4. **Stepper format:** Verify responses follow Summary / Checklist / Notes / Sources structure.
5. **Citation requirement:** Verify every response includes ≥1 KB source citation.
6. **Gap handling:** Ask about something not in knowledge base → verify it escalates to Compliance.

### Character/Token Count
- **Cassidy limit:** ≤24K tokens.
- **Current file:** ~900 words ≈ 1,200 tokens (well under limit).

---

## Deployment Notes

### Deployment Channels
- **Primary:** Cassidy chat interface.
- **Future:** Slack integration (CS channel), HubSpot integration.

### Permissions
- **CS team access only** – Not company-wide.
- **Knowledge base permissions:** System + CS_Operations + BU_Business collections visible to CS team.

### Registry Entry
- **Name:** CS Onboarding & Fund Subscription Assistant.
- **Owner:** CS Operations.
- **Collections:** System, CS_Operations, BU_Business.
- **Model:** Claude 4.5 Sonnet.
- **Status:** Live.

---

## Next Steps

1. Paste instructions (from line 8 onwards) into Cassidy assistant builder.
2. Attach collections: System, CS_Operations, BU_Business.
3. Set model to Claude 4.5 Sonnet.
4. Run validation tests (see checklist above).
5. Update `XBTO/Cassidy (Agents-Workflows)/README_Cassidy-Agent-Registry.md`.
6. Share with CS team for internal testing before full rollout.



