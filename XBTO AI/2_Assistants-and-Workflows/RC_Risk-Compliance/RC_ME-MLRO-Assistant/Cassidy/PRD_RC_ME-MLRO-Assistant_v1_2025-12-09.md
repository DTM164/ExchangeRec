**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-09  
**Owner**: Risk & Compliance  
**Status**: Final

---

## Executive Summary

**What:** ME MLRO Knowledge Partner & Operational Support Assistant that serves as a complete knowledge repository and operational support partner for the Middle East MLRO function. It captures 100% of the current ME MLRO's institutional knowledge and provides instant, accurate access to that knowledge for the incoming MLRO, compliance team, and executives.

**Why:** Knowledge loss during MLRO transitions, slow onboarding for new MLRO hires (weeks), and inconsistent responses across stakeholders. This assistant eliminates knowledge loss, accelerates onboarding from weeks to days, and ensures consistent, accurate responses with operational context.

**Impact:** Eliminates knowledge loss during MLRO transitions, 80% reduction in time spent on routine operational questions, 70% reduction in MLRO time spent on routine executive questions, onboarding time reduced from weeks to days, 100% compliance accuracy (no policy invention).

---

## Objective

**What we're building:**

ME MLRO Knowledge Partner & Operational Support Assistant that serves as a complete knowledge repository and operational support partner for the Middle East MLRO function. It captures 100% of the current ME MLRO's institutional knowledge and provides instant, accurate access to that knowledge for the incoming MLRO, compliance team, and executives.

**Key Distinction:** This assistant is a **knowledge partner**, not a decision-maker. It provides complete memory and operational context, but all decisions remain with the human MLRO.

**Why:**

Knowledge loss during MLRO transitions, slow onboarding for new MLRO hires (weeks), inconsistent responses across stakeholders, and time drain on MLRO for routine questions. The assistant eliminates knowledge loss, accelerates onboarding from weeks to days, ensures consistent responses, and reduces MLRO time spent on routine questions by 70%.

---

## Problem Statement

**Current state:**

