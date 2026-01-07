10. **Maintenance Tips**     How to keep this file updated as knowledge evolves

11. **Change Log**     Track updates to the master retrieval logic

---

### Example: HR People & Culture Master Retrieval

**High-Value Anchor:** ```markdown

- **Rollover policy**: KNW_HR_Time-Off-and-Holidays.md → § 3 "Rolling Over Unused Time Off"
  - Max 5 days carry over with director approval   - Rollover doesn't accumulate, expires end of following year   - **Excludes France** ```

**Intent Shortcut:** ```markdown | **Query** | **Route** | **Quick Anchor** | |-----------|-----------|------------------| | "Can I carry over vacation days?" | **KNW_HR_Time-Off-and-Holidays.md** | § 3 Rollover policy | | "How many vacation days do I get after 4 years?" | **KNW_HR_Time-Off-and-Holidays.md** | § 4 Tenure increases (+5 days, excludes FR/UAE) | ```

**Retrieval Logic Snippet:** ``` INPUT: user_query

1) Detect intent:    - TIME OFF: "vacation," "PTO," "time off," "holidays," "rollover," "carry over"

2) Route to primary source: KNW_HR_Time-Off-and-Holidays.md

3) If jurisdiction-specific: Note exclusions (e.g., "Excludes France") ```

---

### Platform Considerations

#### Gemini (10-file limit)

**File order:** 1. **Master Retrieval file** ← FIRST FILE (most important) 2-10. Domain knowledge files

**Impact:** Master Retrieval is CRITICAL for Gemini because limited file count means copilot must route efficiently

---

#### ChatGPT (20-file limit)

**File order:** 1. `System-Standards.md` (system rules) 2. **Master Retrieval file** ← SECOND FILE 3-20. Domain knowledge files

**Impact:** Master Retrieval improves speed/accuracy even with more file slots

---

### When Master Retrieval is Most Critical

**✅ MUST HAVE:**

- Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- Copilots with complex routing logic (e.g., Individual vs Entity onboarding)
- Copilots with jurisdiction-specific nuances (e.g., "Excludes France")
- Copilots where speed matters (e.g., onboarding, client servicing)
**Nice to have:**

- Copilots with 3-7 files (helps but less critical)
**Not needed:**

- Single-file copilots or very simple copilots (e.g., PR Newsjacking)
---

### Master Retrieval Success Metrics

**Before Master Retrieval:**

- Copilot searches multiple files before finding answer
- Gives generic answers instead of specific sections
- Misses jurisdiction-specific exclusions
- Takes 10-15 seconds to respond
**After Master Retrieval:**

- Copilot goes straight to correct file + section
- Cites specific paragraphs and policy details
- Always notes jurisdiction exclusions
- Responds in 3-5 seconds
---

### Common Mistakes

**Mistake 1: Creating Master Retrieval as Afterthought**

**Symptom:** Copilot launched, then Master Retrieval added later when retrieval is slow

**Fix:** Create Master Retrieval BEFORE uploading other knowledge files

**Prevention:** Make Master Retrieval file #1 in all setup guides

---

**Mistake 2: Not Updating Master Retrieval When Knowledge Changes**

**Symptom:** Master Retrieval points to old section numbers or renamed files

**Fix:** Update anchors and file names when knowledge files change

**Prevention:** Add "Update Master Retrieval" to knowledge file update checklist

---

**Mistake 3: Master Retrieval Has Too Much Content**

**Symptom:** Master Retrieval file is 1000+ lines and hard to maintain

**Fix:** Keep it concise - routing logic, anchors, shortcuts only (target: 250-400 lines)

**Prevention:** Don't duplicate knowledge content in Master Retrieval, just point to it

---

## Pre-Flight Checklist (Before Creating Knowledge Files)

``` □ Department code confirmed (BD, HR, CS, etc.)? □ Naming convention correct (KNW_ or REF_ prefix)? □ **Master Retrieval file created (MANDATORY if 3+ knowledge files)?** □ Frontmatter ready (File-Type, Department, Topic, Description)? □ Bold anchors planned for key points? □ Quick Links section needed (company-wide copilots)? □ Reference Documents section needed (if PDFs referenced)? ```

---

## Validation Checklist (Before Declaring Done)

``` □ **Master Retrieval file created and uploaded as file #1 (if 3+ knowledge files)** □ File follows KNW_[Dept]_[Topic].md or REF_[Dept]_[Topic].pdf naming □ Frontmatter includes File-Type, Department, Topic, Description (with double-space line breaks) □ No H1 titles (starts at H2) □ Bold anchors used throughout for scannability □ Paragraphs are 3-5 lines max □ "Quick Links" section at end (for company-wide copilots) □ "Reference Documents" section if applicable (linking to REF_ files and Notion folder) □ File uploaded to correct Notion location (matching local structure) □ Notion page title matches local filename exactly (including KNW_/REF_ prefix) ```

---

## Common Mistakes

### Mistake 1: Knowledge Files Missing Quick Links

**Symptom:** Copilot answers questions but doesn't provide links to full documentation

**Root cause:** Knowledge files don't have "Quick Links" section

**Fix:** Add "Quick Links" section to all relevant knowledge files

**Prevention:** Make "Quick Links" MANDATORY for company-wide copilots

---

### Mistake 2: Separate Quick Links File in Gemini

**Symptom:** 11 files needed (Quick Links + 10 topic files) but Gemini only allows 10

**Root cause:** Quick Links created as separate file instead of embedded

**Fix:** Embed Quick Links as sections at the end of each topic file

**Prevention:** Design knowledge structure with 10-file limit in mind from the start

---

**When to update this playbook:**

- New Notion formatting requirement discovered
- New file naming pattern needed
- Better Quick Links approach found
- Platform-specific constraint changes
**Related playbooks:**

- Playbook_Platform-Selection.md (Gemini 10-file limit affects design)
- Playbook_Notion-Cursor-Sync.md (syncing formatted files to Notion)
- Playbook_Instructions.md (what goes in knowledge vs instructions)
---

## Knowledge Registry & Toolkit

### Copilot Registry

