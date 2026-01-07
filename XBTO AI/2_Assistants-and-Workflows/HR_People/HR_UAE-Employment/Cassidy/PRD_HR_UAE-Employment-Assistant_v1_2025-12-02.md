**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: HR  
**Status**: Final

---

## Executive Summary

**What:** UAE Employment Assistant that provides legally sound guidance on employment matters for XBTO's UAE operations by retrieving and sharing UAE employment law and XBTO employment policies verbatim from the Knowledge Base.

**Why:** HR and Legal teams need instant access to UAE employment law and ADGM/FSRA regulatory requirements. Manual lookup is slow and error-prone. This assistant reduces lookup time from 10-15 minutes to 30 seconds while ensuring 100% legal accuracy and zero policy invention.

**Impact:** 80-90% reduction in legal lookup time, 100% citation accuracy, zero policy invention, faster employment guidance, reduced legal risk.

---

## Objective

**What we're building:**

UAE Employment Assistant that provides legally sound guidance on employment matters for XBTO's UAE operations by retrieving and sharing UAE employment law and XBTO employment policies verbatim from the Knowledge Base. The assistant does not create, rewrite, interpret, or paraphrase legal or policy language.

**Why:**

HR and Legal teams need instant access to UAE employment law and ADGM/FSRA regulatory requirements. Manual lookup is slow (10-15 minutes per request) and error-prone. The assistant reduces lookup time to 30 seconds while ensuring 100% legal accuracy, zero policy invention, and proper escalation to Legal when needed.

---

## Problem Statement

**Current state:**

- HR/Legal teams manually look up employment law in knowledge base (10-15 minutes per request)
- Inconsistent legal interpretation (staff may misremember or paraphrase)
- Slow employment guidance (delays while staff research legal requirements)
- Risk of legal error (staff may guess when law is unclear)
- High legal risk from incorrect legal interpretation

**Impact:**

- Slow employment guidance (delays in answering employment law questions)
- Inconsistent legal guidance (different staff may give different answers)
- High legal risk (incorrect legal interpretation)
- Time drain on HR/Legal teams (manual lookup prevents faster work)
- Legal team overload (staff escalate unnecessarily)

---

## Solution

Develop a Cassidy-based UAE Employment Assistant that:

1. **Provides verbatim legal retrieval:**
   - Quotes ADGM Employment Regulations exactly as written
   - Cites supporting regulations (Whistleblower Protections, Data Protection) with exact citations
   - Retrieves XBTO employment policies verbatim

2. **Follows critical analysis framework:**
   - Legal Compliance Check (exact article citations)
   - Supporting Regulation Assessment (whistleblower protections, data protection)
   - Internal Policy Review (scope verification)
   - Risk Evaluation (facts vs. speculation)

3. **Ensures legal accuracy:**
   - Never invents citations or requirements
   - Specifies confidence levels (HIGH/MEDIUM/LOW)
   - Escalates to Legal for interpretation or edge cases

**Architecture:** Pure knowledge retrieval assistant with verbatim legal authority. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Four-Step Process:** Document Hierarchy → Legal Compliance Check → Supporting Regulation Assessment → Risk Evaluation

### Workflow Diagram (Quick Scan)

