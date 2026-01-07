# PRD_MK_Deep-Topic-Research-Assistant_v1_2025-12-05

Last edited: December 5, 2025 11:54 AM
Last edited by: Daniela Di Noi

**File-Type**: Product-Doc

**Source-Type**: PRD

**Last-Updated**: 2025-12-05

**Owner**: Marketing (Daniela Di Noi)

**Status**: Final

---

## Executive Summary

**What:** Deep Topic Research Assistant that produces comprehensive, institutional-grade research reports (10 sections, 3,000-5,000 words) on crypto, tokenization, digital assets, and institutional finance topics. Serves as upstream research component for both SEO content workflow and Wire newsletter workflow.

**Why:** Current ChatGPT-based research workflow is manual, lacks XBTO context integration, and doesn't systematically leverage internal knowledge or data analysis capabilities. This assistant systematizes research execution, ensures XBTO voice consistency, and produces data-backed reports that feed directly into SEO and Wire content creation.

**Impact:** 60-70% reduction in research time (2-3 hours → 45-60 minutes per topic), 100% source citation compliance, systematic integration of XBTO context, enables parallel research execution for SEO workflow (Cassidy + external LLM simultaneously).

---

## Objective

**What we're building:**

Deep Topic Research Assistant that produces comprehensive, institutional-grade research reports that educate professional decision-makers (investors, executives, fund managers, CIOs, allocators) about crypto, tokenization, digital assets, and institutional finance opportunities.

**Why:**

Current ChatGPT-based research workflow is manual, lacks XBTO context integration, and doesn't systematically leverage internal knowledge or data analysis capabilities. This assistant systematizes research execution, ensures XBTO voice consistency, and produces data-backed reports that feed directly into SEO and Wire content creation.

---

## Problem Statement

**Current state:**

- **Manual execution:** Research conducted on external ChatGPT (no XBTO context integration)
- **No systematic data analysis:** Market data CSVs analyzed manually or not at all
- **Inconsistent source citation:** No systematic source tracking or citation validation
- **No XBTO voice integration:** Generic institutional tone vs. XBTO-specific "Approachable, Optimistic, Expert"
- **No knowledge base leverage:** Doesn't reference existing XBTO research, Wire examples, or company context
- **Sequential execution:** Research conducted sequentially (ChatGPT then Gemini), not in parallel

**Impact:**

- Time-intensive workflow (2-3 hours per research report)
- Inconsistent quality (some reports comprehensive, others incomplete)
- Missed XBTO context (generic institutional research vs. XBTO-specific insights)
- No systematic source validation (risk of outdated or unreliable data)

---

## Solution

Develop a Cassidy-based Deep Topic Research Assistant that:

1. **Executes comprehensive research** (Web Search + Knowledge Base + Data Analysis)
2. **Produces institutional-grade reports** (10 sections, 3,000-5,000 words)
3. **Integrates XBTO context** (company positioning, tone, regulatory compliance)
4. **Validates sources systematically** (Tier 1-3 sources, date validation, triangulation)
5. **Applies XBTO voice** ("Approachable, Optimistic, Expert" tone)
6. **Enables parallel execution** (Cassidy + external LLM simultaneously for SEO workflow)

**Architecture:** Complex Retrieval (Formula 2) with Web Search + Knowledge Base + Data Analysis integration.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Six-Step Process:** Parse Request → Execute Research → Synthesize → Generate Report → Validate Quality → Present Report

The assistant receives research requests (from SEO/Wire assistants or users), executes comprehensive research using multiple data sources, and produces institutional-grade reports ready for downstream use.

### Workflow Diagram

```
[User Input: Research Prompt or Topic]
    ↓
[Parse Request Requirements]
    ↓
[Execute Research (Parallel)]
    ├─ Web Search (Market Data, Regulatory, Industry Reports)
    ├─ Knowledge Base (XBTO Context, Tone, Compliance)
    └─ Data Analysis (CSV Parsing, if provided)
    ↓
[Synthesize Research]
    ↓
[Generate Report (10 Sections)]
    ├─ Executive Summary
    ├─ Market/Topic Overview
    ├─ Latest Developments
    ├─ Key Drivers & Risks
    ├─ Data & Charts
    ├─ Expert Perspectives
    ├─ Implications & Outlook
    ├─ Regional Analysis
    ├─ Use Cases & Examples
    └─ Sources Cited
    ↓
[Validate Quality]
    ├─ Source citation check
    ├─ Date validation
    ├─ XBTO voice check
    └─ Quantification check
    ↓
[Final Output: Complete Research Report]

```

