---
Type: PROMPT
Purpose: Workflow Automation Prompt for SEO Keyword Research Assistant
Date: 2025-12-02
Status: For Workflow Copilot Builder
---

# Workflow Automation Prompt: SEO Keyword Research Assistant

**Purpose:** This prompt is designed for the Workflow Copilot Builder to create an automated workflow that orchestrates the complete SEO content production process, reducing manual interactions from 11+ to a streamlined automated flow.

---

## Workflow Objective

Create a Cassidy workflow that automates the complete SEO content production process:

**Input:** User provides topic (e.g., "Treasury 2.0") + optional Search Console CSV files

**Output:** Complete content calendar + all research prompts + all writing prompts ready for execution

**Goal:** Reduce user interaction from 11+ separate requests to 1-2 automated workflow executions

---

## Workflow Structure

### Phase 1: Content Calendar Creation (Automated)

**Step 1: Data Validation**
- **Action:** Check if Search Console CSV files are provided
- **If CSV provided:**
  - Validate data freshness (check date range)
  - Flag if data is >90 days old: "Data is [X] days old. Consider refreshing for accuracy."
  - Flag if data is >30 days old: "Data is recent but consider monthly refresh."
- **If CSV NOT provided:**
  - Note: "Proceeding with web search estimates (Medium confidence)"
  - Continue workflow

**Step 2: Keyword Research**
- **Trigger:** SEO Keyword Research Assistant - Capability 1
- **Input:** Topic + Search Console CSV (if available)
- **Output:** Keyword analysis with prioritized keywords (5-8 keywords)

**Step 3: Competitor Analysis**
- **Trigger:** SEO Keyword Research Assistant - Capability 2
- **Input:** Top keywords from Step 2
- **Output:** Competitor analysis (top 5 competitors, gaps, opportunities)

**Step 4: Content Calendar Generation**
- **Trigger:** SEO Keyword Research Assistant - Capability 3
- **Input:** Keywords (Step 2) + Competitor gaps (Step 3)
- **Output:** Content calendar (1 main + 2 supporting articles)

**Progress Tracking:** Display "Phase 1 Complete: Keyword Research ✓, Competitor Analysis ✓, Content Calendar ✓"

---

### Phase 2: Deep Research & Prompt Generation (Semi-Automated)

**For Each Article in Calendar (3 articles total):**

**Step 5: Generate Deep Research Prompt**
- **Trigger:** SEO Keyword Research Assistant - Capability 4
- **Input:** Article from content calendar
- **Output:** Deep research prompt (ready to run on LLMs)

**Step 6: User Action Required (External Research)**
- **Action:** User runs deep research prompt on 2 LLMs (e.g., ChatGPT + Gemini, Claude + Gemini)
- **Note:** This step cannot be automated (requires external LLM execution)
- **Workflow pauses** and waits for user to provide research outputs

**Step 7: Consolidate Research**
- **Trigger:** SEO Keyword Research Assistant - Capability 5
- **Input:** Research outputs from 2 LLMs (provided by user)
- **Output:** Consolidated research summary (validated data, conflicts flagged, gaps identified)

**Step 8: Generate Writing Prompts**
- **Trigger:** SEO Keyword Research Assistant - Capability 6
- **Input:** Consolidated research (Step 7) + Article from calendar
- **Output:** TWO writing prompts:
  - Version 1: Optimized for SEO Copywriter Assistant
  - Version 2: Optimized for Notebook LM
- **Quality Check:** Automatically validates prompt completeness (quality checklist)

**Progress Tracking:** Display "Article 1: Research Prompt ✓, Waiting for research outputs...", "Article 1: Writing Prompts ✓", etc.

---

### Phase 3: Strategic Insights (Automated)

**Step 9: Generate Strategic Insights**
- **Trigger:** SEO Keyword Research Assistant - Capability 8
- **Input:** Content calendar (from Step 4)
- **Output:** Strategic insights (internal linking, backlink targets, schema markup, seasonal trends)

---

## Workflow Features

### Smart Defaults

