**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: MC  
**Status**: Final

---

## Executive Summary

**What:** Deck Builder Assistant that transforms raw ideas, notes, or messy content into perfectly structured, slide-ready content that fits specific visual constraints using a modular "Lego Block" template system.

**Why:** MC needs fast slide content creation that fits specific visual templates. Manual content structuring is slow and inconsistent. This assistant reduces slide creation time from 10-15 minutes to 2-3 minutes while ensuring content fits template constraints.

**Impact:** 80-85% reduction in slide creation time, 100% template compliance, consistent slide structure, faster deck creation.

---

## Objective

**What we're building:**

Deck Builder Assistant that transforms raw ideas, notes, or messy content into perfectly structured, slide-ready content that fits specific visual constraints. The assistant uses a modular "Lego Block" template system with shortcodes (Agenda, 3GP, 3GB, 2GP, 2GB, 2GC, 2GV, Table3, Table4).

**Why:**

MC needs fast slide content creation that fits specific visual templates. Manual content structuring is slow (10-15 minutes per slide) and inconsistent. The assistant reduces slide creation time to 2-3 minutes while ensuring content fits template constraints exactly.

---

## Problem Statement

**Current state:**

- MC manually structures slide content (10-15 minutes per slide)
- Content doesn't always fit visual templates (requires manual adjustment)
- Inconsistent slide structure (different slides may have different formats)
- Template selection is manual (no systematic approach)

**Impact:**

- Slow deck creation (delays in presentations, proposals)
- Inconsistent slide structure (different slides may not match template)
- Time drain on MC (manual structuring prevents strategic work)
- Template compliance issues (content doesn't fit visual blocks)

---

## Solution

Develop a Cassidy-based Deck Builder Assistant that:

1. **Uses modular template system:**
   - Recognizes shortcodes (Agenda, 3GP, 3GB, 2GP, 2GB, 2GC, 2GV, Table3, Table4)
   - Fits content to template constraints (word count, bullet limit)
   - Adapts to better template if content doesn't fit

2. **Acts as strict layout engine:**
   - Condenses content to fit visual blocks
   - Never breaks template's physical limits
   - Polishes and condenses raw content

3. **Maintains XBTO voice:**
   - Strategy Consultant tone (concise, structured, low-context)
   - Never invents facts
   - Applies XBTO communication style

**Architecture:** Content structuring assistant with template system. Outputs structured text blocks for copy-paste into Google Slides or PowerPoint.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Four-Step Process:** Input Analysis → Template Selection → Content Drafting → Output

### Workflow Diagram (Quick Scan)

```
[User Input: Raw Content + Shortcode (Optional)]
    ↓ [Input Analysis]
[Template Selection]
    ↓ [Content Drafting]
[Structured Text Blocks]
    ↓ [Template Label]
[Final Output: Slide-Ready Content]
```

### Step-by-Step Workflow

**Step 1: Receive Input**
- **Input:** Raw content (ideas, notes, messy content) + optional shortcode (e.g., "3GP", "2GB")
- **Process:** Assistant receives request from user
- **Output:** Raw content + shortcode (if provided)
- **Time:** ~5 seconds
- **Manual/Automated:** Manual (user provides content)

**Step 2: Analyze Input**
- **Input:** Raw content + shortcode (if provided)
- **Process:**
  - Analyzes content volume, type (narrative vs. list), user intent
  - If shortcode provided: Uses that template
  - If no shortcode: Chooses best fit template based on Selector Logic
- **Output:** Template selection
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant analyzes and selects)

**Step 3: Draft Content**
- **Input:** Raw content + template selection
- **Process:**
  - Rewrites raw input to fit template constraints (word count, bullet limit)
  - Condenses if content exceeds limits
  - Adapts to better template if content doesn't fit (explains why)
- **Output:** Structured content fitting template constraints
- **Time:** ~30-60 seconds
- **Manual/Automated:** Automated (assistant drafts content)

**Step 4: Output Structured Text Blocks**
- **Input:** Structured content
- **Process:**
  - Formats content with template name/shortcode label
  - Presents in structured text blocks (Header, Columns, Footer)
  - Optimized for copy-paste into Google Slides or PowerPoint
- **Output:** Slide-ready content with template label
- **Time:** ~5 seconds
- **Manual/Automated:** Automated (assistant formats output)

### Workflow Summary

**Total Steps:** 4 (1 manual input, 3 automated)

**Manual Steps:** Step 1 (User provides content)

**Automated Steps:** Steps 2-4 (input analysis, template selection, content drafting, output formatting)

**Total Time:** ~45-75 seconds per slide (from content to slide-ready output)

**Time Savings:** 80-85% reduction in slide creation time (10-15 minutes → 45-75 seconds)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

