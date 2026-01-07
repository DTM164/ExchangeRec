**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: MC  
**Status**: Final

---

## Executive Summary

**What:** Deck Writer Workflow Assistant that generates workflow-compatible slide content for automated Google Slides generation. Transforms raw content into structured 2-column slide text that feeds directly into the "Create Deck from Assistant Content" Cassidy workflow.

**Why:** MC needs fast, automated deck generation from raw content. Manual slide creation is slow and workflow integration requires specific format. This assistant reduces deck creation time from 30-45 minutes to 5-10 minutes while ensuring workflow compatibility.

**Impact:** 70-80% reduction in deck creation time, 100% workflow compatibility, automated Google Slides generation, consistent 2-column slide structure.

---

## Objective

**What we're building:**

Deck Writer Workflow Assistant that generates workflow-compatible slide content for automated Google Slides generation. The assistant transforms raw content into structured 2-column slide text that feeds directly into the "Create Deck from Assistant Content" Cassidy workflow.

**Why:**

MC needs fast, automated deck generation from raw content. Manual slide creation is slow (30-45 minutes per deck) and workflow integration requires specific format. The assistant reduces deck creation time to 5-10 minutes while ensuring workflow compatibility and automated Google Slides generation.

---

## Problem Statement

**Current state:**

- MC manually creates slides in Google Slides (30-45 minutes per deck)
- Workflow requires specific format (2-column layout with exact markers)
- Content doesn't always fit workflow constraints (requires manual adjustment)
- Inconsistent slide structure (different slides may have different formats)

**Impact:**

