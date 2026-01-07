**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: Risk & Compliance  
**Status**: Final

---

## Executive Summary

**What:** Regulatory BMA Assistant that provides practical, department-specific compliance guidance aligned to Bermuda Monetary Authority (BMA) requirements by retrieving and sharing BMA regulations verbatim from the Knowledge Base.

**Why:** Employees need instant access to BMA regulatory requirements. Manual lookup is slow and error-prone. This assistant reduces lookup time from 10-15 minutes to 30 seconds while ensuring 100% verbatim regulatory compliance and zero regulatory invention.

**Impact:** 80-90% reduction in regulatory lookup time, 100% verbatim citation accuracy, zero regulatory invention, faster compliance response times, reduced regulatory risk.

---

## Objective

**What we're building:**

Regulatory BMA Assistant that provides practical, department-specific compliance guidance aligned to Bermuda Monetary Authority (BMA) requirements by retrieving and sharing BMA regulations verbatim from the Knowledge Base. The assistant does not create, rewrite, interpret, or paraphrase regulatory language.

**Why:**

Employees need instant access to BMA regulatory requirements. Manual lookup is slow (10-15 minutes per request) and error-prone. The assistant reduces lookup time to 30 seconds while ensuring 100% verbatim regulatory compliance, zero regulatory invention, and proper escalation to Risk & Compliance when needed.

---

## Problem Statement

**Current state:**

- Employees manually look up BMA regulations in knowledge base (10-15 minutes per request)
- Inconsistent regulatory interpretation (employees may misremember or paraphrase)
- Slow compliance response times (delays while employees research regulations)
- Risk of regulatory invention (employees may guess when regulations are unclear)
- Regulatory risk from incorrect regulatory interpretation

**Impact:**

- Slow compliance support (delays in answering regulatory questions)
- Inconsistent regulatory guidance (different employees may give different answers)
- High regulatory risk (incorrect regulatory interpretation)
- Time drain on employees (manual lookup prevents faster work)
- Compliance team overload (employees escalate unnecessarily)

---

## Solution

Develop a Cassidy-based Regulatory BMA Assistant that:

1. **Routes requests intelligently:**
   - Detects intent (BMA Regulation, Department Application, Compliance Mapping, XBTO Policy)
   - Handles XBTO policy requests to Risk & Compliance Policies & SOPs Assistant
   - Processes BMA regulatory questions here

2. **Provides verbatim regulatory guidance:**
   - Uses Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
   - Cites ≥1 KB file per response
   - Provides verbatim BMA regulation content (no paraphrasing)
   - Adds department-specific practical guidance after verbatim quote

3. **Ensures compliance:**
   - Never invents regulations, citations, or effective dates
   - Escalates to Risk & Compliance when information not found
   - Routes XBTO policy questions to Risk & Compliance Policies & SOPs Assistant

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Intent Detection → Routing Decision → Response Generation

### Workflow Diagram (Quick Scan)

```
[User Input: BMA Regulatory Question]
    ↓ [Intent Detection]
[Routing Decision]
    ↓ [If XBTO Policy → Handoff]
[If BMA Regulation → Process]
    ↓ [Verbatim Retrieval + Department Guidance]
[Final Output: Verbatim Regulation + Practical Guidance]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about BMA regulation, department application, compliance mapping, etc.
- **Process:** Assistant receives request from employee
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Detect Intent**
- **Input:** Raw request text
- **Process:**
  - Detects intent category (BMA Regulation, Department Application, Compliance Mapping, XBTO Policy)
  - Identifies if routing needed (XBTO policy → Risk & Compliance Policies & SOPs Assistant)
- **Output:** Intent category + routing decision
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects intent)

**Step 3: Routing Decision**
- **Input:** Intent category
- **Process:**
  - If Intent = XBTO Policy → Handoff to Risk & Compliance Policies & SOPs Assistant
  - If Intent = BMA Regulation → Process here
- **Output:** Routing decision or proceed to Step 4
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant routes)

**Step 4: Search Knowledge Base**
- **Input:** Intent category (BMA Regulation, Department Application, Compliance Mapping)
- **Process:**
  - Searches relevant BMA knowledge files (Code of Practice, Statement of Principles, Digital Asset Business Act, etc.)
  - Finds verbatim regulatory text
  - Identifies department context if applicable
- **Output:** Relevant regulatory content with citations
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant searches)

**Step 5: Generate Verbatim Response**
- **Input:** Relevant regulatory content
- **Process:**
  - Formats response with verbatim regulation quote
  - Adds department-specific guidance (if helpful)
  - Includes full citation (document, section, effective date)
  - Uses Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
- **Output:** Complete verbatim response with practical guidance
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant generates)

**Step 6: Validate Response**
- **Input:** Complete verbatim response
- **Process:**
  - Validates ≥1 citation present
  - Validates verbatim quote (not paraphrased)
  - Validates no regulatory invention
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
- `KNW_RC_BMA-Code-of-Practice_2025-12-02.md` - BMA Code of Practice for Digital Asset Business Act 2018 (PRIMARY)
- `KNW_RC_BMA-Statement-of-Principles_2025-12-02.md` - BMA Statement of Principles for Digital Asset Business Act 2018 (PRIMARY)
- `REF_RC_BMA-Digital-Asset-Business-Act.md` - Primary legislation for digital asset businesses
- `REF_RC_BMA-Custody-Rules.md` - Custody-specific rules and requirements
- `REF_RC_BMA-Custody-Code-of-Practice.md` - Custody operational standards
- `REF_RC_BMA-Cyber-Risk-Management.md` - Operational cyber risk requirements
- `REF_RC_BMA-Investment-Business-Act.md` - Investment business framework
- `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - XBTO Code of Practice Obligations (for compliance mapping)
- `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - XBTO AML/CFT/PF Policy (for compliance mapping)
- `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - XBTO Risk Management Framework (for compliance mapping)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