**Purpose:** Central registry of all copilots to enable governance, routing, and maturity tracking.

| Copilot Name | Formula | Function | Status | Owner | Deployed | Last Updated | |--------------|---------|----------|--------|-------|----------|--------------| | Brand Copilot | Formula 1 | Marketing | Production | MC/DN | ChatGPT | 2025-11-05 | | CS Onboarding | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | CS Client Servicing | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | Next Actions | Formula 3 | Exec Ops | Production | MC | ChatGPT | 2025-11-06 |

Extend with new copilots plus routing map, metrics, and file paths as copilot fleet grows.

### Knowledge Capture Framework

**Framework:** Capture → Codify → Automate.

**Step 1 – Identify Sources**

- Core workflows, policies, references, edge cases.
- Sources: Notion, SharePoint, SMEs, systems logs.
- Discovery questions: Top 10 questions, longest workflows, high-error processes, escalation triggers.
**Step 2 – Categorize (Hub / Spoke / Reference)**

- Hub = primary workflows, Spoke = variations, Reference = supporting PDFs.
- Use metadata template to log Type, Priority, Source, Owner, Last Updated, Planned file name.
**Step 3 – Validate Completeness**

- Coverage checklist (core workflows, edge cases, escalations).
- Quality checklist (citations, owners, currency).
- Gap analysis template for missing docs/outdated sections.
**Step 4 – Structure Output**

- Build `Knowledge-Inventory.md` with Hub/Spoke/Reference tables, gap log, next steps.
**Best Practices**

- Start broad, document sources, assign owners, validate with SMEs, standardize naming. Never assume—log gaps explicitly.
### Knowledge Index Template

Embed this block in Master Retrieval files:

```markdown

## **X. Knowledge Index (Deployment Reference)**

Quick reference for every file needed at deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location | |-----------|-----------|---------|----------| | `SPOKE_[DEPT]-name.md` | Markdown | [Purpose] | `[Spoke Path]/Knowledge/` |

### **Files from Other Spokes**

| File Name | Source Copilot | Location | Purpose |

### **System-Level Files**

| File Name | Location | Purpose | |-----------|----------|---------| | `CustomGPT-Level_System-Requirements_Global.md` | `Main/00_System-Level/` | Behavioral rules |

### **Quick Upload Checklist**

1. Upload system-level files. 2. Upload this copilot's files. 3. Upload cross-reference files. 4. Paste instructions. ```

### Cross-Copilot Knowledge Reference Template

Add the following section to Master Retrieval + Instructions:

```markdown

## **X. Cross-Copilot Knowledge References**

When questions require other copilots, route using this table:

| Topic | Source Copilot | Location | Example Queries | |-------|----------------|----------|-----------------| | **BMA Government Regulations** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/` | "What does the BMA Code of Practice require?" |

**Routing instruction example:** > **Cross-Reference:** For BMA regulatory requirements, consult the **BMA Regulatory Sounding Board** at `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`. ```

Use detailed topic map to keep routing consistent (BMA regulations, HR policies, CS workflows, Brand guidelines, etc.).

### Master Retrieval Template

Key components:

1. **Retrieval Folder Order** – prioritized list of Hub_/Spoke_/Reference_ sources. 2. **Retrieval Logic** – intent table (Intent, Example Queries, Source Priority). 3. **Retrieval Rules** – verbatim-only, single source, preserve formatting, context tagging, currency warnings. 4. **Example Output** – show verbatim quote + citation format. 5. **File Index & Escalation Contacts** – ensures maintainability.

Use this template verbatim when drafting new Master Retrieval files (replace bracketed text with copilot-specific content).

**Last Updated:** November 17, 2025

**Purpose:** How to structure and format knowledge files

**Builds:** `KNW_[Dept]_[Topic].md` and `REF_[Dept]_[Topic].pdf`

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every knowledge file must follow:**

- **SIMPLE** - Clear structure, no complex formatting
- **PREDICTABLE** - Same format every time, mandatory sections
- **SYSTEMATIC** - Platform-specific rules, validation checklists
**This playbook enforces the golden rule through:**

- Standardized naming convention (same format everywhere)
- Mandatory frontmatter (consistent metadata)
- Platform-specific patterns (Cassidy RAG vs file uploads)
- Systematic validation (pre-flight checklist)
---

## File Naming Convention

**Format:** `[Prefix]_[Dept]_[Topic].md`

**Prefixes:**

- `KNW_` = Knowledge file (core content)
- `REF_` = Reference file (supporting docs, often PDFs)
- `Instructions_` = Instructions file (copilot behavior)
**Examples:**

- ✅ `KNW_HR_Benefits-and-Compensation.md`
- ✅ `REF_HR_ADGM-Data-Protection-Regulations-2021.pdf`
- ✅ `Instructions_HR_People-and-Culture-Copilot.md`
**Department Codes:**

- `BD` = Business Development / Sales
- `CS` = Client Services
- `HR` = People & Culture
- `RC` = Risk & Compliance
- `MK` = Marketing
- `BU` = Business & Brand
- `PT` = Productivity (Next Actions)
---

## Notion Formatting Rules (MANDATORY)

Every Knowledge file uploaded to Notion MUST follow these rules:

### 0. Compatibility (CRITICAL)

**AVOID Complex Markdown Tables:**

- Notion struggles to parse markdown tables with complex content (bullets, code blocks, or pipes `|` inside cells).
- **Rule:** If a table cell requires bullet points or multiple lines, **convert the table to a list**.
- **Rule:** Ensure blank lines exist before and after all horizontal rules (`---`).
**Templates & Email Scripts:**

- Use **Code Blocks** (` ```text `) for email templates or scripts.
- **Why:** Preserves exact spacing/line breaks and makes copying easy.
- **Avoid:** Blockquotes (`>`) for templates with complex internal formatting (lists inside quotes often break).
**Indentation Warning:**

- **Do NOT indent paragraphs** with 4 spaces or a tab. Notion interprets this as a Code Block.
- Keep text flush left unless nesting a list item.
**❌ BAD (Breaks in Notion):** ```markdown | Column 1 | Column 2 | | :--- | :--- | | Item 1 | - Detail A<br>- Detail B | ```

