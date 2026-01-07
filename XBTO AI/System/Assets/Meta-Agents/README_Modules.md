**Purpose**: Reusable "lego block" modules for building AI assistants and agents faster.

**Philosophy**: Each module is self-contained, mechanism-focused, and composable. Copy, customize placeholders, and combine modules to build new assistants in minutes instead of hours.

## Assistant vs. Agent

**Assistants** (Interactive, user-prompted):

- You prompt them with a request
- They respond with output
- **Examples**: Research Assistant, Report Generator, Data Analyzer
**Agents** (Automated, triggered):

- Run on schedule or trigger
- Execute workflows autonomously
- **Examples**: Monthly Competitive Intelligence Agent, Daily News Digest Agent
**This folder contains**: Assistant modules (interactive). Agent modules (automation) will be added later.

---

## Module Naming Convention

**Pattern**: `[Input-Type]-to-[Output-Type]_[Platform]`

**Examples**:

- `Research-to-Table_Agent-Mode` → Web research produces structured table
- `Table-to-Notion_CustomGPT` → Table data updates Notion database
- `Comparative-Analysis-to-Report_CustomGPT` → Multiple tables produce insights report
**Why**: Names describe the mechanism (what it does), not the use case (what you use it for). This makes modules reusable across many scenarios.

---

## Available Assistants

### Research Assistants

#### `Research-to-Table Assistant`

- **Type**: Assistant (interactive)
- **Input**: CSV template OR research description
- **Output**: Completed research table (CSV or Markdown)
- **Platform**: ChatGPT Projects with Agent Mode
- **Use Cases**: Competitive analysis, vendor comparison, market research, feature comparison
- **Combines With**: `Table-to-Notion Assistant`, `Comparative-Analysis-to-Report Assistant`
---

### Database Update Assistants

#### `Table-to-Notion Assistant`

- **Type**: Assistant (interactive)
- **Input**: Structured table (CSV or Markdown)
- **Output**: Updated Notion database rows (via API)
- **Platform**: ChatGPT Custom GPT
- **Use Cases**: Research tracking, CRM updates, project tracking, knowledge base population
- **Combines With**: `Research-to-Table Assistant`, `Comparative-Analysis-to-Report Assistant`
---

### Analysis & Reporting Assistants

#### `Comparative-Analysis-to-Report Assistant`

- **Type**: Assistant (interactive)
- **Input**: 2+ tables with comparative data (e.g., Company A vs. Company B)
- **Output**: Structured insights report (Markdown, Notion page)
- **Platform**: ChatGPT Custom GPT
- **Use Cases**: Competitive positioning, vendor selection, market comparison, SWOT analysis
- **Combines With**: `Research-to-Table Assistant`, `Table-to-Notion Assistant`
---

## How to Use Modules

### Step 1: Choose Assistants

- Scan the list above
- Pick 2-3 assistants that fit your workflow
- Example: For competitive analysis, use `Research-to-Table Assistant` → `Table-to-Notion Assistant` → `Comparative-Analysis-to-Report Assistant`
### Step 2: Customize

1. Open the module file (e.g., `Research-to-Table_Assistant.md`) 2. Copy the "Instructions" section 3. Find-replace placeholders (if needed):    - `{{COMPANY_A}}` → Your company name    - `{{COMPANY_B}}` → Competitor name    - `{{DATABASE_ID}}` → Your Notion database ID 4. Paste into ChatGPT (Project or Custom GPT)

### Step 3: Combine

- Chain assistants together (output of Assistant 1 = input of Assistant 2)
- Example workflow: Research → Store in database → Generate report
- Each assistant is independent, so you can swap/replace as needed
**Total setup time**: 10-15 minutes per new assistant

---

## Module Structure

Each module file contains:

1. **What This Does**: Quick description of mechanism 2. **When to Use**: Example use cases 3. **Combines With**: Compatible modules 4. **Instructions**: Copy-paste ready ChatGPT instructions (with placeholders) 5. **Templates**: Table structures, schemas, output formats 6. **Customization Guide**: How to replace placeholders 7. **Example Output**: What the module produces 8. **Troubleshooting**: Common issues and fixes

---

## Assistant Combinations (Examples)

### Competitive Positioning Workflow

``` Research-to-Table Assistant   ↓ (produces comparative table) Table-to-Notion Assistant   ↓ (stores in tracking database) Comparative-Analysis-to-Report Assistant   ↓ (generates positioning insights) ```

### Vendor Comparison Workflow

``` Research-to-Table Assistant   ↓ (produces feature comparison) Table-to-Google-Sheets Assistant (coming soon)   ↓ (stores in procurement tracker) Comparative-Analysis-to-Report Assistant   ↓ (generates vendor recommendation) ```

### Market Research Workflow

``` Research-to-Table Assistant   ↓ (produces market data) Table-to-Notion Assistant   ↓ (stores in market intelligence database) Comparative-Analysis-to-Report Assistant   ↓ (generates market trends report) ```

---

## Design Principles

1. **Mechanism-focused**: Name describes what it does, not what you use it for 2. **Self-contained**: Everything needed is in one file 3. **Placeholder-based**: Use `{{VARIABLE}}` for easy customization 4. **Standard I/O**: Clear input/output formats for chaining modules 5. **Copy-paste ready**: No dependencies, no setup required 6. **Formula + Flexibility**: 80% template, 20% customization

---

## Adding New Modules

Want to contribute a new module? Follow this pattern:

1. **Name**: `[Input-Type]-to-[Output-Type]_[Platform]` 2. **One file**: Everything self-contained in one .md file 3. **Placeholders**: Use `{{VARIABLE}}` for customizable fields 4. **Examples**: Include real-world example output 5. **Test**: Validate module works standalone 6. **Document**: Update this README with module details

---

## Version History

- **2025-11-12**: Initial module system created
  - Assistant 1: `Research-to-Table Assistant`   - Assistant 2: `Table-to-Notion Assistant`   - Assistant 3: `Comparative-Analysis-to-Report Assistant`   - Established Assistant vs. Agent naming distinction

---

## Questions?

Each module file has detailed instructions and troubleshooting. Start with the module that matches your input/output needs, then customize and combine as needed.