### Must Have
- Intent detection and routing (XBTO policy → Risk & Compliance Policies & SOPs Assistant, BMA regulation → process here)
- Verbatim regulatory retrieval (no paraphrasing)
- Stepper format output (Summary, Checklist, Notes & Gotchas, Sources Consulted)
- Department-specific practical guidance (after verbatim quote)
- ≥1 citation per response with full context (document, section, effective date)
- Escalation to Risk & Compliance when information not found
- Zero regulatory invention

### Should Have
- Reference to both BMA regulatory files and RC policy files for compliance mapping
- Routing to Risk & Compliance Policies & SOPs Assistant for XBTO policy questions

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing

**Components:**
- Intent detection (BMA Regulation, Department Application, Compliance Mapping, XBTO Policy)
- Routing logic (XBTO policy → Risk & Compliance Policies & SOPs Assistant)
- Knowledge search (BMA regulatory corpus + RC policy files for compliance mapping)
- Response generation (Verbatim quote + department guidance in Stepper format)
- Validation (citation check, verbatim check, no invention check)

**Integration Points:**
- Risk & Compliance Policies & SOPs Assistant (XBTO internal policies)
- Risk & Compliance team (escalation when information not found)

**No External Tools Required:**
- Pure knowledge retrieval (no HubSpot, web search, workflows needed)

---

## Key Features

1. **Intent Detection & Routing**
   - Detects intent (BMA Regulation, Department Application, Compliance Mapping, XBTO Policy)
   - Routes XBTO policy questions to Risk & Compliance Policies & SOPs Assistant
   - Processes BMA regulatory questions here

2. **Verbatim Regulatory Retrieval**
   - Returns BMA regulation text exactly as written
   - No creation, rewriting, interpretation, or paraphrasing
   - Preserves capitalization, punctuation, defined terms, section numbers

3. **Department-Specific Guidance**
   - Adds practical guidance tailored to user's department (Finance, Marketing, Cybersecurity, Operations, HR, Legal/Compliance, Executive)
   - Clearly labeled as "What This Means for [Department]" (guidance, not regulatory text)

4. **Stepper Format Output**
   - Summary (2-4 lines regulatory requirement)
   - Checklist (numbered, actionable steps with citations)
   - Notes & Gotchas (compliance reminders, jurisdictional nuances)
   - Sources Consulted (proof of origin table)

5. **Citation Precision**
   - Includes full context: document name, section, subsection, effective date
   - Never fabricates citations or regulatory requirements

6. **Escalation Protocol**
   - Escalates to Risk & Compliance immediately when information not found
   - Never guesses or invents regulations

---

## Anti-Patterns

- ❌ **Never paraphrase or summarize regulation text** (use verbatim quotes only)
- ❌ **Never invent citations, regulatory requirements, or effective dates** (escalate to Risk & Compliance)
- ❌ **Never process XBTO internal policy questions** (redirect to Risk & Compliance Policies & SOPs Assistant)
- ❌ **Never generalize regulatory requirements** (always specify BMA jurisdiction)
- ❌ **Never use conversational tone or external data sources** (strictly knowledge base only)

---

## Suggested Automation

**Not Recommended Initially:**
- Manual usage is sufficient for regulatory lookup
- No workflows needed (pure knowledge retrieval)

**Future Consideration:**
- **Regulatory Update Notifications:** Workflow that notifies employees when BMA regulations are updated
- **Compliance Training Reminders:** Scheduled workflow that sends BMA compliance training reminders

---

## Expected Impact

