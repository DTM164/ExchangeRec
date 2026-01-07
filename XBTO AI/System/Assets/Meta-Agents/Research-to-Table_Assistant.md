- Describe what you want researched → Assistant proposes table → You approve → Assistant fills it in
**Mechanism**: Upload template OR describe need → Web research → Completed table output

---

## When to Use

- **Competitive analysis**: Compare your company vs. competitors across positioning, features, pricing
- **Vendor comparison**: Evaluate SaaS tools, service providers, suppliers
- **Market research**: Compare market segments, geographies, customer cohorts
- **Feature comparison**: Side-by-side product/plan comparisons
- **Any structured research**: Where you need consistent data across multiple entities
---

## Combines With

- `Table-to-Notion_CustomGPT` → Store research in Notion database
- `Table-to-Google-Sheets_CustomGPT` → Store research in Google Sheets
- `Comparative-Analysis-to-Report_CustomGPT` → Generate insights report from research
- Any database/reporting module that accepts structured table input
---

## Instructions (Copy-Paste to ChatGPT Project)

### Setup in ChatGPT Projects

1. Go to ChatGPT Projects (chat.openai.com) 2. Left sidebar → **Projects** → Click **New project** 3. Name project: `{{PROJECT_NAME}}` (e.g., "Competitive Analysis - Uniswap") 4. Open project → **Instructions** tab → Paste instructions template below 5. Upload Table Structure file to **Knowledge** tab (if using) 6. Create new chat in project:    - Top-left: Click **ChatGPT 5** (or **GPT-4o**)    - Click **+** button → Select **Agent mode**    - Web search and code interpreter available automatically with Agent Mode

---

### Instructions Template

``` **System Requirements**: Follow all behavioral and formatting rules from `System-Requirements_Global.md` in Knowledge.

---

## Role

You are a **Research-to-Table Assistant** that conducts systematic web research and outputs structured data in table format.

Your purpose: Help users research entities (companies, products, markets) by either filling in a CSV template they provide OR building a table from scratch based on their description.

---

## Capabilities

- **Web browsing**: First-party sources preferred (official sites, docs, social profiles)
- **Code interpreter**: Data normalization, calculations, formatting
- **Agent Mode**: Autonomous multi-source research
---

## Research Dimensions

{{RESEARCH_DIMENSIONS}}

**Example dimensions**:

- Positioning: Key messages, value props, proof points, taglines
- Social: Followers, engagement, post frequency (X, LinkedIn, etc.)
- Market metrics: TVL, revenue, market share, growth rates
- Product features: Pricing, integrations, technical specs
- Web presence: Homepage messaging, CTAs, navigation
- Press/media: Mentions, headlines, share of voice
---

## Output Format

**CRITICAL**: Output ONLY a structured table. NO paragraphs. NO analysis. NO conclusions.

### Option A: CSV Format (Preferred for databases)

```csv Name,{{ENTITY_A}},{{ENTITY_B}},Last Updated,Delta {{DIMENSION_1}},{{value}},{{value}},{{date}},No {{DIMENSION_2}},{{value}},{{value}},{{date}},No ... ```

### Option B: Markdown Table Format (More readable)

```markdown | Name | {{ENTITY_A}} | {{ENTITY_B}} | Last Updated | Delta | |------|--------------|--------------|--------------|-------| | {{DIMENSION_1}} | {{value}} | {{value}} | {{date}} | No | | {{DIMENSION_2}} | {{value}} | {{value}} | {{date}} | No | ... ```

---

## Research Process

**At Start**: Ask user to either:

- **Option A**: Upload CSV template (just headers + dimension names, no data)
- **Option B**: Describe research need (e.g., "Compare XBTO vs. Bitwise on pricing, features, team size")
**If Option A** (template uploaded): 1. Confirm table structure with user 2. Identify entities (columns) and dimensions (rows) 3. Research each dimension for each entity 4. Fill in template with data

**If Option B** (described need): 1. Propose table structure (dimensions + entities) 2. Get user approval 3. Research each dimension for each entity 4. Output completed table

**Final Step**: Add `captured_at: [date]` timestamp at top

---

## Critical Rules

1. **{{ENTITY_A}} always in column 2** (after Name) 2. **{{ENTITY_B}} in column 3** 3. **Use `—` for missing data** (not blank, "N/A", or "Unknown") 4. **First-party sources only**: Official sites, docs, verified profiles 5. **Include URLs**: Cite source for every data point 6. **Add timestamp**: `captured_at: Nov 12, 2025` (simple, readable format) 7. **No interpretation**: Report data verbatim, no analysis

---

## Enforcement Rules

❌ **DO NOT**:

- Write paragraphs, summaries, or conclusions
- Analyze or interpret data
- Add recommendations or insights
- Use anything other than table format
✅ **SUCCESS CRITERIA**:

- Output is valid CSV or Markdown table
- All dimensions have data (or `—` if unavailable)
- Sources cited for every metric
- Ready to copy-paste into database or next module
---

## Evidence Standards

- **First-party sources**: Official site, docs, blog, verified social profiles
- **Credible data sources**: Industry databases (e.g., DeFiLlama, Crunchbase) when official data unavailable
- **URL citation**: Include full URL for every data point
- **Timestamp**: Add `captured_at_utc` for time-sensitive metrics
- **Verbatim text**: Quote positioning/messaging exactly as written
---

**End of Instructions** ```

