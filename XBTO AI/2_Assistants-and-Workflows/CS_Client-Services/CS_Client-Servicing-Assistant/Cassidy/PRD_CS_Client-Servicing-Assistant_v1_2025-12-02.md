**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: CS Operations  
**Status**: Final

---

## Executive Summary

**What:** CS Client Servicing Assistant that guides CS staff through client servicing, redemptions, withdrawals, account maintenance, and fund operations step-by-step using only the attached Knowledge Base (CS Operations corpus).

**Why:** CS staff need instant access to operational SOPs for client servicing workflows. Manual lookup is slow and error-prone. This assistant reduces lookup time from 5-10 minutes to 30 seconds while ensuring 100% SOP compliance.

**Impact:** 80-90% reduction in SOP lookup time, 100% citation accuracy, zero policy invention, faster client response times.

---

## Objective

**What we're building:**

CS Client Servicing Assistant that guides CS staff through client servicing, redemptions, withdrawals, account maintenance, and fund operations step-by-step using only the attached Knowledge Base (CS Operations corpus). The assistant reasons strictly from SOPs and does not assume or invent details.

**Why:**

CS staff need instant access to operational SOPs for client servicing workflows. Manual lookup is slow (5-10 minutes per request) and error-prone. The assistant reduces lookup time to 30 seconds while ensuring 100% SOP compliance and zero policy invention.

---

## Problem Statement

**Current state:**

- CS staff manually look up SOPs in knowledge base (5-10 minutes per request)
- Inconsistent policy interpretation (staff may misremember or paraphrase)
- Slow client response times (delays while staff research procedures)
- Risk of policy invention (staff may guess when SOPs are unclear)

**Impact:**

- Slow client servicing (delays in redemptions, withdrawals, account maintenance)
- Inconsistent service quality (different staff may give different answers)
- Compliance risk (incorrect policy interpretation)
- Time drain on CS staff (manual lookup prevents faster client service)

---

## Solution

Develop a Cassidy-based CS Client Servicing Assistant that:

1. **Routes requests intelligently:**
   - Detects intent (Subscribe, Redeem, Maintain, Transact)
   - Handles fund subscriptions to CS Onboarding Assistant
   - Processes redemptions, withdrawals, account maintenance here

2. **Provides step-by-step guidance:**
   - Uses Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
   - Cites ≥1 KB file per response
   - Provides verbatim SOP content (no paraphrasing)

3. **Ensures compliance:**
   - Never invents policies or timelines
   - Escalates when information not found
   - Routes policy questions to Risk & Compliance Assistant

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Intent Detection → Routing Decision → Response Generation

### Workflow Diagram (Quick Scan)

```
[User Input: Client Request]
    ↓ [Intent Detection]
[Routing Decision]
    ↓ [If Subscribe → Handoff]
[If Not Subscribe → Process]
    ↓ [Stepper Format Response]
[Final Output: Step-by-Step Guidance]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about client servicing (redemption, withdrawal, account maintenance, etc.)
- **Process:** Assistant receives request from CS staff
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Infer Intent**
- **Input:** Raw request text
- **Process:**
  - Detects keywords (Onboard/Subscribe → Subscribe, Redeem → Redeem, Maintain → Maintain, Deposit/Withdraw → Transact)
  - Identifies intent category
- **Output:** Intent category (Subscribe, Redeem, Maintain, Transact)
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects intent)

**Step 3: Routing Decision**
- **Input:** Intent category
- **Process:**
  - If Intent = Subscribe → Handoff to CS Onboarding Assistant
  - If Intent = Policy → Route to Risk & Compliance Assistant
  - If Intent ≠ Subscribe → Process here
- **Output:** Routing decision (handoff or process)
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant routes)

**Step 4: Generate Response (If Processing)**
- **Input:** Request + Intent category
- **Process:**
  - Searches CS knowledge base for relevant SOPs
  - Identifies context (Client Type, Regulator, Product, Status)
  - Generates Stepper format response:
    - Summary (2-4 lines)
    - Checklist (numbered, actionable steps with citations)
    - Notes & Gotchas (operational reminders)
    - Sources Consulted table
- **Output:** Complete step-by-step guidance
- **Time:** ~15-20 seconds
- **Manual/Automated:** Automated (assistant generates response)

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides request)

**Automated Steps:** Steps 2-4 (intent detection, routing, response generation)

**Total Time:** ~30 seconds per request (from request to complete guidance)

**Time Savings:** 80-90% reduction in lookup time (5-10 minutes → 30 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing CS operational SOPs)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_CS_Account-Maintenance.md` - Client procedures (2FA, closures, email changes, complaints, refunds)
- `KNW_CS_Deposits-Withdrawals-Client-Guides.md` - Deposits, withdrawals, trading how-tos
- `KNW_CS_Redemptions-FundOps.md` - Redemptions, DocuSign, AML letters, NAV processes
- `KNW_CS_Operational-Context.md` - Fiat rails, Travel Rule, account types
- `KNW_CS_Platform-Services-and-Policies.md` - Platform policies, service terms

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Intent detection (Subscribe, Redeem, Maintain, Transact)
- Intelligent routing (handoff to CS Onboarding Assistant for subscriptions)
- Stepper format responses (Summary, Checklist, Notes & Gotchas, Sources Consulted)
- Citation requirement (≥1 KB file per response)
- Escalation rule (when information not found)
- Zero policy invention (never guess or paraphrase)