**✅ GOOD (Safe for Notion):** ```markdown

### Column 1 Item

- Detail A
- Detail B
```

---

### 1. Frontmatter (Top of File)

**Format:** ```markdown **File-Type**: [Knowledge/Reference/Instructions] **Department**: [Department Name] **Topic**: [Topic Name]

**Description**: [1-2 sentence description] ```

**Line breaks:** Use double-space between each line (for Notion rendering)

**❌ BAD:** ```markdown --- title: "Benefits Guide" department: "HR" --- ```

**✅ GOOD:** ```markdown **File-Type**: Knowledge

**Department**: People & Culture

**Topic**: Benefits and Compensation

**Description**: Comprehensive guide to employee benefits, ESOP, health insurance, pension plans, and pay dates by jurisdiction. ```

---

### 2. No H1 Titles

**❌ BAD:** ```markdown

# Benefits and Compensation

```

**✅ GOOD:** ```markdown

## Benefits and Compensation

```

**Why:** Notion treats H1 as page titles. Start internal docs at H2.

---

### 3. Bold Anchors

**Use bold 1-2 word anchors** at the start of key paragraphs/bullets for scannability.

**❌ BAD:** ```markdown

- Employees are entitled to 20 days of PTO annually
```

**✅ GOOD:** ```markdown

- **PTO entitlement:** Employees are entitled to 20 days annually
```

---

### 4. Paragraph Length

**Max 3-5 lines per paragraph.** Break long paragraphs into smaller chunks.

**❌ BAD:** 10-line paragraph

**✅ GOOD:** 3-4 line paragraph → blank line → next 3-4 line paragraph

---

### 5. Quick Links Section (Company-Wide Copilots)

For company-wide copilots (HR, Business & Brand, etc.), **ALWAYS include a "Quick Links" section at the end** with direct URLs to relevant resources.

**Format:** ```markdown ---

## Quick Links

**[Category]:**

- [Link text](https://notion.so/...) - [Optional description]
- [Link text](https://drive.google.com/...) - [Optional description]
**[Category 2]:**

- [Link text](https://...) - [Optional description]
```

**Example from HR People & Culture:** ```markdown

## Quick Links

**Benefits & Compensation:**

- [Employee Benefits (Full Guide)](https://www.notion.so/xbto/Employee-benefits-...)
- [Employee Stock Options (ESOP) FAQ](https://drive.google.com/file/d/...)
- [Team Directory](https://www.notion.so/xbto/...)
**Time Off:**

- [How to Request Time Off](https://www.notion.so/xbto/...)
- [Google XBTO PTO Calendar](https://calendar.google.com/...)
- [Bank/Public Holidays](https://www.notion.so/xbto/...)
```

**Why this matters:** Links turn copilot responses from "here's the answer" to "here's the answer + here's where to find more info." Massively improves usefulness.

---

### 6. Reference Documents Section (Where Applicable)

If a Knowledge file references PDF files (handbooks, regulations, etc.), **include a "Reference Documents" section** linking to: 1. The specific REF_ files 2. The Notion department folder where these files live

**Example:** ```markdown ---

## Reference Documents

**Related Reference Files:**

- REF_HR_ADGM-Data-Protection-Regulations-2021.pdf
- REF_HR_UAE-Labour-Law-2021.pdf
- REF_HR_UAE-Visa-Sponsorship-Guide-2024.pdf
**📂 All HR reference files:** [HR_People Department Folder](https://www.notion.so/xbto/HR_People-2ad9a0d59e49814fbebef3deda671b47) ```

---

## Knowledge File Structure Template

```markdown **File-Type**: Knowledge

**Department**: [Department]

**Topic**: [Topic]

**Description**: [1-2 sentence description]

---

## [Section 1]

**[Bold anchor]:** [Content]

**[Bold anchor]:** [Content]

---

## [Section 2]

**[Bold anchor]:** [Content]

---

## Quick Links

**[Category]:**

- [Link text](URL) - Description
**[Category 2]:**

- [Link text](URL) - Description
---

## Reference Documents

**Related Reference Files:**

- REF_[Dept]_[Filename].pdf
**📂 All [Dept] reference files:** [Link to Notion folder] ```

---

## The "80% Upfront" Pattern (Onboarding Copilots)

**When building onboarding or trainee copilots, create ONE comprehensive "curriculum" or "essentials" file that gives 80% of what a new person needs upfront.**

**Examples:**

- **BD Trainee:** `KNW_BD-Onboarding-Curriculum.md` (comprehensive overview, then 6 topic files for deep dives)
- **HR People & Culture:** `KNW_HR_Employee-Onboarding-Essentials.md` (Day 1, Week 1, how we work, common Q&A, all links)
**Structure:** ```markdown

## Day 1 Essentials

[What they need to do on Day 1]

## Week 1 Must-Knows

[What they need to know in Week 1]

## How We Work

[Cultural context, key processes]

## Quick Reference

[Common Q&A, who to contact]

## Quick Links

[All critical links in one place] ```

**Why this pattern works:**

- New people are overwhelmed → Give them one file to read first
- They get 80% of context upfront → Then use topic files for deep dives
- Reduces repetitive questions → They can self-serve
---

## Platform-Specific Patterns

### Gemini Pattern: Embed Quick Links in Files (10-file limit)