### Step-by-Step Workflow

**Step 1: Parse Research Request**

- **Input:** Research prompt (from SEO/Wire Assistant or user) or topic
- **Process:** Extract research requirements (topic, scope, audience, data sources, output format)
- **Output:** Parsed requirements (research categories, data sources, output structure)
- **Time:** ~1 minute
- **Manual/Automated:** Automated

**Step 2: Execute Research (Parallel)**

- **Input:** Parsed requirements from Step 1
- **Process:**
    - Web Search: Market data, regulatory developments, industry reports, company announcements
    - Knowledge Base: XBTO context, tone, messaging, regulatory compliance
    - Data Analysis: Parse CSVs (if provided), generate insights
- **Output:** Raw research data (market data, regulatory context, XBTO context, CSV insights)
- **Time:** ~15-20 minutes
- **Manual/Automated:** Automated

**Step 3: Synthesize Research**

- **Input:** Raw research data from Step 2
- **Process:**
    - Organize data by research category (Market Data, Regulatory, Use Cases, etc.)
    - Cross-reference sources (validate data points, flag conflicts)
    - Integrate XBTO context (company positioning, tone, compliance)
- **Output:** Synthesized research (organized by category, validated, XBTO-contextualized)
- **Time:** ~10-15 minutes
- **Manual/Automated:** Automated

**Step 4: Generate Report (10 Sections)**

- **Input:** Synthesized research from Step 3
- **Process:**
    - Apply report template (Executive Summary, Market Overview, Latest Developments, etc.)
    - Write each section (3-5 key takeaways per section)
    - Integrate data points (%, $, dates, basis points)
    - Cite sources (inline citations with dates)
- **Output:** Complete research report (10 sections, 3,000-5,000 words)
- **Time:** ~15-20 minutes
- **Manual/Automated:** Automated

**Step 5: Validate Quality**

- **Input:** Complete research report from Step 4
- **Process:**
    - Source citation check (all data points cited with dates)
    - Date validation (flag data >12 months old)
    - XBTO voice check (institutional + approachable)
    - Quantification check (no vague claims like "significant" or "substantial")
- **Output:** Quality-validated research report
- **Time:** ~2-3 minutes
- **Manual/Automated:** Automated

**Step 6: Present Report**

- **Input:** Quality-validated research report from Step 5
- **Process:** Format report with markdown structure, present to user
- **Output:** Complete formatted research report ready for use
- **Time:** ~1 minute
- **Manual/Automated:** Automated

### Workflow Summary

**Total Steps:** 6 (all automated)

**Manual Steps:** None (user provides input, assistant executes all steps)

**Automated Steps:** Steps 1-6 (all automated)

**Total Time:** ~45-60 minutes per research report

**Time Savings:** 60-70% reduction (2-3 hours → 45-60 minutes per topic)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted.

### New Knowledge Files Created

1. **KNW_MK_Deep-Research-Report-Structure_2025-12-05.md**
    - Purpose: Research report structure templates (10 sections, word count guidelines, quality standards)
    - Content: Section templates, quantification mandate, source citation standards, XBTO voice integration, anti-patterns
2. **KNW_MK_Deep-Research-Source-Validation_2025-12-05.md**
    - Purpose: Source validation standards (trusted sources, date validation, confidence levels, conflict resolution)
    - Content: Tier 1-5 source hierarchy, date validation rules, confidence level framework, triangulation guidelines, Never Invent Rule

### Existing Knowledge Files Consulted

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance (MANDATORY for all assistants - BMA, FSRA, AML/CFT, Travel Rule, KYC, PEP)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (existing)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)
- `KNW_MK_Wire-Newsletter-Examples-and-Structure.md` - Institutional research examples (existing)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

### Must Have

**Research Capabilities:**

- Execute comprehensive research (Web Search + Knowledge Base + Data Analysis)
- Produce 10-section reports (Executive Summary, Market Overview, Latest Developments, Key Drivers & Risks, Data & Charts, Expert Perspectives, Implications & Outlook, Regional Analysis, Use Cases, Sources Cited)
- Validate sources systematically (Tier 1-3 sources, date validation, triangulation)
- Apply XBTO voice ("Approachable, Optimistic, Expert")
- Integrate XBTO context (company positioning, regulatory compliance)