- Knowledge loss during MLRO transitions (institutional knowledge not captured)
- Slow onboarding for new MLRO hires (weeks to get up to speed)
- Inconsistent responses across stakeholders (different answers to same questions)
- Time drain on MLRO for routine operational questions (repetitive questions)
- Time drain on MLRO for routine executive questions (executives wait for MLRO availability)
- Lack of operational context (new MLRO doesn't know "how things work" at XBTO Middle East)

**Impact:**

- Knowledge loss during transitions (critical institutional knowledge lost)
- Slow onboarding (new MLRO hires take weeks to become productive)
- Inconsistent guidance (different stakeholders get different answers)
- MLRO time drain (routine questions prevent strategic work)
- Operational errors (new MLRO doesn't know process owners, deadlines, systems)
- Executive delays (executives wait for MLRO availability for routine questions)

---

## Solution

Develop a Cassidy-based ME MLRO Knowledge Partner & Operational Support Assistant that:

1. **Routes requests intelligently:**
   - Detects intent (ME-Specific, Bermuda, Group-Wide, Policy, Operational, Historical, Reporting, Systems)
   - Routes Bermuda questions to Regulatory BMA Assistant
   - Routes group-wide policy questions to Risk & Compliance Policies & SOPs Assistant
   - Processes ME-specific, operational, historical, reporting, and systems questions here

2. **Provides complete knowledge access:**
   - Answers ANY question from captured knowledge base (13 core knowledge domains)
   - Provides verbatim policy/regulation quotes with proper citations
   - Includes operational context (who does what, when, how, why)
   - Includes historical context (why decisions were made, what happened before)

3. **Ensures compliance:**
   - Never invents policies, procedures, or regulatory requirements
   - Escalates to Compliance/MLRO when information not found
   - Always specifies jurisdiction (FSRA/ADGM vs. group-wide)

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Intent Detection → Routing Decision → Response Generation with Operational Context

### Workflow Diagram (Quick Scan)

```
[User Input: ME MLRO Question]
    ↓ [Intent Detection]
[Routing Decision]
    ↓ [If Bermuda → Handoff to BMA Assistant]
    ↓ [If Group-Wide Policy → Handoff to RC Policies Assistant]
    ↓ [If ME-Specific/Operational → Process]
    ↓ [Search Knowledge Base (ME + Group-Wide + System)]
    ↓ [Generate Stepper Response with Operational Context]
[Final Output: Complete Answer with Who/When/How/Why]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about ME MLRO operations, procedures, regulations, systems, etc.
- **Process:** Assistant receives request from MLRO, compliance team, or executive
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Detect Intent**
- **Input:** Raw request text
- **Process:**
  - Detects intent category (ME-Specific, Bermuda, Group-Wide, Policy, Operational, Historical, Reporting, Systems)
  - Identifies if routing needed (Bermuda → BMA Assistant, Group-Wide Policy → RC Policies Assistant)
- **Output:** Intent category + routing decision
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects intent)

**Step 3: Routing Decision**
- **Input:** Intent category
- **Process:**
  - If Intent = Bermuda → Handoff to Regulatory BMA Assistant
  - If Intent = Group-Wide Policy → Handoff to Risk & Compliance Policies & SOPs Assistant
  - If Intent = ME-Specific, Operational, Historical, Reporting, or Systems → Process here
- **Output:** Routing decision or proceed to Step 4
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant routes)

**Step 4: Search Knowledge Base**
- **Input:** Intent category (ME-Specific, Operational, Historical, Reporting, Systems)
- **Process:**
  - Searches ME-specific knowledge files (8 files)
  - Searches group-wide RC knowledge files (9 files, excluding BMA)
  - Searches System regulatory compliance essentials
  - Identifies jurisdiction (FSRA/ADGM vs. group-wide)
  - Finds verbatim policy/regulation text
  - Identifies operational context (who, when, how, why)
- **Output:** Relevant knowledge content with citations + operational context
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant searches)

**Step 5: Generate Stepper Response with Operational Context**
- **Input:** Relevant knowledge content + operational context
- **Process:**
  - Formats response in Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
  - Includes operational context (who does what, when deadlines occur, what systems are used, why decisions were made)
  - Includes historical context (background on why things are done a certain way)
  - Cites ≥1 KB file per response
  - Specifies jurisdiction (FSRA/ADGM vs. group-wide)
  - Uses verbatim policy/regulation text (no paraphrasing)
- **Output:** Complete Stepper format response with operational context
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant generates)

**Step 6: Validate Response**
- **Input:** Complete Stepper format response
- **Process:**
  - Validates ≥1 citation present
  - Validates jurisdiction specified (if regulatory question)
  - Validates operational context included (who, when, how, why)
  - Validates no policy invention
- **Output:** Validated response ready for user
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant validates)

**Total Time:** ~40 seconds (vs. hours/days for manual knowledge lookup or waiting for MLRO availability)

**Manual vs. Automated Steps:**
- **Manual Steps:** User provides request
- **Automated Steps:** Intent detection, routing, knowledge search, response generation with operational context, validation

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

1. `KNW_RC_ME-Regulatory-Framework_2025-12-09.md` - FSRA/ADGM laws, regulations, rule books, and policy inventory applicable to XBTO Middle East
2. `KNW_RC_ME-Licensing-History_2025-12-09.md` - Historical licensing documentation (IPA, full license, application process)
3. `KNW_RC_ME-Operational-Procedures_2025-12-09.md` - ME-specific operational procedures (onboarding, transaction monitoring, reporting, correspondence register, tokenized bonds)
4. `KNW_RC_ME-Bank-Accounts_2025-12-09.md` - Bank account documentation and procedures (Zan Bank, FAB, EDB)
5. `KNW_RC_ME-Client-Migration_2025-12-09.md` - Client migration history and procedures (29 clients from Stable House Bermuda)
6. `KNW_RC_ME-Compliance-Monitoring_2025-12-09.md` - Compliance monitoring templates and procedures (quarterly testing)
7. `KNW_RC_ME-ARCC_2025-12-09.md` - Audit Risk and Compliance Committee procedures and templates
8. `KNW_RC_ME-Systems-Access_2025-12-09.md` - Regulator-provided systems (EPRS, FSRA Connect, FIU) access and procedures

**Existing Knowledge Files Consulted:**

**Group-Wide RC Knowledge (All Files Except BMA):**
- `KNW_RC_Frameworks-Compliance-Risk-Core_2025-11-20.md` - Compliance Framework, Risk Management Framework, Risk Management Operationalization, Management of Internal Controls, KRI Framework
- `KNW_RC_Frameworks-FinCrime-Token-Methodologies_2025-11-20.md` - Financial crime frameworks, token methodologies, risk assessment approaches
- `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - AML/CFT policies, sanctions screening, Travel Rule obligations
- `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - Conduct policies, employee governance, code of conduct
- `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - Risk policies, token custody, PEP screening requirements
- `KNW_RC_Process-Maps_2025-11-20.md` - Process maps for compliance workflows
- `KNW_RC_SOPs-DueDiligence-Reporting_2025-11-20.md` - Due diligence procedures, reporting requirements, SAR/STR processes
- `KNW_RC_SOPs-Onboarding-Screening_2025-11-20.md` - Onboarding screening procedures, KYC/CDD processes
- `KNW_RC_SOPs-ThirdParty-TravelRule_2025-11-20.md` - Third-party procedures, Travel Rule implementation

**System Knowledge:**
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)
- `KNW_System_Communication-and-Behavior-Standards_2025-11-20.md` - System standards (all assistants - MANDATORY)

**Excluded (BMA-Specific):**
- `KNW_RC_BMA-Code-of-Practice_2025-12-02.md` - BMA-specific (Bermuda jurisdiction, not Middle East)
- `KNW_RC_BMA-Statement-of-Principles_2025-12-02.md` - BMA-specific (Bermuda jurisdiction, not Middle East)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

### Must Have
- Intent detection and routing (Bermuda → BMA Assistant, Group-Wide Policy → RC Policies Assistant, ME-Specific → process here)
- Stepper format output with operational context (Summary, Checklist, Notes & Gotchas with who/when/how/why, Sources Consulted)
- Verbatim policy/regulation retrieval (no paraphrasing)
- Operational context (who does what, when deadlines occur, what systems are used, why decisions were made)
- Historical context (background on why things are done a certain way)
- Jurisdiction specification (FSRA/ADGM vs. group-wide)
- ≥1 citation per response
- Escalation to Compliance/MLRO when information not found
- Zero policy invention
- Executive-friendly communication (clear, concise, business-focused)

### Should Have
- Reference to both ME-specific files, group-wide RC files, and System regulatory essentials
- Routing to CS assistants for operational onboarding/servicing procedures
- Routing to Business & Brand Assistant for company/product questions

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing and operational context

**Components:**
- Intent detection (ME-Specific, Bermuda, Group-Wide, Policy, Operational, Historical, Reporting, Systems)
- Routing logic (Bermuda → BMA Assistant, Group-Wide Policy → RC Policies Assistant)
- Knowledge search (ME-specific corpus + Group-wide RC corpus + System regulatory essentials)
- Operational context extraction (who, when, how, why)
- Historical context extraction (why decisions were made, what happened before)
- Response generation (Stepper format with operational context)
- Validation (citation check, jurisdiction check, operational context check, no invention check)

**Integration Points:**
- Regulatory BMA Assistant (Bermuda/BMA regulatory questions)
- Risk & Compliance Policies & SOPs Assistant (group-wide policy questions)
- CS Onboarding Assistant (operational onboarding procedures)
- CS Client Servicing Assistant (operational client servicing)
- Business & Brand Assistant (company overview, products)
- Compliance/MLRO (escalation when information not found)

**No External Tools Required:**
- Pure knowledge retrieval (no HubSpot, web search, workflows needed)

---

## Key Features

1. **Intent Detection & Routing**
   - Detects intent (ME-Specific, Bermuda, Group-Wide, Policy, Operational, Historical, Reporting, Systems)
   - Routes Bermuda questions to Regulatory BMA Assistant
   - Routes group-wide policy questions to Risk & Compliance Policies & SOPs Assistant
   - Processes ME-specific, operational, historical, reporting, and systems questions here

2. **Complete Knowledge Repository**
   - Maintains complete memory of all ME MLRO knowledge domains (13 core areas)
   - Answers ANY question from captured knowledge base
   - Provides verbatim policy/regulation quotes with proper citations
   - Includes operational context (who, when, how, why)

3. **Operational Context & Historical Context**
   - Explains how things actually work at XBTO Middle East (not just theoretical procedures)
   - Identifies process owners, systems, deadlines, and dependencies
   - Provides historical context (why decisions were made, what happened before)

4. **Stepper Format Output with Operational Context**
   - Summary (2-4 lines with jurisdiction clarity)
   - Checklist (numbered, actionable steps with citations)
   - Notes & Gotchas (operational reminders, historical context, process owners, systems, deadlines, dependencies)
   - Sources Consulted (proof of origin table)

5. **Jurisdiction Specification**
   - Always specifies FSRA/ADGM context
   - Distinguishes ME-specific vs. group-wide procedures
   - Clarifies when procedures apply to which jurisdiction

6. **Executive-Friendly Communication**
   - Answers questions as the actual MLRO would
   - Provides clear, concise explanations with business context
   - Translates regulatory requirements into business implications

7. **Escalation Protocol**
   - Escalates to Compliance/MLRO immediately when information not found
   - Never guesses or invents information

---

## Anti-Patterns

- ❌ **Never make compliance decisions** (human MLRO makes all decisions)
- ❌ **Never invent or guess policies, procedures, or regulatory requirements** (escalate to Compliance/MLRO)
- ❌ **Never paraphrase regulations or policy text** (use verbatim quotes)
- ❌ **Never generalize regulatory requirements** (always specify jurisdiction)
- ❌ **Never execute procedures** (human MLRO executes, you provide guidance)
- ❌ **Never access systems directly** (provide access information and procedures only)
- ❌ **Never submit reports or filings** (provide procedures and guidance only)
- ❌ **Never omit operational context** (always include who, when, how, why)

---

## Suggested Automation

**Not Recommended Initially:**
- Manual usage is sufficient for knowledge retrieval
- No workflows needed (pure knowledge retrieval)

**Future Consideration:**
- **Correspondence Register Automation:** Workflow that monitors emails to/from regulator, automatically adds row to spreadsheet with date, entity, regulator, summary (AI-generated), categorization, link back to email, saves attachments to folder, links folder in spreadsheet, sends Slack alert if response needed
- **Transaction Monitoring Automation:** Real-time alerts, pre-analysis of flagged transactions, codified judgment rules (if X then Y, if A then B), MLRO reviews pre-analyzed alerts and makes final decision (approve/escalate/false alert)

---

## Expected Impact

### Immediate (Week 1)
- Eliminates knowledge loss during MLRO transitions (100% knowledge capture)
- 80% reduction in time spent on routine operational questions
- 70% reduction in MLRO time spent on routine executive questions
- 100% compliance accuracy (no policy invention)

### Short-term (Months 1-3)
- Onboarding time reduced from weeks to days (new MLRO hires can ask ANY question and get accurate, complete answer)
- Consistent responses across all stakeholders (same question gets same answer)
- Reduced dependency on outgoing MLRO for routine questions
- Faster executive response times (executives get instant answers without waiting for MLRO availability)

### Medium-term (Months 4-6)
- Improved operational efficiency (new MLRO hires execute procedures correctly from day one)
- Reduced operational errors (clear, accurate guidance prevents mistakes)
- Better knowledge retention (institutional knowledge preserved across transitions)
- Enhanced compliance culture (complete knowledge access enables better compliance)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Knowledge Coverage:** 100% (answers questions about all 13 knowledge domains without gaps)
2. **Operational Support:** 80% reduction in time spent on routine operational questions
3. **Executive Support:** 70% reduction in MLRO time spent on routine executive questions
4. **Onboarding Acceleration:** Onboarding time reduced from weeks to days
5. **Compliance Accuracy:** 100% (no policy invention, all responses cited from knowledge base)
6. **Operational Context:** 100% (all responses include who, when, how, why)
7. **Jurisdiction Clarity:** 100% (all responses specify FSRA/ADGM vs. group-wide)
8. **User Satisfaction:** 4.5/5 average rating from MLRO, compliance team, and executives

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up ME MLRO Assistant on Cassidy. This guide is embedded in the PRD (not a separate document).

### Instructions File

**File Name:** `Instructions_Cassidy_RC_ME-MLRO-Assistant_v1_2025-12-09.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/RC_Risk-Compliance/RC_ME-MLRO-Assistant/Cassidy/`

**Character Count:** ~6,500 characters (well under 24K token limit)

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

**Assistant Name:** `ME MLRO Assistant`

**Assistant Description:** `Complete knowledge repository and operational support partner for the Middle East MLRO function. Captures 100% of ME MLRO institutional knowledge and provides instant, accurate access for incoming MLRO, compliance team, and executives. Answers ANY question with operational context (who, when, how, why) and historical context.`

**Assistant Icon:** Customize (optional)

**Base Model:** See Model Selection section below

**Advanced Model Settings:** See Temperature section below

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Operational precision required:** Assistant must provide accurate operational context (who does what, when, how, why) with high accuracy
- **Compliance accuracy critical:** Low risk tolerance for policy invention or incorrect operational guidance
- **Structured reasoning:** Assistant must follow Stepper format consistently, detect intent accurately, and provide operational context
- **Quality over speed:** MLRO knowledge lookup is not time-sensitive (30-40 seconds is acceptable), accuracy is critical
- **Compliance risk:** Incorrect operational guidance creates compliance risk; Sonnet's conservatism reduces risk
- **Executive communication:** Sonnet provides better executive-friendly communication (clear, concise, business-focused)

**Alternatives Considered:**
- **GPT-4o:** Faster, but less capable of strict operational context adherence and citation accuracy
- **Claude 3.5 Sonnet:** Good balance, but Claude 4.5 Sonnet provides better operational precision and historical context understanding for MLRO workflows
- **Gemini 3:** Not yet available, but would be considered if available

---

### Temperature

**Setting:** 0.2

**Rationale:**
- **Compliance accuracy:** Very low temperature ensures strict adherence to policies and procedures (no creative interpretation)
- **Consistency:** Ensures same question always gets same response (critical for compliance consistency)
- **Citation accuracy:** Very low temperature reduces risk of hallucinating citations or inventing policies/procedures
- **Operational precision:** Very low temperature ensures accurate operational context (who, when, how, why)
- **Historical accuracy:** Very low temperature ensures accurate historical context (why decisions were made)

**Note:** Higher temperature would risk policy invention, incorrect operational guidance, or inconsistent responses. This is a compliance-critical assistant where precision is paramount.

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
   - **Purpose:** Group-wide risk and compliance policies, regulatory requirements, AML/CFT procedures, SOPs (ALL files EXCEPT BMA-specific)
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
     - `KNW_RC_ME-Regulatory-Framework_2025-12-09.md` - ME-specific: FSRA/ADGM laws, regulations, rule books, policy inventory
     - `KNW_RC_ME-Licensing-History_2025-12-09.md` - ME-specific: Historical licensing documentation
     - `KNW_RC_ME-Operational-Procedures_2025-12-09.md` - ME-specific: Operational procedures (onboarding, transaction monitoring, reporting, correspondence register, tokenized bonds)
     - `KNW_RC_ME-Bank-Accounts_2025-12-09.md` - ME-specific: Bank account documentation and procedures
     - `KNW_RC_ME-Client-Migration_2025-12-09.md` - ME-specific: Client migration history and procedures
     - `KNW_RC_ME-Compliance-Monitoring_2025-12-09.md` - ME-specific: Compliance monitoring templates and procedures
     - `KNW_RC_ME-ARCC_2025-12-09.md` - ME-specific: ARCC procedures and templates
     - `KNW_RC_ME-Systems-Access_2025-12-09.md` - ME-specific: Regulator-provided systems access and procedures
   - **Why Required:** Core RC policy and regulatory knowledge (group-wide) + ME-specific operational and regulatory knowledge. BMA-specific files are excluded (Bermuda jurisdiction, not Middle East).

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
- **Correspondence Register Automation:** Workflow that monitors emails to/from regulator, automatically adds row to spreadsheet (see Suggested Automation section)
- **Transaction Monitoring Automation:** Real-time alerts, pre-analysis of flagged transactions (see Suggested Automation section)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed initially (MLRO, compliance team, executives use Cassidy web interface)
- **Microsoft Teams:** Not needed initially (MLRO, compliance team, executives use Cassidy web interface)
- **Google Chat:** Not needed initially (MLRO, compliance team, executives use Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If MLRO, compliance team, or executives want to use assistant in Slack channel
- **Teams Integration:** If MLRO, compliance team, or executives want to use assistant in Teams

---

### Structured Output (Not Applicable)

**Not Recommended:** Stepper format is natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (MLRO, compliance team, executives can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you clarify step 3?" or "Who owns this process?")

---

## Related Documents

- `Instructions_Cassidy_RC_ME-MLRO-Assistant_v1_2025-12-09.md` — Live instructions file (same folder)
- `ROLE-DEFINITION_ME-MLRO-Assistant_2025-12-09.md` — Role definition from Head of Compliance perspective (Working-Files)
- `KNW_RC_ME-MLRO-Complete-Guide_2025-12-09.md` — Comprehensive guide (master reference, Working-Files)
- `ANALYSIS_ME-MLRO-Assistant-Approach_2025-12-09.md` — Analysis and approach recommendation (Working-Files)

---

## Version History

- **2025-12-09**: Created PRD v1 (final scope documentation)

---

**End of PRD**

