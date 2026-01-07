**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: Marketing (Daniela Di Noi / David Dos Santos)  
**Status**: Final

---

## Executive Summary

**What:** Business & Brand Assistant that retrieves and shares company information, strategic priorities, and approved brand materials verbatim from the XBTO Business & Brand Knowledge Base.

**Why:** Employees need instant access to approved company info, messaging, and brand assets. Manual lookup is slow and risks using outdated or unapproved content. This assistant provides instant, verbatim retrieval of approved content.

**Impact:** 90% reduction in lookup time, 100% accuracy (verbatim retrieval), zero content invention, consistent brand messaging across all employees.

---

## Objective

**What we're building:**

XBTO Business & Brand Assistant that retrieves and shares company information, strategic priorities, and approved brand materials verbatim from the XBTO Business & Brand Knowledge Base. The assistant does not create, rewrite, interpret, or paraphrase—it is a reference library, not a content creator.

**Why:**

Employees need instant access to approved company info, messaging, and brand assets. Manual lookup is slow (2-5 minutes per request) and risks using outdated or unapproved content. The assistant provides instant, verbatim retrieval of approved content with zero content invention.

---

## Problem Statement

**Current state:**

- Employees manually look up company info in various sources (2-5 minutes per request)
- Risk of using outdated or unapproved content
- Inconsistent messaging across employees
- No single source of truth for brand assets

**Impact:**

- Slow information access (delays in client communications, proposals, presentations)
- Inconsistent brand messaging (different employees may use different wording)
- Risk of using unapproved content (compliance and brand risk)
- Time drain on employees (manual lookup prevents faster work)

---

## Solution

Develop a Cassidy-based Business & Brand Assistant that:

1. **Retrieves content verbatim:**
   - Returns approved text exactly as written in knowledge base
   - No creation, rewriting, interpretation, or paraphrasing
   - Acts as reference library, not content creator

2. **Routes intelligently:**
   - Routes HR questions to HR People & Culture Assistant
   - Routes compliance questions to Risk & Compliance Assistant
   - Routes client operations to CS assistants

3. **Ensures accuracy:**
   - Never invents company facts
   - Routes to Marketing/Design when content not found
   - Cites source document for every response

**Architecture:** Pure knowledge retrieval assistant with intelligent routing. No external tools required.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Step Process:** Intent Detection → Knowledge Search → Verbatim Retrieval

### Workflow Diagram (Quick Scan)

```
[User Input: Company Info Request]
    ↓ [Intent Detection]
[Knowledge Search by Priority]
    ↓ [First Complete Match]
[Verbatim Content Return]
    ↓ [Source Citation]
[Final Output: Approved Content]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request for company info, messaging, or brand assets
- **Process:** Assistant receives request from employee
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Identify Intent**
- **Input:** Raw request text
- **Process:**
  - Detects what they're asking for (Company info, Messaging/Voice, Brand assets, Strategic priorities, Corporate structure, Other assistants)
  - Identifies if routing needed (HR, Compliance, CS, BD)
- **Output:** Intent category + routing decision
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects intent)

**Step 3: Search Knowledge by Priority**
- **Input:** Intent category
- **Process:**
  - Searches in exact order: Company Overview & Strategy → Messaging & Voice → Visual Identity → Executive Bios → Corporate Structure
  - Stops at first complete match
- **Output:** Relevant knowledge file + section
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant searches knowledge base)

**Step 4: Return Content Verbatim**
- **Input:** Relevant knowledge file + section
- **Process:**
  - Retrieves approved text exactly as written
  - Formats with natural lead-in and source citation
  - For messaging: presents in quotation marks with source
  - For brand assets: provides filename + location reference
- **Output:** Verbatim approved content with source citation
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant retrieves and formats)

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides request)

**Automated Steps:** Steps 2-4 (intent detection, knowledge search, verbatim retrieval)

**Total Time:** ~20 seconds per request (from request to approved content)

**Time Savings:** 90% reduction in lookup time (2-5 minutes → 20 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing Business & Brand files)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company history, business lines, products, services, regulatory facts
- `KNW_BU_Strategic-Priorities.md` - Company strategic priorities, operating pillars, 2025 focus areas
- `KNW_BU_Corporate-Structure.md` - Legal entities, licensing, organizational structure
- `KNW_MK_Messaging-Framework.md` - Approved taglines, company descriptions, boilerplates
- `KNW_MK_Tone-of-Voice.md` - Brand voice guidelines, writing standards
- `KNW_MK_Visual-Identity.md` - Brand guidelines, logo usage, design standards
- `KNW_MK_Executive-Bios.md` - Leadership team bios, approved bio text
- `KNW_MK_XBTO-Copilots-and-Resources.md` - Directory of all assistants and copilots

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Verbatim retrieval only (no creation, rewriting, interpretation, paraphrasing)
- Intent detection (Company info, Messaging/Voice, Brand assets, Strategic priorities, Corporate structure)
- Intelligent routing (HR → HR Assistant, Compliance → Compliance Assistant, etc.)
- Source citation (every response must cite source document)
- Zero content invention (route to Marketing/Design when content not found)

**Should have:**

- First interaction protocol (proactive guidance for new users)
- Common requests quick reference (frequently asked items)

---

## Architecture

**Type:** Pure knowledge retrieval assistant with intelligent routing

**Components:**
1. **Intent Detection Engine** - Detects what user is asking for
2. **Routing Logic** - Handoff rules for HR, Compliance, CS, BD questions
3. **Knowledge Retrieval** - Business & Brand corpus search
4. **Response Generator** - Verbatim content output with source citation

**Integration Points:**
- HR People & Culture Assistant (for HR, benefits, employee policies)
- Risk & Compliance Assistant (for compliance, regulatory, AML, SOPs)
- CS Onboarding / CS Client Servicing Assistants (for operational client workflows)
- BD Trainee Assistant (for BD-specific onboarding)

---

## Key Features

1. **Verbatim Retrieval**
   - Returns approved content exactly as written
   - No creation, rewriting, interpretation, or paraphrasing
   - Acts as reference library, not content creator

2. **Intelligent Routing**
   - Routes HR questions to HR People & Culture Assistant
   - Routes compliance questions to Risk & Compliance Assistant
   - Routes client operations to CS assistants
   - Routes BD questions to BD Trainee Assistant

3. **Source Citation**
   - Every response cites source document
   - Format: "Source: [Document Name] – [Section]"
   - Enables traceability and verification

4. **First Interaction Protocol**
   - Proactive guidance for new users
   - Offers options: Company info, Brand assets, Messaging, Other assistants
   - Provides immediate value (content, not just questions)

---

## Anti-Patterns

- ❌ **Never create or paraphrase content** (return approved text verbatim only)
- ❌ **Never use web search** (knowledge base only)
- ❌ **Never mix or rewrite sources** (one source per response)
- ❌ **Never invent company facts** (route to Marketing/Design if not found)
- ❌ **Never skip source citation** (every response must cite source document)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

None initially (manual usage is sufficient for reference library use case)

**Future Consideration:**
- **Slack Integration:** If employees want to query assistant in Slack
- **Email Integration:** If automated brand asset retrieval workflow is implemented

---

## Expected Impact

**Immediate (Week 1):**
- 90% reduction in lookup time (2-5 minutes → 20 seconds)
- 100% accuracy (verbatim retrieval ensures approved content only)
- Zero content invention (assistant never creates or paraphrases)

**Short-term (Months 1-3):**
- Consistent brand messaging (all employees use same approved content)
- Faster client communications (instant access to approved messaging)
- Reduced brand risk (zero unapproved content usage)

**Medium-term (Months 4-6):**
- Employee efficiency improvement (more time for strategic work)
- Knowledge base quality improvement (gaps identified and filled)
- Brand consistency across all touchpoints

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <20 seconds per request (target: 90% of requests)
2. **Citation Accuracy:** 100% of responses cite source document
3. **Content Invention:** 0% (zero instances of created or paraphrased content)
4. **Routing Accuracy:** 95% correct routing (HR → HR Assistant, Compliance → Compliance Assistant)
5. **User Satisfaction:** 4.5/5 average rating from employees

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_BU_Business-and-Brand-Assistant_v1_2025-11-25.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/BU_Business/BU_Business-and-Brand-Assistant/Cassidy/`

