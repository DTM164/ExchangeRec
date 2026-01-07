**File-Type**: Product-Doc

**Source-Type**: PRD

**Last-Updated**: 2025-12-02

**Owner**: Marketing (Daniela Di Noi)

**Status**: Final

## Executive Summary

**What:** SEO Keyword Research Assistant that orchestrates the complete SEO content workflow across three phases: Content Calendar Creation (keyword research, competitor analysis, calendar generation), Deep Research & Prompt Generation (research prompts, consolidation, writing prompts), and Strategic Insights (internal linking, backlink targets, schema markup).

**Why:** The current ChatGPT workflow is sophisticated but manual, requiring 12+ sequential prompts per topic. This assistant systematizes and upgrades the workflow, reducing manual orchestration by 80% while enabling parallel article generation (SEO Writer + Notebook LM) and producing first-page-ranking, conversion-focused articles.

**Impact:** 80% reduction in manual orchestration time, 100% workflow systematization, 35-50% improvement in SEO content effectiveness, enables parallel article generation (2X speed improvement).

---

## Objective

**What we're building:**

SEO Keyword Research Assistant that orchestrates the complete SEO content workflow across three phases, transforming topics into fully-researched, prompt-ready specifications that enable parallel article generation (SEO Writer + Notebook LM) and produce first-page-ranking, conversion-focused articles.

**Why:**

The current ChatGPT workflow requires 12+ sequential prompts per topic (3 for calendar, 3 per article for research, 2 per article for prompts, 2 per article for writing). This is time-intensive, error-prone, and doesn't leverage Search Console data systematically. This assistant systematizes and upgrades the workflow, reducing manual orchestration by 80% while ensuring data-driven strategy and consistent quality.

---

## Problem Statement

**Current state:**

- **Manual orchestration:** 12+ sequential prompts per topic (3 for calendar, 3 per article for research, 2 per article for prompts, 2 per article for writing)
- **No systematization:** Each prompt requires manual copy-paste, no workflow automation
- **Inconsistent data sources:** Search Console data not systematically analyzed, keyword volumes estimated manually
- **No parallel research:** Research conducted sequentially (ChatGPT then Gemini), not in parallel
- **No prompt quality validation:** Writing prompts generated without quality checklist
- **No performance feedback loop:** No systematic analysis of ranking results to optimize future strategies
**Impact:**

- Time-intensive workflow (4-6 hours per topic for calendar + research + prompts)
- Error-prone (manual copy-paste, inconsistent formats)
- Missed opportunities (Search Console data not systematically analyzed)
- Slow content production (sequential research, no parallel generation)
---

## Solution

Develop a Cassidy-based SEO Keyword Research Assistant that:

1. **PHASE 1: Content Calendar Creation**    
- Analyzes keyword opportunities (Search Console CSV when available, web search estimates when not)    
- Researches competitors (dynamic selection based on topic, not hard-coded)    
- Creates content calendars (1 main + 2 supporting articles per topic, prioritized by opportunity)

2. **PHASE 2: Deep Research & Prompt Generation**    
- Generates deep research prompts (optimal prompts for comprehensive topic research)    
- Consolidates research outputs (synthesizes ChatGPT + Gemini research summaries)    
- Generates writing prompts (complete specifications for SEO Writer + Notebook LM, with quality checklist)

3. **PHASE 3: Strategic Insights**    
- Provides strategic insights (internal linking, backlink targets, schema markup)    
- Analyzes performance & optimizes (feedback loop for continuous improvement)

**Architecture:** Three-phase workflow (Calendar → Research → Prompts → Writing). This assistant is the strategic orchestration layer that transforms topics into fully-researched, prompt-ready specifications.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step. This is CRITICAL for automation and understanding how the assistant operates.

### Workflow Overview

**Three-Phase Process:** Content Calendar Creation → Deep Research & Prompt Generation → Strategic Insights

The assistant orchestrates the complete SEO content workflow, transforming topics into fully-researched, prompt-ready specifications that enable parallel article generation (SEO Writer + Notebook LM).

### Workflow Diagram (Quick Scan)