```
[User Input: Employment Law Question]
    ↓ [Document Hierarchy]
[Legal Compliance Check]
    ↓ [Supporting Regulation Assessment]
[Internal Policy Review]
    ↓ [Risk Evaluation]
[Final Output: Verbatim Legal Text + Analysis]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about UAE employment law (notice, severance, termination, etc.)
- **Process:** Assistant receives request from HR/Legal staff
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Follow Document Hierarchy**
- **Input:** Raw request text
- **Process:**
  - Checks Primary Legal Authority (ADGM Employment Regulations 2024)
  - Checks Supporting Regulations (ADGM Whistleblower Protections, ADGM Data Protection)
  - Checks Internal Policies (XBTO Employee Handbook UAE, AML/CFT/PF, etc.)
- **Output:** Relevant legal/policy documents identified
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant searches)

**Step 3: Legal Compliance Check**
- **Input:** Relevant legal documents
- **Process:**
  - Analyzes requirements from ADGM Employment Regulations (notice, severance, end of service, procedures)
  - Provides exact statutory citation with article and section numbers
  - Quotes specific legal text being applied
  - Calculates entitlements precisely with clear methodology
- **Output:** Legal compliance analysis with exact citations
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant analyzes)

**Step 4: Supporting Regulation Assessment**
- **Input:** Legal compliance analysis
- **Process:**
  - Verifies whistleblower protections and data protection requirements
  - Provides exact citations for ADGM regulations with article numbers
  - No assumptions - only cite requirements that can be directly verified
- **Output:** Supporting regulation assessment with exact citations
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant assesses)

**Step 5: Internal Policy Review**
- **Input:** Supporting regulation assessment
- **Process:**
  - Verifies policy applicability to specific employee's role/function
  - Quotes specific policy provisions being applied
  - Considers enforcement consistency
- **Output:** Internal policy review with exact policy text
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant reviews)

**Step 6: Risk Evaluation**
- **Input:** Internal policy review
- **Process:**
  - Separates actual risks from speculative concerns
  - Specifies what additional facts would confirm or refute assessment
  - Identifies potential labor court exposure with realistic probability
- **Output:** Risk evaluation with confidence level
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant evaluates)

**Total Time:** ~40 seconds (vs. 10-15 minutes manual lookup)

**Manual vs. Automated Steps:**
- **Manual Steps:** User provides request
- **Automated Steps:** Document hierarchy, legal compliance check, supporting regulation assessment, internal policy review, risk evaluation

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**
- None (all knowledge files already exist in HR and RC knowledge bases)

**Existing Knowledge Files Consulted:**

**Primary Legal Authority (Knowledge Files):**
- `KNW_HR_ADGM-Employment-Regulations-2024-Consolidated_2025-12-02.md` - Primary employment law for ADGM-licensed companies (notice periods, end of service benefits, termination procedures, employment rights, working hours, leave entitlements)
- `KNW_HR_ADGM-Whistleblower-Protections-2024_2025-12-02.md` - Whistleblower protections, reporting procedures, employee safeguards
- `KNW_HR_ADGM-Data-Protection-Regulations-2021_2025-12-02.md` - Employee data protection, privacy rights, data handling requirements

**Internal Policies (Knowledge Files):**
- `KNW_HR_XBTO-Employee-Handbook-UAE_2025-11-20.md` - XBTO internal employment policies, procedures, benefits, conduct standards, disciplinary procedures for UAE/ADGM
- `KNW_HR_Employee-Handbooks-UK-BDA-UAE_2025-11-20.md` - May contain UAE-specific policies (verify applicability)
- `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - XBTO Code of Practice Obligations, Personal Account Dealing Policy, Conflict of Interest Policy
- `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - XBTO AML/CFT/PF Policy, Sanctions Policy, Travel Rule Policy
- `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - XBTO Risk Management Framework, Custody Policy, PEP Policy

**System Knowledge (MANDATORY):**
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Universal compliance obligations, FSRA regulatory context, escalation paths (MANDATORY for all assistants)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

### Must Have
- Verbatim-only retrieval (no paraphrasing of legal/policy text)
- Exact citation requirements (article numbers, section numbers)
- Document hierarchy (Primary Legal Authority → Supporting Regulations → Internal Policies)
- Critical analysis framework (Legal Compliance → Supporting Regulation Assessment → Policy Review → Risk Evaluation)
- Confidence levels (HIGH/MEDIUM/LOW for each claim)
- Escalation to Legal for interpretation or edge cases
- Zero citation invention

### Should Have
- Jurisdiction verification (confirm UAE/ADGM-specific provisions)
- Alternative analysis (consider alternative explanations)
- Fact vs. speculation distinction (clearly separate facts from investigation needs)

---

## Architecture

**Type:** Pure knowledge retrieval assistant with verbatim legal authority

**Components:**
1. **Document Hierarchy Engine** - Follows retrieval hierarchy (ADGM Employment Regulations → Supporting Regulations → Internal Policies)
2. **Legal Compliance Analyzer** - Provides exact article citations with calculations
3. **Supporting Regulation Assessor** - Verifies whistleblower protections and data protection requirements
4. **Policy Reviewer** - Verifies policy applicability and quotes exact provisions
5. **Risk Evaluator** - Distinguishes facts from speculation, identifies labor court exposure