**Character Count:** ~4,500 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** Claude 3.5 Sonnet

**Rationale:**
- **Task Profile:** Simple retrieval + routing (no complex reasoning needed)
- **Speed vs. Quality:** 3.5 Sonnet is faster than 4.5 Sonnet for simple retrieval tasks
- **Cost Efficiency:** Lower cost for reference library use case (no complex reasoning required)
- **Quality Sufficient:** 3.5 Sonnet provides excellent retrieval accuracy for verbatim content

**Alternative:** GPT-4o if speed is critical (faster inference, but Claude 3.5 Sonnet recommended for quality)

**Testing Plan:** Build with Claude 3.5 Sonnet; test retrieval accuracy and routing logic. If speed is insufficient, test GPT-4o side-by-side.

---

### Temperature

**Setting:** 0.2

**Rationale:**
- **Verbatim Retrieval:** Very low temperature ensures exact content retrieval (no creative interpretation)
- **Consistency:** Ensures same request always gets same response (critical for brand consistency)
- **Citation Accuracy:** Low temperature reduces risk of hallucinating citations or inventing content

**Note:** Higher temperature would risk content invention or inconsistent retrieval. Lower temperature (0.1) would be too rigid for natural language understanding.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **BU Business** (MANDATORY)
   - **Purpose:** Business knowledge, company overview, strategic priorities
   - **Key Files:**
     - `KNW_BU_About-XBTO-and-Products.md`
     - `KNW_BU_Strategic-Priorities.md`
     - `KNW_BU_Corporate-Structure.md`
   - **Why Required:** Core business knowledge for company info retrieval

3. **MK Marketing** (MANDATORY)
   - **Purpose:** Marketing knowledge, messaging, brand assets
   - **Key Files:**
     - `KNW_MK_Messaging-Framework.md`
     - `KNW_MK_Tone-of-Voice.md`
     - `KNW_MK_Visual-Identity.md`
     - `KNW_MK_Executive-Bios.md`
     - `KNW_MK_XBTO-Copilots-and-Resources.md`
   - **Why Required:** Marketing knowledge for messaging and brand asset retrieval

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

None required (pure knowledge retrieval assistant)

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information in knowledge base, verbatim retrieval only)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **Workflows:** Not needed initially (manual usage is sufficient)
- **HubSpot Beta:** Not needed (no CRM integration required)

**Future Consideration:**
- **Web Search:** Not recommended (would violate verbatim retrieval principle)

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

**Not Recommended:** Verbatim retrieval is natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (employees can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables clarification questions ("Can you provide the long-form version?")

---

## Related Documents

- `Instructions_Cassidy_BU_Business-and-Brand-Assistant_v1_2025-11-25.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-25**: Initial instructions created (Cassidy port from CustomGPT)

---

**End of PRD**