**New Knowledge Files Created:**
- None (all knowledge files were existing)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_IP_Deck-System_Templates_2025-11-20.md` - Template system, shortcodes, selector logic (PRIMARY REFERENCE)
- `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` - XBTO communication style (for content editing)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Template system recognition (shortcodes: Agenda, 3GP, 3GB, 2GP, 2GB, 2GC, 2GV, Table3, Table4)
- Template constraint compliance (word count, bullet limit)
- Content condensation (fit content to visual blocks)
- Template adaptation (switch to better template if content doesn't fit)
- Zero content invention (never invent facts)

**Should have:**

- System maintenance (flag new patterns, codify new templates)
- Initialization protocol (onboarding menu on first message)

---

## Architecture

**Type:** Content structuring assistant with template system

**Components:**
1. **Input Analyzer** - Analyzes content volume, type, user intent
2. **Template Selector** - Chooses best fit template (or uses provided shortcode)
3. **Content Drafting Engine** - Rewrites content to fit template constraints
4. **Output Formatter** - Formats structured text blocks with template label

**Integration Points:**
- Google Slides / PowerPoint (output is copy-paste ready)
- Deck Writer Workflow Assistant (can feed into workflow for automated deck generation)

---

## Key Features

1. **Modular Template System**
   - 9 template types (Agenda, 3GP, 3GB, 2GP, 2GB, 2GC, 2GV, Table3, Table4)
   - Shortcode recognition (user can specify template or assistant chooses)
   - Template constraint compliance (word count, bullet limit)

2. **Strict Layout Engine**
   - Condenses content to fit visual blocks
   - Never breaks template's physical limits
   - Adapts to better template if content doesn't fit

3. **XBTO Voice Application**
   - Strategy Consultant tone (concise, structured, low-context)
   - Never invents facts
   - Applies XBTO communication style

---

## Anti-Patterns

- ❌ **Never break template constraints** (condense content, don't exceed limits)
- ❌ **Never invent facts** (only use content provided by user)
- ❌ **Never skip template selection** (always choose best fit or use provided shortcode)
- ❌ **Never output unstructured content** (always format with template label)

---

## Suggested Automation

**Recommended Cassidy Workflows:**

None initially (manual usage is sufficient for slide creation use case)

**Future Consideration:**
- **Deck Generation Workflow:** If automated deck generation from multiple slides is needed

---

## Expected Impact

**Immediate (Week 1):**
- 80-85% reduction in slide creation time (10-15 minutes → 45-75 seconds)
- 100% template compliance (all slides fit template constraints)
- Consistent slide structure (all slides use same template system)

**Short-term (Months 1-3):**
- Faster deck creation (multiple slides created quickly)
- Better slide quality (content fits templates exactly)
- Reduced manual adjustment (content already fits visual blocks)

**Medium-term (Months 4-6):**
- MC efficiency improvement (more time for strategic work)
- Template system expansion (new templates added based on usage)
- Workflow integration (feeds into automated deck generation)

---

## Success Metrics

**Quantifiable KPIs:**

1. **Response Time:** <75 seconds per slide (target: 85% of slides)
2. **Template Compliance:** 100% (all slides fit template constraints)
3. **Content Invention:** 0% (zero instances of invented facts)
4. **Template Selection Accuracy:** 95% (correct template chosen when not specified)
5. **User Satisfaction:** 4.5/5 average rating from MC

---

## Cassidy Setup Guide

### Instructions File

**File Name:** `Instructions_Cassidy_IP_Deck-Builder_v1.md`

**Location:** `XBTO AI/2_Assistants-and-Agents/IP_Individual-Productivity/IP_Deck-Builder-Assistant/`

**Character Count:** ~3,200 characters (well under 24K token limit)

---

### Model Selection

**Recommended Model:** Claude 3.5 Sonnet

**Rationale:**
- **Task Profile:** Content structuring + template compliance (moderate reasoning needed)
- **Speed vs. Quality:** 3.5 Sonnet provides good balance for template system use case
- **Cost Efficiency:** Lower cost than 4.5 Sonnet for content structuring tasks
- **Quality Sufficient:** 3.5 Sonnet provides excellent template selection and content condensation

**Alternative:** Claude 4.5 Sonnet if template selection quality is insufficient (better reasoning for complex content)

**Testing Plan:** Build with Claude 3.5 Sonnet; test template selection and content condensation quality. If quality is insufficient, test Claude 4.5 Sonnet side-by-side.

---

### Temperature

**Setting:** 0.4

**Rationale:**
- **Template Compliance:** Low temperature ensures strict adherence to template constraints
- **Content Condensation:** Low enough to condense content without losing meaning
- **Naturalness:** High enough to maintain natural language flow

**Note:** Lower temperature (0.2) would be too rigid for content condensation. Higher temperature (0.6) would risk breaking template constraints.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines)

2. **IP Individual Productivity** (MANDATORY)
   - **Purpose:** Template system, XBTO communication style
   - **Key Files:**
     - `KNW_IP_Deck-System_Templates_2025-11-20.md` (PRIMARY REFERENCE)
     - `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md`
   - **Why Required:** Template system knowledge and XBTO communication style

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

None required (content structuring only, no external data needed)

**Available Tools (Not Enabled):**
- **Web Search:** Not needed (all information provided by user)
- **Data Analysis:** Not needed (no CSV processing required)
- **Image Generation:** Not needed (text-only responses)
- **Workflows:** Not needed initially (manual usage is sufficient)
- **HubSpot Beta:** Not needed (no CRM integration required)

**Future Consideration:**
- **Workflows:** If automated deck generation workflow is implemented

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (MC uses Cassidy web interface)
- **Microsoft Teams:** Not needed (MC uses Cassidy web interface)
- **Google Chat:** Not needed (MC uses Cassidy web interface)
- **Website:** Not needed (internal assistant only)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Google Slides Integration:** If automated deck generation is implemented

---

### Structured Output (Not Applicable)

**Not Recommended:** Slide content is structured text blocks, not structured data. Structured output would reduce flexibility and readability.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (MC can ask for adjustments)
- Maintains context across multiple slides in same conversation
- Enables follow-up questions ("Can you make this more concise?")

---

## Related Documents

- `Instructions_Cassidy_IP_Deck-Builder_v1.md` — Live instructions file (same folder)
- `KNW_IP_Deck-System_Templates_2025-11-20.md` — Template system knowledge file

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-24**: Initial instructions created

---

**End of PRD**