**Competitor Auto-Selection:**
- If topic contains "active management" → Auto-suggest DCG and Pantera Capital
- If topic contains "tokenization" → Auto-suggest Galaxy Digital, Coinbase Institutional
- If topic contains "custody" → Auto-suggest Fidelity Digital Assets
- User can override, but defaults save time

**Regional Variations:**
- If user specifies region (USA/UAE/EU), automatically include regional keyword variations
- Reference regional keyword knowledge file proactively

### Data Freshness Validation

**Before Step 2 (Keyword Research):**
- Check if Search Console CSV files provided
- If provided, validate date range
- Flag if >90 days old (recommend refresh)
- Flag if >30 days old (note for accuracy)

### Progress Tracking

**Display progress at each phase:**
- "Phase 1: 3/3 steps complete ✓"
- "Phase 2: Article 1 - 2/3 steps complete (waiting for research outputs)"
- "Phase 3: 1/1 steps complete ✓"

### Quality Validation

**Before outputting writing prompts (Step 8):**
- Automatically run quality checklist:
  - All required sections present
  - H2/H3 structure complete
  - Data points specified
  - Sources cited
  - Internal links specified
  - Keyword usage clear
  - Word count specified
  - Meta fields included
- If any item missing, flag and request clarification

---

## Workflow Output

**Final Output Structure:**

```
## SEO Content Production Package: [Topic]

### Content Calendar
[Complete calendar with 1 main + 2 supporting articles]

### Deep Research Prompts
- Article 1: [Deep research prompt]
- Article 2: [Deep research prompt]
- Article 3: [Deep research prompt]

### Writing Prompts (Ready for Execution)
- Article 1:
  - SEO Copywriter Version: [Complete prompt]
  - Notebook LM Version: [Complete prompt]
- Article 2:
  - SEO Copywriter Version: [Complete prompt]
  - Notebook LM Version: [Complete prompt]
- Article 3:
  - SEO Copywriter Version: [Complete prompt]
  - Notebook LM Version: [Complete prompt]

### Strategic Insights
[Internal linking, backlink targets, schema markup, trends]
```

---

## User Experience

**Workflow Execution:**
1. User provides: Topic + optional Search Console CSV files
2. Workflow executes Phase 1 automatically (3 steps)
3. Workflow pauses for Phase 2 - User provides research outputs
4. Workflow continues Phase 2 automatically (consolidation + prompt generation)
5. Workflow executes Phase 3 automatically (strategic insights)
6. User receives complete package ready for article creation

**Time Savings:**
- **Before:** 11+ separate interactions
- **After:** 1 workflow execution + 1 pause for research outputs
- **Estimated time saved:** 70-80% reduction in manual interaction

---

## Error Handling

**If Search Console CSV invalid:**
- Flag error: "CSV file format invalid. Expected columns: Query, Clicks, Impressions, CTR, Position"
- Fall back to web search estimates
- Continue workflow

**If research outputs missing:**
- Pause workflow
- Display: "Waiting for research outputs. Please provide research summaries from 2 LLMs."
- Resume when provided

**If quality check fails:**
- Flag missing items
- Request clarification
- Do not output incomplete prompt

---

## Integration Points

**SEO Keyword Research Assistant:**
- All capabilities accessible via workflow triggers
- Maintains same quality standards
- Uses same knowledge files

**SEO Copywriter Assistant:**
- Receives writing prompts from workflow
- Executes prompts to create articles
- No changes needed to Copywriter Assistant

**External LLMs (ChatGPT, Gemini, Claude):**
- User runs deep research prompts externally
- Provides research outputs back to workflow
- Workflow consolidates and generates writing prompts

---

## Success Metrics

**Workflow Success Indicators:**
- ✅ Complete content calendar generated
- ✅ All research prompts generated
- ✅ All writing prompts generated and validated
- ✅ Strategic insights provided
- ✅ User interaction reduced from 11+ to 1-2
- ✅ Quality checklist passed for all prompts

---

**End of Workflow Prompt**

