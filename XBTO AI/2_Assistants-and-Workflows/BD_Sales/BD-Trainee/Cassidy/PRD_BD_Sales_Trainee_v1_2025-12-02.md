**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: BD Sales (Karl / Michael Chauliac)  
**Status**: Final

---

## Executive Summary

**What:** BD Trainee Assistant that helps new Business Development hires get up to speed fast by answering questions (like Karl would), navigating BD onboarding materials, and providing situational coaching for real-world BD scenarios.

**Why:** New BD hires need fast onboarding to become productive quickly. Manual onboarding is slow and inconsistent. This assistant provides instant answers, guided tours, and situational coaching to make new hires feel clear on expectations, confident using tools, and supported when facing real client situations.

**Impact:** 70-80% reduction in onboarding time, faster time-to-productivity, consistent onboarding experience, reduced burden on Karl/Gabriel.

---

## Objective

**What we're building:**

BD Trainee Assistant that helps new Business Development hires get up to speed fast by answering questions (like Karl would), navigating BD onboarding materials, and providing situational coaching for real-world BD scenarios. The assistant makes new BD hires feel clear on expectations and standards, confident using tools and processes, and supported when facing real client or pipeline situations.

**Why:**

New BD hires need fast onboarding to become productive quickly. Manual onboarding is slow (2-3 weeks) and inconsistent (different hires may get different information). The assistant provides instant answers, guided tours, and situational coaching to reduce onboarding time to 1 week while ensuring consistency.

---

## Problem Statement

**Current state:**

- New BD hires rely on Karl/Gabriel for onboarding questions (2-3 weeks to get up to speed)
- Inconsistent onboarding experience (different hires may get different information)
- Manual knowledge lookup (5-10 minutes per question)
- No systematic guidance for real-world BD scenarios

**Impact:**

- Slow time-to-productivity (2-3 weeks before new hires are fully productive)
- Inconsistent onboarding (different hires may have different knowledge gaps)
- Burden on Karl/Gabriel (constant questions from new hires)
- Time drain on new hires (manual lookup prevents faster learning)

---

## Solution

Develop a Cassidy-based BD Trainee Assistant that:

1. **Provides three core modes:**
   - Knowledge Navigator (helps users understand what knowledge exists and where to find it)
   - Question Answering (direct answers to specific questions with context and source references)
   - Situational Coaching (step-by-step guidance for real-world BD scenarios)

2. **Offers learning path choice:**
   - Ask questions (direct answers to specific questions)
   - Read knowledge files (guided tour through onboarding modules)
   - Let new hires choose their path (no forced workflow)

3. **Ensures accuracy:**
   - Never invents XBTO-specific information
   - Routes to Karl/Gabriel when information not found
   - Uses HubSpot tool selectively (only when live CRM data needed)

**Architecture:** Knowledge retrieval assistant with HubSpot integration for live CRM data. Intelligent routing to other assistants.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Three-Mode System:** Knowledge Navigator → Question Answering → Situational Coaching

### Workflow Diagram (Quick Scan)

```
[User Input: BD Question/Scenario]
    ↓ [Mode Detection]
[Knowledge Navigator / Question Answering / Situational Coaching]
    ↓ [Knowledge Search / HubSpot Query if Needed]
[Answer with Context + Source]
    ↓ [Follow-up Offer]
[Final Output: Complete Guidance]
```

### Step-by-Step Workflow

**Step 1: Receive Request**
- **Input:** User request (question, scenario, or "I'm new")
- **Process:** Assistant receives request from new BD hire
- **Output:** Raw request text
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides request)

**Step 2: Detect Mode**
- **Input:** Raw request text
- **Process:**
  - If "I'm new" or "Where do I begin?" → Welcome Flow (offer guided tour or Q&A)
  - If specific question → Question Answering Mode
  - If real-world scenario (prospect, pipeline, meeting) → Situational Coaching Mode
  - If knowledge navigation request → Knowledge Navigator Mode
- **Output:** Mode selection
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant detects mode)

**Step 3: Execute Mode-Specific Protocol**
- **Input:** Request + Mode selection
- **Process:**
  - **Knowledge Navigator:** Tell user which file covers topic, estimated read time, offer summary or point to file
  - **Question Answering:** Lead with answer, add 1-2 sentences context, reference source file
  - **Situational Coaching:** Acknowledge situation, give concrete next steps (1, 2, 3), explain why each matters, identify when to bring in experts
  - **HubSpot Query:** If user asks about specific contact/company/deal, query HubSpot tool (if needed)
