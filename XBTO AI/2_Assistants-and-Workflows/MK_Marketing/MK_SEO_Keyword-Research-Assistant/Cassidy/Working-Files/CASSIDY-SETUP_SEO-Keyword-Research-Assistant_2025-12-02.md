---
Type: SETUP-GUIDE
Purpose: Cassidy Configuration Details for SEO Keyword Research Assistant
Date: 2025-12-02
Status: Ready for Setup
---

# Cassidy Setup: SEO Keyword Research Assistant

**Complete configuration details for setting up the SEO Keyword Research Assistant in Cassidy**

---

## Basic Information

**Assistant Name:** SEO Keyword Research Assistant

**Description:**
XBTO's strategic SEO research assistant that orchestrates the complete SEO content workflow. Analyzes keyword opportunities, researches competitors, creates content calendars, generates deep research prompts, consolidates research outputs, and produces complete writing specifications for the SEO Copywriter Assistant. Transforms topics into fully-researched, prompt-ready specifications that enable first-page-ranking, conversion-focused articles.

**Owner:** Marketing (Daniela Di Noi)

**Status:** Live

---

## Model Configuration

**Primary Model:** Claude 4.5 Sonnet

**Rationale:**
- Best balance of reasoning quality, data analysis, and consistency
- Strong strategic thinking required for keyword research and competitor analysis
- Excellent at synthesizing complex information (research consolidation)
- Consistent output format (critical for prompt generation)

**Alternative Consideration:**
- Gemini 3 (Google) - Strong for Phase 1 (keyword research, competitor analysis) due to native Google Search access
- **Recommendation:** Start with Claude 4.5 Sonnet for consistency, test Gemini 3 later for Phase 1 capabilities if needed

**Temperature:** 0.6

**Rationale:**
- Strategic thinking requires some creativity, but outputs must be consistent and actionable
- Lower than Copywriter Assistant (0.7) because Research Assistant outputs are more structured
- 0.6 provides balance: creative enough for strategic insights, consistent enough for reliable templates

---

## Tools & Capabilities

### Required Tools

**1. Knowledge Base (MANDATORY)**
- **Collections:**
  - **System** (MANDATORY) - Contains `KNW_System_Communication-and-Behavior-Standards.md`
  - **BU Business** (MANDATORY) - Contains `KNW_BU_About-XBTO-and-Products.md` (company context, services, positioning)
  - **MK Marketing** - Contains all `KNW_MK_` knowledge files (12 files total)

**2. Web Search (MANDATORY)**
- Required for:
  - Keyword volume/difficulty estimates (when Search Console data not available)
  - Competitor research (analyzing competitor content, backlinks)
  - Trending opportunity identification (regulatory changes, market events)
  - Data source validation (Forbes, Bloomberg, Galaxy Research, etc.)

### Optional Tools

**3. Data Analysis (RECOMMENDED)**
- **Purpose:** Parse and analyze Search Console CSV files
- **Use Case:** When user uploads `Queries.csv` and `Pages.csv` files
- **Note:** Can work without this tool (manual CSV analysis or web search estimates), but Data Analysis tool improves accuracy

**4. Structured Output (OPTIONAL)**
- **Recommendation:** Start without structured output (markdown format is more flexible)
- **Rationale:** Markdown is easier to read/edit, more flexible for complex outputs
- **Can add later:** If structured parsing becomes necessary

---

## Knowledge Base Configuration

### Required Collections

**1. System Collection (MANDATORY)**
- **Purpose:** System-wide communication and behavior standards
- **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
- **Why:** All assistants inherit these standards (tone, formatting, routing rules)

**2. BU Business Collection (MANDATORY)**
- **Purpose:** Company and product information
- **Key File:** `KNW_BU_About-XBTO-and-Products.md`
- **Why:** All assistants need access to XBTO company context, services, positioning

**3. MK Marketing Collection (MANDATORY)**
- **Purpose:** All marketing knowledge files
- **Files (12 total):**

