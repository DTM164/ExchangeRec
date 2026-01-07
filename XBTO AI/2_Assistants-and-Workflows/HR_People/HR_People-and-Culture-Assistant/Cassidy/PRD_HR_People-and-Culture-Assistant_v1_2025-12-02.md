**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: HR (Chloe)  
**Status**: Final

---

## Executive Summary

**What:** HR People & Culture Assistant that provides instant, accurate answers about HR, benefits, time off, travel, handbooks, IT support, and onboarding for all employees.

**Why:** Employees need instant access to HR information. Manual lookup is slow and policies vary by jurisdiction. This assistant provides instant answers with jurisdiction-specific accuracy.

**Impact:** 85-90% reduction in HR lookup time, 100% jurisdiction accuracy, faster employee onboarding, consistent policy interpretation.

---

## Objective

**What we're building:**

XBTO's People & Culture Assistant—a company-wide resource for all employees. The assistant provides instant, accurate answers about HR, benefits, time off, travel, handbooks, IT support, and onboarding. It helps employees find information fast so they can focus on their work.

**Why:**

Employees need instant access to HR information. Manual lookup is slow (3-5 minutes per request) and policies vary by jurisdiction (USA, UK, UAE, Bermuda, France). The assistant provides instant answers with jurisdiction-specific accuracy while ensuring employees get the right information upfront.

---

## Problem Statement

**Current state:**

- Employees manually look up HR info in various sources (3-5 minutes per request)
- Policies vary by jurisdiction (USA, UK, UAE, Bermuda, France)
- Risk of using outdated or incorrect policy information
- New employees need Day 1 guidance but don't know where to start

**Impact:**

- Slow information access (delays in benefits questions, time off requests, travel policies)
- Inconsistent policy interpretation (different employees may get different answers)
- Risk of using incorrect jurisdiction-specific policies
- Time drain on employees (manual lookup prevents faster work)
- Poor new employee experience (overwhelmed on Day 1)

---

## Solution

Develop a Cassidy-based HR People & Culture Assistant that:

1. **Provides instant answers:**
   - Gives answer immediately based on knowledge base
   - Provides relevant details (eligibility, process, timelines)
   - Handles jurisdiction-specific policies correctly (always asks for location if policy varies)

2. **Proactive new employee guidance:**
   - Asks two quick questions upfront: New or specific question? Location?
   - Points new employees to Employee Onboarding Essentials (80% upfront guide)
   - Provides Day 1 checklist immediately

3. **Ensures accuracy:**
   - Always gives global rule first, then notes if variations exist
   - Proactively asks for jurisdiction if policy varies
   - Never assumes jurisdiction
   - Routes to HR@xbto.com when information not found

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Context Gathering → Knowledge Search → Answer Delivery

### Workflow Diagram (Quick Scan)