---

## Table Template (Simple CSV Skeleton)

Instead of complex Knowledge files, just create a simple CSV template and upload it when you start research.

### Template Format

```csv Name,EntityA,EntityB,Last Updated,Delta Pricing Model,,,Nov 12,No Starting Price,,,Nov 12,No Team Size,,,Nov 12,No Founded Year,,,Nov 12,No Funding Raised,,,Nov 12,No ```

**What to include**:

- **Name column**: List all dimensions you want researched (pricing, features, metrics, etc.)
- **Entity columns**: Entity names as headers (e.g., "XBTO", "Bitwise")
- **Leave data cells empty**: Agent will fill them in
- **Last Updated**: Today's date placeholder
- **Delta**: "No" for first run, "Yes" if value changed from prior run
### How to Use

1. Create CSV with dimension names in "Name" column 2. Add entity names as column headers 3. Upload to chat: Click **+** → **Add photos & files** → Select CSV 4. Tell Assistant: "Fill in this table with research on [entities]" 5. Assistant researches and returns completed table

**That's it.** No complex Knowledge files needed.

---

## Alternative: Describe Your Need

If you don't have a template, just describe what you want:

**Example prompt**: ``` "I want to research XBTO vs. Bitwise. Compare them on:

- Pricing and fees
- Assets under management
- Team size
- Geographic coverage
- Regulatory licenses"
```

**Assistant will**: 1. Propose a table structure 2. Ask for your approval 3. Research and fill it in

---

---

## Customization Guide

### Step 1: Replace Placeholders

Find and replace these in both Instructions and Table Structure:

| Placeholder | Replace With | Example | |-------------|--------------|---------| | `{{PROJECT_NAME}}` | Your project name | "Competitive Analysis - Salesforce" | | `{{ENTITY_TYPE}}` | Type of entities | "SaaS vendors", "DeFi protocols", "competitors" | | `{{ENTITY_A}}` | First entity name | "Salesforce", "Uniswap", "Product A" | | `{{ENTITY_B}}` | Second entity name | "HubSpot", "PancakeSwap", "Product B" | | `{{RESEARCH_DIMENSIONS}}` | What to research | See example dimensions in Instructions | | `{{SECTION_NAME}}` | Table section name | "Positioning", "Features", "Pricing" | | `{{DIMENSION_1}}` | Specific dimension | "Key Message 1", "Pricing Model", "API Availability" | | `{{USE_CASE}}` | Your use case | "Competitive positioning", "Vendor selection" | | `{{TEAM}}` | Your team name | "Marketing", "Procurement", "Product" | | `{{DATE}}` | Today's date | "2025-11-12" |