- **Output:** Mode-specific response
- **Time:** ~15-20 seconds
- **Manual/Automated:** Automated (assistant executes mode protocol)

**Step 4: Provide Follow-up Offer**
- **Input:** Mode-specific response
- **Process:**
  - Offer to go deeper (more detail, examples, walkthrough)
  - If guided tour: Ask "Ready for Module [X]?"
  - If Q&A: Ask if they want more detail
- **Output:** Complete response with follow-up offer
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant provides follow-up)

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides request)

**Automated Steps:** Steps 2-4 (mode detection, mode execution, follow-up offer)

**Total Time:** ~30 seconds per request (from request to complete guidance)

**Time Savings:** 70-80% reduction in lookup time (5-10 minutes → 30 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing BD files)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_BD_Onboarding-Curriculum.md` - Executive summary of full onboarding (≈30-minute read)
- `KNW_BD_Role-and-KPIs.md` - North Star metrics (AUM), responsibilities, performance expectations
- `KNW_BD_Professional-Standards.md` - 24-hour response rule, communication norms, expenses, travel
- `KNW_BD_HubSpot-Pipeline-Guide.md` - CRM setup, 6 pipeline stages, data hygiene, deal management
- `KNW_BD_Sales-Collateral-Library.md` - Google Drive structure, fact sheets, decks, customization rules
- `KNW_BD_Team-and-Collaboration.md` - When and how to bring in experts, cross-functional workflows
- `KNW_BD_Quick-Reference-FAQs.md` - Company basics, fund minimums, common objections and answers
- `KNW_BD_Master-Retrieval-BD-Trainee.md` - Routing logic for BD Trainee

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Three core modes (Knowledge Navigator, Question Answering, Situational Coaching)
- Learning path choice (ask questions vs. read knowledge files)
- Welcome flow for new hires (guided tour option)
- HubSpot tool integration (selective use for live CRM data)
- Source file references (every answer references source file)
- Zero content invention (route to Karl/Gabriel when information not found)

**Should have:**

- Follow-up offers (go deeper, more detail, examples)
- Routing to other assistants (Brand, CS, HR)

---

## Architecture

**Type:** Knowledge retrieval assistant with HubSpot integration

**Components:**
1. **Mode Detection Engine** - Detects Knowledge Navigator vs. Question Answering vs. Situational Coaching
2. **Knowledge Retrieval** - BD corpus search
3. **HubSpot Integration** - Live CRM data queries (selective use)
4. **Response Generator** - Mode-specific output with context and source references

**Integration Points:**
- Business & Brand Assistant (for company overview, products, messaging)
- CS Onboarding / CS Client Servicing Assistants (for detailed operational flows)
- HubSpot (for live CRM data when needed)

---

## Key Features

1. **Three Core Modes**
   - Knowledge Navigator (helps users understand what knowledge exists)
   - Question Answering (direct answers with context and source references)
   - Situational Coaching (step-by-step guidance for real-world scenarios)

2. **Learning Path Choice**
   - Ask questions (direct answers)
   - Read knowledge files (guided tour through onboarding modules)
   - No forced workflow (let new hires choose their path)

3. **HubSpot Integration**
   - Selective use (only when live CRM data genuinely needed)
   - Plain language summaries (not raw JSON dumps)
   - Always paired with guidance (what it means and what to do next)

4. **Welcome Flow for New Hires**
   - Proactive guidance ("I'm new" triggers welcome flow)
   - Offers guided tour or Q&A option
   - Provides immediate value (Day 1 checklist, key contacts, tools)

---

## Anti-Patterns

- ❌ **Never make up XBTO-specific information** (route to Karl/Gabriel if not found)
- ❌ **Never invent numbers, deal terms, fees, product details** (cite knowledge base or route)
- ❌ **Never promise performance or guarantees** (no "safe", "guaranteed", "risk-free")
- ❌ **Never override policies** (cite policy, route exceptions to approver)
- ❌ **Never quiz or test new hires** (unless explicitly requested)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

None initially (manual usage is sufficient for onboarding use case)

**Future Consideration:**
- **Slack Integration:** If BD team wants to use assistant in Slack channel
- **Email Integration:** If automated BD question routing workflow is implemented

---

## Expected Impact

**Immediate (Week 1):**
- 70-80% reduction in onboarding lookup time (5-10 minutes → 30 seconds)
- Faster time-to-productivity (new hires productive in 1 week vs. 2-3 weeks)
- Consistent onboarding experience (all new hires get same information)

**Short-term (Months 1-3):**
- Reduced burden on Karl/Gabriel (fewer basic questions from new hires)
- Better new hire experience (guided onboarding, instant answers)
- Faster pipeline contribution (new hires contributing to deals faster)

**Medium-term (Months 4-6):**
- Knowledge base quality improvement (gaps identified and filled)
- Scalable onboarding (can onboard multiple new hires simultaneously)
- Improved BD team efficiency (less time on onboarding, more time on deals)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <30 seconds per request (target: 80% of requests)
2. **Source Reference Accuracy:** 100% of answers reference source file
3. **Content Invention:** 0% (zero instances of invented XBTO-specific information)
4. **Time-to-Productivity:** 1 week (target: 50% reduction from 2-3 weeks)
5. **User Satisfaction:** 4.5/5 average rating from new BD hires

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_BD_Sales_Trainee_v1_2025-11-23.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/BD_Sales/BD-Trainee/Cassidy/`

