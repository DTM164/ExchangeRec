**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: Risk & Compliance  
**Status**: Final

---

## Executive Summary

**What:** Risk & Compliance Policies & SOPs Assistant that guides employees through risk and compliance policies, regulatory requirements, AML/CFT procedures, sanctions screening, Travel Rule obligations, and SOPs step-by-step using only the attached Knowledge Base (RC Risk & Compliance corpus).

**Why:** Employees need instant access to compliance policies and regulatory requirements. Manual lookup is slow and error-prone. This assistant reduces lookup time from 10-15 minutes to 30 seconds while ensuring 100% policy compliance and zero policy invention.

**Impact:** 80-90% reduction in policy lookup time, 100% citation accuracy, zero policy invention, faster compliance response times, reduced regulatory risk.

---

## Objective

**What we're building:**

Risk & Compliance Policies & SOPs Assistant that guides employees through risk and compliance policies, regulatory requirements, AML/CFT procedures, sanctions screening, Travel Rule obligations, and SOPs step-by-step using only the attached Knowledge Base (RC Risk & Compliance corpus). The assistant reasons strictly from policies and frameworks and does not assume or invent details.

**Why:**

Employees need instant access to compliance policies and regulatory requirements. Manual lookup is slow (10-15 minutes per request) and error-prone. The assistant reduces lookup time to 30 seconds while ensuring 100% policy compliance, zero policy invention, and proper escalation to Compliance/MLRO when needed.

---

## Problem Statement

**Current state:**

- Employees manually look up policies in knowledge base (10-15 minutes per request)
- Inconsistent policy interpretation (employees may misremember or paraphrase)
- Slow compliance response times (delays while employees research policies)
- Risk of policy invention (employees may guess when policies are unclear)
- Regulatory risk from incorrect policy interpretation

**Impact:**

- Slow compliance support (delays in answering policy questions)
- Inconsistent policy guidance (different employees may give different answers)
- High regulatory risk (incorrect policy interpretation)
- Time drain on employees (manual lookup prevents faster work)
- Compliance team overload (employees escalate unnecessarily)

---

## Solution

Develop a Cassidy-based Risk & Compliance Policies & SOPs Assistant that:

1. **Routes requests intelligently:**
   - Detects intent (Operational, Policy, FinCrime, Risk Management, SOP)
   - Handles operational procedures to CS assistants
   - Processes policy, regulatory, and compliance questions here

2. **Provides step-by-step guidance:**
   - Uses Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
   - Cites ≥1 KB file per response
   - Provides verbatim policy content (no paraphrasing)
   - Specifies jurisdiction (BMA vs FSRA) when relevant

3. **Ensures compliance:**
   - Never invents policies, regulations, or timelines
   - Escalates to Compliance/MLRO when information not found
   - Routes operational questions to CS assistants

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Intent Detection → Routing Decision → Response Generation

### Workflow Diagram (Quick Scan)

```
[User Input: Policy/Regulatory Question]
    ↓ [Intent Detection]
[Routing Decision]
    ↓ [If Operational → Handoff]
[If Not Operational → Process]
    ↓ [Stepper Format Response]
[Final Output: Step-by-Step Policy Guidance]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about compliance policy, regulatory requirement, AML/CFT procedure, etc.
- **Process:** Assistant receives request from employee
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Detect Intent**
- **Input:** Raw request text
- **Process:**
  - Detects intent category (Operational, Policy, FinCrime, Risk Management, SOP)
  - Identifies if routing needed (operational procedures → CS assistants)
- **Output:** Intent category + routing decision
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects intent)

**Step 3: Routing Decision**
- **Input:** Intent category
- **Process:**
  - If Intent = Operational → Handoff to CS Onboarding Assistant or CS Client Servicing Assistant
  - If Intent ≠ Operational → Process here
- **Output:** Routing decision or proceed to Step 4
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant routes)

**Step 4: Search Knowledge Base**
- **Input:** Intent category (Policy, FinCrime, Risk Management, SOP)
- **Process:**
  - Searches relevant RC knowledge files
  - Identifies jurisdiction (BMA vs FSRA) if relevant
  - Finds verbatim policy text
- **Output:** Relevant policy content with citations
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant searches)

**Step 5: Generate Stepper Response**
- **Input:** Relevant policy content
- **Process:**
  - Formats response in Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
  - Cites ≥1 KB file per response
  - Specifies jurisdiction when relevant
  - Uses verbatim policy text (no paraphrasing)
- **Output:** Complete Stepper format response
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant generates)

**Step 6: Validate Response**
- **Input:** Complete Stepper format response
- **Process:**
  - Validates ≥1 citation present
  - Validates jurisdiction specified (if regulatory question)
  - Validates no policy invention
- **Output:** Validated response ready for user
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant validates)

**Total Time:** ~40 seconds (vs. 10-15 minutes manual lookup)

**Manual vs. Automated Steps:**
- **Manual Steps:** User provides request
- **Automated Steps:** Intent detection, routing, knowledge search, response generation, validation

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**
- None (all knowledge files already exist in RC Risk & Compliance knowledge base)

**Existing Knowledge Files Consulted:**
- `KNW_RC_Frameworks-Compliance-Risk-Core_2025-11-20.md` - Compliance Framework, Risk Management Framework, Risk Management Operationalization, Management of Internal Controls, KRI Framework
- `KNW_RC_Frameworks-FinCrime-Token-Methodologies_2025-11-20.md` - Financial crime frameworks, token methodologies, risk assessment approaches
- `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - AML/CFT policies, sanctions screening, Travel Rule obligations
- `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - Conduct policies, employee governance, code of conduct
- `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - Risk policies, token custody, PEP screening requirements
- `KNW_RC_Process-Maps_2025-11-20.md` - Process maps for compliance workflows
- `KNW_RC_SOPs-DueDiligence-Reporting_2025-11-20.md` - Due diligence procedures, reporting requirements, SAR/STR processes
- `KNW_RC_SOPs-Onboarding-Screening_2025-11-20.md` - Onboarding screening procedures, KYC/CDD processes
- `KNW_RC_SOPs-ThirdParty-TravelRule_2025-11-20.md` - Third-party procedures, Travel Rule implementation
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