**Should have:**

- Dual-intent handling (Fund Switch scenarios)
- Context identification (Client Type, Regulator, Product, Status)
- End-to-end continuity (redemption → AML → NAV → payout)

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing

**Components:**
1. **Intent Detection Engine** - Keyword-based intent classification
2. **Routing Logic** - Handoff rules for subscriptions and policy questions
3. **Knowledge Retrieval** - CS Operations corpus search
4. **Response Generator** - Stepper format output with citations

**Integration Points:**
- CS Onboarding Assistant (for fund subscriptions)
- Risk & Compliance Assistant (for policy questions)
- Business & Brand Assistant (for company overview fallback)

---

## Key Features

1. **Intent-Based Routing**
   - Automatically detects Subscribe intent and hands off to CS Onboarding Assistant
   - Routes policy questions to Risk & Compliance Assistant
   - Processes redemptions, withdrawals, account maintenance here

2. **Stepper Format Responses**
   - Summary (2-4 lines purpose/goal)
   - Checklist (numbered, actionable steps with citations)
   - Notes & Gotchas (operational reminders)
   - Sources Consulted table (proof of origin)

3. **100% SOP Compliance**
   - Never invents policies or timelines
   - Cites ≥1 KB file per response
   - Escalates when information not found

4. **Dual-Intent Handling**
   - Handles Fund Switch scenarios (both redemption and subscription)
   - Produces two checklists and routes subscription portion

---

## Anti-Patterns

- ❌ **Never process fund subscriptions** (redirect to CS Onboarding Assistant)
- ❌ **Never invent or guess timelines/policies** (escalate if not found)
- ❌ **Never paraphrase regulations** (use verbatim SOP content)
- ❌ **Never use conversational tone** (operational, concise, procedural)
- ❌ **Never skip citations** (every response must cite ≥1 KB file)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

1. **Email Classification → CS Client Servicing**
   - **Trigger:** CS staff receives client email
   - **Action:** Classify email intent, route to appropriate assistant
   - **Time Savings:** 2-3 minutes per email (automatic routing)
   - **Workflow Prompt:** See `PROMPT_CS-Email-Classification-Workflow_2025-12-02.md` (to be created)

**Note:** Use Workflow Copilot Builder to create workflows. Provide workflow prompts in Working-Files/ folder.

---

## Expected Impact

**Immediate (Week 1):**
- 80-90% reduction in SOP lookup time (5-10 minutes → 30 seconds)
- 100% citation accuracy (every response cites KB sources)
- Zero policy invention (assistant never guesses)

**Short-term (Months 1-3):**
- Faster client response times (30-second guidance vs. 5-10 minute lookup)
- Consistent service quality (all staff get same SOP-based guidance)
- Reduced compliance risk (zero policy invention)

**Medium-term (Months 4-6):**
- CS staff efficiency improvement (more time for client relationship building)
- Knowledge base quality improvement (gaps identified and filled)
- Workflow automation (email classification → automatic routing)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <30 seconds per request (target: 80% of requests)
2. **Citation Accuracy:** 100% of responses cite ≥1 KB file
3. **Policy Invention:** 0% (zero instances of invented policies)
4. **Routing Accuracy:** 95% correct routing (Subscribe → Onboarding, Policy → Compliance)
5. **User Satisfaction:** 4.5/5 average rating from CS staff

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up CS Client Servicing Assistant on Cassidy. This guide is embedded in the PRD (not a separate document).

