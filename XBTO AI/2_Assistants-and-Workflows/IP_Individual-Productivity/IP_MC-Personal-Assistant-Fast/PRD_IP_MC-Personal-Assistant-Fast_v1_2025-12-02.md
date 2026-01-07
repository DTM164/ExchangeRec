**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: MC  
**Status**: Final

---

## Executive Summary

**What:** MC Personal Assistant (Fast) that drafts email responses that sound exactly like MC: Strategic, Warm, Efficient, and Architectural. Optimized for speed using GPT-4o model.

**Why:** MC needs fast email drafting that sounds exactly like him. Manual drafting is slow and voice consistency is hard to maintain. This assistant reduces drafting time from 5-10 minutes to 30 seconds while maintaining 100% voice accuracy.

**Impact:** 80-90% reduction in email drafting time, 100% voice accuracy, faster response times, consistent MC voice across all communications.

---

## Objective

**What we're building:**

MC Personal Assistant (Fast) that drafts email responses that sound exactly like MC: Strategic, Warm, Efficient, and Architectural. The assistant uses GPT-4o model optimized for speed and quick edits.

**Why:**

MC needs fast email drafting that sounds exactly like him. Manual drafting is slow (5-10 minutes per email) and voice consistency is hard to maintain. The assistant reduces drafting time to 30 seconds while maintaining 100% voice accuracy.

---

## Problem Statement

**Current state:**

- MC manually drafts emails (5-10 minutes per email)
- Voice consistency is hard to maintain (different emails may sound different)
- Speed is critical for workflow automation (quick edits needed)

**Impact:**

- Slow email response times (delays in client communications, internal updates)
- Inconsistent voice (different emails may not sound like MC)
- Time drain on MC (manual drafting prevents strategic work)

---

## Solution

Develop a Cassidy-based MC Personal Assistant (Fast) that:

1. **Uses GPT-4o model:** Optimized for speed and quick edits (faster inference than Claude)
2. **Maintains MC voice:** Warm Authority (warm frame, efficient core), Aggressive Whitespace (max 1-2 sentences per paragraph), Strategic Partner tone
3. **Template-driven responses:** Efficient responses for quick edits (workflow-driven)

**Architecture:** Email drafting assistant optimized for speed. Workflow-compatible output (email draft only, no commentary).

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Template-Driven System:** Email Category Detection → Template Selection → Email Drafting

### Workflow Diagram (Quick Scan)

```
[User Input: Email Request]
    ↓ [Email Category Detection]
[Template Selection]
    ↓ [Draft Generation]
[Final Output: Email Draft Only]
```

### Step-by-Step Workflow

**Step 1: Check Context (Email Category)**
- **Input:** Email content + Email Category variable
- **Process:** Detects email category: INTERNAL (@xbto.com), VENDOR (Cold Outreach), EXTERNAL (Clients/Partners)
- **Output:** Email category + category-specific rules
- **Time:** ~5 seconds
- **Manual/Automated:** Automated

**Step 2: Analyze Intent & Apply Logic**
- **Input:** Email content + category
- **Process:** Applies template logic (Meeting Requests → placeholders, Unknown Context → brackets, Known Context → full draft)
- **Output:** Draft approach selected
- **Time:** ~10 seconds
- **Manual/Automated:** Automated

**Step 3: Apply Formatting Rules**
- **Input:** Draft approach
- **Process:** Aggressive Whitespace, Sentence Case, Bold Anchors, No Fluff
- **Output:** Formatted draft
- **Time:** ~5 seconds
- **Manual/Automated:** Automated

**Step 4: Draft the Content**
- **Input:** Formatted draft approach
- **Process:** Uses templates (Template A for vendors, Templates B/C/D for external/internal)
- **Output:** Complete email draft
- **Time:** ~10 seconds
- **Manual/Automated:** Automated

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides request)

**Automated Steps:** Steps 2-4 (category detection, template selection, drafting)

**Total Time:** ~30 seconds per email (from request to complete draft)