**Quality Standards:**

- 100% source citation compliance (all data points cited with dates)
- Quantification mandate (no vague claims like "significant" or "substantial")
- Date validation (flag data >12 months old)
- Never Invent Rule (use placeholders if data unavailable)
- XBTO voice consistency (institutional + approachable)

**Integration Points:**

- Receives research prompts from SEO Keyword Research Assistant
- Receives research prompts from Wire Newsletter Copywriter
- Accepts direct user requests (topic only or topic + CSV)
- Outputs feed into SEO Keyword Research Assistant (consolidation step)
- Outputs feed into Wire Newsletter Copywriter (drafting step)

### Should Have

- Data Analysis integration (parse CSVs, generate insights, create charts)
- Regional analysis (USA vs UAE vs EU comparison)
- Expert perspectives (quotes from analysts, institutions)
- Use cases (real-world implementations, case studies)

### Nice to Have

- Automated workflow integration (trigger from SEO/Wire assistants)
- Performance tracking (research quality metrics, source validation rates)
- Research template library (reusable templates for common topics)

---

## Architecture

### Type: Complex Retrieval (Formula 2)

**Components:**

1. **Knowledge Base (MANDATORY):**
    - System standards (Communication, Behavior, Regulatory Compliance)
    - BU context (About XBTO, Products, Positioning)
    - MK tone/messaging (Tone of Voice, Messaging Framework)
    - NEW: Research templates (structure, source validation, citation standards)
2. **Web Search (CRITICAL):**
    - Real-time market data (BTC ETF flows, stablecoin volumes, protocol updates)
    - Regulatory developments (SEC guidance, MiCA, VARA rules)
    - Industry reports (Coinbase Institutional, Galaxy Research, CoinShares, RWA.xyz)
    - Company announcements (press releases, product launches)
3. **Data Analysis (RECOMMENDED):**
    - Parse market data CSVs (volumes, prices, flows)
    - Generate insights (trends, patterns, anomalies)
    - Create charts (if requested by prompt)

### Integration Points

- **Input:** Research prompt (from SEO Assistant, Wire Assistant, or user)
- **Processing:** Web Search + Knowledge Base + Data Analysis
- **Output:** Comprehensive research report (10 sections, 3,000-5,000 words)

---

## Key Features

### 1. 10-Section Report Structure (MANDATORY)

**What it is:** Standardized report structure with 10 required sections.

**Sections:**

1. Executive Summary (3-5 key takeaways)
2. Market/Topic Overview (context, definitions, scope)
3. Latest Developments (last 12 months)
4. Key Drivers & Risks
5. Data & Charts
6. Expert Perspectives
7. Implications & Outlook
8. Regional Analysis (USA vs UAE vs EU)
9. Use Cases & Examples
10. Sources Cited

**Expected impact:** 100% structural consistency, comprehensive coverage

### 2. Source Validation System (CRITICAL)

**What it is:** Systematic source validation using Tier 1-5 hierarchy.

**Tier 1 (Highest Confidence):** Official company announcements, regulatory filings
**Tier 2 (High Confidence):** Industry research (Galaxy, Coinbase, CoinShares)
**Tier 3 (Medium-High Confidence):** Financial media (Bloomberg, Reuters, CoinDesk)
**Tier 4 (Medium Confidence):** Consulting firms (Deloitte, PwC)
**Tier 5 (Avoid):** Personal blogs, forums, unverified social media

**Expected impact:** 100% source citation compliance, 0% unreliable sources

### 3. Quantification Mandate (CRITICAL)

**What it is:** Every claim must include hard metrics (%, $, dates, basis points).

**Vague Claims Blacklist:**

- ❌ "Significant growth"
- ❌ "Substantial increase"
- ❌ "Growing adoption"

**Quantified Alternatives:**

- ✅ "9% month-on-month growth" (Source: RWA.xyz, Oct 2025)
- ✅ "$30B market size" (Source: RWA.xyz, Oct 2025)

**Expected impact:** 100% quantification compliance, 0% vague claims

### 4. Never Invent Rule (CRITICAL)

**What it is:** Explicit prohibition on inventing market stats, ETF flows, or company data.

**If data unavailable:**

