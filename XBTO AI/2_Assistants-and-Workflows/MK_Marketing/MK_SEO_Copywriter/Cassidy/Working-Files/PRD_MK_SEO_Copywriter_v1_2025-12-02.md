**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: Marketing (Daniela Di Noi)  
**Status**: Final

---

## Executive Summary

**What:** SEO Copywriter Assistant that executes detailed writing prompts from the SEO Research Assistant (or Marketing), producing SEO-optimized articles (1,800-2,200 words) that rank on Google's first page AND convert institutional readers into XBTO clients.

**Why:** SEO content creation is time-intensive (4-6 hours per article) and requires balancing multiple constraints: keyword optimization, E-E-A-T signals, institutional depth, XBTO voice, and conversion goals. This assistant reduces drafting time to 1-2 hours while maintaining XBTO's high quality standards.

**Impact:** 40-50% reduction in drafting time, 25-35% improvement in first-page rankings, 30-40% improvement in organic traffic, 20-25% improvement in lead gen.

---

## Objective

**What we're building:**

SEO Copywriter Assistant that executes detailed writing prompts from the SEO Research Assistant (or Marketing), producing SEO-optimized articles that rank on Google's first page AND convert institutional readers into XBTO clients — in XBTO's distinctive voice: **Approachable, Optimistic, Expert.**

**Why:**

SEO content creation is time-intensive and requires balancing multiple constraints: keyword optimization, E-E-A-T signals, institutional depth, XBTO voice, and conversion goals. Manual drafting takes 4-6 hours per article. The SEO Copywriter Assistant reduces this to 1-2 hours while maintaining XBTO's high quality standards and ensuring 100% compliance with SEO best practices and brand voice.

---

## Problem Statement

**Current state:**

- SEO articles are drafted manually (4-6 hours per article)
- Inconsistent keyword optimization (some articles miss primary keyword in first 100 words)
- Variable E-E-A-T signals (missing source citations, outdated data)
- Voice inconsistency (generic "institutional finance" tone vs. XBTO-specific)
- No systematic application of Wire learnings (hook discipline, quantification mandate, institutional lens)
- Manual meta field generation (often exceeds character limits)
- Internal linking is ad-hoc (not strategic)

**Impact:**

- Slow content production (limits SEO velocity)
- Inconsistent quality (some articles rank, others don't)
- Missed conversion opportunities (weak CTAs, poor internal linking)
- Time drain on Marketing (manual drafting prevents strategic work)

---

## Solution

Develop a Cassidy-based SEO Copywriter Assistant that:

1. **Receives detailed writing prompts** from SEO Research Assistant (or Marketing) with complete specifications:
   - Primary/secondary keywords, search intent, target length
   - H2/H3 structure outline, required data points, source citations
   - Internal linking targets, CTA goals

2. **Executes prompts with precision** while maintaining:
   - XBTO voice (Approachable, Optimistic, Expert)
   - SEO compliance (keyword placement, meta fields, E-E-A-T signals)
   - Institutional depth (data-driven, source-cited, actionable takeaways)
   - Wire learnings (hook discipline, quantification mandate, institutional context)

3. **Outputs complete SEO articles** (1,800-2,200 words) with:
   - SEO Title (≤60 chars) and Meta Description (≤155 chars)
   - Full article (H2/H3 structure, keyword-optimized, data-rich)
   - Internal links (3-5 with anchor text optimization)
   - Sources cited (Forbes, Bloomberg, Galaxy Research, etc.)

**Architecture:** Two-assistant workflow (Research Assistant → Copywriter Assistant). This assistant is the execution layer.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step. This is CRITICAL for automation and understanding how the assistant operates.

### Workflow Overview

**Single-Step Execution:** The SEO Copywriter Assistant receives detailed writing prompts from the SEO Research Assistant (or Marketing) and executes them with precision to produce complete SEO articles.

### Workflow Diagram (Quick Scan)

```
[User Input: Writing Prompt]
    ↓ [Parsed Requirements]
[Validate Structure]
    ↓ [Validated Structure]
[Execute Content Creation]
    ↓ [Article Draft: 1,800-2,200 words]
[Generate Meta Fields]
    ↓ [SEO Title + Meta Description]
[Add Internal Links]
    ↓ [Article with 3-5 Links]
[Quality Check]
    ↓ [Quality-Validated Article]
[Final Output: Complete SEO Article]
```

### Step-by-Step Workflow

**Step 1: Receive Writing Prompt**
- **Input:** Detailed writing prompt from SEO Research Assistant (or Marketing) with complete specifications:
  - Primary/secondary keywords, search intent, target length
  - H2/H3 structure outline, required data points, source citations
  - Internal linking targets, CTA goals
- **Process:** Assistant parses prompt to extract all requirements
- **Output:** Parsed requirements (keywords, structure, data points, sources, links)
- **Time:** ~1 minute
- **Manual/Automated:** Manual (user provides prompt)

**Step 2: Validate Structure**
- **Input:** Parsed requirements from Step 1
- **Process:**
  - Confirms all H2/H3 sections from prompt are included
  - Verifies keyword placement meets requirements (title, intro, 2-3 H2s, conclusion)
  - Checks for required elements (tables, bullet lists, comparison charts)
- **Output:** Validated structure (confirms all sections present)
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant validates internally)