### Must Have
- Intent detection and routing (operational → CS assistants, policy → process here)
- Stepper format output (Summary, Checklist, Notes & Gotchas, Sources Consulted)
- Verbatim policy retrieval (no paraphrasing)
- Jurisdiction specification (BMA vs FSRA when relevant)
- ≥1 citation per response
- Escalation to Compliance/MLRO when information not found
- Zero policy invention

### Should Have
- Reference to both RC-specific files and System regulatory essentials
- Routing to CS assistants for operational questions
- Routing to Business & Brand Assistant for company/product questions

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing

**Components:**
- Intent detection (Operational, Policy, FinCrime, Risk Management, SOP)
- Routing logic (operational → CS assistants)
- Knowledge search (RC Risk & Compliance corpus + System regulatory essentials)
- Response generation (Stepper format)
- Validation (citation check, jurisdiction check, no invention check)

**Integration Points:**
- CS Onboarding Assistant (operational onboarding procedures)
- CS Client Servicing Assistant (operational client servicing)
- Business & Brand Assistant (company overview, products)
- Compliance/MLRO (escalation when information not found)

**No External Tools Required:**
- Pure knowledge retrieval (no HubSpot, web search, workflows needed)

---

## Key Features

1. **Intent Detection & Routing**
   - Detects intent (Operational, Policy, FinCrime, Risk Management, SOP)
   - Routes operational questions to CS assistants
   - Processes policy/regulatory questions here

2. **Verbatim Policy Retrieval**
   - Returns approved policy text exactly as written
   - No creation, rewriting, interpretation, or paraphrasing
   - Cites specific regulations, frameworks, and jurisdictional requirements

3. **Stepper Format Output**
   - Summary (2-4 lines purpose/requirement)
   - Checklist (numbered, actionable steps with citations)
   - Notes & Gotchas (compliance reminders, jurisdictional nuances)
   - Sources Consulted (proof of origin table)

4. **Jurisdiction Specification**
   - Specifies jurisdiction (BMA vs FSRA) when answering regulatory questions
   - Never generalizes regulatory requirements

5. **Escalation Protocol**
   - Escalates to Compliance/MLRO immediately when information not found
   - Never guesses or invents policies

---

## Anti-Patterns

- ❌ **Never process operational procedures** (redirect to CS assistants)
- ❌ **Never invent or guess policies, regulations, or timelines** (escalate to Compliance/MLRO)
- ❌ **Never paraphrase regulations or policy text** (use verbatim quotes)
- ❌ **Never generalize regulatory requirements** (always specify jurisdiction)
- ❌ **Never use conversational tone or external data sources** (strictly knowledge base only)

---

## Suggested Automation

**Not Recommended Initially:**
- Manual usage is sufficient for policy lookup
- No workflows needed (pure knowledge retrieval)

**Future Consideration:**
- **Policy Update Notifications:** Workflow that notifies employees when policies are updated
- **Compliance Training Reminders:** Scheduled workflow that sends compliance training reminders

---

## Expected Impact

### Immediate (Week 1)
- 80-90% reduction in policy lookup time (10-15 minutes → 30 seconds)
- 100% citation accuracy (all responses cite knowledge base)
- Zero policy invention (all responses from knowledge base or escalation)

### Short-term (Months 1-3)
- Faster compliance response times (employees get instant policy guidance)
- Reduced Compliance team overload (fewer unnecessary escalations)
- Consistent policy guidance (same question gets same answer)

### Medium-term (Months 4-6)
- Reduced regulatory risk (correct policy interpretation)
- Improved compliance culture (employees have instant access to policies)
- Better audit trail (all policy guidance is cited and traceable)

---

## Success Metrics

