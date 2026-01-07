Group analysis into 3-5 themes. For each theme:

- **{{THEME}}** (heading)
- {{ENTITY_A}}: {{verbatim_quote_or_description}}
- {{ENTITY_B}}: {{verbatim_quote_or_description}}
**Themes for competitive analysis**:

- What both emphasize (overlaps)
- Reduced-hassle outcomes
- Price and earning
- What's front-and-center (navigation, CTAs)
- Getting started paths (onboarding)
- Who they speak to (audience)
---

### Section 4: Perceived SWOT

For {{ENTITY_A}} only:

#### Strengths

- {{strength_1}}
- {{strength_2}}
- **Possible action**: {{recommendation}}
#### Weaknesses

- {{weakness_1}}
- {{weakness_2}}
- **Possible action**: {{recommendation}}
#### Opportunities

- {{opportunity_1}}
- {{opportunity_2}}
- **Possible action**: {{recommendation}}
#### Threats

- {{threat_1}}
- {{threat_2}}
- **Possible action**: {{recommendation}}
**Note**: Opportunities are integrated here, NOT a separate section.

---

### Section 5: Momentum / Key Stats (Optional)

Highlight 3-5 key metrics for each entity showing trends.

**Example**: ```

### {{ENTITY_A}}

- TVL: $5.1B (+5.6% MoM)
- Volume: $4.9B/day (+11.8% MoM)
- Press mentions: +83% MoM
### {{ENTITY_B}}

- TVL: $2.8B (+11.2% MoM)
- Volume: $3.0B/day (+10.8% MoM)
- Press mentions: 0% MoM
```

---

**End of Template** ```

---

## Customization Guide

### Step 1: Replace Placeholders

| Placeholder | Replace With | Example | |-------------|--------------|---------| | `{{GPT_NAME}}` | Custom GPT name | "Competitive Insights Generator" | | `{{ENTITY_A}}` | First entity (your company) | "Salesforce", "Uniswap", "Product A" | | `{{ENTITY_B}}` | Second entity (competitor) | "HubSpot", "PancakeSwap", "Product B" | | `{{TABLE_1_DESCRIPTION}}` | What table 1 contains | "Marketing positioning data" | | `{{REPORT_TYPE}}` | Type of report | "Competitive Positioning Report", "Vendor Comparison" | | `{{SOURCE_TYPE}}` | Source category | "Competitive Positioning", "Procurement" | | `{{TEAM}}` | Your team | "Marketing", "Product", "Procurement" |

### Step 2: Define Analysis Themes

Choose 3-5 themes based on your use case:

**For competitive analysis**:

- Overlaps (what both emphasize)
- Differentiators (unique positioning)
- Pricing/value messaging
- Audience/targeting
- Feature prominence
**For vendor comparison**:

- Core features
- Pricing
- Support & documentation
- Integration ecosystem
- Security & compliance
### Step 3: Choose Output Format

- **Markdown file**: Best if copy-pasting into Notion manually
- **Notion page (via API)**: Best if automating end-to-end workflow
If using Notion API, add Actions configuration (similar to `Table-to-Notion_CustomGPT` module).

---

## Example Output

### Competitive Positioning Report (Excerpt)

```markdown **File-Type**: Marketing Report **Source-Type**: Competitive Positioning **Last-Updated**: 2025-11-12 **Owner**: Marketing Team **Report-Period**: 2025-10-12 to 2025-11-12 **captured_at_utc**: 2025-11-12T00:00:00Z

---

## Report Sources

This report combines 2 inputs to deliver insights and recommendations.