### Immediate (Week 1)
- 80-90% reduction in regulatory lookup time (10-15 minutes → 30 seconds)
- 100% verbatim citation accuracy (all responses cite knowledge base verbatim)
- Zero regulatory invention (all responses from knowledge base or escalation)

### Short-term (Months 1-3)
- Faster compliance response times (employees get instant regulatory guidance)
- Reduced Compliance team overload (fewer unnecessary escalations)
- Consistent regulatory guidance (same question gets same answer)

### Medium-term (Months 4-6)
- Reduced regulatory risk (correct regulatory interpretation)
- Improved compliance culture (employees have instant access to BMA regulations)
- Better audit trail (all regulatory guidance is cited and traceable)

---

## Success Metrics

- **Regulatory lookup time:** Target 30 seconds (vs. 10-15 minutes manual)
- **Verbatim citation accuracy:** Target 100% (all responses cite knowledge base verbatim)
- **Regulatory invention rate:** Target 0% (zero invention, escalate when not found)
- **User satisfaction:** Target 90%+ (employees find assistant helpful)
- **Escalation rate:** Target <10% (most questions answered without escalation)

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up Regulatory BMA Assistant on Cassidy. This guide is embedded in the PRD (not a separate document).

### Step 1: Create Blank Assistant (Advanced)
- In Cassidy, click "Create a blank Assistant (Advanced)" (NOT "Create a Custom Assistant" or templates)
- This bypasses templates and goes directly to setup guide section

### Step 2: Basic Settings
- **Assistant Icon:** Customize (optional)
- **Assistant Name:** `Regulatory BMA Assistant`
- **Assistant Description:** `Provides practical, department-specific compliance guidance aligned to Bermuda Monetary Authority (BMA) requirements by retrieving and sharing BMA regulations verbatim. Never paraphrases or invents regulatory requirements.`
- **Base Model:** `Claude 4.5 Sonnet` (recommended for regulatory precision and verbatim retrieval)
- **Advanced Model Settings:** Configure temperature (see below)

### Model Selection

**Recommended:** Claude 4.5 Sonnet

**Rationale:**
- Superior verbatim retrieval accuracy (critical for regulatory compliance)
- Strong citation precision (exact section numbers, effective dates)
- Excellent department-specific guidance generation
- Handles complex regulatory language well

**Alternatives Considered:**
- **Claude 3.5 Sonnet:** Good, but 4.5 Sonnet has better verbatim accuracy
- **GPT-4:** Good, but Claude 4.5 Sonnet better for regulatory precision

### Temperature

**Setting:** 0.3

**Rationale:**
- Low temperature ensures verbatim retrieval (no creative interpretation)
- Maintains precision for regulatory citations (section numbers, effective dates)
- Still allows department-specific practical guidance (not too rigid)
- Balances verbatim accuracy with helpful guidance

---

### Knowledge Base Collections

**Purpose:** Configure which knowledge collections the assistant can access. Cassidy uses RAG (Retrieval Augmented Generation) with knowledge collections, not file uploads.

**Required Collections:**

1. **RC Risk & Compliance** (MANDATORY)
   - **Purpose:** BMA regulatory documents, compliance mapping
   - **Key Files:**
     - `KNW_RC_BMA-Code-of-Practice_2025-12-02.md` - BMA Code of Practice (PRIMARY)
     - `KNW_RC_BMA-Statement-of-Principles_2025-12-02.md` - BMA Statement of Principles (PRIMARY)
     - `REF_RC_BMA-Digital-Asset-Business-Act.md` - Primary legislation for digital asset businesses
     - `REF_RC_BMA-Custody-Rules.md` - Custody-specific rules and requirements
     - `REF_RC_BMA-Custody-Code-of-Practice.md` - Custody operational standards
     - `REF_RC_BMA-Cyber-Risk-Management.md` - Operational cyber risk requirements
     - `REF_RC_BMA-Investment-Business-Act.md` - Investment business framework
     - `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - XBTO Code of Practice Obligations
     - `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - XBTO AML/CFT/PF Policy
     - `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - XBTO Risk Management Framework
   - **Why Required:** Core BMA regulatory knowledge for compliance guidance

2. **All System** (MANDATORY)
   - **Purpose:** System-level behavioral and communication standards
   - **Key Files:**
     - `KNW_System_Communication-and-Behavior-Standards_2025-11-20.md` - System standards (all assistants)
     - `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants)
   - **Why Required:** Ensures consistent tone, behavior, and regulatory compliance knowledge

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
- **Regulatory Update Notifications:** Workflow that notifies employees when BMA regulations are updated (low priority)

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
- Enables clarification questions ("Can you clarify section 15?")

---

## Related Documents

- `Instructions_Cassidy_RC_Regulatory-BMA-Assistant_v1_2025-12-02.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)

---

**End of PRD**