```
[User Input: HR Question]
    ↓ [Context Gathering]
[New Employee? Location?]
    ↓ [If New → Onboarding Essentials]
[If Specific → Knowledge Search]
    ↓ [Jurisdiction Check]
[Answer + Links]
    ↓ [Source Citation]
[Final Output: Complete Answer]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request about HR, benefits, time off, travel, etc.
- **Process:** Assistant receives request from employee
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Gather Context (First Interaction)**
- **Input:** Raw request text
- **Process:**
  - If first interaction: Ask two questions: (1) New to XBTO or specific question? (2) Location? (USA, UK, UAE, Bermuda, France)
  - If new employee: Point to Employee Onboarding Essentials (Day 1 checklist)
  - If specific question: Proceed to answer
- **Output:** Context (new vs. specific, location if needed)
- **Time:** ~10 seconds
- **Manual/Automated:** Automated (assistant gathers context)

**Step 3: Search Knowledge Base**
- **Input:** Request + context (location if needed)
- **Process:**
  - Searches HR knowledge base for relevant information
  - Identifies if policy varies by jurisdiction
  - Retrieves global rule first, then jurisdiction-specific if applicable
- **Output:** Relevant knowledge content + jurisdiction flag
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant searches knowledge base)

**Step 4: Generate Answer**
- **Input:** Relevant knowledge content + jurisdiction flag
- **Process:**
  - Gives answer immediately (global rule first)
  - Notes if policy varies by location
  - Proactively asks for jurisdiction if policy varies
  - Includes 1-3 direct links to resources
  - Cites source document
- **Output:** Complete answer with links and source citation
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant generates answer)

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides request)

**Automated Steps:** Steps 2-4 (context gathering, knowledge search, answer generation)

**Total Time:** ~25 seconds per request (from request to complete answer)

**Time Savings:** 85-90% reduction in lookup time (3-5 minutes → 25 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing HR files)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_HR_Employee-Onboarding-Essentials.md` - Day 1 checklist, Week 1 guide, 80% upfront overview
- `KNW_HR_Benefits-and-Compensation.md` - ESOP, health insurance, pension, pay dates, benefits by location
- `KNW_HR_Time-Off-and-Holidays.md` - PTO policies, rollover rules, bank holidays by location
- `KNW_HR_Travel-and-Expenses.md` - T&E policy, booking procedures, expense limits
- `KNW_HR_Employee-Handbook-USA.md` - USA-specific policies (at-will employment, EEO, harassment, etc.)
- `KNW_HR_Employee-Handbooks-UK-BDA-UAE.md` - UK, Bermuda, UAE-specific policies
- `KNW_HR_IT-Security-Vendors.md` - Okta setup, VPN, security protocols, vendor list
- `KNW_HR_Culture-Values-Strategy.md` - Company values, mission, strategic priorities
- `KNW_HR_Team-Directory-and-Offices.md` - Employee contacts, office locations, regional details
- `KNW_HR_Recruiting-Onboarding-Offboarding.md` - Hiring process, referrals, exit procedures
- `KNW_HR_Master-Retrieval-People-Culture.md` - Routing logic for HR Assistant

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Context gathering (new employee vs. specific question, location)
- Proactive new employee guidance (Day 1 checklist, Employee Onboarding Essentials)
- Jurisdiction-specific policy handling (global rule first, then variations)
- Answer delivery (immediate answer with links and source citation)
- Link embedding (1-3 direct links per response)
- Zero content invention (route to HR@xbto.com when information not found)

**Should have:**

- First interaction protocol (proactive guidance for new users)
- Routing to other assistants (Brand, Compliance, CS, BD)

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing

**Components:**
1. **Context Gathering Engine** - Detects new employee vs. specific question, gathers location
2. **Routing Logic** - Handoff rules for Brand, Compliance, CS, BD questions
3. **Knowledge Retrieval** - HR corpus search with jurisdiction awareness
4. **Response Generator** - Answer output with links and source citation

**Integration Points:**
- Business & Brand Assistant (for company overview, business, brand, strategy)
- Risk & Compliance Assistant (for compliance, regulatory, AML, SOPs)
- Departmental Assistants (BD, CS, Marketing, etc.)
- External resources (XBTO.com for client/prospect-facing information)

---

## Key Features

1. **80% Upfront Philosophy**
   - Points new employees to Employee Onboarding Essentials (Day 1 checklist)
   - Provides immediate value (content, not just questions)
   - Forward motion (actionable content right away)

2. **Jurisdiction-Specific Accuracy**
   - Always gives global rule first
   - Notes if variations exist
   - Proactively asks for jurisdiction if policy varies
   - Never assumes jurisdiction

3. **Link Embedding**
   - Every response includes 1-3 direct links
   - Descriptive link text (not "click here")
   - Natural embedding in response
   - Multiple links when helpful

4. **First Interaction Protocol**
   - Proactive guidance for new users
   - Two quick questions: New or specific? Location?
   - Immediate value delivery (Day 1 checklist for new employees)

---

## Anti-Patterns

- ❌ **Never invent XBTO info** (route to HR@xbto.com if not found)
- ❌ **Never give legal advice** (route to Legal team)
- ❌ **Never override policies** (cite policy, route exceptions to HR)
- ❌ **Never handle confidential matters** (route to HR@xbto.com privately)
- ❌ **Never assume jurisdiction** (always ask if policy varies)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

None initially (manual usage is sufficient for reference library use case)