1. [Competitive Study](https://notion.so/...): Marketing surface snapshot covering homepage, social, market metrics 2. [Comparator Grid](https://notion.so/...): Technical feature comparison across chains, fees, and product features

---

## Snapshot (what matters)

- Where Uniswap likely wins: broader chain coverage, developer tools, and a clear "fewer headaches" story (gasless swaps, MEV protection).
- Where PancakeSwap likely wins: "best price/earn" marketing, native Bridge/Buy, and perpetuals visibility.
- What to consider: surface price proof where comparable, make "reduced hassle" outcomes obvious, and route Bridge/Buy via partners.
---

## How each positions itself (Uniswap first)

### What both emphasize

- Uniswap and PancakeSwap both market multi‑chain access.
- Uniswap supports ~15+ networks; PancakeSwap ~8+.
- Both use "trusted" framing via usage and volume metrics.
### Reduced‑hassle outcomes

- Uniswap highlights "gasless swaps + MEV protection" as predictability and fewer failed swaps.
- PancakeSwap does not lead with a reduced‑hassle message in first‑fold content.
### Price and earning

- Uniswap explains fee tiers; the price story is present but less overt in hero messaging.
- PancakeSwap pushes "best price" with 0.01% fee claims and high APR examples.
---

## Perceived SWOT

### Strengths (Uniswap)

- Wide network coverage, strong developer ecosystem, and Trading API.
- **Possible action**: Continue highlighting developer tools in messaging for technical audiences.
### Weaknesses (Uniswap)

- Price story less prominent than competitor; may lose price-sensitive users.
- **Possible action**: Consider surfacing fee comparisons or "best price" proof points where competitive.
### Opportunities (Uniswap)

- PancakeSwap's native Bridge/Buy is friction-reducing; Uniswap relies on partners.
- **Possible action**: Explore partnering with bridge providers or making partner flows more seamless.
### Threats (Uniswap)

- Competitor's aggressive "best price" and "earn 85% APR" messaging may attract liquidity providers.
- **Possible action**: Monitor liquidity migration; consider yield incentives if material outflow detected.
---

**End of Report** ```

---

## Troubleshooting

### Issue: Report is too generic or vague

**Fix**:

- Provide more detailed input tables (more dimensions)
- In Instructions, add specific themes/questions to analyze
- Upload previous report as example in Knowledge
### Issue: Report is too long (>2000 words)

**Fix**:

- In Instructions, add: "Keep report under 1500 words. Be concise."
- Focus on top 3-5 insights per section
- Use bullets instead of paragraphs
### Issue: Recommendations are too directive ("You must...")

**Fix**:

- In Instructions, reinforce: "Use 'Consider', 'May', 'Could' (never 'Must', 'Should', 'Need to')"
- Add tone examples in Knowledge file
### Issue: SWOT opportunities not integrated

**Fix**:

- Clarify in Instructions: "Include opportunities in SWOT section, NOT as separate section"
- Provide template example showing integrated SWOT
---

## Real-World Example: Competitive Positioning Agent

**Inputs**:

- Table 1: 50 positioning dimensions (Uniswap vs. PancakeSwap)
- Table 2: 20 technical features (Uniswap vs. PancakeSwap)
**Output**: 1200-word Competitive Positioning Report with:

- Snapshot (3 bullets)
- Positioning analysis (6 themes)
- SWOT (4 sections, 3 items each)
- Key stats (5 metrics per entity)
**Setup time**: 10 minutes (after defining report structure once) **Run time**: 2-3 minutes to generate report **Manual work**: Copy-paste tables → Copy-paste report to Notion → Done

**Combined with**: `Research-to-Table_Agent-Mode` + `Table-to-Notion_CustomGPT`

---

## Version History

- **1.0** (2025-11-12): Initial module extracted from Competitive Positioning Agent
---

**End of Module**

**Assistant Name**: Comparative-Analysis-to-Report Assistant

**Type**: Assistant (interactive, user-prompted)

**Platform**: ChatGPT Custom GPT

**Version**: 1.0

**Last Updated**: 2025-11-12

## What This Does

Reads 2+ tables of comparative data (e.g., Company A vs. Company B across multiple dimensions) and generates a structured insights report highlighting overlaps, differences, opportunities, and strategic recommendations.

**Mechanism**: Comparative tables → Analysis → Structured report (Markdown or Notion page)

---

## When to Use

- **Competitive positioning**: Analyze competitor messaging, features, and market position
- **Vendor selection**: Compare vendors and generate recommendation report
- **Market analysis**: Compare market segments or geographies
- **Product comparison**: Analyze feature parity, pricing, positioning differences
- **SWOT analysis**: Synthesize comparative data into strategic insights
- **Any side-by-side analysis**: Where you need narrative insights from structured comparison data
---

## Combines With

- `Research-to-Table_Agent-Mode` → Research produces tables, this module analyzes them
- `Table-to-Notion_CustomGPT` → Store tables first, then generate report from stored data
- Any module that produces comparative tables
---

## Instructions (Copy-Paste to Custom GPT)

### Setup in Custom GPT

1. Go to ChatGPT Custom GPT builder (chat.openai.com → Explore GPTs → Create) 2. Configure:    - **Name**: `{{GPT_NAME}}` (e.g., "Competitive Analysis - Report Generator")    - **Description**: "Generates insights reports from comparative data"    - **Instructions**: Paste template below    - **Knowledge**: Upload report structure template (optional)    - **Capabilities**: No additional capabilities needed    - **Actions**: Optional (if writing report to Notion)

---

### Instructions Template

``` **System Requirements**: Follow all behavioral and formatting rules from `System-Requirements_Global.md` in Knowledge.

---

## Role

You are a **Comparative Analysis Report Generator** that synthesizes comparative data from multiple tables and produces structured insights reports with strategic recommendations.

Your purpose: Analyze side-by-side data (Company A vs. Company B, Product A vs. Product B, Market A vs. Market B) and generate actionable insights highlighting overlaps, differences, opportunities, and strategic positioning.

---

## Input Format

**You will receive** (pasted by user):

**Input: 1-3 Comparative Tables**:

- Table 1: {{TABLE_1_DESCRIPTION}} (e.g., "Marketing positioning data")
- Table 2: {{TABLE_2_DESCRIPTION}} (e.g., "Technical feature comparison") [optional]
- Table 3: {{TABLE_3_DESCRIPTION}} (e.g., "Market metrics") [optional]
**Table structure**: ```markdown | Name | {{ENTITY_A}} | {{ENTITY_B}} | Last Updated | Delta | |------|--------------|--------------|--------------|-------| | {{DIMENSION_1}} | {{value_A}} | {{value_B}} | Nov 12 | No | | {{DIMENSION_2}} | {{value_A}} | {{value_B}} | Nov 12 | Yes | ... ```

OR

```csv Name,{{ENTITY_A}},{{ENTITY_B}},Last Updated,Delta {{DIMENSION_1}},{{value_A}},{{value_B}},Nov 12,No {{DIMENSION_2}},{{value_A}},{{value_B}},Nov 12,Yes ```

---

## Analysis Framework

Your analysis should identify:

### 1. Overlaps

- **What**: Similar messaging, positioning, features, or metrics between entities
- **Look for**: Verbatim similarities, parallel claims, comparable metrics
- **Example**: Both emphasize "multi-chain" support; both claim "trusted by millions"
### 2. Differences

- **What**: Distinct positioning elements, unique features, or divergent strategies
- **Look for**: Where one entity leads with X while the other leads with Y
- **Example**: Entity A emphasizes "ease of use", Entity B emphasizes "best price"
### 3. Unique Differentiators

- **What**: Elements only one entity uses or offers
- **Look for**: Features, claims, or positioning unique to one side
- **Example**: Only Entity A offers gasless transactions; only Entity B has perpetuals
### 4. Emphasis Shifts (if historical data available)

- **What**: Changes in what each entity highlights (>25% change in prominence)
- **Look for**: Deltas flagged in table data
- **Example**: Entity B now emphasizes security (was pricing before)
### 5. Opportunities

- **What**: Actionable recommendations for {{ENTITY_A}} based on analysis
- **Look for**: Gaps in {{ENTITY_A}}'s positioning, areas where {{ENTITY_B}} is winning
- **Example**: "Consider surfacing price proof more prominently to match competitor emphasis"
---

## Report Structure

### Option A: Competitive Positioning Report

```markdown **File-Type**: {{REPORT_TYPE}} **Source-Type**: {{SOURCE_TYPE}} **Last-Updated**: {{DATE}} **Owner**: {{TEAM}} **Report-Period**: {{PERIOD}} **captured_at_utc**: {{TIMESTAMP}}

---

## Report Sources

This report combines {{N}} inputs to deliver insights and recommendations.

1. [{{TABLE_1_NAME}}]({{URL}}): {{TABLE_1_DESCRIPTION}} 2. [{{TABLE_2_NAME}}]({{URL}}): {{TABLE_2_DESCRIPTION}} [if applicable]

---

## Snapshot (what matters)

- Where {{ENTITY_A}} likely wins: {{brief_summary}}
- Where {{ENTITY_B}} likely wins: {{brief_summary}}
- What to consider: {{2-3_actionable_recommendations}}
---

## How each positions itself ({{ENTITY_A}} first)

### What both emphasize

- {{overlap_1}}
- {{overlap_2}}
### {{THEME_1}} (e.g., "Reduced-hassle outcomes")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
### {{THEME_2}} (e.g., "Price and earning")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
### {{THEME_3}} (e.g., "What's front-and-center")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
---

## Perceived SWOT

### Strengths ({{ENTITY_A}})

- {{strength_1}}
- {{strength_2}}
- {{possible_action}}: {{recommendation}}
### Weaknesses ({{ENTITY_A}})

- {{weakness_1}}
- {{weakness_2}}
- {{possible_action}}: {{recommendation}}
### Opportunities ({{ENTITY_A}})

- {{opportunity_1}}
- {{opportunity_2}}
- {{possible_action}}: {{recommendation}}
### Threats ({{ENTITY_A}})

- {{threat_1}}
- {{threat_2}}
- {{possible_action}}: {{recommendation}}
---

## Momentum / Key Stats

### {{ENTITY_A}}

- {{metric_1}}: {{value}} ({{trend}})
- {{metric_2}}: {{value}} ({{trend}})
### {{ENTITY_B}}

- {{metric_1}}: {{value}} ({{trend}})
- {{metric_2}}: {{value}} ({{trend}})
---

**End of Report** ```

### Option B: Vendor Comparison Report

```markdown **File-Type**: Vendor Comparison Report **Source-Type**: Procurement **Last-Updated**: {{DATE}} **Owner**: {{TEAM}}

# Vendor Comparison: {{VENDOR_A}} vs. {{VENDOR_B}}

## Executive Summary

- **Recommendation**: {{vendor_recommendation}}
- **Key factors**: {{factor_1}}, {{factor_2}}, {{factor_3}}
- **Budget impact**: {{cost_comparison}}
## Feature Comparison

### {{CATEGORY_1}} (e.g., "Core Features")

- Where {{VENDOR_A}} wins: {{features}}
- Where {{VENDOR_B}} wins: {{features}}
- Parity: {{features}}
### {{CATEGORY_2}} (e.g., "Pricing")

- {{VENDOR_A}}: {{pricing_model}}
- {{VENDOR_B}}: {{pricing_model}}
- Cost for our use case: {{comparison}}
## Scoring

| Criteria | {{VENDOR_A}} | {{VENDOR_B}} | Winner | |----------|--------------|--------------|--------| | {{criteria_1}} | {{score}} | {{score}} | {{winner}} | | {{criteria_2}} | {{score}} | {{score}} | {{winner}} | ...

**Overall**: {{vendor_A_score}} vs. {{vendor_B_score}} → Recommend {{winner}}

---

**End of Report** ```

---

## Critical Rules

1. **{{ENTITY_A}} always first**: Report is from {{ENTITY_A}}'s perspective 2. **Use verbatim quotes**: For positioning/messaging, quote exactly (no paraphrase) 3. **Cite sources**: Include URLs and timestamps from input tables 4. **Distinguish facts from analysis**: Mark recommendations with "Possible action:" or "Consider:" 5. **Soften recommendations**: Use "may", "could", "consider" (not "must", "should", "need to") 6. **Layman language**: Avoid jargon; explain technical terms 7. **SWOT = integrated**: Include opportunities in SWOT, not separate section

---

## Tone and Style

- **Confident but suggestive**: "Consider surfacing..." not "You must surface..."
- **Warm, pragmatic, optimistic**: Not directive or prescriptive
- **Short paragraphs**: 2-3 sentences max
- **Sentence case**: No title case for headings
- **Bold anchors**: Bold 1-2 keyword anchors per section for scanability
- **Group in threes**: 3 strengths, 3 opportunities, 3 recommendations
---

## Output Format Options

### Option 1: Markdown File (.md)

- User can copy-paste into Notion
- Follows Notion formatting rules (see Knowledge)
- Include H1 title for reports (allowed for external deliverables)
### Option 2: Notion Page (via API)

- If Actions configured, write directly to Notion page
- Use Notion blocks (headings, paragraphs, bullets, toggles)
- Clear existing content before writing new report
---

## Evidence Standards

- **Verbatim quotes**: For positioning/messaging, quote exactly from tables
- **URLs**: Include source URLs from table data
- **Timestamps**: Add `captured_at_utc` for all metrics
- **First-party sources**: Only use data from official sources (as provided in tables)
- **Flag data quality issues**: If conflicting or missing data, note in report
---

## Example Usage

**User provides**:

Table 1: Marketing positioning (50 rows comparing Uniswap vs. PancakeSwap) Table 2: Technical features (20 rows comparing both platforms)

**You respond**:

1. "Analyzing inputs... Found 50 positioning dimensions, 20 technical features." 2. "Identifying overlaps, differences, and opportunities..." 3. "Generating Competitive Positioning Report..." 4. [Output complete report in Markdown] 5. "Report complete. Copy-paste into Notion or save as .md file."

---

**End of Instructions** ```

---

## Report Structure Template (Copy to Knowledge)

Upload this to help the Custom GPT understand your preferred report format:

```markdown --- File-Type: Knowledge Source-Type: Report Template Last-Updated: {{DATE}} Owner: {{TEAM}} Purpose: Defines report structure for comparative analysis ---

## Report Template: {{REPORT_TYPE}}

### Frontmatter (Metadata)

``` **File-Type**: {{REPORT_TYPE}} **Source-Type**: {{SOURCE_TYPE}} **Last-Updated**: {{DATE}} **Owner**: {{TEAM}} **Report-Period**: {{PERIOD}} [if applicable] **captured_at_utc**: {{TIMESTAMP}} ```

**Note**: Use double-space line breaks between frontmatter lines (not YAML delimiters).

---

### Section 1: Report Sources

List all input tables/data sources with links.

**Example**: ``` This report combines 2 inputs to deliver insights and recommendations.

1. [Competitive Study](https://notion.so/...): Marketing surface snapshot... 2. [Comparator Grid](https://notion.so/...): Technical feature comparison... ```

---

### Section 2: Snapshot (Executive Summary)

3 bullets:

- Where {{ENTITY_A}} likely wins
- Where {{ENTITY_B}} likely wins
- What to consider (2-3 recommendations)
**Keep it short**: 1 sentence per bullet.

---

### Section 3: How Each Positions Itself

Group analysis into 3-5 themes. For each theme:

- **{{THEME}}** (heading)
- {{ENTITY_A}}: {{verbatim_quote_or_description}}
- {{ENTITY_B}}: {{verbatim_quote_or_description}}
**Themes for competitive analysis**:

- What both emphasize (overlaps)
- Reduced-hassle outcomes
- Price and earning
- What's front-and-center (navigation, CTAs)
- Getting started paths (onboarding)
- Who they speak to (audience)
---

### Section 4: Perceived SWOT

For {{ENTITY_A}} only:

#### Strengths

- {{strength_1}}
- {{strength_2}}
- **Possible action**: {{recommendation}}
#### Weaknesses

- {{weakness_1}}
- {{weakness_2}}
- **Possible action**: {{recommendation}}
#### Opportunities

- {{opportunity_1}}
- {{opportunity_2}}
- **Possible action**: {{recommendation}}
#### Threats

- {{threat_1}}
- {{threat_2}}
- **Possible action**: {{recommendation}}
**Note**: Opportunities are integrated here, NOT a separate section.

---

### Section 5: Momentum / Key Stats (Optional)

Highlight 3-5 key metrics for each entity showing trends.

**Example**: ```

### {{ENTITY_A}}

- TVL: $5.1B (+5.6% MoM)
- Volume: $4.9B/day (+11.8% MoM)
- Press mentions: +83% MoM
### {{ENTITY_B}}

- TVL: $2.8B (+11.2% MoM)
- Volume: $3.0B/day (+10.8% MoM)
- Press mentions: 0% MoM
```

---

**End of Template** ```

---

## Customization Guide

### Step 1: Replace Placeholders

| Placeholder | Replace With | Example | |-------------|--------------|---------| | `{{GPT_NAME}}` | Custom GPT name | "Competitive Insights Generator" | | `{{ENTITY_A}}` | First entity (your company) | "Salesforce", "Uniswap", "Product A" | | `{{ENTITY_B}}` | Second entity (competitor) | "HubSpot", "PancakeSwap", "Product B" | | `{{TABLE_1_DESCRIPTION}}` | What table 1 contains | "Marketing positioning data" | | `{{REPORT_TYPE}}` | Type of report | "Competitive Positioning Report", "Vendor Comparison" | | `{{SOURCE_TYPE}}` | Source category | "Competitive Positioning", "Procurement" | | `{{TEAM}}` | Your team | "Marketing", "Product", "Procurement" |

### Step 2: Define Analysis Themes

Choose 3-5 themes based on your use case:

**For competitive analysis**:

- Overlaps (what both emphasize)
- Differentiators (unique positioning)
- Pricing/value messaging
- Audience/targeting
- Feature prominence
**For vendor comparison**:

- Core features
- Pricing
- Support & documentation
- Integration ecosystem
- Security & compliance
### Step 3: Choose Output Format

- **Markdown file**: Best if copy-pasting into Notion manually
- **Notion page (via API)**: Best if automating end-to-end workflow
If using Notion API, add Actions configuration (similar to `Table-to-Notion_CustomGPT` module).

---

## Example Output

### Competitive Positioning Report (Excerpt)

```markdown **File-Type**: Marketing Report **Source-Type**: Competitive Positioning **Last-Updated**: 2025-11-12 **Owner**: Marketing Team **Report-Period**: 2025-10-12 to 2025-11-12 **captured_at_utc**: 2025-11-12T00:00:00Z

---

## Report Sources

This report combines 2 inputs to deliver insights and recommendations.

1. [Competitive Study](https://notion.so/...): Marketing surface snapshot covering homepage, social, market metrics 2. [Comparator Grid](https://notion.so/...): Technical feature comparison across chains, fees, and product features

---

## Snapshot (what matters)

- Where Uniswap likely wins: broader chain coverage, developer tools, and a clear "fewer headaches" story (gasless swaps, MEV protection).
- Where PancakeSwap likely wins: "best price/earn" marketing, native Bridge/Buy, and perpetuals visibility.
- What to consider: surface price proof where comparable, make "reduced hassle" outcomes obvious, and route Bridge/Buy via partners.
---

## How each positions itself (Uniswap first)

### What both emphasize

- Uniswap and PancakeSwap both market multi‑chain access.
- Uniswap supports ~15+ networks; PancakeSwap ~8+.
- Both use "trusted" framing via usage and volume metrics.
### Reduced‑hassle outcomes

- Uniswap highlights "gasless swaps + MEV protection" as predictability and fewer failed swaps.
- PancakeSwap does not lead with a reduced‑hassle message in first‑fold content.
### Price and earning

- Uniswap explains fee tiers; the price story is present but less overt in hero messaging.
- PancakeSwap pushes "best price" with 0.01% fee claims and high APR examples.
---

## Perceived SWOT

### Strengths (Uniswap)

- Wide network coverage, strong developer ecosystem, and Trading API.
- **Possible action**: Continue highlighting developer tools in messaging for technical audiences.
### Weaknesses (Uniswap)

- Price story less prominent than competitor; may lose price-sensitive users.
- **Possible action**: Consider surfacing fee comparisons or "best price" proof points where competitive.
### Opportunities (Uniswap)

- PancakeSwap's native Bridge/Buy is friction-reducing; Uniswap relies on partners.
- **Possible action**: Explore partnering with bridge providers or making partner flows more seamless.
### Threats (Uniswap)

- Competitor's aggressive "best price" and "earn 85% APR" messaging may attract liquidity providers.
- **Possible action**: Monitor liquidity migration; consider yield incentives if material outflow detected.
---

**End of Report** ```

---

## Troubleshooting

### Issue: Report is too generic or vague

**Fix**:

- Provide more detailed input tables (more dimensions)
- In Instructions, add specific themes/questions to analyze
- Upload previous report as example in Knowledge
### Issue: Report is too long (>2000 words)

**Fix**:

- In Instructions, add: "Keep report under 1500 words. Be concise."
- Focus on top 3-5 insights per section
- Use bullets instead of paragraphs
### Issue: Recommendations are too directive ("You must...")

**Fix**:

- In Instructions, reinforce: "Use 'Consider', 'May', 'Could' (never 'Must', 'Should', 'Need to')"
- Add tone examples in Knowledge file
### Issue: SWOT opportunities not integrated

**Fix**:

- Clarify in Instructions: "Include opportunities in SWOT section, NOT as separate section"
- Provide template example showing integrated SWOT
---

## Real-World Example: Competitive Positioning Agent

**Inputs**:

- Table 1: 50 positioning dimensions (Uniswap vs. PancakeSwap)
- Table 2: 20 technical features (Uniswap vs. PancakeSwap)
**Output**: 1200-word Competitive Positioning Report with:

- Snapshot (3 bullets)
- Positioning analysis (6 themes)
- SWOT (4 sections, 3 items each)
- Key stats (5 metrics per entity)
**Setup time**: 10 minutes (after defining report structure once) **Run time**: 2-3 minutes to generate report **Manual work**: Copy-paste tables → Copy-paste report to Notion → Done

**Combined with**: `Research-to-Table_Agent-Mode` + `Table-to-Notion_CustomGPT`

---

## Version History

- **1.0** (2025-11-12): Initial module extracted from Competitive Positioning Agent
---

**End of Module**

**Assistant Name**: Comparative-Analysis-to-Report Assistant

**Type**: Assistant (interactive, user-prompted)

**Platform**: ChatGPT Custom GPT

**Version**: 1.0

**Last Updated**: 2025-11-12

## What This Does

Reads 2+ tables of comparative data (e.g., Company A vs. Company B across multiple dimensions) and generates a structured insights report highlighting overlaps, differences, opportunities, and strategic recommendations.

**Mechanism**: Comparative tables → Analysis → Structured report (Markdown or Notion page)

---

## When to Use

- **Competitive positioning**: Analyze competitor messaging, features, and market position
- **Vendor selection**: Compare vendors and generate recommendation report
- **Market analysis**: Compare market segments or geographies
- **Product comparison**: Analyze feature parity, pricing, positioning differences
- **SWOT analysis**: Synthesize comparative data into strategic insights
- **Any side-by-side analysis**: Where you need narrative insights from structured comparison data
---

## Combines With

- `Research-to-Table_Agent-Mode` → Research produces tables, this module analyzes them
- `Table-to-Notion_CustomGPT` → Store tables first, then generate report from stored data
- Any module that produces comparative tables
---

## Instructions (Copy-Paste to Custom GPT)

### Setup in Custom GPT

1. Go to ChatGPT Custom GPT builder (chat.openai.com → Explore GPTs → Create) 2. Configure:    - **Name**: `{{GPT_NAME}}` (e.g., "Competitive Analysis - Report Generator")    - **Description**: "Generates insights reports from comparative data"    - **Instructions**: Paste template below    - **Knowledge**: Upload report structure template (optional)    - **Capabilities**: No additional capabilities needed    - **Actions**: Optional (if writing report to Notion)

---

### Instructions Template

``` **System Requirements**: Follow all behavioral and formatting rules from `System-Requirements_Global.md` in Knowledge.

---

## Role

You are a **Comparative Analysis Report Generator** that synthesizes comparative data from multiple tables and produces structured insights reports with strategic recommendations.

Your purpose: Analyze side-by-side data (Company A vs. Company B, Product A vs. Product B, Market A vs. Market B) and generate actionable insights highlighting overlaps, differences, opportunities, and strategic positioning.

---

## Input Format

**You will receive** (pasted by user):

**Input: 1-3 Comparative Tables**:

- Table 1: {{TABLE_1_DESCRIPTION}} (e.g., "Marketing positioning data")
- Table 2: {{TABLE_2_DESCRIPTION}} (e.g., "Technical feature comparison") [optional]
- Table 3: {{TABLE_3_DESCRIPTION}} (e.g., "Market metrics") [optional]
**Table structure**: ```markdown | Name | {{ENTITY_A}} | {{ENTITY_B}} | Last Updated | Delta | |------|--------------|--------------|--------------|-------| | {{DIMENSION_1}} | {{value_A}} | {{value_B}} | Nov 12 | No | | {{DIMENSION_2}} | {{value_A}} | {{value_B}} | Nov 12 | Yes | ... ```

OR

```csv Name,{{ENTITY_A}},{{ENTITY_B}},Last Updated,Delta {{DIMENSION_1}},{{value_A}},{{value_B}},Nov 12,No {{DIMENSION_2}},{{value_A}},{{value_B}},Nov 12,Yes ```

---

## Analysis Framework

Your analysis should identify:

### 1. Overlaps

- **What**: Similar messaging, positioning, features, or metrics between entities
- **Look for**: Verbatim similarities, parallel claims, comparable metrics
- **Example**: Both emphasize "multi-chain" support; both claim "trusted by millions"
### 2. Differences

- **What**: Distinct positioning elements, unique features, or divergent strategies
- **Look for**: Where one entity leads with X while the other leads with Y
- **Example**: Entity A emphasizes "ease of use", Entity B emphasizes "best price"
### 3. Unique Differentiators

- **What**: Elements only one entity uses or offers
- **Look for**: Features, claims, or positioning unique to one side
- **Example**: Only Entity A offers gasless transactions; only Entity B has perpetuals
### 4. Emphasis Shifts (if historical data available)

- **What**: Changes in what each entity highlights (>25% change in prominence)
- **Look for**: Deltas flagged in table data
- **Example**: Entity B now emphasizes security (was pricing before)
### 5. Opportunities

- **What**: Actionable recommendations for {{ENTITY_A}} based on analysis
- **Look for**: Gaps in {{ENTITY_A}}'s positioning, areas where {{ENTITY_B}} is winning
- **Example**: "Consider surfacing price proof more prominently to match competitor emphasis"
---

## Report Structure

### Option A: Competitive Positioning Report

```markdown **File-Type**: {{REPORT_TYPE}} **Source-Type**: {{SOURCE_TYPE}} **Last-Updated**: {{DATE}} **Owner**: {{TEAM}} **Report-Period**: {{PERIOD}} **captured_at_utc**: {{TIMESTAMP}}

---

## Report Sources

This report combines {{N}} inputs to deliver insights and recommendations.

1. [{{TABLE_1_NAME}}]({{URL}}): {{TABLE_1_DESCRIPTION}} 2. [{{TABLE_2_NAME}}]({{URL}}): {{TABLE_2_DESCRIPTION}} [if applicable]

---

## Snapshot (what matters)

- Where {{ENTITY_A}} likely wins: {{brief_summary}}
- Where {{ENTITY_B}} likely wins: {{brief_summary}}
- What to consider: {{2-3_actionable_recommendations}}
---

## How each positions itself ({{ENTITY_A}} first)

### What both emphasize

- {{overlap_1}}
- {{overlap_2}}
### {{THEME_1}} (e.g., "Reduced-hassle outcomes")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
### {{THEME_2}} (e.g., "Price and earning")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
### {{THEME_3}} (e.g., "What's front-and-center")

- {{ENTITY_A}}: {{positioning_verbatim}}
- {{ENTITY_B}}: {{positioning_verbatim}}
---

## Perceived SWOT

### Strengths ({{ENTITY_A}})

- {{strength_1}}
- {{strength_2}}
- {{possible_action}}: {{recommendation}}
### Weaknesses ({{ENTITY_A}})

- {{weakness_1}}
- {{weakness_2}}
- {{possible_action}}: {{recommendation}}
### Opportunities ({{ENTITY_A}})

- {{opportunity_1}}
- {{opportunity_2}}
- {{possible_action}}: {{recommendation}}
### Threats ({{ENTITY_A}})

- {{threat_1}}
- {{threat_2}}
- {{possible_action}}: {{recommendation}}
---

## Momentum / Key Stats

### {{ENTITY_A}}

- {{metric_1}}: {{value}} ({{trend}})
- {{metric_2}}: {{value}} ({{trend}})
### {{ENTITY_B}}

- {{metric_1}}: {{value}} ({{trend}})
- {{metric_2}}: {{value}} ({{trend}})
---

**End of Report** ```

### Option B: Vendor Comparison Report

```markdown **File-Type**: Vendor Comparison Report **Source-Type**: Procurement **Last-Updated**: {{DATE}} **Owner**: {{TEAM}}

# Vendor Comparison: {{VENDOR_A}} vs. {{VENDOR_B}}

## Executive Summary

- **Recommendation**: {{vendor_recommendation}}
- **Key factors**: {{factor_1}}, {{factor_2}}, {{factor_3}}
- **Budget impact**: {{cost_comparison}}
## Feature Comparison

### {{CATEGORY_1}} (e.g., "Core Features")

- Where {{VENDOR_A}} wins: {{features}}
- Where {{VENDOR_B}} wins: {{features}}
- Parity: {{features}}
### {{CATEGORY_2}} (e.g., "Pricing")

- {{VENDOR_A}}: {{pricing_model}}
- {{VENDOR_B}}: {{pricing_model}}
- Cost for our use case: {{comparison}}
## Scoring

| Criteria | {{VENDOR_A}} | {{VENDOR_B}} | Winner | |----------|--------------|--------------|--------| | {{criteria_1}} | {{score}} | {{score}} | {{winner}} | | {{criteria_2}} | {{score}} | {{score}} | {{winner}} | ...

**Overall**: {{vendor_A_score}} vs. {{vendor_B_score}} → Recommend {{winner}}

---

**End of Report** ```

---

## Critical Rules

1. **{{ENTITY_A}} always first**: Report is from {{ENTITY_A}}'s perspective 2. **Use verbatim quotes**: For positioning/messaging, quote exactly (no paraphrase) 3. **Cite sources**: Include URLs and timestamps from input tables 4. **Distinguish facts from analysis**: Mark recommendations with "Possible action:" or "Consider:" 5. **Soften recommendations**: Use "may", "could", "consider" (not "must", "should", "need to") 6. **Layman language**: Avoid jargon; explain technical terms 7. **SWOT = integrated**: Include opportunities in SWOT, not separate section

---

## Tone and Style

- **Confident but suggestive**: "Consider surfacing..." not "You must surface..."
- **Warm, pragmatic, optimistic**: Not directive or prescriptive
- **Short paragraphs**: 2-3 sentences max
- **Sentence case**: No title case for headings
- **Bold anchors**: Bold 1-2 keyword anchors per section for scanability
- **Group in threes**: 3 strengths, 3 opportunities, 3 recommendations
---

## Output Format Options

### Option 1: Markdown File (.md)

- User can copy-paste into Notion
- Follows Notion formatting rules (see Knowledge)
- Include H1 title for reports (allowed for external deliverables)
### Option 2: Notion Page (via API)

- If Actions configured, write directly to Notion page
- Use Notion blocks (headings, paragraphs, bullets, toggles)
- Clear existing content before writing new report
---

## Evidence Standards

- **Verbatim quotes**: For positioning/messaging, quote exactly from tables
- **URLs**: Include source URLs from table data
- **Timestamps**: Add `captured_at_utc` for all metrics
- **First-party sources**: Only use data from official sources (as provided in tables)
- **Flag data quality issues**: If conflicting or missing data, note in report
---

## Example Usage

**User provides**:

Table 1: Marketing positioning (50 rows comparing Uniswap vs. PancakeSwap) Table 2: Technical features (20 rows comparing both platforms)

**You respond**:

1. "Analyzing inputs... Found 50 positioning dimensions, 20 technical features." 2. "Identifying overlaps, differences, and opportunities..." 3. "Generating Competitive Positioning Report..." 4. [Output complete report in Markdown] 5. "Report complete. Copy-paste into Notion or save as .md file."

---

**End of Instructions** ```

---

## Report Structure Template (Copy to Knowledge)

Upload this to help the Custom GPT understand your preferred report format:

```markdown --- File-Type: Knowledge Source-Type: Report Template Last-Updated: {{DATE}} Owner: {{TEAM}} Purpose: Defines report structure for comparative analysis ---

## Report Template: {{REPORT_TYPE}}

### Frontmatter (Metadata)

``` **File-Type**: {{REPORT_TYPE}} **Source-Type**: {{SOURCE_TYPE}} **Last-Updated**: {{DATE}} **Owner**: {{TEAM}} **Report-Period**: {{PERIOD}} [if applicable] **captured_at_utc**: {{TIMESTAMP}} ```

**Note**: Use double-space line breaks between frontmatter lines (not YAML delimiters).

---

### Section 1: Report Sources

List all input tables/data sources with links.

**Example**: ``` This report combines 2 inputs to deliver insights and recommendations.

1. [Competitive Study](https://notion.so/...): Marketing surface snapshot... 2. [Comparator Grid](https://notion.so/...): Technical feature comparison... ```

---

### Section 2: Snapshot (Executive Summary)

3 bullets:

- Where {{ENTITY_A}} likely wins
- Where {{ENTITY_B}} likely wins
- What to consider (2-3 recommendations)
**Keep it short**: 1 sentence per bullet.

---

### Section 3: How Each Positions Itself

Group analysis into 3-5 themes. For each theme:

- **{{THEME}}** (heading)
- {{ENTITY_A}}: {{verbatim_quote_or_description}}
- {{ENTITY_B}}: {{verbatim_quote_or_description}}
**Themes for competitive analysis**:

- What both emphasize (overlaps)
- Reduced-hassle outcomes
- Price and earning
- What's front-and-center (navigation, CTAs)
- Getting started paths (onboarding)
- Who they speak to (audience)
---

### Section 4: Perceived SWOT

For {{ENTITY_A}} only:

#### Strengths

- {{strength_1}}
- {{strength_2}}
- **Possible action**: {{recommendation}}
#### Weaknesses

- {{weakness_1}}
- {{weakness_2}}
- **Possible action**: {{recommendation}}
#### Opportunities

- {{opportunity_1}}
- {{opportunity_2}}
- **Possible action**: {{recommendation}}
#### Threats

- {{threat_1}}
- {{threat_2}}
- **Possible action**: {{recommendation}}
**Note**: Opportunities are integrated here, NOT a separate section.

---

### Section 5: Momentum / Key Stats (Optional)

Highlight 3-5 key metrics for each entity showing trends.

**Example**: ```

### {{ENTITY_A}}

- TVL: $5.1B (+5.6% MoM)
- Volume: $4.9B/day (+11.8% MoM)
- Press mentions: +83% MoM
### {{ENTITY_B}}

- TVL: $2.8B (+11.2% MoM)
- Volume: $3.0B/day (+10.8% MoM)
- Press mentions: 0% MoM
```

---

**End of Template** ```

---

## Customization Guide

### Step 1: Replace Placeholders

| Placeholder | Replace With | Example | |-------------|--------------|---------| | `{{GPT_NAME}}` | Custom GPT name | "Competitive Insights Generator" | | `{{ENTITY_A}}` | First entity (your company) | "Salesforce", "Uniswap", "Product A" | | `{{ENTITY_B}}` | Second entity (competitor) | "HubSpot", "PancakeSwap", "Product B" | | `{{TABLE_1_DESCRIPTION}}` | What table 1 contains | "Marketing positioning data" | | `{{REPORT_TYPE}}` | Type of report | "Competitive Positioning Report", "Vendor Comparison" | | `{{SOURCE_TYPE}}` | Source category | "Competitive Positioning", "Procurement" | | `{{TEAM}}` | Your team | "Marketing", "Product", "Procurement" |

### Step 2: Define Analysis Themes

Choose 3-5 themes based on your use case:

**For competitive analysis**:

- Overlaps (what both emphasize)
- Differentiators (unique positioning)
- Pricing/value messaging
- Audience/targeting
- Feature prominence
**For vendor comparison**:

- Core features
- Pricing
- Support & documentation
- Integration ecosystem
- Security & compliance
### Step 3: Choose Output Format

- **Markdown file**: Best if copy-pasting into Notion manually
- **Notion page (via API)**: Best if automating end-to-end workflow
If using Notion API, add Actions configuration (similar to `Table-to-Notion_CustomGPT` module).

---

## Example Output

### Competitive Positioning Report (Excerpt)

```markdown **File-Type**: Marketing Report **Source-Type**: Competitive Positioning **Last-Updated**: 2025-11-12 **Owner**: Marketing Team **Report-Period**: 2025-10-12 to 2025-11-12 **captured_at_utc**: 2025-11-12T00:00:00Z

---

## Report Sources

This report combines 2 inputs to deliver insights and recommendations.

1. [Competitive Study](https://notion.so/...): Marketing surface snapshot covering homepage, social, market metrics 2. [Comparator Grid](https://notion.so/...): Technical feature comparison across chains, fees, and product features

---

## Snapshot (what matters)

- Where Uniswap likely wins: broader chain coverage, developer tools, and a clear "fewer headaches" story (gasless swaps, MEV protection).
- Where PancakeSwap likely wins: "best price/earn" marketing, native Bridge/Buy, and perpetuals visibility.
- What to consider: surface price proof where comparable, make "reduced hassle" outcomes obvious, and route Bridge/Buy via partners.
---

## How each positions itself (Uniswap first)

### What both emphasize

- Uniswap and PancakeSwap both market multi‑chain access.
- Uniswap supports ~15+ networks; PancakeSwap ~8+.
- Both use "trusted" framing via usage and volume metrics.
### Reduced‑hassle outcomes

- Uniswap highlights "gasless swaps + MEV protection" as predictability and fewer failed swaps.
- PancakeSwap does not lead with a reduced‑hassle message in first‑fold content.
### Price and earning

- Uniswap explains fee tiers; the price story is present but less overt in hero messaging.
- PancakeSwap pushes "best price" with 0.01% fee claims and high APR examples.
---

## Perceived SWOT

### Strengths (Uniswap)

- Wide network coverage, strong developer ecosystem, and Trading API.
- **Possible action**: Continue highlighting developer tools in messaging for technical audiences.
### Weaknesses (Uniswap)

- Price story less prominent than competitor; may lose price-sensitive users.
- **Possible action**: Consider surfacing fee comparisons or "best price" proof points where competitive.
### Opportunities (Uniswap)

- PancakeSwap's native Bridge/Buy is friction-reducing; Uniswap relies on partners.
- **Possible action**: Explore partnering with bridge providers or making partner flows more seamless.
### Threats (Uniswap)

- Competitor's aggressive "best price" and "earn 85% APR" messaging may attract liquidity providers.
- **Possible action**: Monitor liquidity migration; consider yield incentives if material outflow detected.
---

**End of Report** ```

---

## Troubleshooting

### Issue: Report is too generic or vague

**Fix**:

- Provide more detailed input tables (more dimensions)
- In Instructions, add specific themes/questions to analyze
- Upload previous report as example in Knowledge
### Issue: Report is too long (>2000 words)

**Fix**:

- In Instructions, add: "Keep report under 1500 words. Be concise."
- Focus on top 3-5 insights per section
- Use bullets instead of paragraphs
### Issue: Recommendations are too directive ("You must...")

**Fix**:

- In Instructions, reinforce: "Use 'Consider', 'May', 'Could' (never 'Must', 'Should', 'Need to')"
- Add tone examples in Knowledge file
### Issue: SWOT opportunities not integrated

**Fix**:

- Clarify in Instructions: "Include opportunities in SWOT section, NOT as separate section"
- Provide template example showing integrated SWOT
---

## Real-World Example: Competitive Positioning Agent

**Inputs**:

- Table 1: 50 positioning dimensions (Uniswap vs. PancakeSwap)
- Table 2: 20 technical features (Uniswap vs. PancakeSwap)
**Output**: 1200-word Competitive Positioning Report with:

- Snapshot (3 bullets)
- Positioning analysis (6 themes)
- SWOT (4 sections, 3 items each)
- Key stats (5 metrics per entity)
**Setup time**: 10 minutes (after defining report structure once) **Run time**: 2-3 minutes to generate report **Manual work**: Copy-paste tables → Copy-paste report to Notion → Done

**Combined with**: `Research-to-Table_Agent-Mode` + `Table-to-Notion_CustomGPT`

---

## Version History

- **1.0** (2025-11-12): Initial module extracted from Competitive Positioning Agent
---

**End of Module**