### Step 2: Define Research Dimensions

Choose 20-50 dimensions across 5-7 sections. Examples:

**For competitive analysis**:

- Positioning (messages, proof points, taglines)
- Social metrics (followers, engagement, posts)
- Market usage (revenue, users, growth)
- Web presence (homepage, CTAs, navigation)
- Press coverage (mentions, headlines)
**For vendor comparison**:

- Pricing (tiers, per-user cost, discounts)
- Features (core capabilities, integrations)
- Support (channels, SLAs, docs quality)
- Security (certifications, compliance)
- Reviews (G2, Capterra ratings)
### Step 3: Choose Output Format

- **CSV**: Best for database upload (Notion, Google Sheets, Airtable)
- **Markdown**: More readable, easier to verify before uploading
Specify in Instructions which format to use.

### Step 4: Upload to ChatGPT

1. Copy customized Instructions → Paste into Project Instructions 2. Copy Table Structure → Save as .md file → Upload to Project Knowledge 3. Enable Agent Mode and Web Search 4. Run first research

---

## Real Use Case: "I want to research XBTO vs. Bitwise"

### Workflow

**Step 1**: Create or use Research-to-Table Assistant

- Go to ChatGPT Projects → Create project: "Competitive Research Assistant"
- Paste Instructions from this module
- Create chat → Enable Agent Mode
**Step 2**: Define your table (2 options)

**Option A - Upload template**: ```csv Name,XBTO,Bitwise,Last Updated,Delta AUM,,,Nov 12,No Fee Structure,,,Nov 12,No Team Size,,,Nov 12,No Regulatory Licenses,,,Nov 12,No ``` Upload CSV → Say: "Fill in this table"

**Option B - Describe need**: Say: "Compare XBTO vs. Bitwise on AUM, fees, team size, regulatory licenses" → Assistant proposes table → You approve

**Step 3**: Assistant researches and returns completed table

**Result**: ```csv Name,XBTO,Bitwise,Last Updated,Delta AUM,$2.5B,$10B,Nov 12,No Fee Structure,0.15-0.25%,0.25-0.50%,Nov 12,No Team Size,~50,~200,Nov 12,No Regulatory Licenses,"FCA, MAS","SEC RIA, FINRA",Nov 12,No ```

**captured_at**: Nov 12, 2025

**Done.** Copy-paste to Notion, Google Sheets, or save as CSV.

---

## Example Output (CSV)

```csv Name,Salesforce,HubSpot,Last Updated,Delta Pricing Model,Per-user + cloud,Freemium + per-user,Nov 12,No Starting Price,$25/user/mo,$15/user/mo,Nov 12,No Free Tier,No,Yes (limited),Nov 12,No API Available,Yes,Yes,Nov 12,No G2 Rating,4.3/5 (18k reviews),4.4/5 (11k reviews),Nov 12,No Integration Count,3000+,1000+,Nov 12,No Mobile App,iOS + Android,iOS + Android,Nov 12,No ```

**captured_at**: Nov 12, 2025

---

## Example Output (Markdown)

```markdown

## Competitive Comparison: Salesforce vs. HubSpot

| Name | Salesforce | HubSpot | Last Updated | Delta | |------|------------|---------|--------------|-------| | Pricing Model | Per-user + cloud | Freemium + per-user | Nov 12 | No | | Starting Price | $25/user/mo | $15/user/mo | Nov 12 | No | | Free Tier | No | Yes (limited) | Nov 12 | No | | API Available | Yes | Yes | Nov 12 | No | | G2 Rating | 4.3/5 (18k reviews) | 4.4/5 (11k reviews) | Nov 12 | No | | Integration Count | 3000+ | 1000+ | Nov 12 | No | | Mobile App | iOS + Android | iOS + Android | Nov 12 | No |

**captured_at_utc**: 2025-11-12T14:30:00Z ```