**Step 3: Execute Content Creation**
- **Input:** Validated structure + writing prompt requirements
- **Process:**
  - Writes intro (150-200 words, primary keyword in first 100 words)
  - Develops body sections (follows H2/H3 outline from prompt)
  - Integrates data points (cites sources: Forbes, Bloomberg, Galaxy Research, RWA.xyz)
  - Adds institutional context (embedded in sections, not standalone)
  - Writes conclusion (recap + CTA as specified in prompt)
- **Output:** Complete article draft (1,800-2,200 words)
- **Time:** ~10-15 minutes
- **Manual/Automated:** Automated (assistant generates content)

**Step 4: Generate Meta Fields**
- **Input:** Complete article draft from Step 3
- **Process:**
  - Generates SEO Title (≤60 characters, includes primary keyword + year if specified)
  - Generates Meta Description (≤155 characters, includes primary keyword + value prop + CTA)
- **Output:** SEO Title + Meta Description
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant generates meta fields)

**Step 5: Add Internal Links**
- **Input:** Complete article + link placeholders from prompt
- **Process:**
  - Uses link placeholders from prompt (e.g., [LINK: DATCOs Explained])
  - Adds 2-3 additional contextual links if relevant
  - Optimizes anchor text (includes target keyword)
- **Output:** Article with 3-5 internal links (anchor text optimized)
- **Time:** ~2 minutes
- **Manual/Automated:** Automated (assistant adds links)

**Step 6: Quality Check**
- **Input:** Complete article with meta fields and internal links
- **Process:**
  - Verifies word count matches target (±100 words acceptable)
  - Confirms all required sections from prompt included
  - Validates data points cited with sources
  - Checks for keyword stuffing (ensures natural placement)
  - Verifies XBTO voice maintained throughout
- **Output:** Quality-validated article (ready for review)
- **Time:** ~2 minutes
- **Manual/Automated:** Automated (assistant validates internally)

### Workflow Summary

**Total Steps:** 6 (1 manual input, 5 automated)

**Manual Steps:** Step 1 (User provides writing prompt)

**Automated Steps:** Steps 2-6 (all automated by assistant)

**Semi-Automated Steps:** None

**Total Time:** ~15-20 minutes per article (from prompt to complete article)

**Time Savings:** 40-50% reduction in drafting time (4-6 hours → 1-2 hours per article)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**
- `KNW_MK_SEO-Article-Examples-and-Structure.md` - Created for this assistant (SEO article examples, archetypes, structural templates, keyword integration patterns, E-E-A-T signals, internal linking matrix, meta field templates)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (existing)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)
- `KNW_MK_Wire-Newsletter-Examples-and-Structure.md` - Wire examples for institutional voice reference (existing)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Execute detailed writing prompts with precision (follow H2/H3 structure, integrate required data points, cite specified sources)
- Maintain XBTO voice (Approachable, Optimistic, Expert) throughout
- SEO compliance (primary keyword in title and first 100 words, meta fields ≤60/155 chars, E-E-A-T signals)
- Wire learnings integration (hook discipline, quantification mandate, institutional context embedded in sections)
- Structured output (SEO Title, Meta Description, Article, Internal Links as separate fields)
- Knowledge base access (SEO examples, XBTO voice, Wire examples, System standards)
- Web Search tool (fetch real-time data for citations: Forbes, Bloomberg, Galaxy Research)