``` [User Input: Topic + CSV (optional)]     ↓ [Keyword Analysis: 5-8 prioritized keywords] [Competitor Analysis]     ↓ [Competitor Gaps & Opportunities] [Content Calendar Generation]     ↓ [3 Articles Specs: 1 main + 2 supporting] [Generate Deep Research Prompts] (×3 articles)     ↓ [3 Deep Research Prompts] [User: External Research] (ChatGPT + Gemini)     ↓ [Research Outputs from 2 LLMs] [Consolidate Research] (×3 articles)     ↓ [Validated Data + Conflicts Flagged] [Generate Writing Prompts] (×3 articles)     ↓ [6 Writing Prompts: 3 SEO Writer + 3 Notebook LM] [Strategic Insights]     ↓ [Internal Linking + Backlink Targets + Schema] [Final Output: Complete Content Package] ```

### Step-by-Step Workflow

**PHASE 1: Content Calendar Creation**

**Step 1: Keyword Research**

- **Input:** Topic (e.g., "Treasury 2.0") + optional Search Console CSV files (Queries.csv, Pages.csv)
- **Process:**
  - If CSV provided: Analyzes real search data (volumes, positions, CTR), validates data freshness (flags if >90 days old)   - If CSV not provided: Uses web search estimates (Ahrefs, SEMrush), notes confidence levels   - Identifies theme areas (Institutional Adoption, Active Management, BTC Yield, etc.)   - Generates seed keywords per theme   - Maps search intent (Informational, Commercial, Transactional, Navigational)   - Identifies trending opportunities   - Prioritizes keywords (high/medium/low based on opportunity + competition)

- **Output:** Keyword analysis document with 5-8 prioritized keywords, theme areas, search intent mapping, trending opportunities
- **Time:** ~10-15 minutes (automated) or ~20-30 minutes (manual)
- **Manual/Automated:** Can be automated via workflow
**Step 2: Competitor Analysis**