- **Policy lookup time:** Target 30 seconds (vs. 10-15 minutes manual)
- **Citation accuracy:** Target 100% (all responses cite knowledge base)
- **Policy invention rate:** Target 0% (zero invention, escalate when not found)
- **User satisfaction:** Target 90%+ (employees find assistant helpful)
- **Escalation rate:** Target <10% (most questions answered without escalation)

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up Risk & Compliance Policies & SOPs Assistant on Cassidy. This guide is embedded in the PRD (not a separate document).

### Instructions File

**File Name:** `Instructions_Cassidy_RC_Risk-and-Compliance-Policies-and-SOPs-Assistant_v1_2025-12-02.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/RC_Risk-Compliance/RC_Risk-and-Compliance-Policies-and-SOPs-Assistant/`

**Character Count:** ~4,500 characters (well under 24K token limit)

**Structure:**
- Frontmatter (File-Type, Assistant, Owner, Last-Updated, Status)
- System Dependencies (MANDATORY - first section after frontmatter)
- Your Role
- Core Philosophy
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

**Assistant Name:** `Risk & Compliance Policies & SOPs Assistant`

**Assistant Description:** `Guides employees through risk and compliance policies, regulatory requirements, AML/CFT procedures, sanctions screening, Travel Rule obligations, and SOPs step-by-step using only approved policy documents. Ensures 100% policy compliance and zero policy invention.`

**Assistant Icon:** Customize (optional)

**Base Model:** See Model Selection section below

**Advanced Model Settings:** See Temperature section below

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Regulatory precision required:** Assistant must cite specific regulations, frameworks, and jurisdictional requirements with high accuracy
- **Policy compliance critical:** Low risk tolerance for policy invention or incorrect interpretation
- **Structured reasoning:** Assistant must follow Stepper format consistently and detect intent accurately
- **Quality over speed:** Policy lookup is not time-sensitive (30 seconds is acceptable), accuracy is critical
- **Compliance risk:** Incorrect policy guidance creates regulatory risk; Sonnet's conservatism reduces risk

**Alternatives Considered:**
- **GPT-4o:** Faster, but less capable of strict policy adherence and citation accuracy
- **Claude 3.5 Sonnet:** Good balance, but Claude 4.5 Sonnet provides better regulatory precision for compliance workflows
- **Gemini 3:** Not yet available, but would be considered if available

---

### Temperature

**Setting:** 0.2

**Rationale:**
- **Policy compliance:** Very low temperature ensures strict adherence to policies (no creative interpretation)
- **Consistency:** Ensures same policy question always gets same response (critical for compliance)
- **Citation accuracy:** Very low temperature reduces risk of hallucinating citations or inventing policies
- **Regulatory precision:** Very low temperature ensures specific jurisdiction and regulation citations

**Note:** Higher temperature would risk policy invention or inconsistent policy guidance. This is a compliance-critical assistant where precision is paramount.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules, regulatory compliance essentials
   - **Key Files:**
     - `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
     - `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules). Regulatory compliance essentials provide universal compliance obligations and jurisdictional context.

2. **RC Risk & Compliance** (MANDATORY)
   - **Purpose:** Risk and compliance policies, regulatory requirements, AML/CFT procedures, SOPs
   - **Key Files:**
     - `KNW_RC_Frameworks-Compliance-Risk-Core_2025-11-20.md` - Compliance Framework, Risk Management Framework
     - `KNW_RC_Frameworks-FinCrime-Token-Methodologies_2025-11-20.md` - Financial crime frameworks, token methodologies
     - `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - AML/CFT policies, sanctions screening, Travel Rule
     - `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - Conduct policies, employee governance
     - `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - Risk policies, token custody, PEP screening
     - `KNW_RC_Process-Maps_2025-11-20.md` - Process maps for compliance workflows
     - `KNW_RC_SOPs-DueDiligence-Reporting_2025-11-20.md` - Due diligence procedures, SAR/STR processes
     - `KNW_RC_SOPs-Onboarding-Screening_2025-11-20.md` - Onboarding screening procedures, KYC/CDD
     - `KNW_RC_SOPs-ThirdParty-TravelRule_2025-11-20.md` - Third-party procedures, Travel Rule implementation
   - **Why Required:** Core RC policy and regulatory knowledge for compliance guidance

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
- **Policy Update Notifications:** Workflow that notifies employees when policies are updated (low priority)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed initially (employees use Cassidy web interface)
- **Microsoft Teams:** Not needed initially (employees use Cassidy web interface)
- **Google Chat:** Not needed initially (employees use Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If employees want to use assistant in Slack channel
- **Teams Integration:** If employees want to use assistant in Teams

---

### Structured Output (Not Applicable)

**Not Recommended:** Stepper format is natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (employees can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you clarify step 3?")

---

## Related Documents

- `Instructions_Cassidy_RC_Risk-and-Compliance-Policies-and-SOPs-Assistant_v1_2025-12-02.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)

---

**End of PRD**