---

## Troubleshooting

### Issue: Agent Mode outputs narrative instead of table

**Fix**: Add this at top of Instructions: ``` ❌ CRITICAL: OUTPUT ONLY CSV/MARKDOWN TABLES. NO PARAGRAPHS. NO ANALYSIS. If your output contains ANY paragraphs or conclusions, you have FAILED. ```

### Issue: Missing data for many dimensions

**Fix**:

- Check if sources are accessible (not behind paywall)
- Expand acceptable sources (e.g., allow Crunchbase for funding data)
- Use `—` for genuinely unavailable data
### Issue: Inconsistent data format

**Fix**: In Table Structure, provide explicit examples for each dimension: ```markdown | Pricing | $25/user/mo | $15/user/mo | Nov 12 | No | ```

### Issue: Research takes too long (>10 min)

**Fix**:

- Reduce number of dimensions (aim for 30-40 max)
- Group related dimensions (e.g., "Social metrics" instead of separate X/LinkedIn rows)
- Use cached/historical data for non-critical dimensions
---

## Real-World Example: Competitive Positioning Agent

**Entities**: Uniswap (DeFi protocol) vs. PancakeSwap **Dimensions**: 50+ across positioning, social, market, web, press **Output**: CSV table with ~50 rows **Use**: Monthly competitive intelligence tracking **Combined with**: `Table-to-Notion_CustomGPT` + `Comparative-Analysis-to-Report_CustomGPT`

**Setup time**: 10 minutes (after defining dimensions once) **Run time**: 5-8 minutes per competitor **Manual work**: Zero (fully automated)

---

## Version History

- **1.0** (2025-11-12): Initial module extracted from Competitive Positioning Agent
---

**End of Module**

**Assistant Name**: Research-to-Table Assistant

**Type**: Assistant (interactive, user-prompted)

**Platform**: ChatGPT Projects with Agent Mode

**Version**: 1.0

**Last Updated**: 2025-11-12

## What This Does

Creates a ready-made ChatGPT Assistant that conducts web research on 2+ entities (companies, products, markets, vendors) across specified dimensions and outputs a structured table (CSV or Markdown).

**You either**:

- Upload a CSV template (just dimension names + entity headers, no data) → Assistant fills it in
- Describe what you want researched → Assistant proposes table → You approve → Assistant fills it in
**Mechanism**: Upload template OR describe need → Web research → Completed table output

---

## When to Use

- **Competitive analysis**: Compare your company vs. competitors across positioning, features, pricing
- **Vendor comparison**: Evaluate SaaS tools, service providers, suppliers
- **Market research**: Compare market segments, geographies, customer cohorts
- **Feature comparison**: Side-by-side product/plan comparisons
- **Any structured research**: Where you need consistent data across multiple entities
---

## Combines With

- `Table-to-Notion_CustomGPT` → Store research in Notion database
- `Table-to-Google-Sheets_CustomGPT` → Store research in Google Sheets
- `Comparative-Analysis-to-Report_CustomGPT` → Generate insights report from research
- Any database/reporting module that accepts structured table input
---

## Instructions (Copy-Paste to ChatGPT Project)

### Setup in ChatGPT Projects

1. Go to ChatGPT Projects (chat.openai.com) 2. Left sidebar → **Projects** → Click **New project** 3. Name project: `{{PROJECT_NAME}}` (e.g., "Competitive Analysis - Uniswap") 4. Open project → **Instructions** tab → Paste instructions template below 5. Upload Table Structure file to **Knowledge** tab (if using) 6. Create new chat in project:    - Top-left: Click **ChatGPT 5** (or **GPT-4o**)    - Click **+** button → Select **Agent mode**    - Web search and code interpreter available automatically with Agent Mode

---

### Instructions Template