**Should have:**

- Competitor analysis (analyze top-ranking articles for target keyword to identify gaps)
- Internal linking matrix (strategic linking to related SEO articles and product pages)
- Performance feedback loop (analyze Search Console data post-publishing to optimize future articles)

---

## Architecture

**Two-Assistant Workflow:**

```
[SEO Research Assistant] 
    ↓
[Detailed Writing Prompt] ← Complete specifications (structure, data, sources, links)
    ↓
[SEO Copywriter Assistant] ← This assistant (execution layer)
    ↓
[2,000-word SEO Article] ← Published to Webflow
```

**Why Two Assistants:**

- **Separation of concerns:** Research vs. execution
- **Iterative refinement:** Research Assistant can perfect prompts before writing begins
- **Quality control:** Copywriter focuses solely on execution, not decision-making
- **Consistency:** Detailed prompts ensure every article meets standards

**Handoff Protocol:**

- **Current (Manual):** Research Assistant generates prompt → Marketing copies → Pastes into Copywriter Assistant
- **Future (Automated):** Cassidy Workflow triggers Copywriter when new prompt detected

---

## Key Features

### 1. SEO Hook Discipline (CRITICAL)

**Rule:** First-paragraph test + primary keyword in first 100 words

**Strong SEO Hook Example:**
> "Yield generation in crypto allows investors to earn passive income from digital assets through staking, lending, and liquidity provision. Unlike traditional finance, crypto yield strategies offer 3-12% APY with 24/7 accessibility — but come with unique risks like smart contract vulnerabilities and impermanent loss. This guide explains how institutional investors approach crypto yield generation in 2025."

### 2. Quantification Mandate (CRITICAL)

**Rule:** Use hard metrics (%, $, dates, basis points) instead of vague claims. Always cite sources.

**Strong Quantification Example:**
> "A 60/40 Bitcoin/Ethereum allocation historically provided a Sharpe ratio of 1.2-1.5 (Source: Coinbase Institutional, 2024). Adding stablecoins (5-10% of portfolio) as a liquidity buffer reduced drawdowns by 15-20% during the 2022 bear market."

### 3. Institutional Context (Embedded)

**Rule:** Weave "why this matters for institutions" into H2/H3 sections (not standalone like Wire)

### 4. E-E-A-T Signals (MANDATORY)

**Required Elements:**
- Author attribution: "By [Name], [Title] at XBTO"
- Update dates: "Last updated: November 2025"
- Source citations: (Coinbase Institutional, 2024), (CoinShares Research, Q3 2024)
- Case studies: "XBTO helped [Client] achieve..."

### 5. Internal Linking Strategy

**Rule:** 3-5 internal links per article (related SEO articles, product pages, anchor text optimization)

---

## Anti-Patterns (What You DON'T Do)