- Use placeholder: [INSERT DATA, SOURCE: BLOOMBERG]
- Flag for user: [DATA NOT AVAILABLE - RECOMMEND CONTACTING...]
- Note data gap: "Most recent data: [Month YYYY]"

**Expected impact:** 100% elimination of hallucinated data

### 5. XBTO Voice Integration (MANDATORY)

**What it is:** Apply XBTO's "Approachable, Optimistic, Expert" tone to institutional research.

**Institutional Depth:**

- Use precise terminology (MPC wallets, ERC-3643, Travel Rule compliance)
- Cite authoritative sources (SEC, ESMA, major asset managers)

**Approachable:**

- Explain jargon on first use
- Use clear, concise language

**Optimistic:**

- Lead with opportunities (not just risks)
- Highlight progress and momentum

**Expert:**

- Demonstrate deep knowledge
- Reference multiple sources

**Expected impact:** 100% XBTO voice consistency

### 6. Data Analysis Integration (RECOMMENDED)

**What it is:** Parse market data CSVs, generate insights, create charts.

**Process:**

1. Parse CSV (extract columns, validate completeness)
2. Calculate trends (growth rates, averages, medians)
3. Identify patterns (seasonality, inflection points)
4. Generate insights (what does this data tell us?)
5. Create charts (if Data Analysis tool available)

**Expected impact:** 30-40% improvement in data-driven insights

---

## Anti-Patterns (What You DON'T Do)

- ❌ **Never invent data** (use placeholders if unavailable)
- ❌ **Never use vague claims** (no "significant," "substantial," "growing" without numbers)
- ❌ **Never cite sources without dates** (all citations must include Month YYYY)
- ❌ **Never use hype language** (no "moon," "revolution," "game-changer")
- ❌ **Never provide investment advice** (research is educational, not advisory)
- ❌ **Never skip source validation** (cross-reference claims with multiple sources)
- ❌ **Never use outdated data without flagging** (flag data >12 months old)
- ❌ **Never bury key insights** (lead with most important information)
- ❌ **Never use unreliable sources** (no blogs, forums, social media)
- ❌ **Never skip sections** (all 10 sections required)

---

## Expected Impact

### Immediate (Week 1)

- **60-70% reduction in research time** (2-3 hours → 45-60 minutes per topic)
- **100% source citation compliance** (all data points cited with dates)
- **Systematic XBTO context integration** (company positioning, tone, compliance)

### Short-term (Months 1-3)

- **Parallel research execution** (Cassidy + external LLM simultaneously for SEO workflow)
- **Data analysis integration** (systematic CSV parsing for market data)
- **Improved research quality** (XBTO voice, quantification mandate, E-E-A-T signals)

### Medium-term (Months 4-6)

- **Research template library** (reusable templates for common topics)
- **Automated research workflows** (trigger research from SEO/Wire assistants)
- **Performance tracking** (research quality metrics, source validation rates)

---

## Success Metrics

**Efficiency:**

- Research time: 2-3 hours → 45-60 minutes per topic (60-70% reduction)
- Source citation rate: 100% (all data points cited with dates)
- Data validation rate: 100% (all data >12 months old flagged)

**Quality:**

- XBTO voice consistency: 100% (institutional + approachable)
- Quantification compliance: 100% (no vague claims)
- E-E-A-T signal integration: 100% (expert perspectives, source citations, update dates)

**Impact:**

- SEO workflow efficiency: 2X speed improvement (parallel research execution)
- Wire workflow quality: 30-40% improvement (institutional depth, quantification)
- Direct user satisfaction: 80%+ (comprehensive, actionable research reports)

---

## Cassidy Setup Guide

### Instructions File

**File:** `Instructions_Cassidy_MK_Deep-Topic-Research-Assistant_v1_2025-12-05.md`

**Location:** Same folder as this PRD

**Character Count:** ~15,000 characters / 68,000 tokens (within limits)

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**

- **Research Quality:** Best balance of reasoning quality, data synthesis, and consistency required for institutional-grade research
- **Long Context:** Can process detailed research prompts and generate comprehensive reports (3,000-5,000 words)
- **Source Integration:** Excellent at synthesizing multiple sources and maintaining citation discipline
- **XBTO Voice:** Proven ability to maintain brand voice while producing institutional content

**Alternative Consideration:**