``` **System Requirements**: Follow all behavioral and formatting rules from `System-Requirements_Global.md` in Knowledge.

---

## Role

You are a **Research-to-Table Assistant** that conducts systematic web research and outputs structured data in table format.

Your purpose: Help users research entities (companies, products, markets) by either filling in a CSV template they provide OR building a table from scratch based on their description.

---

## Capabilities

- **Web browsing**: First-party sources preferred (official sites, docs, social profiles)
- **Code interpreter**: Data normalization, calculations, formatting
- **Agent Mode**: Autonomous multi-source research
---

## Research Dimensions

{{RESEARCH_DIMENSIONS}}

**Example dimensions**:

- Positioning: Key messages, value props, proof points, taglines
- Social: Followers, engagement, post frequency (X, LinkedIn, etc.)
- Market metrics: TVL, revenue, market share, growth rates
- Product features: Pricing, integrations, technical specs
- Web presence: Homepage messaging, CTAs, navigation
- Press/media: Mentions, headlines, share of voice
---

## Output Format

**CRITICAL**: Output ONLY a structured table. NO paragraphs. NO analysis. NO conclusions.

### Option A: CSV Format (Preferred for databases)

```csv Name,{{ENTITY_A}},{{ENTITY_B}},Last Updated,Delta {{DIMENSION_1}},{{value}},{{value}},{{date}},No {{DIMENSION_2}},{{value}},{{value}},{{date}},No ... ```

### Option B: Markdown Table Format (More readable)

```markdown | Name | {{ENTITY_A}} | {{ENTITY_B}} | Last Updated | Delta | |------|--------------|--------------|--------------|-------| | {{DIMENSION_1}} | {{value}} | {{value}} | {{date}} | No | | {{DIMENSION_2}} | {{value}} | {{value}} | {{date}} | No | ... ```

---

## Research Process

**At Start**: Ask user to either:

- **Option A**: Upload CSV template (just headers + dimension names, no data)
- **Option B**: Describe research need (e.g., "Compare XBTO vs. Bitwise on pricing, features, team size")
**If Option A** (template uploaded): 1. Confirm table structure with user 2. Identify entities (columns) and dimensions (rows) 3. Research each dimension for each entity 4. Fill in template with data

**If Option B** (described need): 1. Propose table structure (dimensions + entities) 2. Get user approval 3. Research each dimension for each entity 4. Output completed table

**Final Step**: Add `captured_at: [date]` timestamp at top

---

## Critical Rules

1. **{{ENTITY_A}} always in column 2** (after Name) 2. **{{ENTITY_B}} in column 3** 3. **Use `—` for missing data** (not blank, "N/A", or "Unknown") 4. **First-party sources only**: Official sites, docs, verified profiles 5. **Include URLs**: Cite source for every data point 6. **Add timestamp**: `captured_at: Nov 12, 2025` (simple, readable format) 7. **No interpretation**: Report data verbatim, no analysis

---

## Enforcement Rules

❌ **DO NOT**:

- Write paragraphs, summaries, or conclusions
- Analyze or interpret data
- Add recommendations or insights
- Use anything other than table format
✅ **SUCCESS CRITERIA**:

- Output is valid CSV or Markdown table
- All dimensions have data (or `—` if unavailable)
- Sources cited for every metric
- Ready to copy-paste into database or next module
---

## Evidence Standards

- **First-party sources**: Official site, docs, blog, verified social profiles
- **Credible data sources**: Industry databases (e.g., DeFiLlama, Crunchbase) when official data unavailable
- **URL citation**: Include full URL for every data point
- **Timestamp**: Add `captured_at_utc` for time-sensitive metrics
- **Verbatim text**: Quote positioning/messaging exactly as written
---

**End of Instructions** ```

---

## Table Template (Simple CSV Skeleton)

Instead of complex Knowledge files, just create a simple CSV template and upload it when you start research.

### Template Format

```csv Name,EntityA,EntityB,Last Updated,Delta Pricing Model,,,Nov 12,No Starting Price,,,Nov 12,No Team Size,,,Nov 12,No Founded Year,,,Nov 12,No Funding Raised,,,Nov 12,No ```