- **Input:** Top keywords from Step 1
- **Process:**
  - Applies selection criteria (domain authority DR 70+, institutional focus, content overlap, geographic relevance, topic-specific relevance)   - Selects top 5 competitors dynamically (not hard-coded) based on criteria   - Analyzes their content, keyword targeting, formats, backlink strategies   - Identifies gaps (what competitors don't cover)   - Finds opportunities (high-volume/low-competition keywords, regional gaps)

- **Output:** Competitor analysis document with top 5 competitors, selection rationale, content gaps, opportunities to outrank
- **Time:** ~10-15 minutes (automated) or ~20-30 minutes (manual)
- **Manual/Automated:** Can be automated via workflow
**Step 3: Content Calendar Generation**

- **Input:** Keywords (Step 1) + Competitor gaps (Step 2)
- **Process:**
  - Selects 1 main keyword + 2 supporting keywords   - Creates series structure (1 main + 2 supporting articles)   - For each article: Specifies primary/secondary keywords, SEO-optimized title, meta description (≤160 chars), recommended format, word count (1,500-2,000), priority level   - Specifies internal linking strategy (supporting articles link to main, main links to supporting)

- **Output:** Complete content calendar (3 articles with full specifications: keywords, titles, meta descriptions, formats, word counts, priorities)
- **Time:** ~5-10 minutes (automated) or ~15-20 minutes (manual)
- **Manual/Automated:** Can be automated via workflow
**PHASE 2: Deep Research & Prompt Generation (Repeated for Each Article - 3 articles total)**

**Step 4: Generate Deep Research Prompt**

- **Input:** Article from content calendar (Step 3)
- **Process:**
  - Analyzes article requirements (keywords, format, audience, region)   - Generates comprehensive research prompt with 6 categories:     - Market Data & Trends     - Regulatory Context     - Competitor Analysis     - Use Cases & Examples     - Technical Details     - Data Sources Required

- **Output:** Complete deep research prompt (ready to run on LLMs like ChatGPT, Gemini, Claude)
- **Time:** ~5 minutes
- **Manual/Automated:** Can be automated via workflow
**Step 5: User Action Required (External Research)**

- **Input:** Deep research prompt from Step 4
- **Process:** User runs prompt on 2 LLMs (e.g., ChatGPT + Gemini, Claude + Gemini) externally
- **Output:** Research summaries from 2 LLMs (provided by user)
- **Time:** ~30-45 minutes (user time, external LLMs)
- **Manual/Automated:** Manual (cannot be automated - requires external LLM execution)
**Step 6: Consolidate Research**

- **Input:** Research outputs from 2 LLMs (Step 5)
- **Process:**
  - Compares research outputs (identifies overlapping data points, unique insights, conflicts)   - Validates data (cross-references sources, flags discrepancies, notes confidence levels)   - Synthesizes (combines validated data points, preserves unique insights, resolves conflicts)

- **Output:** Consolidated research summary with validated data, unique insights, conflicts flagged, gaps identified
- **Time:** ~10-15 minutes
- **Manual/Automated:** Can be automated via workflow
**Step 7: Generate Writing Prompts**

- **Input:** Consolidated research (Step 6) + Article from calendar (Step 3)
- **Process:**
  - Generates TWO complete writing prompts:     - Version 1: Optimized for SEO Copywriter Assistant (includes H2/H3 structure, data points, sources, internal links)     - Version 2: Optimized for Notebook LM (same structure, Notebook LM-specific formatting)   - Runs quality checklist (validates all required sections present, H2/H3 structure complete, data points specified, sources cited, internal links specified)   - If quality check fails: Flags missing items, requests clarification, does not output incomplete prompt

- **Output:** TWO complete writing prompts (SEO Writer version + Notebook LM version), both validated by quality checklist
- **Time:** ~10-15 minutes
- **Manual/Automated:** Can be automated via workflow
**PHASE 3: Strategic Insights**

**Step 8: Generate Strategic Insights**

- **Input:** Content calendar (from Step 3)
- **Process:**
  - Provides internal linking strategy (which articles link to which, anchor text optimization)   - Identifies backlink targets (crypto media, institutional finance outlets, blockchain research reports)   - Suggests schema markup (FAQ, How-To, Financial Services) for SERP visibility   - Identifies seasonal/regulatory trends (ETF approvals, MiCA in EU, U.S. regulation, GCC adoption)

- **Output:** Strategic insights document with internal linking, backlink targets, schema markup, seasonal trends
- **Time:** ~10-15 minutes
- **Manual/Automated:** Can be automated via workflow
**Step 9: Performance Analysis (Optional - Post-Publishing)**

- **Input:** Updated Search Console CSV (30-60 days after publication)
- **Process:**
  - Analyzes ranking performance (position changes, CTR improvements, impression growth)   - Identifies patterns (what works, what doesn't)   - Recommends optimizations (add more data points, strengthen intro hook, add FAQs section)

- **Output:** Performance analysis report with ranking metrics, pattern analysis, optimization recommendations
- **Time:** ~15-20 minutes
- **Manual/Automated:** Can be automated via workflow
### Workflow Summary

**Total Steps:** 9 (3 for Phase 1, 3 per article for Phase 2 × 3 articles = 9, 1 for Phase 3, 1 optional for performance)

**Manual Steps:** Step 5 (External Research - requires user to run prompts on external LLMs)

**Automated Steps:** Steps 1-4, 6-8, 9 (can all be automated via Cassidy workflows)

**Semi-Automated Steps:** None

**Total Time (Manual):** ~4-6 hours per topic (calendar + research + prompts for 3 articles)

**Total Time (Automated):** ~1-2 hours per topic (workflow automates Phase 1, Phase 2 pauses for user research, Phase 3 automated)

**Time Savings:** 70-80% reduction in manual interaction

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

- `KNW_MK_SEO-Keyword-Research-Templates.md` - Created for this assistant (keyword research templates, Search Console CSV analysis, theme identification, search intent mapping, prioritization frameworks)
- `KNW_MK_SEO-Competitor-Profiles.md` - Created for this assistant (competitor profiles, selection criteria, keyword targeting patterns, dynamic competitor system)
- `KNW_MK_SEO-Content-Calendar-Templates.md` - Created for this assistant (content calendar structure, series structure templates, priority scoring)
- `KNW_MK_SEO-Regional-Keyword-Variations.md` - Created for this assistant (regional keyword patterns for USA, UAE, EU markets)
- `KNW_MK_SEO-Deep-Research-Prompt-Templates.md` - Created for this assistant (deep research prompt structure, research requirements checklist, LLM-agnostic templates)
- `KNW_MK_SEO-Research-Consolidation-Templates.md` - Created for this assistant (research comparison framework, data validation, conflict resolution)
- `KNW_MK_SEO-Writing-Prompt-Templates.md` - Created for this assistant (complete writing prompt templates, H2/H3 structure templates, prompt quality checklist)
- `KNW_MK_SEO-Strategic-Insights-Templates.md` - Created for this assistant (internal linking strategies, backlink targets, schema markup)
- `KNW_MK_SEO-Performance-Tracking-Templates.md` - Created for this assistant (performance tracking frameworks, optimization strategies)
**Existing Knowledge Files Consulted:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (existing)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)
**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- **Phase 1 Capabilities:**
  - Keyword research (Search Console CSV analysis, web search estimates, theme identification, search intent mapping, prioritization)   - Competitor analysis (dynamic selection, ranking analysis, content gap identification)   - Content calendar generation (1 main + 2 supporting articles per topic, series structure, priority scoring)

- **Phase 2 Capabilities:**
  - Deep research prompt generation (optimal prompts for comprehensive topic research)   - Research consolidation (synthesize ChatGPT + Gemini outputs, validate data, flag conflicts)   - Writing prompt generation (complete specifications for SEO Writer + Notebook LM, quality checklist)

- **Phase 3 Capabilities:**
  - Strategic insights (internal linking, backlink targets, schema markup, seasonal trends)   - Performance analysis (ranking performance, pattern analysis, optimization recommendations)

- **Additional Capabilities:**
  - Prompt refinement mode (iterative improvement based on feedback)   - Full workflow mode (execute multiple capabilities sequentially)   - CSV freshness validation (flag stale Search Console data)

**Should have:**

- Automated workflow integration (Cassidy workflows for Phase 1 automation)
- Performance feedback loop (analyze ranking results, optimize future strategies)
---

## Architecture

**Three-Phase Workflow:**

``` PHASE 1: Content Calendar Creation [Search Console CSV (optional)]     ↓ [Keyword Research] → [Competitor Analysis] → [Content Calendar]     ↓ [1 Main + 2 Supporting Articles per Topic]

PHASE 2: Deep Research & Prompt Generation [For each article in calendar]     ↓ [Deep Research Prompt] → [Parallel Research (ChatGPT + Gemini)] → [Research Consolidation] → [Writing Prompts (SEO Writer + Notebook LM)]     ↓ [Complete Writing Specifications]

PHASE 3: Strategic Insights [Content Calendar]     ↓ [Strategic Insights] → [Internal Linking] → [Backlink Targets] → [Schema Markup]     ↓ [SEO Optimization Strategy] ```

**Full Workflow Mode:**

- User requests: "Create complete content calendar and research prompts for [Topic]"
- Assistant executes Phase 1 sequentially (keyword research → competitor analysis → calendar)
- Provides progress tracking
- Generates all prompts ready for Phase 2
**Handoff Protocol:**

- **Research Assistant → Copywriter Assistant:** Detailed writing prompts (complete specifications)
- **Research Assistant → Notebook LM:** Writing prompts (Notebook LM-specific format)
- **Manual:** Marketing copies prompts and executes on respective platforms
---

## Key Features

### 1. Data-Driven Keyword Research (CRITICAL)

**Data Sources (Priority Order):** 1. **Primary:** Google Search Console CSV (Queries.csv, Pages.csv) - XBTO's actual search data 2. **Secondary:** Web Search (Ahrefs, SEMrush estimates via web search) 3. **Tertiary:** Industry reports (Coinbase Institutional, Galaxy Research, CoinShares)

**Validation:**

- Cross-reference multiple sources
- Flag discrepancies
- Note confidence levels
- CSV freshness validation (flag if data >90 days old)
### 2. Dynamic Competitor Selection (CRITICAL)

**Selection Criteria:**

- Domain Authority (DR 70+)
- Institutional Focus (yes/no)
- Content Overlap (high/medium/low)
- Geographic Relevance (USA/UAE/EU/Multi-region)
- Topic-Specific Relevance (e.g., active management → include DCG and Pantera)
**Default Set (Always Include if They Meet Criteria):**

- Coinbase Institutional
- Galaxy Digital
- Bitwise
- Fidelity Digital Assets
- Digital Currency Group (DCG)
- Pantera Capital
**No Hard-Coding:** System works with any set of competitors that meet selection criteria.

### 3. Content Calendar Structure (MANDATORY)

**Series Structure:** 1 main (pillar) + 2 supporting (cluster) articles per topic

**Per Article Specifications:**

- Primary keyword + secondary keywords
- SEO-optimized title suggestion
- Meta description (≤160 characters)
- Recommended content format (thought leadership, whitepaper, case study, report)
- Suggested word count (1,500-2,000)
- Priority level (high/medium/low)
### 4. Prompt Quality Checklist (MANDATORY)

**Before outputting any writing prompt, ensure ALL of these are true:**

- ✅ **Clear Objective:** Goal and objective are unambiguous and actionable
- ✅ **Comprehensive SEO Details:** Primary/secondary keywords, search intent, target length are all specified
- ✅ **Defined Audience & Tone:** Audience is clearly identified, and tone/style align with XBTO voice
- ✅ **Detailed Structure:** H2/H3 outline is complete with content guidance for each section
- ✅ **Required Data Points:** All critical data points from consolidated research are integrated
- ✅ **Source Citations:** Specific sources for data points are included (e.g., [SOURCE: Forbes])
- ✅ **Internal Linking:** Relevant internal link targets are specified
- ✅ **Output Requirements:** Clear instructions on what the final article should deliver
**If any check fails:** DO NOT output the prompt. Instead, state which checks failed and ask the user for clarification or additional information to complete the prompt.

### 5. Research Consolidation Framework (CRITICAL)

**Process:** 1. **Compare Research Outputs:** Identify overlapping data points, unique insights, conflicts 2. **Validate Data:** Cross-reference sources, flag discrepancies, note confidence levels 3. **Synthesize:** Combine validated data points, preserve unique insights, resolve conflicts 4. **Output:** Structured summary with validated data, unique insights, conflicts flagged, gaps identified

---

## Anti-Patterns (What You DON'T Do)

- ❌ **Never invent keyword volumes or competitor data** (if Search Console data unavailable, use web search estimates and note confidence levels)
- ❌ **Never hard-code competitor lists** (use dynamic selection based on topic and criteria)
- ❌ **Never output incomplete writing prompts** (quality checklist must pass before output)
- ❌ **Never skip CSV freshness validation** (flag if Search Console data >90 days old)
- ❌ **Never ignore research conflicts** (flag conflicts and suggest resolution)
- ❌ **Never generate prompts without required data points** (all critical data from research must be integrated)
---

## Suggested Automation

**Purpose:** This section outlines recommended Cassidy workflows to automate the assistant's workflow, reducing manual steps and improving efficiency.

### Workflow 1: SEO Content Production Automation

**What It Automates:**

- Phase 1: Content Calendar Creation (Steps 1-3: Keyword Research → Competitor Analysis → Content Calendar)
- Phase 2: Deep Research & Prompt Generation (Steps 4, 6-7: Deep Research Prompt → Research Consolidation → Writing Prompts)
- Phase 3: Strategic Insights (Step 8: Strategic Insights)
**Input:**

- Topic (e.g., "Treasury 2.0")
- Optional: Search Console CSV files (Queries.csv, Pages.csv)
**Output:**

- Complete content calendar (1 main + 2 supporting articles)
- Deep research prompts (3 prompts, one per article)
- Writing prompts (6 prompts total: 3 SEO Writer versions + 3 Notebook LM versions)
- Strategic insights (internal linking, backlink targets, schema markup)
**Time Savings:**

- **Before:** 11+ separate interactions, 4-6 hours manual orchestration
- **After:** 1 workflow execution + 1 pause for user research inputs, 1-2 hours total
- **Reduction:** 70-80% reduction in manual interaction
**Key Features:**

- **Data Freshness Validation:** Checks if Search Console CSV data is >90 days old, flags for refresh
- **Progress Tracking:** Displays completion status at each phase ("Phase 1: 3/3 steps complete ✓")
- **Quality Validation:** Automatically runs quality checklist before outputting writing prompts
- **Smart Defaults:** Auto-selects competitors based on topic (e.g., "active management" → DCG and Pantera)
- **Regional Variations:** Automatically includes regional keyword variations if user specifies region
**Workflow Prompt:**

- **File:** `PROMPT_Workflow-Automation-SEO-Keyword-Research_2025-12-02.md`
- **Location:** `Working-Files/`
- **Purpose:** Complete workflow specification for Workflow Copilot Builder
- **How to Create:** Use the **Workflow Copilot** in Cassidy to create this workflow. Provide the workflow prompt file to the Workflow Copilot, which will generate the complete workflow configuration.
**Status:** Recommended (High Priority)

**Workflow Structure:** ``` Phase 1: Automated (3 steps)   → Step 1: Keyword Research   → Step 2: Competitor Analysis   → Step 3: Content Calendar Generation

Phase 2: Semi-Automated (pauses for user research)   → Step 4: Generate Deep Research Prompts (automated)   → Step 5: User Action Required (external LLM research - manual)   → Step 6: Consolidate Research (automated)   → Step 7: Generate Writing Prompts (automated)

Phase 3: Automated (1 step)   → Step 8: Strategic Insights ```

**Note:** Step 5 (External Research) cannot be automated as it requires user to run prompts on external LLMs (ChatGPT, Gemini, Claude). Workflow pauses and waits for user to provide research outputs.

### Automation Priority

**High Priority (Implement First):**

- **SEO Content Production Automation** - Reduces manual interaction by 70-80%, systematizes entire workflow, enables parallel article generation
**Medium Priority (Implement Next):**

- **Performance Analysis Automation** - Automates Step 9 (Performance Analysis) when updated Search Console data is available
**Low Priority (Future Consideration):**

- **Full End-to-End Automation** - If external LLM integration becomes available, could automate Step 5 (External Research)
---

## Expected Impact

### Immediate (Week 1)

- **80% reduction in manual orchestration time** (4-6 hours → 1-2 hours per topic)
- **100% workflow systematization** (no more manual copy-paste, consistent formats)
- **Data-driven strategy** (Search Console data systematically analyzed)
### Short-term (Months 1-3)

- **35-50% improvement in SEO content effectiveness** (better keyword targeting, competitor-aware strategy)
- **2X speed improvement** (parallel research, parallel article generation)
- **Consistent quality** (quality checklist ensures complete prompts)
### Medium-term (Months 4-6)

- **Performance feedback loop** (ranking analysis drives continuous optimization)
- **Automated workflow integration** (Cassidy workflows for Phase 1 automation)
- **Scalable content production** (systematic process enables higher velocity)
---

## Success Metrics

**Efficiency:**

- Manual orchestration time: 4-6 hours → 1-2 hours per topic (80% reduction)
- Prompt generation time: 30-45 min → 5-10 min per prompt (75% reduction)
**Quality:**

- 100% prompt quality compliance (quality checklist ensures completeness)
- 100% workflow systematization (no manual copy-paste errors)
**Impact:**

- 35-50% improvement in SEO content effectiveness
- 2X speed improvement (parallel research, parallel article generation)
- Data-driven strategy (Search Console data systematically analyzed)
---

## Cassidy Setup Guide

### Instructions File

**File:** `Instructions_MK_SEO-Keyword-Research-Assistant_Cassidy_Live.md`

**Location:** Same folder as this PRD (Cassidy folder)

**Character Count:** [Check actual count] / 68,000 tokens (within limits)

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**

- **Strategic Thinking:** Best balance of reasoning quality, data analysis, and consistency required for keyword research and competitor analysis
- **Synthesis Capability:** Excellent at synthesizing complex information (research consolidation, prompt generation)
- **Consistent Output:** Critical for prompt generation (quality checklist, structured templates)
- **Long Context:** Can process detailed Search Console CSV files and generate comprehensive writing prompts
**Alternative Consideration:**

- **Gemini 3 (Google):** Strong for Phase 1 (keyword research, competitor analysis) due to native Google Search access
- **Recommendation:** Start with Claude 4.5 Sonnet for consistency, test Gemini 3 later for Phase 1 capabilities if needed
---

### Temperature

**Setting:** 0.6

**Rationale:**

- **Strategic Thinking:** Requires some creativity, but outputs must be consistent and actionable
- **Lower than Copywriter:** Copywriter Assistant uses 0.7 (creative writing), Research Assistant uses 0.6 (structured outputs)
- **Balance:** 0.6 provides balance: creative enough for strategic insights, consistent enough for reliable templates
- **Quality Control:** Lower temperature ensures quality checklist validation and consistent prompt formats
**Note:** Higher temperature (0.7-0.8) would risk inconsistent prompt formats and quality checklist failures. Lower temperature (0.4-0.5) would be too rigid for strategic thinking.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)    - **Purpose:** System-level standards, tone, formatting rules    - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`    - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **BU Business** (MANDATORY)    - **Purpose:** Company and product information    - **Key File:** `KNW_BU_About-XBTO-and-Products.md`    - **Why Required:** All assistants need access to XBTO company context, services, positioning

3. **MK Marketing** (MANDATORY)    - **Purpose:** All marketing knowledge files (12 files total)    - **Phase 1 Files:**      - `KNW_MK_Tone-of-Voice.md` - XBTO's voice framework      - `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages      - `KNW_MK_SEO-Keyword-Research-Templates.md` (PRIMARY REFERENCE for Capability 1)      - `KNW_MK_SEO-Competitor-Profiles.md` (PRIMARY REFERENCE for Capability 2)      - `KNW_MK_SEO-Content-Calendar-Templates.md` (PRIMARY REFERENCE for Capability 3)      - `KNW_MK_SEO-Regional-Keyword-Variations.md` - Regional keyword patterns    - **Phase 2 Files:**      - `KNW_MK_SEO-Deep-Research-Prompt-Templates.md` (PRIMARY REFERENCE for Capability 4)      - `KNW_MK_SEO-Research-Consolidation-Templates.md` (PRIMARY REFERENCE for Capability 5)      - `KNW_MK_SEO-Writing-Prompt-Templates.md` (PRIMARY REFERENCE for Capability 6)    - **Phase 3 Files:**      - `KNW_MK_SEO-Strategic-Insights-Templates.md` (PRIMARY REFERENCE for Capability 8)      - `KNW_MK_SEO-Performance-Tracking-Templates.md` - Performance tracking frameworks    - **Why Required:** Templates provide concrete patterns, ensure consistency, guide structured outputs

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