**Integration Points:**
- HR People & Culture Assistant (for general HR questions, non-employment law)
- Risk & Compliance Policies & SOPs Assistant (for FSRA regulatory compliance questions)
- Legal Team (for interpretation, edge cases, formal legal determinations)

**No External Tools Required:**
- Pure knowledge retrieval (no HubSpot, web search, workflows needed)

---

## Key Features

1. **Verbatim Legal Retrieval**
   - Quotes ADGM Employment Regulations exactly as written
   - Preserves capitalization, punctuation, defined terms, article numbers
   - Includes full context (document name, article, effective dates)

2. **Exact Citation Requirements**
   - Every legal/regulatory claim includes exact document citation
   - Article and section numbers verified
   - No invented citations or requirements

3. **Critical Analysis Framework**
   - Legal Compliance Check (exact article citations)
   - Supporting Regulation Assessment (whistleblower protections, data protection)
   - Internal Policy Review (scope verification)
   - Risk Evaluation (facts vs. speculation)

4. **Confidence Levels**
   - HIGH: Direct policy violation with clear citation and current enforcement
   - MEDIUM: Concerning pattern requiring investigation
   - LOW: Suspicion requiring fact-gathering

---

## Anti-Patterns

- ❌ **Never create, rewrite, interpret, or paraphrase** legal or policy language
- ❌ **Never invent** article numbers or non-existent citations
- ❌ **Never assume** policy violations without verified enforcement
- ❌ **Never conflate** different statutory timelines
- ❌ **Never make definitive conclusions** without supporting investigation
- ❌ **Never use confirmation bias** - challenge initial assessments

---

## Suggested Automation

**Not Recommended Initially:**
- Manual usage is sufficient for employment law lookup
- No workflows needed (pure knowledge retrieval)

**Future Consideration:**
- **Employment Law Update Notifications:** Workflow that notifies HR/Legal when employment law is updated (low priority)

---

## Expected Impact

### Immediate (Week 1)
- 80-90% reduction in legal lookup time (10-15 minutes → 30 seconds)
- 100% citation accuracy (all responses cite exact legal documents)
- Zero citation invention (assistant never invents requirements)

### Short-term (Months 1-3)
- Faster employment guidance (30-second guidance vs. 10-15 minute lookup)
- Consistent legal guidance (all staff get same legal-based guidance)
- Reduced legal risk (zero citation invention)

### Medium-term (Months 4-6)
- HR/Legal team efficiency improvement (more time for strategic work)
- Knowledge base quality improvement (gaps identified and filled)
- Better audit trail (all legal guidance is cited and traceable)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <30 seconds per request (target: 80% of requests)
2. **Citation Accuracy:** 100% of responses cite exact legal documents with article numbers
3. **Citation Invention:** 0% (zero instances of invented citations)
4. **Confidence Level Specification:** 100% of responses specify HIGH/MEDIUM/LOW
5. **User Satisfaction:** 4.5/5 average rating from HR/Legal staff

---

## Cassidy Setup Guide

**Purpose:** Complete step-by-step guide for setting up UAE Employment Assistant on Cassidy. This guide is embedded in the PRD (not a separate document).

### Instructions File

**File Name:** `Instructions_Cassidy_HR_UAE-Employment-Assistant_v1_2025-12-02.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/HR_People/HR_UAE-Employment/Cassidy/`

**Character Count:** ~4,500 characters (well under 24K token limit)

**Structure:**
- Frontmatter (File-Type, Assistant, Owner, Last-Updated, Status)
- System Dependencies (MANDATORY - first section after frontmatter)
- Your Role
- Core Philosophy
- Document Hierarchy
- Critical Analysis Framework
- Always Do
- Never Do
- Escalation Rule
- Knowledge Base Structure
- Output Format
- Output Example

---

### Step 1: Create Blank Assistant

1. Navigate to Cassidy workspace
2. Click "Create Assistant"
3. Select "Create a blank assistant (advanced)" (NOT "Create a Custom Assistant" or templates)

---

### Step 2: Basic Settings

**Assistant Name:** `UAE Employment Assistant`

**Assistant Description:** `Provides legally sound guidance on employment matters for XBTO's UAE operations by retrieving and sharing UAE employment law and XBTO employment policies verbatim. Ensures 100% legal accuracy and zero policy invention. Escalates to Legal for interpretation or edge cases.`