**Phase 1 (Content Calendar Creation):**
- `KNW_MK_Tone-of-Voice.md` - XBTO's voice framework
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages
- `KNW_MK_SEO-Keyword-Research-Templates.md` - Keyword research templates, Search Console CSV analysis
- `KNW_MK_SEO-Competitor-Profiles.md` - Competitor profiles, selection criteria
- `KNW_MK_SEO-Content-Calendar-Templates.md` - Content calendar structure, series templates
- `KNW_MK_SEO-Regional-Keyword-Variations.md` - Regional keyword patterns (USA, UAE, EU)

**Phase 2 (Deep Research & Prompt Generation):**
- `KNW_MK_SEO-Deep-Research-Prompt-Templates.md` - Deep research prompt structure
- `KNW_MK_SEO-Research-Consolidation-Templates.md` - Research comparison, validation, synthesis
- `KNW_MK_SEO-Writing-Prompt-Templates.md` - Complete writing prompt templates

**Phase 3 (Strategic Insights):**
- `KNW_MK_SEO-Strategic-Insights-Templates.md` - Internal linking, backlink targets, schema markup

**Performance Tracking:**
- `KNW_MK_SEO-Performance-Tracking-Templates.md` - Performance tracking frameworks, optimization strategies

---

## Conversation Memory

**Recommended:** Enabled

**Rationale:**
- User may work on same topic across multiple interactions (keyword research → competitor analysis → calendar)
- Research consolidation requires context from previous research prompts
- Performance analysis requires reference to original content calendar
- Enables "Full Workflow Mode" where assistant executes multiple capabilities sequentially

**Memory Duration:** Default (or as per Cassidy settings)

---

## Advanced Settings

### Response Format

**Format:** Markdown

**Rationale:**
- More flexible than structured output (YAML/JSON)
- Easier to read/edit for users
- Better for complex outputs (writing prompts, competitor analysis)
- Can add structured output later if needed

### Output Constraints

**None Required** - Assistant follows templates from knowledge files

**Note:** Quality checklist is built into instructions (Capability 6 validates prompt completeness before output)

---

## Workflow Integration

### Manual Usage (Default)

**How It Works:**
- User requests each capability separately
- Assistant detects phase/capability from user request
- Executes capability and outputs result
- User orchestrates workflow manually

**Example:**
1. User: "Let's start with keyword research for Treasury 2.0"
2. Assistant: Executes Capability 1 (Keyword Research)
3. User: "Now analyze competitors"
4. Assistant: Executes Capability 2 (Competitor Analysis)
5. etc.

### Automated Workflow (Optional - Future)

**Setup:** Use workflow prompt document to configure in Cassidy Workflows
- **File:** `PROMPT_Workflow-Automation-SEO-Keyword-Research_2025-12-02.md`
- **Purpose:** Automates Phase 1 (3 steps), semi-automates Phase 2 (pauses for user research), automates Phase 3

---

## Testing Checklist

### Phase 1: Content Calendar Creation

**Test 1: Keyword Research**
- [ ] Provide topic: "Treasury 2.0"
- [ ] Optional: Upload Search Console CSV files
- [ ] Verify: Output includes keyword analysis, prioritized keywords (5-8), theme areas
- [ ] Verify: If CSV provided, analyzes real data first; if not, uses web search estimates

**Test 2: Competitor Analysis**
- [ ] Provide top keywords from Test 1
- [ ] Verify: Output includes top 5 competitors, selection rationale, gaps, opportunities
- [ ] Verify: Competitors selected dynamically (not hard-coded)

**Test 3: Content Calendar**
- [ ] Provide keywords + competitor gaps
- [ ] Verify: Output includes 1 main + 2 supporting articles (series structure)
- [ ] Verify: Each article has complete specifications (keywords, title, meta, format, word count)

### Phase 2: Deep Research & Prompt Generation

**Test 4: Deep Research Prompt**
- [ ] Provide article from calendar
- [ ] Verify: Output includes complete research prompt with 6 categories (Market Data, Regulatory, Competitor, Use Cases, Technical, Data Sources)

**Test 5: Research Consolidation**
- [ ] Provide 2 research summaries (simulated ChatGPT + Gemini outputs)
- [ ] Verify: Output includes validated data, unique insights, conflicts flagged, gaps identified