**Problem:** Need Quick Links + 10 topic files = 11 files (over Gemini's 10-file limit)

**Solution:** Embed Quick Links as sections at the END of each knowledge file

**Result:** 10 files total (no separate Quick Links file needed)

---

---

## Master Retrieval File (MANDATORY FOR ALL COPILOTS)

**What it is:** A "routing brain" file that tells the copilot where to find specific information

**Why it matters:**

- **Speeds up retrieval:** Copilot knows exactly which file to check
- **Improves accuracy:** Provides quick-jump anchors to specific sections within files
- **Reduces hallucination:** Always pairs query with correct source
- **Handles complexity:** Maps intent shortcuts (e.g., "Can I carry over vacation?" → Time-Off file § 3)
---

### File Naming Convention

**Format:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Examples:**

- `KNW_HR_Master-Retrieval-People-Culture.md`
- `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`
- `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md`
- `Knowledge_RC_Master-Retrieval-Risk-Compliance.md`
---

### Master Retrieval File Structure

**Required sections:**

1. **Purpose**    What this file does and why it exists

2. **Canonical Knowledge Files (Exact Names)**    List all knowledge files with exact names and what each covers

3. **Retrieval Folder Order (Priority Logic)**    Table mapping query types to primary/secondary sources

4. **Retrieval Logic (Step-by-Step)**    Pseudocode showing how to detect intent and route to correct file

5. **High-Value Anchors (Quick-Jump References)**    Specific sections within files for common queries    Format: `[File].md → § [Section Number] "[Section Title]"`

6. **Intent Shortcuts (Common Queries → Routes)**    Table mapping example queries to specific files and sections

7. **Guardrails (Apply in Every Response)**    Key rules specific to this copilot's domain

8. **Escalation Contacts**    Who to contact when information is missing

9. **Fitness-for-Use Notes (Why This File Matters)**    Explain the value of this retrieval manifest

10. **Maintenance Tips**     How to keep this file updated as knowledge evolves

11. **Change Log**     Track updates to the master retrieval logic

---

### Example: HR People & Culture Master Retrieval

**High-Value Anchor:** ```markdown

- **Rollover policy**: KNW_HR_Time-Off-and-Holidays.md → § 3 "Rolling Over Unused Time Off"
  - Max 5 days carry over with director approval   - Rollover doesn't accumulate, expires end of following year   - **Excludes France** ```

**Intent Shortcut:** ```markdown | **Query** | **Route** | **Quick Anchor** | |-----------|-----------|------------------| | "Can I carry over vacation days?" | **KNW_HR_Time-Off-and-Holidays.md** | § 3 Rollover policy | | "How many vacation days do I get after 4 years?" | **KNW_HR_Time-Off-and-Holidays.md** | § 4 Tenure increases (+5 days, excludes FR/UAE) | ```

**Retrieval Logic Snippet:** ``` INPUT: user_query

1) Detect intent:    - TIME OFF: "vacation," "PTO," "time off," "holidays," "rollover," "carry over"

2) Route to primary source: KNW_HR_Time-Off-and-Holidays.md

3) If jurisdiction-specific: Note exclusions (e.g., "Excludes France") ```

---

### Platform Considerations

#### Gemini (10-file limit)

**File order:** 1. **Master Retrieval file** ← FIRST FILE (most important) 2-10. Domain knowledge files

**Impact:** Master Retrieval is CRITICAL for Gemini because limited file count means copilot must route efficiently

---

#### ChatGPT (20-file limit)

**File order:** 1. `System-Standards.md` (system rules) 2. **Master Retrieval file** ← SECOND FILE 3-20. Domain knowledge files

**Impact:** Master Retrieval improves speed/accuracy even with more file slots

---

### When Master Retrieval is Most Critical

**✅ MUST HAVE:**

- Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- Copilots with complex routing logic (e.g., Individual vs Entity onboarding)
- Copilots with jurisdiction-specific nuances (e.g., "Excludes France")
- Copilots where speed matters (e.g., onboarding, client servicing)
**Nice to have:**

- Copilots with 3-7 files (helps but less critical)
**Not needed:**

- Single-file copilots or very simple copilots (e.g., PR Newsjacking)
---

### Master Retrieval Success Metrics

**Before Master Retrieval:**

- Copilot searches multiple files before finding answer
- Gives generic answers instead of specific sections
- Misses jurisdiction-specific exclusions
- Takes 10-15 seconds to respond
**After Master Retrieval:**

- Copilot goes straight to correct file + section
- Cites specific paragraphs and policy details
- Always notes jurisdiction exclusions
- Responds in 3-5 seconds
---

### Common Mistakes

**Mistake 1: Creating Master Retrieval as Afterthought**

**Symptom:** Copilot launched, then Master Retrieval added later when retrieval is slow

**Fix:** Create Master Retrieval BEFORE uploading other knowledge files

**Prevention:** Make Master Retrieval file #1 in all setup guides

---

**Mistake 2: Not Updating Master Retrieval When Knowledge Changes**

**Symptom:** Master Retrieval points to old section numbers or renamed files

**Fix:** Update anchors and file names when knowledge files change

**Prevention:** Add "Update Master Retrieval" to knowledge file update checklist

---

**Mistake 3: Master Retrieval Has Too Much Content**

**Symptom:** Master Retrieval file is 1000+ lines and hard to maintain

**Fix:** Keep it concise - routing logic, anchors, shortcuts only (target: 250-400 lines)

**Prevention:** Don't duplicate knowledge content in Master Retrieval, just point to it

---

## Pre-Flight Checklist (Before Creating Knowledge Files)

``` □ Department code confirmed (BD, HR, CS, etc.)? □ Naming convention correct (KNW_ or REF_ prefix)? □ **Master Retrieval file created (MANDATORY if 3+ knowledge files)?** □ Frontmatter ready (File-Type, Department, Topic, Description)? □ Bold anchors planned for key points? □ Quick Links section needed (company-wide copilots)? □ Reference Documents section needed (if PDFs referenced)? ```

---

## Validation Checklist (Before Declaring Done)

``` □ **Master Retrieval file created and uploaded as file #1 (if 3+ knowledge files)** □ File follows KNW_[Dept]_[Topic].md or REF_[Dept]_[Topic].pdf naming □ Frontmatter includes File-Type, Department, Topic, Description (with double-space line breaks) □ No H1 titles (starts at H2) □ Bold anchors used throughout for scannability □ Paragraphs are 3-5 lines max □ "Quick Links" section at end (for company-wide copilots) □ "Reference Documents" section if applicable (linking to REF_ files and Notion folder) □ File uploaded to correct Notion location (matching local structure) □ Notion page title matches local filename exactly (including KNW_/REF_ prefix) ```

---

## Common Mistakes

### Mistake 1: Knowledge Files Missing Quick Links

**Symptom:** Copilot answers questions but doesn't provide links to full documentation

**Root cause:** Knowledge files don't have "Quick Links" section

**Fix:** Add "Quick Links" section to all relevant knowledge files

**Prevention:** Make "Quick Links" MANDATORY for company-wide copilots

---

### Mistake 2: Separate Quick Links File in Gemini

**Symptom:** 11 files needed (Quick Links + 10 topic files) but Gemini only allows 10

**Root cause:** Quick Links created as separate file instead of embedded

**Fix:** Embed Quick Links as sections at the end of each topic file

**Prevention:** Design knowledge structure with 10-file limit in mind from the start

---

**When to update this playbook:**

- New Notion formatting requirement discovered
- New file naming pattern needed
- Better Quick Links approach found
- Platform-specific constraint changes
**Related playbooks:**

- Playbook_Platform-Selection.md (Gemini 10-file limit affects design)
- Playbook_Notion-Cursor-Sync.md (syncing formatted files to Notion)
- Playbook_Instructions.md (what goes in knowledge vs instructions)
---

## Knowledge Registry & Toolkit

### Copilot Registry

**Purpose:** Central registry of all copilots to enable governance, routing, and maturity tracking.

| Copilot Name | Formula | Function | Status | Owner | Deployed | Last Updated | |--------------|---------|----------|--------|-------|----------|--------------| | Brand Copilot | Formula 1 | Marketing | Production | MC/DN | ChatGPT | 2025-11-05 | | CS Onboarding | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | CS Client Servicing | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | Next Actions | Formula 3 | Exec Ops | Production | MC | ChatGPT | 2025-11-06 |

Extend with new copilots plus routing map, metrics, and file paths as copilot fleet grows.

### Knowledge Capture Framework

**Framework:** Capture → Codify → Automate.

**Step 1 – Identify Sources**

- Core workflows, policies, references, edge cases.
- Sources: Notion, SharePoint, SMEs, systems logs.
- Discovery questions: Top 10 questions, longest workflows, high-error processes, escalation triggers.
**Step 2 – Categorize (Hub / Spoke / Reference)**

- Hub = primary workflows, Spoke = variations, Reference = supporting PDFs.
- Use metadata template to log Type, Priority, Source, Owner, Last Updated, Planned file name.
**Step 3 – Validate Completeness**

- Coverage checklist (core workflows, edge cases, escalations).
- Quality checklist (citations, owners, currency).
- Gap analysis template for missing docs/outdated sections.
**Step 4 – Structure Output**

- Build `Knowledge-Inventory.md` with Hub/Spoke/Reference tables, gap log, next steps.
**Best Practices**

- Start broad, document sources, assign owners, validate with SMEs, standardize naming. Never assume—log gaps explicitly.
### Knowledge Index Template

Embed this block in Master Retrieval files:

```markdown

## **X. Knowledge Index (Deployment Reference)**

Quick reference for every file needed at deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location | |-----------|-----------|---------|----------| | `SPOKE_[DEPT]-name.md` | Markdown | [Purpose] | `[Spoke Path]/Knowledge/` |

### **Files from Other Spokes**

| File Name | Source Copilot | Location | Purpose |

### **System-Level Files**

| File Name | Location | Purpose | |-----------|----------|---------| | `CustomGPT-Level_System-Requirements_Global.md` | `Main/00_System-Level/` | Behavioral rules |

### **Quick Upload Checklist**

1. Upload system-level files. 2. Upload this copilot's files. 3. Upload cross-reference files. 4. Paste instructions. ```

### Cross-Copilot Knowledge Reference Template

Add the following section to Master Retrieval + Instructions:

```markdown

## **X. Cross-Copilot Knowledge References**

When questions require other copilots, route using this table:

| Topic | Source Copilot | Location | Example Queries | |-------|----------------|----------|-----------------| | **BMA Government Regulations** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/` | "What does the BMA Code of Practice require?" |

**Routing instruction example:** > **Cross-Reference:** For BMA regulatory requirements, consult the **BMA Regulatory Sounding Board** at `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`. ```

Use detailed topic map to keep routing consistent (BMA regulations, HR policies, CS workflows, Brand guidelines, etc.).

### Master Retrieval Template

Key components:

1. **Retrieval Folder Order** – prioritized list of Hub_/Spoke_/Reference_ sources. 2. **Retrieval Logic** – intent table (Intent, Example Queries, Source Priority). 3. **Retrieval Rules** – verbatim-only, single source, preserve formatting, context tagging, currency warnings. 4. **Example Output** – show verbatim quote + citation format. 5. **File Index & Escalation Contacts** – ensures maintainability.

Use this template verbatim when drafting new Master Retrieval files (replace bracketed text with copilot-specific content).

**Last Updated:** November 17, 2025

**Purpose:** How to structure and format knowledge files

**Builds:** `KNW_[Dept]_[Topic].md` and `REF_[Dept]_[Topic].pdf`

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every knowledge file must follow:**

- **SIMPLE** - Clear structure, no complex formatting
- **PREDICTABLE** - Same format every time, mandatory sections
- **SYSTEMATIC** - Platform-specific rules, validation checklists
**This playbook enforces the golden rule through:**

- Standardized naming convention (same format everywhere)
- Mandatory frontmatter (consistent metadata)
- Platform-specific patterns (Cassidy RAG vs file uploads)
- Systematic validation (pre-flight checklist)
---

## File Naming Convention

**Format:** `[Prefix]_[Dept]_[Topic].md`

**Prefixes:**

- `KNW_` = Knowledge file (core content)
- `REF_` = Reference file (supporting docs, often PDFs)
- `Instructions_` = Instructions file (copilot behavior)
**Examples:**

- ✅ `KNW_HR_Benefits-and-Compensation.md`
- ✅ `REF_HR_ADGM-Data-Protection-Regulations-2021.pdf`
- ✅ `Instructions_HR_People-and-Culture-Copilot.md`
**Department Codes:**

- `BD` = Business Development / Sales
- `CS` = Client Services
- `HR` = People & Culture
- `RC` = Risk & Compliance
- `MK` = Marketing
- `BU` = Business & Brand
- `PT` = Productivity (Next Actions)
---

## Notion Formatting Rules (MANDATORY)

Every Knowledge file uploaded to Notion MUST follow these rules:

### 0. Compatibility (CRITICAL)

**AVOID Complex Markdown Tables:**

- Notion struggles to parse markdown tables with complex content (bullets, code blocks, or pipes `|` inside cells).
- **Rule:** If a table cell requires bullet points or multiple lines, **convert the table to a list**.
- **Rule:** Ensure blank lines exist before and after all horizontal rules (`---`).
**Templates & Email Scripts:**

- Use **Code Blocks** (` ```text `) for email templates or scripts.
- **Why:** Preserves exact spacing/line breaks and makes copying easy.
- **Avoid:** Blockquotes (`>`) for templates with complex internal formatting (lists inside quotes often break).
**Indentation Warning:**