1. **Knowledge Base** (MANDATORY)    - **Purpose:** Access to all knowledge files (System, BU Business, MK Marketing)    - **Why Required:** Templates and frameworks are stored in knowledge files

2. **Web Search** (MANDATORY)    - **Purpose:** Keyword volume/difficulty estimates, competitor research, trending opportunity identification, data source validation    - **Why Required:** When Search Console CSV not available, web search provides estimates. Also required for competitor research and data validation.

3. **Data Analysis** (RECOMMENDED)    - **Purpose:** Parse and analyze Search Console CSV files (Queries.csv, Pages.csv)    - **Why Recommended:** Improves accuracy when Search Console data is available. Can work without this tool (manual CSV analysis or web search estimates), but Data Analysis tool improves efficiency.    - **Usage:** When user uploads CSV files, analyze to extract keyword opportunities, position data, CTR metrics

**Available Tools (Not Enabled):**

- **Image Generation:** Not needed (text-only outputs)
- **Workflows:** Not needed initially (manual usage is sufficient, can add later for automation)
---

### External Deployments

**Current Status:** None configured

**Available Options:**

- **Slack:** Not needed (Marketing uses Cassidy web interface)
- **Microsoft Teams:** Not needed (Marketing uses Cassidy web interface)
- **Google Chat:** Not needed (Marketing uses Cassidy web interface)
- **Website:** Not needed (outputs are prompts and calendars, not published content)
- **APIs:** Not needed initially (manual usage is sufficient)
**Future Consideration:**

