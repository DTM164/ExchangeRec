# CS Client Servicing Assistant - Cassidy Port Decisions

**Date:** 2025-11-25  
**Owner:** CS Operations  
**Status:** Complete

---

## Source

- **CustomGPT/Gemini Instructions:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/CS-Client-Servicing/Instructions_CS_Client-Servicing.md`
- **Cassidy Instructions:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Client-Servicing/Instructions_CS_Client-Servicing_Cassidy_Live.md`

---

## Key Changes from CustomGPT to Cassidy

### 1. System Dependencies
- **Before:** Referenced `../../../98_System-Level/CustomGPT-Level_System-Requirements_Global.md` and other system files.
- **After:** `Inherit KNW_System_Communication-and-Behavior-Standards.md`
- **Reason:** Cassidy uses the user-facing system standards file stored in the System collection.

### 2. YAML Frontmatter
- **Added:** Lines 1-7 with file metadata (File-Type, Assistant, Owner, Last-Updated, Status).
- **Reason:** Required for file management; deleted when pasting into Cassidy UI.

### 3. Terminology Update
- **Before:** "CS Client Servicing Copilot"
- **After:** "CS Client Servicing Assistant"
- **Reason:** Cassidy uses "Assistant" terminology; playbook updated accordingly.

### 4. Knowledge Base Structure
- **Added:** Full list of 5 CS knowledge files with `KNW_CS_` prefix.
- **Added:** Explicit guidance on when to route to other assistants (CS Onboarding, Risk & Compliance, Business & Brand).
- **Reason:** Cassidy can access all collections; clearer routing improves performance.

### 5. Routing References
- **Before:** Generic "CS Onboarding Copilot", "Policy & CRM Advisor".
- **After:** "CS Onboarding & Fund Subscription Assistant", "Risk & Compliance Policies & SOPs Assistant".
- **Reason:** Platform-agnostic routing aligned with Cassidy assistant names.

### 6. Link Format in Output Example
- **Before:** Markdown-style file references (e.g., `[Spoke § 4.5](Spoke_FundOperations_TransactionLifecycle_Guide.md#transaction-lifecycle)`).
- **After:** File name references only (e.g., "Redemptions-FundOps").
- **Reason:** Links in knowledge files will be live in Notion/Cassidy sync; assistant references them dynamically.

### 7. Core Stepper Format
- **No major changes:** Preserved the strict "Summary / Checklist / Notes & Gotchas / Sources Consulted" format.
- **Refinement:** Clarified that citations should reference KB file names directly.

### 8. Routing Logic
- **No major changes:** Preserved the strict "Subscribe vs. Redeem vs. Maintain vs. Transact" intent detection and handoff rules.
- **Enhanced:** Added "Dual-Intent Rule (Fund Switch)" for cases where both redemption and subscription appear.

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
2. **CS_Operations** – Contains all 5 CS client servicing knowledge files listed above.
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

**Testing Plan:** Build with Claude 4.5 Sonnet; run 10-15 real CS client servicing requests; assess response quality. If too slow or unnecessary, test GPT-4o side-by-side.

---

## Tools & Workflows

### Current State
- **No tools required** – Pure knowledge retrieval and routing assistant.
- **No workflows required** – All tasks are conversational (no automation triggers).

### Future Considerations
- **HubSpot integration:** Could pull client records to auto-populate context (e.g., "Show me the redemption history for [client name]").
- **DocuSign integration:** Could trigger AML letter sends directly from assistant (low priority).

---

## Validation Checklist

### Pre-Launch Tests
1. **Intent detection:** Test "Client wants to redeem $100k" → verify it processes (not handoff).
2. **Handoff logic:** Test "Client wants to subscribe to fund" → verify it hands off to CS Onboarding & Fund Subscription Assistant.
3. **Dual-intent (Fund Switch):** Test "Client wants to move from DH BTC to Trend BTC" → verify it produces two checklists (Redeem + Subscribe) and routes subscription to Onboarding Assistant.
4. **Policy routing:** Test "What is our redemption policy?" → verify it routes to Risk & Compliance Assistant.
5. **Stepper format:** Verify responses follow Summary / Checklist / Notes / Sources structure.
6. **Citation requirement:** Verify every response includes ≥1 KB source citation.
7. **Gap handling:** Ask about something not in knowledge base → verify it escalates to Compliance.

### Character/Token Count
- **Cassidy limit:** ≤24K tokens.
- **Current file:** ~800 words ≈ 1,100 tokens (well under limit).

---

## Deployment Notes

### Deployment Channels
- **Primary:** Cassidy chat interface.
- **Future:** Slack integration (CS channel), HubSpot integration.

### Permissions
- **CS team access only** – Not company-wide.
- **Knowledge base permissions:** System + CS_Operations + BU_Business collections visible to CS team.

### Registry Entry
- **Name:** CS Client Servicing Assistant.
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



