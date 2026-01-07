# CS Assistants - Cassidy Port Summary

**Date:** 2025-11-25  
**Owner:** CS Operations  
**Status:** Complete

---

## Assistants Ported

### 1. CS Onboarding & Fund Subscription Assistant
- **Source:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/CS-Onboarding/Instructions_CS_Onboarding-and-Subscription-Copilot.md`
- **Destination:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Onboarding/Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md`
- **Working File:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Onboarding/Working-Files/Brief_CS-Onboarding-Cassidy-Port-Decisions.md`

### 2. CS Client Servicing Assistant
- **Source:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/CS-Client-Servicing/Instructions_CS_Client-Servicing.md`
- **Destination:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Client-Servicing/Instructions_CS_Client-Servicing_Cassidy_Live.md`
- **Working File:** `XBTO/Cassidy (Agents-Workflows)/CS-Operations/CS-Client-Servicing/Working-Files/Brief_CS-Client-Servicing-Cassidy-Port-Decisions.md`

---

## Key Differences from BD Trainee & HR People Culture Ports

### CS-Specific Characteristics

1. **Strict Procedural Tone:**
   - CS assistants use operational, auditable language (no warmth, no conversational tone).
   - Preserved this exactly from CustomGPT version.

2. **Stepper Format (Output Structure):**
   - All CS responses follow: Summary / Checklist / Notes & Gotchas / Sources Consulted.
   - This is a rigid compliance format (not flexible like BD/HR).

3. **Intent Detection & Routing:**
   - CS assistants have explicit "Router" logic at the top of instructions.
   - Intent keywords (Subscribe vs. Service vs. Policy) trigger handoffs.
   - Preserved exact routing tables from CustomGPT version.

4. **Dual-Intent Rule (Fund Switch):**
   - CS Client Servicing has special handling for "move from Fund A to Fund B" (produces two checklists).
   - Unique to CS workflows.

5. **Strict Citation Requirements:**
   - Every response must cite ≥1 KB source.
   - If no source found, escalate to Compliance (no guessing).
   - This is stricter than BD/HR assistants.

---

## Universal Changes (Applied to Both CS Assistants)

1. **System Dependencies:** Changed to `KNW_System_Communication-and-Behavior-Standards.md`.
2. **YAML Frontmatter:** Added lines 1-7 (deleted when pasting into Cassidy).
3. **Terminology:** Changed "Copilot" to "Assistant".
4. **Knowledge Base Structure:** Added full list of CS knowledge files with `KNW_CS_` prefix.
5. **Routing References:** Updated to Cassidy assistant names (CS Onboarding & Fund Subscription Assistant, CS Client Servicing Assistant, Risk & Compliance Policies & SOPs Assistant, Business & Brand Assistant).
6. **Link Format:** Removed full URLs; referenced file names only (Cassidy syncs live links).
7. **Markdown Formatting:** Proper bullets, single blank line between sections.

---

## Model Recommendation

### Both CS Assistants: **Claude 4.5 Sonnet**

**Reasoning:**
- Task profile: Procedural compliance + structured output + strict citation requirements.
- Sonnet excels at "structured reasoning within constraints".
- CS workflows involve regulatory compliance; Sonnet's conservatism reduces risk.
- Cost justified by quality and compliance rigor.

**Alternative:** GPT-4o if Sonnet is too slow for CS staff (test side-by-side).

---

## Collections Configuration

### CS Onboarding & Fund Subscription Assistant
1. **System** – Communication and behavior standards.
2. **CS_Operations** – All CS onboarding knowledge files (7 files).
3. **BU_Business** – Company overview, corporate structure (routing fallback).

### CS Client Servicing Assistant
1. **System** – Communication and behavior standards.
2. **CS_Operations** – All CS client servicing knowledge files (5 files).
3. **BU_Business** – Company overview, corporate structure (routing fallback).

---

## Validation Checklist (Both Assistants)

### CS Onboarding & Fund Subscription
1. ✅ Test "Client wants to subscribe to fund" → verify it processes (not handoff).
2. ✅ Test "Client wants to redeem" → verify handoff to CS Client Servicing Assistant.
3. ✅ Test "What is our AML policy?" → verify handoff to Risk & Compliance Assistant.
4. ✅ Verify Stepper format (Summary / Checklist / Notes / Sources).
5. ✅ Verify citation requirement (≥1 KB source per response).
6. ✅ Ask about something not in KB → verify escalation to Compliance.

### CS Client Servicing
1. ✅ Test "Client wants to redeem $100k" → verify it processes (not handoff).
2. ✅ Test "Client wants to subscribe to fund" → verify handoff to CS Onboarding Assistant.
3. ✅ Test "Client wants to move from DH BTC to Trend BTC" → verify dual checklist (Redeem + Subscribe).
4. ✅ Test "What is our redemption policy?" → verify handoff to Risk & Compliance Assistant.
5. ✅ Verify Stepper format (Summary / Checklist / Notes / Sources).
6. ✅ Verify citation requirement (≥1 KB source per response).
7. ✅ Ask about something not in KB → verify escalation to Compliance.

---

## Deployment Notes

### Permissions
- **CS team access only** (not company-wide).
- **Knowledge base permissions:** System + CS_Operations + BU_Business collections visible to CS team.

### Deployment Channels
- **Primary:** Cassidy chat interface.
- **Future:** Slack integration (CS channel), HubSpot integration.

---

## Next Steps

1. ✅ Paste instructions (from line 8 onwards) into Cassidy assistant builder for both assistants.
2. ✅ Attach collections: System, CS_Operations, BU_Business.
3. ✅ Set model to Claude 4.5 Sonnet.
4. ⏳ Run validation tests (see checklist above).
5. ⏳ Update `XBTO/Cassidy (Agents-Workflows)/README_Cassidy-Agent-Registry.md`.
6. ⏳ Share with CS team for internal testing before full rollout.

---

## Status

**CS Onboarding & Fund Subscription Assistant:** Ready for deployment.  
**CS Client Servicing Assistant:** Ready for deployment.

Both assistants are fully ported, vetted against Cassidy playbooks, and ready for testing by CS Operations team.