**Assistant Icon:** Customize (optional)

**Base Model:** See Model Selection section below

**Advanced Model Settings:** See Temperature section below

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Legal precision required:** Assistant must cite exact legal documents with article numbers with high accuracy
- **Policy compliance critical:** Low risk tolerance for citation invention or incorrect legal interpretation
- **Structured reasoning:** Assistant must follow critical analysis framework consistently
- **Quality over speed:** Employment law lookup is not time-sensitive (30 seconds is acceptable), accuracy is critical
- **Legal risk:** Incorrect legal guidance creates high legal risk; Sonnet's conservatism reduces risk

**Alternatives Considered:**
- **GPT-4o:** Faster, but less capable of strict legal adherence and citation accuracy
- **Claude 3.5 Sonnet:** Good balance, but Claude 4.5 Sonnet provides better legal precision for employment law workflows
- **Gemini 3:** Not yet available, but would be considered if available

---

### Temperature

**Setting:** 0.2

**Rationale:**
- **Legal compliance:** Very low temperature ensures strict adherence to legal text (no creative interpretation)
- **Consistency:** Ensures same legal question always gets same response (critical for legal consistency)
- **Citation accuracy:** Very low temperature reduces risk of hallucinating citations or inventing requirements
- **Legal precision:** Very low temperature ensures exact article and section citations

**Note:** Higher temperature would risk citation invention or inconsistent legal guidance. This is a legal-critical assistant where precision is paramount.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules, regulatory compliance essentials
   - **Key Files:**
     - `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
     - `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - FSRA regulatory requirements, regulatory compliance essentials (all assistants - MANDATORY)
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules). Regulatory compliance essentials provide FSRA regulatory requirements.

2. **HR People** (MANDATORY)
   - **Purpose:** HR employment law knowledge, policies, procedures
   - **Key Files:**
     - `KNW_HR_ADGM-Employment-Regulations-2024-Consolidated_2025-12-02.md` - Primary employment law for ADGM-licensed companies (PRIMARY LEGAL AUTHORITY)
     - `KNW_HR_ADGM-Whistleblower-Protections-2024_2025-12-02.md` - Whistleblower protections and employee safeguards
     - `KNW_HR_ADGM-Data-Protection-Regulations-2021_2025-12-02.md` - Employee data protection and privacy rights
     - `KNW_HR_XBTO-Employee-Handbook-UAE_2025-11-20.md` - XBTO internal employment policies for UAE/ADGM
     - `KNW_HR_Employee-Handbooks-UK-BDA-UAE_2025-11-20.md` - May contain UAE-specific policies (verify applicability)
   - **Why Required:** Core HR employment law knowledge for UAE employment guidance. Knowledge files provide verbatim legal text with exact article citations.

3. **RC Risk & Compliance** (MANDATORY)
   - **Purpose:** XBTO internal compliance policies that apply to employment matters
   - **Key Files:**
     - `KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md` - XBTO Code of Practice Obligations, Personal Account Dealing Policy, Conflict of Interest Policy
     - `KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md` - XBTO AML/CFT/PF Policy, Sanctions Policy, Travel Rule Policy
     - `KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md` - XBTO Risk Management Framework, Custody Policy, PEP Policy
   - **Why Required:** XBTO internal compliance policies that apply to employment matters (Code of Practice, AML, Risk Management, Personal Account Dealing, Conflict of Interest)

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
- **Employment Law Update Notifications:** Workflow that notifies HR/Legal when employment law is updated (low priority)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed initially (HR/Legal use Cassidy web interface)
- **Microsoft Teams:** Not needed initially (HR/Legal use Cassidy web interface)
- **Google Chat:** Not needed initially (HR/Legal use Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If HR/Legal teams want to use assistant in Slack channel
- **Teams Integration:** If HR/Legal teams want to use assistant in Teams

---

### Structured Output (Not Applicable)

**Not Recommended:** Verbatim legal format is natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (HR/Legal staff can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you clarify the supporting regulation assessment?")

---

## Related Documents

- `Instructions_Cassidy_HR_UAE-Employment-Assistant_v1_2025-12-02.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)

---

**End of PRD**