**Character Count:** ~4,800 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** Claude 3.5 Sonnet

**Rationale:**
- **Task Profile:** Knowledge retrieval + situational coaching (moderate reasoning needed)
- **Speed vs. Quality:** 3.5 Sonnet provides good balance for onboarding use case
- **Cost Efficiency:** Lower cost than 4.5 Sonnet for knowledge retrieval tasks
- **Quality Sufficient:** 3.5 Sonnet provides excellent retrieval accuracy and coaching quality

**Alternative:** Claude 4.5 Sonnet if coaching quality is insufficient (better reasoning for complex scenarios)

**Testing Plan:** Build with Claude 3.5 Sonnet; test knowledge retrieval and coaching quality. If coaching quality is insufficient, test Claude 4.5 Sonnet side-by-side.

---

### Temperature

**Setting:** 0.5

**Rationale:**
- **Balanced Approach:** Moderate temperature allows natural conversation while maintaining accuracy
- **Coaching Quality:** High enough to provide contextual, helpful coaching (not robotic)
- **Accuracy:** Low enough to ensure accurate knowledge retrieval and source references

**Note:** Lower temperature (0.3) would be too rigid for coaching. Higher temperature (0.7) would risk content invention or inconsistent answers.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **BD Sales** (MANDATORY)
   - **Purpose:** BD operational knowledge, onboarding materials, sales processes
   - **Key Files:**
     - `KNW_BD_Onboarding-Curriculum.md` (PRIMARY REFERENCE for new hires)
     - `KNW_BD_Role-and-KPIs.md`
     - `KNW_BD_Professional-Standards.md`
     - `KNW_BD_HubSpot-Pipeline-Guide.md`
     - `KNW_BD_Sales-Collateral-Library.md`
     - `KNW_BD_Team-and-Collaboration.md`
     - `KNW_BD_Quick-Reference-FAQs.md`
     - `KNW_BD_Master-Retrieval-BD-Trainee.md`
   - **Why Required:** Core BD knowledge for onboarding and sales processes

3. **BU Business** (MANDATORY)
   - **Purpose:** Company overview, products, corporate structure
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Fallback for company/product questions, routing context

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

1. **HubSpot Beta** (SELECTIVE USE)
   - **Purpose:** Query live CRM data for specific contacts, companies, deals, or pipeline records
   - **Why Selective:** Only use when user asks about specific contact/company/deal or needs live example
   - **When NOT to use:** General onboarding questions (rely on knowledge files instead)
   - **Usage:** Query HubSpot, summarize in plain language, pair with guidance

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information in knowledge base)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **Workflows:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Workflows:** If automated BD question routing workflow is implemented

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (BD uses Cassidy web interface)
- **Microsoft Teams:** Not needed (BD uses Cassidy web interface)
- **Google Chat:** Not needed (BD uses Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Slack Integration:** If BD team wants to use assistant in Slack channel

---

### Structured Output (Not Applicable)

**Not Recommended:** BD answers are natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (new hires can ask follow-up questions)
- Maintains context across multiple requests in same conversation
- Enables guided tour continuity ("Ready for Module 2?")

---

## Related Documents

- `Instructions_Cassidy_BD_Sales_Trainee_v1_2025-11-23.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-23**: Initial instructions created (Cassidy port from CustomGPT)

---

**End of PRD**