- **Do NOT indent paragraphs** with 4 spaces or a tab. Notion interprets this as a Code Block.
- Keep text flush left unless nesting a list item.
**❌ BAD (Breaks in Notion):** ```markdown | Column 1 | Column 2 | | :--- | :--- | | Item 1 | - Detail A<br>- Detail B | ```

**✅ GOOD (Safe for Notion):** ```markdown

### Column 1 Item

- Detail A
- Detail B
```

---

### 1. Frontmatter (Top of File)

**Format:** ```markdown **File-Type**: [Knowledge/Reference/Instructions] **Department**: [Department Name] **Topic**: [Topic Name]

**Description**: [1-2 sentence description] ```

**Line breaks:** Use double-space between each line (for Notion rendering)

**❌ BAD:** ```markdown --- title: "Benefits Guide" department: "HR" --- ```

**✅ GOOD:** ```markdown **File-Type**: Knowledge

**Department**: People & Culture

**Topic**: Benefits and Compensation

**Description**: Comprehensive guide to employee benefits, ESOP, health insurance, pension plans, and pay dates by jurisdiction. ```

---

### 2. No H1 Titles

**❌ BAD:** ```markdown

# Benefits and Compensation

```

**✅ GOOD:** ```markdown

## Benefits and Compensation

```