**Test 6: Writing Prompt Generation**
- [ ] Provide consolidated research + article from calendar
- [ ] Verify: Output includes TWO prompts (SEO Writer + Notebook LM versions)
- [ ] Verify: Quality checklist passed (all sections complete, H2/H3 structure, data points, sources)

### Phase 3: Strategic Insights

**Test 7: Strategic Insights**
- [ ] Provide content calendar
- [ ] Verify: Output includes internal linking, backlink targets, schema markup, seasonal trends

### Additional Capabilities

**Test 8: Prompt Refinement**
- [ ] Provide existing prompt + requested changes
- [ ] Verify: Changes applied, structure maintained, quality checklist still passes

**Test 9: Performance Analysis**
- [ ] Provide updated Search Console CSV (30-60 days after publication)
- [ ] Verify: Output includes ranking performance, pattern analysis, optimization recommendations

**Test 10: Full Workflow Mode**
- [ ] Request: "Create complete content calendar and research prompts for [Topic]"
- [ ] Verify: Executes Phase 1 sequentially, provides progress tracking, generates all prompts

---

## Quick Start Guide

### Step 1: Create Assistant in Cassidy

1. **Name:** SEO Keyword Research Assistant
2. **Description:** [Use description from "Basic Information" above]
3. **Model:** Claude 4.5 Sonnet
4. **Temperature:** 0.6
5. **Tools:** Knowledge Base, Web Search, Data Analysis (optional but recommended)

### Step 2: Configure Knowledge Base

1. **Add System Collection** (MANDATORY)
2. **Add BU Business Collection** (MANDATORY) - Contains `KNW_BU_About-XBTO-and-Products.md`
3. **Add MK Marketing Collection** (MANDATORY)
4. **Verify:** All knowledge files are accessible (System standards, About XBTO, 12 marketing files)

### Step 3: Upload Instructions

1. **File:** `Instructions_MK_SEO-Keyword-Research-Assistant_Cassidy_Live.md`
2. **Location:** Assistant Instructions field
3. **Verify:** Instructions are complete and formatted correctly

### Step 4: Enable Conversation Memory

1. **Setting:** Enable Conversation Memory
2. **Rationale:** Required for Full Workflow Mode and multi-step processes

### Step 5: Test Basic Functionality

1. **Test:** "Let's start with keyword research for Treasury 2.0"
2. **Verify:** Assistant executes Capability 1 correctly
3. **Verify:** Output follows template from knowledge files

---

## Configuration Summary

| Setting | Value | Notes |
|---------|-------|-------|
| **Model** | Claude 4.5 Sonnet | Primary choice; Gemini 3 alternative for Phase 1 |
| **Temperature** | 0.6 | Lower than Copywriter (0.7) for structured outputs |
| **Knowledge Base** | System + BU Business + MK Marketing | 13 knowledge files total (12 marketing + 1 business) |
| **Tools** | Knowledge Base, Web Search | Data Analysis optional but recommended |
| **Conversation Memory** | Enabled | Required for Full Workflow Mode |
| **Structured Output** | Disabled | Start with markdown, add later if needed |
| **Response Format** | Markdown | Flexible, easy to read/edit |

---

## Success Indicators

**Assistant is configured correctly if:**
- ✅ Can execute all 9 capabilities
- ✅ Outputs follow templates from knowledge files
- ✅ Quality checklist validates prompts before output
- ✅ Can handle Search Console CSV files (if Data Analysis tool enabled)
- ✅ Can work without CSV files (falls back to web search estimates)
- ✅ Full Workflow Mode executes sequentially
- ✅ Smart defaults work (topic-based competitor auto-selection)

---

## Support & Troubleshooting

**If assistant doesn't follow templates:**
- Verify knowledge files are in correct collections
- Check that instructions reference knowledge files correctly
- Ensure System collection is included (contains behavior standards)

**If outputs are incomplete:**
- Verify quality checklist is running (Capability 6)
- Check that all required knowledge files are accessible
- Ensure conversation memory is enabled (for multi-step processes)

**If Search Console analysis fails:**
- Verify Data Analysis tool is enabled (if using CSV files)
- Check CSV file format (expected columns: Query, Clicks, Impressions, CTR, Position)
- Assistant should fall back to web search estimates if CSV unavailable

---

**End of Setup Guide**