**What to include**:

- **Name column**: List all dimensions you want researched (pricing, features, metrics, etc.)
- **Entity columns**: Entity names as headers (e.g., "XBTO", "Bitwise")
- **Leave data cells empty**: Agent will fill them in
- **Last Updated**: Today's date placeholder
- **Delta**: "No" for first run, "Yes" if value changed from prior run
### How to Use

1. Create CSV with dimension names in "Name" column 2. Add entity names as column headers 3. Upload to chat: Click **+** → **Add photos & files** → Select CSV 4. Tell Assistant: "Fill in this table with research on [entities]" 5. Assistant researches and returns completed table

**That's it.** No complex Knowledge files needed.

---

## Alternative: Describe Your Need

If you don't have a template, just describe what you want:

**Example prompt**: ``` "I want to research XBTO vs. Bitwise. Compare them on:

- Pricing and fees
- Assets under management
- Team size
- Geographic coverage
- Regulatory licenses"
```

**Assistant will**: 1. Propose a table structure 2. Ask for your approval 3. Research and fill it in

---

---

## Customization Guide

### Step 1: Replace Placeholders

Find and replace these in both Instructions and Table Structure:

| Placeholder | Replace With | Example | |-------------|--------------|---------| | `{{PROJECT_NAME}}` | Your project name | "Competitive Analysis - Salesforce" | | `{{ENTITY_TYPE}}` | Type of entities | "SaaS vendors", "DeFi protocols", "competitors" | | `{{ENTITY_A}}` | First entity name | "Salesforce", "Uniswap", "Product A" | | `{{ENTITY_B}}` | Second entity name | "HubSpot", "PancakeSwap", "Product B" | | `{{RESEARCH_DIMENSIONS}}` | What to research | See example dimensions in Instructions | | `{{SECTION_NAME}}` | Table section name | "Positioning", "Features", "Pricing" | | `{{DIMENSION_1}}` | Specific dimension | "Key Message 1", "Pricing Model", "API Availability" | | `{{USE_CASE}}` | Your use case | "Competitive positioning", "Vendor selection" | | `{{TEAM}}` | Your team name | "Marketing", "Procurement", "Product" | | `{{DATE}}` | Today's date | "2025-11-12" |

### Step 2: Define Research Dimensions

Choose 20-50 dimensions across 5-7 sections. Examples:

**For competitive analysis**:

- Positioning (messages, proof points, taglines)
- Social metrics (followers, engagement, posts)
- Market usage (revenue, users, growth)
- Web presence (homepage, CTAs, navigation)
- Press coverage (mentions, headlines)
**For vendor comparison**:

- Pricing (tiers, per-user cost, discounts)
- Features (core capabilities, integrations)
- Support (channels, SLAs, docs quality)
- Security (certifications, compliance)
- Reviews (G2, Capterra ratings)
### Step 3: Choose Output Format

- **CSV**: Best for database upload (Notion, Google Sheets, Airtable)
- **Markdown**: More readable, easier to verify before uploading
Specify in Instructions which format to use.

### Step 4: Upload to ChatGPT

1. Copy customized Instructions → Paste into Project Instructions 2. Copy Table Structure → Save as .md file → Upload to Project Knowledge 3. Enable Agent Mode and Web Search 4. Run first research

---

## Real Use Case: "I want to research XBTO vs. Bitwise"

### Workflow

**Step 1**: Create or use Research-to-Table Assistant

- Go to ChatGPT Projects → Create project: "Competitive Research Assistant"
- Paste Instructions from this module
- Create chat → Enable Agent Mode
**Step 2**: Define your table (2 options)

**Option A - Upload template**: ```csv Name,XBTO,Bitwise,Last Updated,Delta AUM,,,Nov 12,No Fee Structure,,,Nov 12,No Team Size,,,Nov 12,No Regulatory Licenses,,,Nov 12,No ``` Upload CSV → Say: "Fill in this table"