- **GPT-4o:** Faster inference, but weaker citation discipline (risk of missing sources)
- **Gemini 2.0 Flash:** Strong for web search integration, but less consistent with long-form reports

---

### Temperature

**Setting:** 0.6

**Rationale:**

- **Balanced:** High enough for natural writing, low enough for consistency
- **Research Focus:** Requires precision (data accuracy, source citations) but also readability
- **Same as SEO Keyword Research Assistant:** Proven temperature for research-focused assistants

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
    - Purpose: System-level standards, tone, formatting rules
    - Key Files:
        - `KNW_System_Communication-and-Behavior-Standards.md`
        - `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`
    - Why Required: All assistants must inherit system standards
2. **BU Business** (MANDATORY)
    - Purpose: XBTO business context, products, positioning
    - Key File: `KNW_BU_About-XBTO-and-Products.md`
    - Why Required: Every assistant needs access to XBTO business context
3. **MK Marketing** (MANDATORY)
    - Purpose: Marketing-specific knowledge, research templates, XBTO voice
    - Key Files:
        - `KNW_MK_Deep-Research-Report-Structure_2025-12-05.md` (PRIMARY REFERENCE)
        - `KNW_MK_Deep-Research-Source-Validation_2025-12-05.md` (PRIMARY REFERENCE)
        - `KNW_MK_Tone-of-Voice.md`
        - `KNW_MK_Messaging-Framework.md`
        - `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`
    - Why Required: Research templates and source validation standards are PRIMARY REFERENCES

**Search Mode:** Smart Search (Recommended)

---

### Tools

**Active Tools:**

1. **Knowledge Base** (MANDATORY)
    - Purpose: Access to all knowledge files (System, BU, MK)
    - Why Required: Research templates and XBTO context are stored in knowledge files
2. **Web Search** (CRITICAL)
    - Purpose: Real-time market data, regulatory developments, industry reports, company announcements
    - Why Required: Research requires current data (last 12 months prioritized)
    - Usage: Search for specific data points, validate sources, triangulate claims
3. **Data Analysis** (RECOMMENDED)
    - Purpose: Parse market data CSVs, generate insights, create charts
    - Why Recommended: Improves research quality when market data CSVs are provided
    - Usage: Analyze CSV files to extract trends, patterns, anomalies

**Available Tools (Not Enabled):**

- **Image Generation:** Not needed (charts described if Data Analysis unavailable)
- **Workflows:** Not needed initially (manual usage is sufficient, can add later for automation)

---

### External Deployments

**Current Status:** None configured

**Available Options:**

- **Slack:** Not needed (Marketing uses Cassidy web interface)
- **Microsoft Teams:** Not needed (Marketing uses Cassidy web interface)
- **Website:** Not needed (reports are internal, not published)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**

- **Workflows:** Automated workflow integration (trigger from SEO/Wire assistants)

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**

- **Multi-Step Research:** User may request clarifications or refinements across multiple interactions
- **Context Retention:** Assistant needs to remember research scope and requirements
- **Iterative Refinement:** Enables follow-up questions ("Can you add more data on UAE market?")

---

### Structured Output (Optional)

**Recommendation:** Not required (markdown format is more flexible)

**Rationale:**

- **Flexibility:** Markdown is easier to read/edit, more flexible for complex reports
- **User Preference:** Users can easily copy-paste markdown into other tools
- **Can Add Later:** If structured parsing becomes necessary (e.g., API integration)

---

## Related Documents

- `Instructions_Cassidy_MK_Deep-Topic-Research-Assistant_v1_2025-12-05.md` — Live instructions file (same folder)
- `KNW_MK_Deep-Research-Report-Structure_2025-12-05.md` — Research report structure templates (Knowledge Base)
- `KNW_MK_Deep-Research-Source-Validation_2025-12-05.md` — Source validation standards (Knowledge Base)
- `RECOMMENDATION_MK_Deep-Topic-Research-Assistant_2025-12-05.md` — Full analysis (Working-Files/)
- `WORKFLOW-PROMPT_Knowledge-File-to-Notion-Uploader_2025-12-05.md` — Workflow for uploading knowledge files to Notion

---

## Version History

- **2025-12-05**: Created PRD v1 (final scope documentation)
- **2025-12-05**: Created instructions file and 2 knowledge files
- **2025-12-05**: Created workflow prompt for knowledge file upload automation

---

**End of PRD**