**Why:** Notion treats H1 as page titles. Start internal docs at H2.

---

### 3. Bold Anchors

**Use bold 1-2 word anchors** at the start of key paragraphs/bullets for scannability.

**❌ BAD:** ```markdown

- Employees are entitled to 20 days of PTO annually
```

**✅ GOOD:** ```markdown

- **PTO entitlement:** Employees are entitled to 20 days annually
```

---

### 4. Paragraph Length

**Max 3-5 lines per paragraph.** Break long paragraphs into smaller chunks.

**❌ BAD:** 10-line paragraph

**✅ GOOD:** 3-4 line paragraph → blank line → next 3-4 line paragraph

---

### 5. Quick Links Section (Company-Wide Copilots)

For company-wide copilots (HR, Business & Brand, etc.), **ALWAYS include a "Quick Links" section at the end** with direct URLs to relevant resources.

**Format:** ```markdown ---

## Quick Links

**[Category]:**

- [Link text](https://notion.so/...) - [Optional description]
- [Link text](https://drive.google.com/...) - [Optional description]
**[Category 2]:**

- [Link text](https://...) - [Optional description]
```

**Example from HR People & Culture:** ```markdown

## Quick Links

**Benefits & Compensation:**

- [Employee Benefits (Full Guide)](https://www.notion.so/xbto/Employee-benefits-...)
- [Employee Stock Options (ESOP) FAQ](https://drive.google.com/file/d/...)
- [Team Directory](https://www.notion.so/xbto/...)
**Time Off:**

- [How to Request Time Off](https://www.notion.so/xbto/...)
- [Google XBTO PTO Calendar](https://calendar.google.com/...)
- [Bank/Public Holidays](https://www.notion.so/xbto/...)
```

**Why this matters:** Links turn copilot responses from "here's the answer" to "here's the answer + here's where to find more info." Massively improves usefulness.

---

### 6. Reference Documents Section (Where Applicable)

If a Knowledge file references PDF files (handbooks, regulations, etc.), **include a "Reference Documents" section** linking to: 1. The specific REF_ files 2. The Notion department folder where these files live

**Example:** ```markdown ---

## Reference Documents

**Related Reference Files:**

- REF_HR_ADGM-Data-Protection-Regulations-2021.pdf
- REF_HR_UAE-Labour-Law-2021.pdf
- REF_HR_UAE-Visa-Sponsorship-Guide-2024.pdf
**📂 All HR reference files:** [HR_People Department Folder](https://www.notion.so/xbto/HR_People-2ad9a0d59e49814fbebef3deda671b47) ```

---

## Knowledge File Structure Template

```markdown **File-Type**: Knowledge

**Department**: [Department]

**Topic**: [Topic]

**Description**: [1-2 sentence description]

---

## [Section 1]

**[Bold anchor]:** [Content]

**[Bold anchor]:** [Content]

---

## [Section 2]

**[Bold anchor]:** [Content]

---

## Quick Links

**[Category]:**

- [Link text](URL) - Description
**[Category 2]:**

- [Link text](URL) - Description
---

## Reference Documents

**Related Reference Files:**

- REF_[Dept]_[Filename].pdf
**📂 All [Dept] reference files:** [Link to Notion folder] ```

---

## The "80% Upfront" Pattern (Onboarding Copilots)

**When building onboarding or trainee copilots, create ONE comprehensive "curriculum" or "essentials" file that gives 80% of what a new person needs upfront.**

**Examples:**

- **BD Trainee:** `KNW_BD-Onboarding-Curriculum.md` (comprehensive overview, then 6 topic files for deep dives)
- **HR People & Culture:** `KNW_HR_Employee-Onboarding-Essentials.md` (Day 1, Week 1, how we work, common Q&A, all links)
**Structure:** ```markdown

## Day 1 Essentials

[What they need to do on Day 1]

## Week 1 Must-Knows

[What they need to know in Week 1]

## How We Work

[Cultural context, key processes]

## Quick Reference

[Common Q&A, who to contact]

## Quick Links

[All critical links in one place] ```