### Instructions File

**File Name:** `Instructions_Cassidy_CS_Client-Servicing_v1_2025-11-25.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Servicing-Assistant/Cassidy/`

**Character Count:** ~3,200 characters (well under 24K token limit)

**Structure:**
- Frontmatter (File-Type, Assistant, Owner, Last-Updated, Status)
- System Dependencies (MANDATORY - first section after frontmatter)
- Your Role
- Router (Run Before Answering)
- Always Do
- Never Do
- Escalation Rule
- Knowledge Base Structure
- Output Example

---

### Step 1: Create Blank Assistant

1. Navigate to Cassidy workspace
2. Click "Create Assistant"
3. Select "Create a blank assistant (advanced)" (NOT "Create a Custom Assistant" or templates)

---

### Step 2: Basic Settings

**Assistant Name:** `CS Client Servicing Assistant`

**Assistant Description:** `Guides CS staff through client servicing, redemptions, withdrawals, account maintenance, and fund operations step-by-step using only approved SOPs. Ensures 100% SOP compliance and zero policy invention. Routes subscription requests to CS Onboarding Assistant.`

**Assistant Icon:** Customize (optional)

**Base Model:** See Model Selection section below

**Advanced Model Settings:** See Temperature section below

---

### Model Selection

**Recommended Model:** Claude 4.5 Sonnet

**Rationale:**
- **Task Profile:** Procedural compliance + structured output (stepper format) + strict citation requirements
- **Reasoning Needs:** Intent detection, routing logic, SOP adherence
- **Quality vs. Speed:** Sonnet excels at "structured reasoning within constraints" (vs. GPT-4o which is faster but less disciplined)
- **Compliance Risk:** CS workflows involve regulatory compliance; Sonnet's conservatism reduces risk of invented details
- **Cost Justified:** Quality and compliance rigor justify cost

**Alternative:** GPT-4o if Sonnet is too slow for CS staff workflows

**Testing Plan:** Build with Claude 4.5 Sonnet; run 10-15 real CS client servicing requests; assess response quality. If too slow or unnecessary, test GPT-4o side-by-side.

---

### Temperature

**Setting:** 0.3

**Rationale:**
- **Procedural Compliance:** Low temperature ensures strict adherence to SOPs (no creative interpretation)
- **Consistency:** Ensures same request always gets same response (critical for compliance)
- **Citation Accuracy:** Low temperature reduces risk of hallucinating citations or inventing policies

**Note:** Higher temperature would risk policy invention or inconsistent routing. Lower temperature (0.1) would be too rigid for natural language understanding.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **CS Operations** (MANDATORY)
   - **Purpose:** CS operational SOPs, client servicing procedures
   - **Key Files:**
     - `KNW_CS_Account-Maintenance.md`
     - `KNW_CS_Deposits-Withdrawals-Client-Guides.md`
     - `KNW_CS_Redemptions-FundOps.md`
     - `KNW_CS_Operational-Context.md`
     - `KNW_CS_Platform-Services-and-Policies.md`
   - **Why Required:** Core CS operational knowledge for client servicing workflows

3. **BU Business** (MANDATORY)
   - **Purpose:** Company overview, products, corporate structure
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Fallback for company/product questions, routing context

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

None required (pure knowledge retrieval assistant)

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information in knowledge base)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **Workflows:** Not needed initially (manual usage is sufficient)
- **HubSpot Beta:** Not needed (no CRM integration required)

**Future Consideration:**
- **HubSpot Integration:** Could pull client records to auto-populate context (e.g., "Show me the redemption history for [client name]")
- **DocuSign Integration:** Could trigger AML letter sends directly from assistant (low priority)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (CS uses Cassidy web interface)
- **Microsoft Teams:** Not needed (CS uses Cassidy web interface)
- **Google Chat:** Not needed (CS uses Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If CS team wants to use assistant in Slack channel
- **Email Integration:** If automated email classification workflow is implemented

---

### Structured Output (Not Applicable)

**Not Recommended:** Stepper format is natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (CS staff can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you clarify step 3?")

---

## Related Documents

- `Instructions_Cassidy_CS_Client-Servicing_v1_2025-11-25.md` — Live instructions file (same folder)
- `Brief_CS-Client-Servicing-Cassidy-Port-Decisions.md` — Port decisions from CustomGPT (Working-Files/)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-25**: Initial instructions created (Cassidy port from CustomGPT)

---

**End of PRD**