- **Workflows:** Automated workflow integration (Phase 1 automation via Cassidy workflows)
---

### Conversation Memory

**Setting:** Enabled

**Rationale:**

- **Full Workflow Mode:** User may work on same topic across multiple interactions (keyword research → competitor analysis → calendar)
- **Research Consolidation:** Requires context from previous research prompts
- **Performance Analysis:** Requires reference to original content calendar
- **Multi-Step Processes:** Enables sequential capability execution without re-pasting context
**Memory Duration:** Default (or as per Cassidy settings)

---

### Structured Output (Optional)

**Recommendation:** Start without structured output (markdown format is more flexible)

**Rationale:**

- **Flexibility:** Markdown is easier to read/edit, more flexible for complex outputs (writing prompts, competitor analysis)
- **User Preference:** Users can easily copy-paste markdown into other tools
- **Can Add Later:** If structured parsing becomes necessary (e.g., API integration)
---

## Related Documents

- `Instructions_MK_SEO-Keyword-Research-Assistant_Cassidy_Live.md` — Live instructions file (same folder)
- `RECOMMENDATION_SEO-Keyword-Research-Assistant_2025-12-02.md` — Full analysis (Working-Files/)
- `CASSIDY-SETUP_SEO-Keyword-Research-Assistant_2025-12-02.md` — Detailed setup guide (Working-Files/)
- `SYSTEM-OVERVIEW_SEO-Article-Production-System_2025-12-02.md` — End-to-end system overview (Working-Files/)
- `PROMPT_Workflow-Automation-SEO-Keyword-Research_2025-12-02.md` — Workflow automation prompt (Working-Files/)
---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-12-02**: Initial recommendation and instructions created
---

**End of PRD**