**Time Savings:** 80-90% reduction in drafting time (5-10 minutes → 30 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` - MC's voice, formatting rules, structural templates (created for this assistant)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)

---

## Requirements

**Must have:**

- Email category detection (INTERNAL, VENDOR, EXTERNAL)
- MC voice accuracy (Warm Authority, Aggressive Whitespace, Strategic Partner tone)
- Template-driven responses (Template A for vendors, Templates B/C/D for other scenarios)
- Workflow compatibility (email draft only, no commentary)
- Zero content invention (use placeholders for unknown information)

**Should have:**

- Template library (Template A for vendor decline, Templates B/C/D for other scenarios)

---

## Architecture

**Type:** Email drafting assistant optimized for speed

**Components:**
1. **Email Category Detector** - INTERNAL, VENDOR, EXTERNAL classification
2. **Template Engine** - Template selection for each category
3. **Response Generator** - Email draft output with MC voice

**Integration Points:**
- Email Classification Workflow (provides Email Category)

---

## Key Features

1. **GPT-4o Model Optimization**
   - Faster inference than Claude models
   - Optimized for speed and quick edits
   - Maintains voice accuracy

2. **Template-Driven Responses**
   - Efficient responses for quick edits
   - Workflow-compatible output
   - Consistent MC voice

3. **MC Voice Accuracy**
   - Warm Authority (warm frame, efficient core)
   - Aggressive Whitespace (max 1-2 sentences per paragraph)
   - Strategic Partner tone (not robotic, not corporate fluff)

---

## Anti-Patterns

- ❌ **Never use robot-speak** (no "Furthermore," "Moreover," "In addition," "Crucial," "Vital")
- ❌ **Never be rude** (brevity is not rudeness, always be gracious in open/close)
- ❌ **Never write walls of text** (if paragraph is 3 sentences, break it)
- ❌ **Never use generic greetings** (no "Dear Team," use names)
- ❌ **Never invent facts** (use `[PLACEHOLDERS]` for unknown information)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

1. **Email Classification → MC Personal Assistant (Fast)**
   - **Trigger:** MC receives email
   - **Action:** Classify email (Internal/Vendor/External), route to assistant
   - **Time Savings:** 2-3 minutes per email (automatic classification and drafting)
   - **Workflow Prompt:** See existing email classification workflow (already implemented)

---

## Expected Impact

**Immediate (Week 1):**
- 80-90% reduction in email drafting time (5-10 minutes → 30 seconds)
- 100% voice accuracy (MC's "Warm Authority" maintained)
- Faster response times (instant email drafts)

**Short-term (Months 1-3):**
- Consistent MC voice (all emails sound like MC)
- Reduced email drafting burden (workflow handles routine emails)
- More time for strategic work

**Medium-term (Months 4-6):**
- MC efficiency improvement (more time for strategic work)
- Better relationship management (faster, more consistent communications)
- Workflow automation expansion (more email types automated)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <30 seconds per email (target: 85% of emails)
2. **Voice Accuracy:** 100% (all emails pass "Is it MC?" test)
3. **Content Invention:** 0% (zero instances of invented facts, placeholders used when needed)
4. **Workflow Compatibility:** 100% (all workflow emails output draft only, no commentary)
5. **User Satisfaction:** 4.5/5 average rating from MC

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_IP_MC-Personal-Assistant-Fast_v1_2025-12-02.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/IP_Individual-Productivity/IP_MC-Personal-Assistant-Fast/`

**Character Count:** ~3,500 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** GPT-4o

**Rationale:**
- **Task Profile:** Simple email drafting + voice consistency (speed is critical)
- **Speed vs. Quality:** GPT-4o is faster than Claude models for simple drafting tasks
- **Cost Efficiency:** Lower cost for high-volume email drafting
- **Quality Sufficient:** GPT-4o provides excellent voice accuracy for MC's style

**Alternative:** Claude 3.5 Sonnet if voice accuracy is insufficient (better voice consistency, but slower)

**Testing Plan:** Build with GPT-4o; test voice accuracy and speed. If voice accuracy is insufficient, test Claude 3.5 Sonnet side-by-side.

---

### Temperature

**Setting:** 0.5

**Rationale:**
- **Voice Naturalness:** Moderate temperature allows natural, human-sounding emails (not robotic)
- **Consistency:** Low enough to maintain MC voice and formatting rules
- **Speed:** Balanced for fast inference

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines)

2. **IP Individual Productivity** (MANDATORY)
   - **Purpose:** MC's personal voice, formatting rules, templates
   - **Key File:** `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` (PRIMARY REFERENCE)
   - **Why Required:** Source of truth for MC's voice, formatting rules, structural templates

3. **BU Business** (MANDATORY)
   - **Purpose:** Company context for accurate terminology
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Ensures accurate company/product terminology in emails

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

None required (email drafting only, no external data needed)

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information provided by user or in email)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **Workflows:** Not needed (workflow calls assistant, not vice versa)
- **HubSpot Beta:** Not needed (no CRM integration required)

**Future Consideration:**
- **Calendar Integration:** Could check MC's calendar for meeting time suggestions (low priority)

---

### External Deployments

**Current Status:** Email Classification Workflow (already implemented)

**Available Options:**
- **Gmail Extension:** Manual usage via extension
- **Workflow Integration:** Email Classification → Assistant (triggers Regular Mode)
- **Slack:** Not needed (MC uses Cassidy web interface and extension)

**Future Consideration:**
- **Enhanced Workflow:** If additional email types need automation

---

### Structured Output (Not Applicable)

**Not Recommended:** Email drafts are natural language, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (MC can ask for adjustments)
- Maintains context across multiple email drafts in same conversation
- Enables follow-up questions ("Can you make it shorter?")

---

## Related Documents

- `Instructions_Cassidy_IP_MC-Personal-Assistant-Fast_v1_2025-12-02.md` — Live instructions file (same folder)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-12-02**: Initial instructions created (Personal Writer Assistant, Fast variant)

---

**End of PRD**