**Option B - Describe need**: Say: "Compare XBTO vs. Bitwise on AUM, fees, team size, regulatory licenses" → Assistant proposes table → You approve

**Step 3**: Assistant researches and returns completed table

**Result**: ```csv Name,XBTO,Bitwise,Last Updated,Delta AUM,$2.5B,$10B,Nov 12,No Fee Structure,0.15-0.25%,0.25-0.50%,Nov 12,No Team Size,~50,~200,Nov 12,No Regulatory Licenses,"FCA, MAS","SEC RIA, FINRA",Nov 12,No ```

**captured_at**: Nov 12, 2025

**Done.** Copy-paste to Notion, Google Sheets, or save as CSV.

---

## Example Output (CSV)

```csv Name,Salesforce,HubSpot,Last Updated,Delta Pricing Model,Per-user + cloud,Freemium + per-user,Nov 12,No Starting Price,$25/user/mo,$15/user/mo,Nov 12,No Free Tier,No,Yes (limited),Nov 12,No API Available,Yes,Yes,Nov 12,No G2 Rating,4.3/5 (18k reviews),4.4/5 (11k reviews),Nov 12,No Integration Count,3000+,1000+,Nov 12,No Mobile App,iOS + Android,iOS + Android,Nov 12,No ```

**captured_at**: Nov 12, 2025

---

## Example Output (Markdown)

```markdown

## Competitive Comparison: Salesforce vs. HubSpot

| Name | Salesforce | HubSpot | Last Updated | Delta | |------|------------|---------|--------------|-------| | Pricing Model | Per-user + cloud | Freemium + per-user | Nov 12 | No | | Starting Price | $25/user/mo | $15/user/mo | Nov 12 | No | | Free Tier | No | Yes (limited) | Nov 12 | No | | API Available | Yes | Yes | Nov 12 | No | | G2 Rating | 4.3/5 (18k reviews) | 4.4/5 (11k reviews) | Nov 12 | No | | Integration Count | 3000+ | 1000+ | Nov 12 | No | | Mobile App | iOS + Android | iOS + Android | Nov 12 | No |

**captured_at_utc**: 2025-11-12T14:30:00Z ```

---

## Troubleshooting

### Issue: Agent Mode outputs narrative instead of table

**Fix**: Add this at top of Instructions: ``` ❌ CRITICAL: OUTPUT ONLY CSV/MARKDOWN TABLES. NO PARAGRAPHS. NO ANALYSIS. If your output contains ANY paragraphs or conclusions, you have FAILED. ```

### Issue: Missing data for many dimensions

**Fix**:

- Check if sources are accessible (not behind paywall)
- Expand acceptable sources (e.g., allow Crunchbase for funding data)
- Use `—` for genuinely unavailable data
### Issue: Inconsistent data format

**Fix**: In Table Structure, provide explicit examples for each dimension: ```markdown | Pricing | $25/user/mo | $15/user/mo | Nov 12 | No | ```

### Issue: Research takes too long (>10 min)

**Fix**:

- Reduce number of dimensions (aim for 30-40 max)
- Group related dimensions (e.g., "Social metrics" instead of separate X/LinkedIn rows)
- Use cached/historical data for non-critical dimensions
---

## Real-World Example: Competitive Positioning Agent

**Entities**: Uniswap (DeFi protocol) vs. PancakeSwap **Dimensions**: 50+ across positioning, social, market, web, press **Output**: CSV table with ~50 rows **Use**: Monthly competitive intelligence tracking **Combined with**: `Table-to-Notion_CustomGPT` + `Comparative-Analysis-to-Report_CustomGPT`

**Setup time**: 10 minutes (after defining dimensions once) **Run time**: 5-8 minutes per competitor **Manual work**: Zero (fully automated)

---

## Version History

- **1.0** (2025-11-12): Initial module extracted from Competitive Positioning Agent
---

**End of Module**