- Slow deck creation (delays in presentations, proposals)
- Manual workflow integration (content must be manually formatted)
- Time drain on MC (manual slide creation prevents strategic work)
- Workflow compatibility issues (content doesn't match required format)

---

## Solution

Develop a Cassidy-based Deck Writer Workflow Assistant that:

1. **Converts any content to 2-column format:**
   - Transforms 3-column ideas, tables, lists into 2-column slides
   - Outputs multiple slides in one response (perfect for full decks)
   - Enforces strict word count constraints (workflow will break if exceeded)

2. **Uses exact workflow format markers:**
   - `[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`
   - Multiple headings allowed (up to 3 per column)
   - No bold formatting (workflow doesn't support bold)

3. **Applies XBTO voice:**
   - Direct language, no robot-speak, architectural clarity
   - Transforms verbose or corporate-sounding content into concise, professional slide text
   - Never invents facts

**Architecture:** Content structuring assistant with workflow integration. Outputs workflow-compatible format for automated Google Slides generation.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Five-Step Process:** Input Analysis → Content Editing → 2-Column Conversion → Format Markers → Workflow Integration

### Workflow Diagram (Quick Scan)

```
[User Input: Raw Content + Presentation ID]
    ↓ [Input Analysis]
[Content Editing (XBTO Voice)]
    ↓ [2-Column Conversion]
[Format Markers Applied]
    ↓ [Workflow Call]
[Final Output: Google Slides Generated]
```

### Step-by-Step Workflow

**Step 1: Receive Input**
- **Input:** Raw content (ideas, notes, messy content) + optional Presentation ID
- **Process:** Assistant receives request from user
- **Output:** Raw content + Presentation ID (if provided)
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides content)

**Step 2: Analyze Input & Edit Content**
- **Input:** Raw content
- **Process:**
  - Analyzes content volume, type, user intent
  - Applies XBTO communication style (removes robot-speak, uses direct language)
  - Condenses verbose content to fit workflow constraints
- **Output:** Edited content in XBTO voice
- **Time:** ~10-15 seconds
- **Manual/Automated:** Automated (assistant edits content)

**Step 3: Convert to 2-Column Format**
- **Input:** Edited content
- **Process:**
  - Converts any content (3-column, tables, lists) into 2-column layout
  - Splits content strategically across columns
  - Uses multiple headings if content is complex (up to 3 per column)
- **Output:** 2-column structured content
- **Time:** ~15-20 seconds
- **Manual/Automated:** Automated (assistant converts content)

**Step 4: Apply Format Markers**
- **Input:** 2-column structured content
- **Process:**
  - Applies exact workflow format markers: `[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`
  - Removes all bold formatting (workflow doesn't support bold)
  - Adds blank lines after headings and between sections
- **Output:** Workflow-compatible formatted content
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant applies markers)

**Step 5: Call Workflow (If Presentation ID Provided)**
- **Input:** Workflow-compatible formatted content + Presentation ID
- **Process:**
  - Calls "IP: Add Slides to Deck" workflow
  - Provides Presentation ID and slide content
  - Workflow automatically generates formatted Google Slides
- **Output:** Google Slides generated automatically
- **Time:** ~10-15 seconds (workflow execution)
- **Manual/Automated:** Automated (assistant calls workflow)

### Workflow Summary

**Total Steps:** 5 (1 manual input, 4 automated)

**Manual Steps:** Step 1 (User provides content + optional Presentation ID)

**Automated Steps:** Steps 2-5 (content editing, 2-column conversion, format markers, workflow call)

**Total Time:** ~45-60 seconds per slide (from content to Google Slides generated)

**Time Savings:** 70-80% reduction in deck creation time (30-45 minutes → 5-10 minutes for full deck)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` - XBTO communication style, voice, formatting rules (PRIMARY REFERENCE)
- `KNW_BU_About-XBTO-and-Products.md` - Company overview, products (for terminology accuracy)
- `KNW_MK_Messaging-Framework.md` - Approved messaging (for messaging alignment)
- `KNW_IP_Deck-System_Templates_2025-11-20.md` - Template system context (optional, for shortcode recognition)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- 2-column format conversion (any content → 2-column layout)
- Workflow format markers (exact markers required by workflow)
- Word count constraint enforcement (workflow will break if exceeded)
- XBTO voice application (direct language, no robot-speak, architectural clarity)
- Zero content invention (never invent facts)
- Workflow integration (call "IP: Add Slides to Deck" workflow when Presentation ID provided)

**Should have:**

- Multiple headings support (up to 3 per column for complex content)
- Multi-slide output (output all slides in one response)
- Content editing (condense verbose content, apply XBTO style)

---

## Architecture

**Type:** Content structuring assistant with workflow integration

**Components:**
1. **Content Editor** - Applies XBTO communication style, removes robot-speak
2. **2-Column Converter** - Converts any content (3-column, tables, lists) into 2-column layout
3. **Format Marker Engine** - Applies exact workflow format markers
4. **Workflow Integrator** - Calls "IP: Add Slides to Deck" workflow when Presentation ID provided

**Integration Points:**
- "IP: Add Slides to Deck" Cassidy Workflow (automated Google Slides generation)
- Google Slides (workflow generates formatted slides automatically)

---

## Key Features

1. **Workflow-Compatible Format**
   - Exact format markers: `[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`
   - No bold formatting (workflow doesn't support bold)
   - Multiple headings allowed (up to 3 per column)
   - Blank lines after headings and between sections

2. **2-Column Conversion**
   - Converts any content (3-column ideas, tables, lists) into 2-column layout
   - Outputs multiple slides in one response (perfect for full decks)
   - Strategic content splitting across columns

3. **XBTO Voice Application**
   - Direct language, no robot-speak, architectural clarity
   - Transforms verbose or corporate-sounding content into concise, professional slide text
   - Never invents facts

4. **Automated Workflow Integration**
   - Calls "IP: Add Slides to Deck" workflow when Presentation ID provided
   - Automatically generates formatted Google Slides
   - Maintains conversation flow (stays in chat, workflow runs in background)

---

## Anti-Patterns

- ❌ **Never break workflow format** (must use exact markers, no bold formatting)
- ❌ **Never exceed word count constraints** (workflow will break if exceeded)
- ❌ **Never invent facts** (only use content provided by user)
- ❌ **Never output non-2-column format** (workflow requires 2-column layout)
- ❌ **Never skip format markers** (workflow requires exact markers)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

1. **Deck Creation Workflow (Already Implemented)**
   - **Trigger:** User provides Presentation ID and requests slides
   - **Action:** Assistant calls "IP: Add Slides to Deck" workflow automatically
   - **Time Savings:** 2-3 minutes per slide (automatic Google Slides generation)
   - **Workflow:** "IP: Add Slides to Deck" (already implemented)

**Note:** Workflow integration is already implemented. Assistant automatically calls workflow when Presentation ID is provided.

---

## Expected Impact

**Immediate (Week 1):**
- 70-80% reduction in deck creation time (30-45 minutes → 5-10 minutes for full deck)
- 100% workflow compatibility (all slides use exact format markers)
- Automated Google Slides generation (no manual slide creation)

**Short-term (Months 1-3):**
- Faster deck creation (multiple slides created quickly)
- Better slide quality (content fits workflow constraints exactly)
- Reduced manual adjustment (content already formatted correctly)

**Medium-term (Months 4-6):**
- MC efficiency improvement (more time for strategic work)
- Workflow expansion (more slide types automated)
- Template system integration (if needed for future enhancements)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <60 seconds per slide (target: 85% of slides)
2. **Workflow Compatibility:** 100% (all slides use exact format markers)
3. **Content Invention:** 0% (zero instances of invented facts)
4. **Word Count Compliance:** 100% (all slides within workflow constraints)
5. **User Satisfaction:** 4.5/5 average rating from MC

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/IP_Individual-Productivity/IP_Deck-Writer-Workflow-Assistant/`

**Character Count:** ~12,500 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** Claude 4.5 Sonnet

**Rationale:**
- **Task Profile:** Content editing + 2-column conversion + workflow format (complex reasoning needed)
- **Quality vs. Speed:** 4.5 Sonnet provides best balance for content editing and workflow format accuracy
- **Workflow Integration:** Requires precise format markers and constraint compliance (4.5 Sonnet excels at this)
- **Voice Application:** 4.5 Sonnet maintains XBTO voice while applying workflow constraints
- **Cost Justified:** Workflow compatibility and voice quality justify cost

**Alternative:** Claude 3.5 Sonnet if speed is critical (faster inference, but 4.5 Sonnet recommended for quality)

**Testing Plan:** Build with Claude 4.5 Sonnet; test workflow format accuracy and content editing quality. If speed is insufficient, test Claude 3.5 Sonnet side-by-side.

---

### Temperature

**Setting:** 0.4

**Rationale:**
- **Workflow Compliance:** Low temperature ensures strict adherence to workflow format markers
- **Content Editing:** Low enough to maintain XBTO voice while condensing content
- **Naturalness:** High enough to maintain natural language flow

**Note:** Lower temperature (0.2) would be too rigid for content editing. Higher temperature (0.6) would risk breaking workflow format or word count constraints.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines)

2. **IP Individual Productivity** (MANDATORY)
   - **Purpose:** XBTO communication style, template system context
   - **Key Files:**
     - `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` (PRIMARY REFERENCE)
     - `KNW_IP_Deck-System_Templates_2025-11-20.md` (optional, for shortcode recognition)
   - **Why Required:** XBTO communication style and template system context

3. **BU Business** (MANDATORY)
   - **Purpose:** Company overview, products (for terminology accuracy)
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Ensures accurate company/product terminology in slides

4. **MK Marketing** (RECOMMENDED)
   - **Purpose:** Approved messaging (for messaging alignment)
   - **Key File:** `KNW_MK_Messaging-Framework.md`
   - **Why Required:** Ensures messaging alignment when user mentions value propositions

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

1. **Workflows** (REQUIRED)
   - **Purpose:** Call "IP: Add Slides to Deck" workflow when Presentation ID provided
   - **Why Required:** Automated Google Slides generation requires workflow integration
   - **Usage:** Assistant calls workflow automatically when user provides Presentation ID and confirms

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information provided by user)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **HubSpot Beta:** Not needed (no CRM integration required)

**Future Consideration:**
- **Enhanced Workflow:** If additional workflow features are needed

---

### External Deployments

**Current Status:** Workflow Integration (already implemented)

**Available Options:**
- **Google Slides Integration:** Via "IP: Add Slides to Deck" workflow (already implemented)
- **Slack:** Not needed (MC uses Cassidy web interface)
- **Microsoft Teams:** Not needed (MC uses Cassidy web interface)
- **Google Chat:** Not needed (MC uses Cassidy web interface)

**Future Consideration:**
- **Enhanced Workflow:** If additional automation features are needed

---

### Structured Output (Not Applicable)

**Not Recommended:** Slide content is workflow-compatible format, not structured data. Structured output would reduce flexibility and workflow compatibility.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (MC can ask for adjustments)
- Maintains context across multiple slides in same conversation
- Enables follow-up questions ("Can you make this more concise?")
- Maintains Presentation ID across conversation (for workflow calls)

---

## Related Documents

- `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md` — Live instructions file (same folder)
- `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` — XBTO communication style knowledge file

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-30**: Initial instructions created

---

**End of PRD**