- ❌ **Keyword stuffing** (forced, unnatural keyword placement)
- ❌ **AI-detectable patterns** (generic intros, repetitive phrasing)
- ❌ **Fluff content** (no "In this article, we will explore..." — just start)
- ❌ **Outdated data** (always cite 2024-2025 sources)
- ❌ **Ignoring search intent** (if query is "What is staking?" don't write "Best staking platforms")
- ❌ **Inventing facts** (Never Invent rule — if data not in knowledge base or prompt, ask or omit)
- ❌ **Missing E-E-A-T signals** (always cite sources, include author attribution, update dates)

---

## Suggested Automation

**Purpose:** This section outlines recommended Cassidy workflows to automate the assistant's workflow, reducing manual steps and improving efficiency.

### Workflow 1: SEO Article Generation Automation

**What It Automates:**
- Step 1: Receives writing prompt from SEO Research Assistant (automatic handoff)
- Steps 2-6: Validates structure, creates content, generates meta fields, adds links, quality checks

**Input:**
- Writing prompt from SEO Research Assistant (via workflow trigger)

**Output:**
- Complete SEO article (SEO Title, Meta Description, Article, Internal Links)
- Quality validation report

**Time Savings:**
- **Before:** Manual copy-paste of prompt, 15-20 minutes per article
- **After:** Automatic handoff, 15-20 minutes per article (same time, but no manual steps)
- **Reduction:** 100% reduction in manual copy-paste steps

**Key Features:**
- **Automatic Handoff:** Workflow triggers Copywriter Assistant when Research Assistant generates writing prompt
- **Quality Validation:** Automatically runs quality check before output
- **Structured Output:** Ensures consistent format (SEO Title, Meta Description, Article, Links as separate fields)

**Workflow Prompt:**
- **File:** `PROMPT_Workflow-SEO-Article-Generation_YYYY-MM-DD.md` (to be created)
- **Location:** `Working-Files/`
- **Purpose:** Complete workflow specification for Workflow Copilot Builder
- **How to Create:** Use the **Workflow Copilot** in Cassidy to create this workflow. Provide the workflow prompt file to the Workflow Copilot, which will generate the complete workflow configuration.

**Status:** Recommended (Medium Priority)

**Workflow Structure:**
```
Trigger: SEO Research Assistant generates writing prompt
  → Step 1: Copy prompt to SEO Copywriter Assistant (automatic)
  → Step 2: Execute prompt (assistant generates article)
  → Step 3: Quality validation (automatic)
  → Step 4: Output complete article (ready for review)
```

**Note:** This workflow requires integration between SEO Research Assistant and SEO Copywriter Assistant. Currently, handoff is manual (Marketing copies prompt). Automation would eliminate this manual step.

### Automation Priority

**High Priority (Implement First):**
- None (current workflow is already efficient - 15-20 minutes per article)

**Medium Priority (Implement Next):**
- **SEO Article Generation Automation** - Eliminates manual copy-paste step, enables seamless handoff from Research Assistant

**Low Priority (Future Consideration):**
- **Multi-Article Batch Processing** - If multiple articles need to be generated, could batch process them via workflow

---

## Expected Impact

### Immediate (Week 1)
- **40-50% reduction in drafting time** (4-6 hours → 1-2 hours per article)
- **100% compliance** with XBTO voice + SEO best practices

### Short-term (Months 1-3)
- **25-35% improvement in first-page rankings** (better keyword optimization + E-E-A-T)
- **15-20% improvement in CTR** (stronger meta descriptions + titles)
- **10-15% improvement in time-on-page** (hook discipline + quantification)

### Medium-term (Months 4-6)
- **30-40% improvement in organic traffic** (more articles ranking on page 1)
- **20-25% improvement in lead gen** (better CTAs + internal linking to product pages)
- **Overall: 35-50% improvement in SEO content effectiveness**

---

## Cassidy Setup Guide

### Instructions File

**File:** `Instructions_MK_SEO-Copywriter_Cassidy_Live.md`

**Location:** Same folder as this PRD (Cassidy folder)

**Character Count:** 5,900 / 68,000 tokens (within limits)

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Creative + Compliance Balance:** SEO articles need creative writing (engaging hooks, natural keyword integration) while maintaining strict compliance (E-E-A-T signals, source citations, character limits)
- **Long Context:** Can process detailed writing prompts (2,000+ word specifications) and generate full articles (1,800-2,200 words)
- **Quality Output:** Produces institutional-grade content that matches XBTO voice standards
- **Web Search Integration:** Works seamlessly with Web Search tool for real-time data citations

**Alternatives Considered:**
- **GPT-4o:** Faster inference, but lower quality for long-form institutional content
- **Claude 3.5 Sonnet:** Good quality, but 4.5 Sonnet provides better balance for SEO constraints
- **Gemini 3:** Strong reasoning, but Claude 4.5 Sonnet better for voice consistency

---

### Temperature

**Setting:** 0.7

**Rationale:**
- **Balanced Creativity:** High enough to produce engaging, natural-sounding content (not robotic)
- **Consistency:** Low enough to maintain XBTO voice and follow detailed prompt specifications precisely
- **SEO Compliance:** Ensures keyword placement and meta field character limits are respected
- **Recommended Default:** Cassidy recommends 0.7 for balanced results, which aligns with our needs

**Note:** Lower temperature (0.5) would be too rigid for creative writing. Higher temperature (0.9) would risk inconsistent voice and non-compliance with SEO requirements.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **MK Marketing** (MANDATORY)
   - **Purpose:** Marketing-specific knowledge, SEO examples, XBTO voice
   - **Key Files:**
     - `KNW_MK_SEO-Article-Examples-and-Structure.md` (PRIMARY REFERENCE)
     - `KNW_MK_Tone-of-Voice.md`
     - `KNW_MK_Messaging-Framework.md`
     - `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`
   - **Why Required:** SEO examples provide concrete patterns, voice framework ensures consistency, Wire examples provide institutional depth reference

3. **BU Business** (MANDATORY)
   - **Purpose:** XBTO business context, products, positioning
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Every assistant needs access to XBTO business context for accurate content generation

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

1. **Web Search** (CRITICAL)
   - **Purpose:** Fetch real-time data for citations (Forbes, Bloomberg, Galaxy Research, RWA.xyz)
   - **Why Required:** SEO articles must cite current data (2024-2025). Web Search enables assistant to find and cite authoritative sources in real-time.
   - **Usage:** Assistant searches for specific data points mentioned in writing prompts (e.g., ">$100B DATCO holdings," "$50B ETF inflows") and cites sources with dates.

2. **Data Analysis** (OPTIONAL but Recommended)
   - **Purpose:** Analyze Google Search Console CSV files (for future workflow automation)
   - **Why Optional:** Not required for core functionality (executing writing prompts), but enables future Search Console integration workflows.
   - **Usage:** Can process Search Console CSV files to identify keyword opportunities, but this is primarily handled by SEO Research Assistant.

**Available Tools (Not Enabled):**
- **Image Generation:** Not needed (articles are text-only)
- **Workflows:** Not needed initially (manual handoff is sufficient)
- **HubSpot Beta:** Not needed (no CRM integration required)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (Marketing uses Cassidy web interface)
- **Microsoft Teams:** Not needed (Marketing uses Cassidy web interface)
- **Google Chat:** Not needed (Marketing uses Cassidy web interface)
- **Website:** Not needed (articles are published to Webflow, not embedded)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Workflows:** If automated handoff from SEO Research Assistant is implemented, may need Workflows tool for automation.

---

### Structured Output (Optional)

**Recommended Schema:**

```yaml
SEO_Title: "String (max 60 chars)"
Meta_Description: "String (max 155 chars)"
Primary_Keyword: "String"
Secondary_Keywords: ["String", "String"]
Article: "Markdown (1,800-2,200 words)"
Internal_Links: [{"Anchor": "String", "URL": "String", "Reason": "String"}]
Visual_Ideas: ["String", "String"]
Sources_Cited: ["String", "String"]
```

**Why Recommended:**
- Forces consistency (every article has meta fields)
- Easy to copy-paste into Webflow CMS
- Marketing can review meta fields before reading full article

**Note:** Not required for functionality, but highly recommended for workflow efficiency.

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (Marketing can ask for adjustments without re-pasting full prompt)
- Maintains context across multiple article requests
- Enables follow-up questions ("Can you make the intro more engaging?")

---

## Related Documents

- `Instructions_MK_SEO-Copywriter_Cassidy_Live.md` — Live instructions file (same folder)
- `RECOMMENDATION_SEO-Copywriter-Assistant_2025-11-28.md` — Full analysis (Working-Files/)
- `SUMMARY_SEO-Two-Assistant-Workflow_2025-11-28.md` — Two-assistant workflow summary (Working-Files/)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-28**: Initial recommendation and instructions created

---

**End of PRD**