**Why this pattern works:**

- New people are overwhelmed → Give them one file to read first
- They get 80% of context upfront → Then use topic files for deep dives
- Reduces repetitive questions → They can self-serve
---

## Platform-Specific Patterns

### Gemini Pattern: Embed Quick Links in Files (10-file limit)

**Problem:** Need Quick Links + 10 topic files = 11 files (over Gemini's 10-file limit)

**Solution:** Embed Quick Links as sections at the END of each knowledge file

**Result:** 10 files total (no separate Quick Links file needed)

---

---

## Master Retrieval File (MANDATORY FOR ALL COPILOTS)

**What it is:** A "routing brain" file that tells the copilot where to find specific information

**Why it matters:**

- **Speeds up retrieval:** Copilot knows exactly which file to check
- **Improves accuracy:** Provides quick-jump anchors to specific sections within files
- **Reduces hallucination:** Always pairs query with correct source
- **Handles complexity:** Maps intent shortcuts (e.g., "Can I carry over vacation?" → Time-Off file § 3)
---

### File Naming Convention

**Format:** `KNW_[Dept]_Master-Retrieval-[Copilot-Name].md`

**Examples:**

- `KNW_HR_Master-Retrieval-People-Culture.md`
- `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`
- `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md`
- `Knowledge_RC_Master-Retrieval-Risk-Compliance.md`
---

### Master Retrieval File Structure

**Required sections:**

1. **Purpose**    What this file does and why it exists

2. **Canonical Knowledge Files (Exact Names)**    List all knowledge files with exact names and what each covers

3. **Retrieval Folder Order (Priority Logic)**    Table mapping query types to primary/secondary sources

4. **Retrieval Logic (Step-by-Step)**    Pseudocode showing how to detect intent and route to correct file

5. **High-Value Anchors (Quick-Jump References)**    Specific sections within files for common queries    Format: `[File].md → § [Section Number] "[Section Title]"`

6. **Intent Shortcuts (Common Queries → Routes)**    Table mapping example queries to specific files and sections

7. **Guardrails (Apply in Every Response)**    Key rules specific to this copilot's domain

8. **Escalation Contacts**    Who to contact when information is missing

9. **Fitness-for-Use Notes (Why This File Matters)**    Explain the value of this retrieval manifest

10. **Maintenance Tips**     How to keep this file updated as knowledge evolves

11. **Change Log**     Track updates to the master retrieval logic

---

### Example: HR People & Culture Master Retrieval

**High-Value Anchor:** ```markdown

- **Rollover policy**: KNW_HR_Time-Off-and-Holidays.md → § 3 "Rolling Over Unused Time Off"
  - Max 5 days carry over with director approval   - Rollover doesn't accumulate, expires end of following year   - **Excludes France** ```

**Intent Shortcut:** ```markdown | **Query** | **Route** | **Quick Anchor** | |-----------|-----------|------------------| | "Can I carry over vacation days?" | **KNW_HR_Time-Off-and-Holidays.md** | § 3 Rollover policy | | "How many vacation days do I get after 4 years?" | **KNW_HR_Time-Off-and-Holidays.md** | § 4 Tenure increases (+5 days, excludes FR/UAE) | ```

**Retrieval Logic Snippet:** ``` INPUT: user_query

1) Detect intent:    - TIME OFF: "vacation," "PTO," "time off," "holidays," "rollover," "carry over"

2) Route to primary source: KNW_HR_Time-Off-and-Holidays.md

3) If jurisdiction-specific: Note exclusions (e.g., "Excludes France") ```

---

### Platform Considerations

#### Gemini (10-file limit)

**File order:** 1. **Master Retrieval file** ← FIRST FILE (most important) 2-10. Domain knowledge files

**Impact:** Master Retrieval is CRITICAL for Gemini because limited file count means copilot must route efficiently

---

#### ChatGPT (20-file limit)

**File order:** 1. `System-Standards.md` (system rules) 2. **Master Retrieval file** ← SECOND FILE 3-20. Domain knowledge files

**Impact:** Master Retrieval improves speed/accuracy even with more file slots

---

### When Master Retrieval is Most Critical

**✅ MUST HAVE:**

- Copilots with 8+ knowledge files (e.g., HR, CS, RC)
- Copilots with complex routing logic (e.g., Individual vs Entity onboarding)
- Copilots with jurisdiction-specific nuances (e.g., "Excludes France")
- Copilots where speed matters (e.g., onboarding, client servicing)
**Nice to have:**

- Copilots with 3-7 files (helps but less critical)
**Not needed:**

- Single-file copilots or very simple copilots (e.g., PR Newsjacking)
---

### Master Retrieval Success Metrics

**Before Master Retrieval:**

- Copilot searches multiple files before finding answer
- Gives generic answers instead of specific sections
- Misses jurisdiction-specific exclusions
- Takes 10-15 seconds to respond
**After Master Retrieval:**

- Copilot goes straight to correct file + section
- Cites specific paragraphs and policy details
- Always notes jurisdiction exclusions
- Responds in 3-5 seconds
---

### Common Mistakes

**Mistake 1: Creating Master Retrieval as Afterthought**

**Symptom:** Copilot launched, then Master Retrieval added later when retrieval is slow

**Fix:** Create Master Retrieval BEFORE uploading other knowledge files

**Prevention:** Make Master Retrieval file #1 in all setup guides

---

**Mistake 2: Not Updating Master Retrieval When Knowledge Changes**

**Symptom:** Master Retrieval points to old section numbers or renamed files

**Fix:** Update anchors and file names when knowledge files change

**Prevention:** Add "Update Master Retrieval" to knowledge file update checklist

---

**Mistake 3: Master Retrieval Has Too Much Content**

**Symptom:** Master Retrieval file is 1000+ lines and hard to maintain

**Fix:** Keep it concise - routing logic, anchors, shortcuts only (target: 250-400 lines)

**Prevention:** Don't duplicate knowledge content in Master Retrieval, just point to it

---

## Pre-Flight Checklist (Before Creating Knowledge Files)

``` □ Department code confirmed (BD, HR, CS, etc.)? □ Naming convention correct (KNW_ or REF_ prefix)? □ **Master Retrieval file created (MANDATORY if 3+ knowledge files)?** □ Frontmatter ready (File-Type, Department, Topic, Description)? □ Bold anchors planned for key points? □ Quick Links section needed (company-wide copilots)? □ Reference Documents section needed (if PDFs referenced)? ```

---

## Validation Checklist (Before Declaring Done)

``` □ **Master Retrieval file created and uploaded as file #1 (if 3+ knowledge files)** □ File follows KNW_[Dept]_[Topic].md or REF_[Dept]_[Topic].pdf naming □ Frontmatter includes File-Type, Department, Topic, Description (with double-space line breaks) □ No H1 titles (starts at H2) □ Bold anchors used throughout for scannability □ Paragraphs are 3-5 lines max □ "Quick Links" section at end (for company-wide copilots) □ "Reference Documents" section if applicable (linking to REF_ files and Notion folder) □ File uploaded to correct Notion location (matching local structure) □ Notion page title matches local filename exactly (including KNW_/REF_ prefix) ```

---

## Common Mistakes

### Mistake 1: Knowledge Files Missing Quick Links

**Symptom:** Copilot answers questions but doesn't provide links to full documentation

**Root cause:** Knowledge files don't have "Quick Links" section

**Fix:** Add "Quick Links" section to all relevant knowledge files

**Prevention:** Make "Quick Links" MANDATORY for company-wide copilots

---

### Mistake 2: Separate Quick Links File in Gemini

**Symptom:** 11 files needed (Quick Links + 10 topic files) but Gemini only allows 10

**Root cause:** Quick Links created as separate file instead of embedded

**Fix:** Embed Quick Links as sections at the end of each topic file

**Prevention:** Design knowledge structure with 10-file limit in mind from the start

---

**When to update this playbook:**

- New Notion formatting requirement discovered
- New file naming pattern needed
- Better Quick Links approach found
- Platform-specific constraint changes
**Related playbooks:**

- Playbook_Platform-Selection.md (Gemini 10-file limit affects design)
- Playbook_Notion-Cursor-Sync.md (syncing formatted files to Notion)
- Playbook_Instructions.md (what goes in knowledge vs instructions)
---

## Knowledge Registry & Toolkit

### Copilot Registry

**Purpose:** Central registry of all copilots to enable governance, routing, and maturity tracking.

| Copilot Name | Formula | Function | Status | Owner | Deployed | Last Updated | |--------------|---------|----------|--------|-------|----------|--------------| | Brand Copilot | Formula 1 | Marketing | Production | MC/DN | ChatGPT | 2025-11-05 | | CS Onboarding | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | CS Client Servicing | Formula 2 | Client Services | Production | MC | ChatGPT | 2025-10-15 | | Next Actions | Formula 3 | Exec Ops | Production | MC | ChatGPT | 2025-11-06 |

Extend with new copilots plus routing map, metrics, and file paths as copilot fleet grows.

### Knowledge Capture Framework

**Framework:** Capture → Codify → Automate.

**Step 1 – Identify Sources**

- Core workflows, policies, references, edge cases.
- Sources: Notion, SharePoint, SMEs, systems logs.
- Discovery questions: Top 10 questions, longest workflows, high-error processes, escalation triggers.
**Step 2 – Categorize (Hub / Spoke / Reference)**

- Hub = primary workflows, Spoke = variations, Reference = supporting PDFs.
- Use metadata template to log Type, Priority, Source, Owner, Last Updated, Planned file name.
**Step 3 – Validate Completeness**

- Coverage checklist (core workflows, edge cases, escalations).
- Quality checklist (citations, owners, currency).
- Gap analysis template for missing docs/outdated sections.
**Step 4 – Structure Output**

- Build `Knowledge-Inventory.md` with Hub/Spoke/Reference tables, gap log, next steps.
**Best Practices**

- Start broad, document sources, assign owners, validate with SMEs, standardize naming. Never assume—log gaps explicitly.
### Knowledge Index Template

Embed this block in Master Retrieval files:

```markdown

## **X. Knowledge Index (Deployment Reference)**

Quick reference for every file needed at deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location | |-----------|-----------|---------|----------| | `SPOKE_[DEPT]-name.md` | Markdown | [Purpose] | `[Spoke Path]/Knowledge/` |

### **Files from Other Spokes**

| File Name | Source Copilot | Location | Purpose |

### **System-Level Files**

| File Name | Location | Purpose | |-----------|----------|---------| | `CustomGPT-Level_System-Requirements_Global.md` | `Main/00_System-Level/` | Behavioral rules |

### **Quick Upload Checklist**

1. Upload system-level files. 2. Upload this copilot's files. 3. Upload cross-reference files. 4. Paste instructions. ```

### Cross-Copilot Knowledge Reference Template

Add the following section to Master Retrieval + Instructions:

```markdown

## **X. Cross-Copilot Knowledge References**

When questions require other copilots, route using this table:

| Topic | Source Copilot | Location | Example Queries | |-------|----------------|----------|-----------------| | **BMA Government Regulations** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/` | "What does the BMA Code of Practice require?" |

**Routing instruction example:** > **Cross-Reference:** For BMA regulatory requirements, consult the **BMA Regulatory Sounding Board** at `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`. ```

Use detailed topic map to keep routing consistent (BMA regulations, HR policies, CS workflows, Brand guidelines, etc.).

### Master Retrieval Template

Key components:

1. **Retrieval Folder Order** – prioritized list of Hub_/Spoke_/Reference_ sources. 2. **Retrieval Logic** – intent table (Intent, Example Queries, Source Priority). 3. **Retrieval Rules** – verbatim-only, single source, preserve formatting, context tagging, currency warnings. 4. **Example Output** – show verbatim quote + citation format. 5. **File Index & Escalation Contacts** – ensures maintainability.

Use this template verbatim when drafting new Master Retrieval files (replace bracketed text with copilot-specific content).