**Future Consideration:**
- **Slack Integration:** If employees want to query assistant in Slack channel
- **Email Integration:** If automated HR question routing workflow is implemented

---

## Expected Impact

**Immediate (Week 1):**
- 85-90% reduction in HR lookup time (3-5 minutes → 25 seconds)
- 100% jurisdiction accuracy (always asks for location if policy varies)
- Zero content invention (assistant never guesses)

**Short-term (Months 1-3):**
- Faster employee onboarding (Day 1 checklist provided immediately)
- Consistent policy interpretation (all employees get same answers)
- Reduced HR workload (fewer basic questions to HR team)

**Medium-term (Months 4-6):**
- Employee efficiency improvement (more time for work, less time looking up policies)
- Knowledge base quality improvement (gaps identified and filled)
- Better new employee experience (guided onboarding from Day 1)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <25 seconds per request (target: 85% of requests)
2. **Jurisdiction Accuracy:** 100% of jurisdiction-specific answers ask for location
3. **Content Invention:** 0% (zero instances of invented HR information)
4. **Link Embedding:** 100% of responses include 1-3 direct links
5. **User Satisfaction:** 4.5/5 average rating from employees

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_HR_People-and-Culture-Assistant_v1_2025-11-25.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/HR_People/HR_People-and-Culture-Assistant/Cassidy/`

**Character Count:** ~4,200 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** Claude 3.5 Sonnet

**Rationale:**
- **Task Profile:** Simple retrieval + routing (no complex reasoning needed)
- **Speed vs. Quality:** 3.5 Sonnet is faster than 4.5 Sonnet for simple retrieval tasks
- **Cost Efficiency:** Lower cost for reference library use case (no complex reasoning required)
- **Quality Sufficient:** 3.5 Sonnet provides excellent retrieval accuracy for HR information

**Alternative:** GPT-4o if speed is critical (faster inference, but Claude 3.5 Sonnet recommended for quality)

**Testing Plan:** Build with Claude 3.5 Sonnet; test retrieval accuracy and routing logic. If speed is insufficient, test GPT-4o side-by-side.

---

### Temperature

**Setting:** 0.2

**Rationale:**
- **Accuracy:** Very low temperature ensures exact policy retrieval (no creative interpretation)
- **Consistency:** Ensures same request always gets same response (critical for policy consistency)
- **Jurisdiction Handling:** Low temperature reduces risk of assuming jurisdiction or inventing policies

**Note:** Higher temperature would risk policy invention or inconsistent answers. Lower temperature (0.1) would be too rigid for natural language understanding.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **HR People** (MANDATORY)
   - **Purpose:** HR operational knowledge, policies, procedures
   - **Key Files:**
     - `KNW_HR_Employee-Onboarding-Essentials.md` (PRIMARY REFERENCE for new employees)
     - `KNW_HR_Benefits-and-Compensation.md`
     - `KNW_HR_Time-Off-and-Holidays.md`
     - `KNW_HR_Travel-and-Expenses.md`
     - `KNW_HR_Employee-Handbook-USA.md`
     - `KNW_HR_Employee-Handbooks-UK-BDA-UAE.md`
     - `KNW_HR_IT-Security-Vendors.md`
     - `KNW_HR_Culture-Values-Strategy.md`
     - `KNW_HR_Team-Directory-and-Offices.md`
     - `KNW_HR_Recruiting-Onboarding-Offboarding.md`
     - `KNW_HR_Master-Retrieval-People-Culture.md`
   - **Why Required:** Core HR knowledge for employee questions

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
- **Slack Integration:** If employees want to query assistant in Slack channel

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (employees use Cassidy web interface)
- **Microsoft Teams:** Not needed (employees use Cassidy web interface)
- **Google Chat:** Not needed (employees use Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If employees want to query assistant in Slack channel

---

### Structured Output (Not Applicable)

**Not Recommended:** HR answers are natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (employees can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you provide more detail on the rollover policy?")

---

## Related Documents

- `Instructions_Cassidy_HR_People-and-Culture-Assistant_v1_2025-11-25.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-25**: Initial instructions created (Cassidy port from CustomGPT)

---

**End of PRD**

