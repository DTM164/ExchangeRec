### Critical Rules for MD → Notion Copy/Paste

**1. Frontmatter Format** Use bold anchors with double-space line breaks; no YAML delimiters. ``` **File-Type**: Product-Doc **Source-Type**: Other **Last-Updated**: 2025-11-11 **Owner**: Marketing ```

**2. One Sentence Per Line** Keep statements on separate lines for scanning and clean Notion paragraphs.

**3. Bullets for Multi-Sentence Lists** Convert multi-sentence descriptions into bullet lists; bold 1-3 word anchors.

**4. Title Formatting with Colons** Only use `:` when text follows on the same line. If content starts next line, skip colon.

**5. Heading Hierarchy (Title → H1 → H2 → H3 → Bold)**

**GOLDEN RULE: Main document title is BOLD TEXT (not a heading). First content section starts at H1. This prevents wasting H1 on a title and ensures proper visual hierarchy in Notion.**

**For Standard Notion Documents:**

**Main Document Title:**

- **Bold text (`**Document Title**`)**: Main document title (NOT a heading)
- **Why:** Notion has its own page title field. Using H1 for the title wastes the largest heading level and forces all content to start at H2, making documents look condensed and less readable.
- **Rule:** Always use bold text for the main document title. Never use H1 (`#`) for the title.
**Content Hierarchy:**

- **H1 (`#`)**: First major content section (e.g., "Executive Summary", "1. Laws, Regulations and Rule Books", "2. Licensing Regime")
- **H2 (`##`)**: Subsections (e.g., "What This Section Covers", "Why This Matters", "Key Information", "Operational Details")
- **H3 (`###`)**: Detailed breakdowns (as necessary, e.g., "Current Process", "Behavior-Based Rules", "Current Accounts", "KYC/KYB Refresh Process")
- **Bold text (`**Header:**`)**: Granular sub-headers within H3 sections ONLY (as necessary, for very fine-grained organization)
**MANDATORY RULES:** 1. **Main title is bold text**: Never use H1 (`#`) for the main document title. Always use bold text (`**Document Title**`). 2. **First content section is H1**: The first actual content section (after the title) must be H1 (`#`), not H2. 3. **Never skip heading levels**: Never go directly from H1 to H3. Always use H2 for subsections under H1. 4. **Never use bold headers under H2**: If you have bold text that acts as a header (e.g., `**Current Accounts:**`, `**KYC/KYB Refresh Process:**`) sitting directly under an H2 section, you MUST convert it to H3 (`### Current Accounts`, `### KYC/KYB Refresh Process`). 5. **Bold headers only under H3**: Bold text headers (`**Header:**`) can ONLY appear as granular sub-headers within H3 sections, never directly under H2.

**Conversion Rule**: Any bold text that acts as a header (typically ending with `:` or on its own line) that appears directly under an H2 section MUST be converted to H3. Example: `**Current Accounts:**` under `## Key Information` → `### Current Accounts`.

**Example Structure:** ```markdown **File-Type**: Product-Doc **Source-Type**: PRD

---

**ME MLRO Assistant: Complete Knowledge Repository**

# Executive Summary

## What This Covers

## Why This Matters

# 1. Laws, Regulations and Rule Books

## What This Section Covers

## Key Information

### Current Accounts

**Zan Bank:** Client Money Account in AED ```

**For Notion Website Files (files with `_NOTION.md` suffix):** **CRITICAL:** All content headings must start at H1 (`##` in markdown), not H1 (`#`).

**Why:** Notion provides an automatic page title field that you cannot control. If you use H1 (`#`) for the first heading, it creates a dense page with small H2 headings. Starting all content at H1 (`##` in markdown) ensures proper visual hierarchy.

**Rule:** Shift all headings down one level:

- Original H1 (`#`) → H1 (`##` in markdown)
- Original H2 (`##`) → H2 (`###` in markdown)
- Original H3 (`###`) → H3 (`####` in markdown)
- And so on...
**Example:** ```

## Main Heading (H1 in Notion)

### Subsection (H2 in Notion)

#### Detail (H3 in Notion) ```

**6. Line Breaks Between Sections** Leave a blank line before/after headings and horizontal rules to avoid merged blocks.

**7. Paragraph Length** Keep paragraphs ≤2 lines. Break longer thoughts into separate lines or bullets.

**8. Toggles for Supporting Detail** Flag sections intended for Notion toggles via comments (`<!-- Toggle: Sources -->`) or by describing them explicitly.

**9. Bold Anchors on Bullets** Example: ```

- **Current state**: Competitive analysis is manual
```

**10. Lists Limited to 3–7 Items** Longer lists should be grouped or moved into toggles.

### Notion Document Structure

``` **File-Type**: … **Source-Type**: …

---

**Document Title (Bold Text, NOT a Heading)**

# Major Section (H1 - First Content Section)

## Subsection (H2)

### Detailed Breakdown (H3)

- Bullet 1
- Bullet 2
---

# Another Major Section (H1)

## Related Documents

- `file.md` — description
```

**Heading Hierarchy Pattern (Standard Documents):**

- **Bold text (`**Document Title**`):** Main document title (NOT a heading - prevents wasting H1)
- **H1 (`#`):** Major sections (Executive Summary, Competitive Landscape, Key Highlights, SWOT, Recommendations, "1. Laws, Regulations and Rule Books")
- **H2 (`##`):** Subsections (Market positioning, Competitive advantages, Strengths, Immediate actions, "What This Section Covers", "Why This Matters", "Key Information", "Operational Details")
- **H3 (`###`):** Detailed breakdowns (Scale leaders, Network coverage, Fee perception, Homepage messaging, "Current Process", "Behavior-Based Rules")
- **Bold text (`**Header:**`)**: Granular sub-headers within H3 sections (as necessary)
**MANDATORY**: 1. Main title is bold text (never H1) 2. First content section is H1 (not H2) 3. Always follow H1 → H2 → H3 → Bold hierarchy. Never skip levels.

**Heading Hierarchy Pattern (Notion Website Files - `_NOTION.md`):**

- **H1 (`##` in markdown):** Main content headings (appears as H1 in Notion)
- **H2 (`###` in markdown):** Subsections (appears as H2 in Notion)
- **H3 (`####` in markdown):** Detailed breakdowns (appears as H3 in Notion)
**Convert bold headers to H3:**

- `**Scale leaders:**` → `### Scale leaders`
- `**1. Network coverage**` → `### 1. Network coverage`
- `**HIGH: Alert name**` → `### HIGH: Alert name`
### PRD Structure Requirements

1. **Objective** 2. **Problem Statement** 3. **Solution** 4. **User Stories** 5. **Requirements** 6. **Technical Requirements** 7. **Next Steps** 8. **Related Documents** 9. **Version History**

### Checklist Before Copy/Paste

- [ ] No YAML delimiters (`---`)
- [ ] **MANDATORY**: Main document title is bold text (`**Title**`), NOT H1 (`# Title`)
- [ ] **MANDATORY**: First content section starts at H1 (`#`), not H2
- [ ] Heading hierarchy: H1 for major sections, H2 for subsections, H3 for detailed breakdowns (or H1→H2→H3 for `_NOTION.md` website files)
- [ ] **MANDATORY**: Never skip heading levels. Always follow H1 → H2 → H3 → Bold hierarchy
- [ ] **MANDATORY**: No bold headers directly under H2. All bold text headers under H2 must be converted to H3
- [ ] Bold section headers converted to H3 headings (e.g., `**Section:**` → `### Section`) when they appear under H2 sections
- [ ] Bold text headers only used as granular sub-headers within H3 sections (never under H2)
- [ ] One sentence per line
- [ ] Bullets for lists
- [ ] Colon usage follows same-line rule
- [ ] Blank line between sections
- [ ] Paragraphs ≤2 lines
- [ ] Bold anchors on bullets
- [ ] Lists ≤7 items
### Common Mistakes (and Fixes)

| Mistake | Fix | | --- | --- | | Using H1 (`#`) for main document title | **MANDATORY**: Use bold text (`**Title**`) for main title. Never use H1 for title. H1 is wasted on title and forces all content to start at H2, making documents look condensed | | First content section starting at H2 | **MANDATORY**: First content section must be H1 (`#`), not H2. Main title is bold text, so first content section gets H1 | | Paragraph blocks with multiple statements | Break into bullets | | Colon with empty line after | Remove colon or add text on same line | | YAML delimiters | Replace with bold anchors + double-space line breaks | | Bold section headers (`**Section:**`) under H2 | **MANDATORY**: Convert to H3 headings (`### Section`). Never leave bold headers directly under H2 | | Bold section headers (`**Section:**`) under H3 | Can remain as bold text (granular sub-header within H3) | | All sections at H2 level | Use H1 for major sections, H2 for subsections, H3 for detailed breakdowns | | Skipping heading levels (H1 → H3) | **MANDATORY**: Always follow H1 → H2 → H3 → Bold hierarchy. Never skip H2 | | Bold headers directly under H2 | **MANDATORY**: Convert all bold text headers under H2 to H3. Check document for `**Header:**` patterns under H2 sections | | Inconsistent heading hierarchy | Follow Title (bold) → H1 → H2 → H3 → Bold pattern (title → major → subsection → detail → granular) | | Notion website files using H1 (`#`) | Shift all headings down: H1 (`#`) → H1 (`##`), H2 (`##`) → H2 (`###`), etc. |

**Last Updated:** December 5, 2025

**Purpose:** How to format Markdown for Notion and prompts to trigger syncs

**Audience:** Content Writers (Humans & Agents)

## Purpose

This document is the **single reference** for how to talk to an AI agent (in Cursor or elsewhere) when you want to sync knowledge between:

- **Cursor**: markdown files under `XBTO/Knowledge/...`
- **Notion**: the `Knowledge Base` page and its department sub‑pages
Use these prompts as‑is with light edits. The agent is responsible for choosing the right tools (Notion MCP, sync scripts) and commands. You should **never need to remember specific shell commands**.

---

## Core concepts

- **One Knowledge Base**
  - **Cursor root**: `XBTO/Knowledge`   - **Notion root**: `Knowledge Base` page

- **Department mapping**
  - `XBTO/Knowledge/BD_Sales` ↔ `Knowledge Base → BD Sales`   - `XBTO/Knowledge/BU_Business` ↔ `Knowledge Base → BU Business`   - `XBTO/Knowledge/CS_Operations` ↔ `Knowledge Base → CS Operations`   - `XBTO/Knowledge/HR_People` ↔ `Knowledge Base → HR People`   - `XBTO/Knowledge/MK_Marketing` ↔ `Knowledge Base → MK Marketing`   - `XBTO/Knowledge/RC_Risk-Compliance` ↔ `Knowledge Base → RC Risk Compliance`

- **File mapping**
  - Each `KNW_*.md` / `REF_*.md` file maps to **one Notion page** with the **same title as the filename without extension**.   - Example: `XBTO/Knowledge/BU_Business/KNW_BU_About-XBTO-and-Products.md`     ↔ Notion page `KNW_BU_About-XBTO-and-Products` under `Knowledge Base → BU Business`.

- **Folders that must never sync**
  - Any `Z_*` or `Working-Files` path (for example `Z_Inputs`) is **input / archive only**.   - These must **not** be created or updated in Notion by sync operations.

- **Direction of truth**
  - Default: **Cursor is source of truth; Notion is the human‑friendly mirror**.   - Exception: if a human has explicitly edited a Notion page, treat that page as **source of truth for that sync**, pull from Notion into Cursor first, then resume normal flow.

Whenever you ask an AI to sync, you must **state the direction explicitly**: “Cursor → Notion” or “Notion → Cursor”.

---

## Keyword shortcuts (what you actually type)

To avoid remembering details, you can start your instruction with one of these **2–3 word keywords**. The agent MUST treat the keyword as a routing signal to the detailed protocol in this playbook.

- **`KB PULL PAGE`**
  - Meaning: **Notion → Cursor for a single KNW/REF page** (scenario 1).   - Example usage:     - “`KB PULL PAGE:` Sync this Notion page down to Cursor `XBTO/Knowledge` so the local file matches it: `https://www.notion.so/xbto/KNW_BU_About-XBTO-and-Products-2ae9a0d59e49813c8c8fd982d1058d8b`.”

- **`KB PUSH PAGE`**
  - Meaning: **Cursor → Notion for a single KNW/REF file** (scenario 2).   - Example usage:     - “`KB PUSH PAGE:` Use the current file I have open in Cursor as source of truth and update the matching Notion page under the correct department.”

- **`KB PUSH FOLDER`**
  - Meaning: **Cursor → Notion for an entire department folder** (scenario 3).   - Example usage:     - “`KB PUSH FOLDER:` Push all KNW_/REF_ files in `XBTO/Knowledge/MK_Marketing` to their department page in the Notion Knowledge Base.”

- **`KB PULL FOLDER`**
  - Meaning: **Notion → Cursor for all KNW/REF pages in a department** (scenario 4, rare).   - Example usage:     - “`KB PULL FOLDER:` Treat Notion as temporary source of truth for BU Business and pull all KNW_/REF_ pages under `Knowledge Base → BU Business` into `XBTO/Knowledge/BU_Business`.”

When one of these keywords appears at the **start of a user message**, the agent should:

1. Identify the scenario from the keyword. 2. Apply the corresponding detailed prompt template below (sections 1–4). 3. Ask only for the **minimum extras** needed (page URL or title, department name/folder) if they are not already present in the message.

---

## Prompt library

### 1. Notion → Cursor (single page is source of truth)

**Use when**: a specific Notion page has been updated by a human and Cursor needs to match it.

**Prompt template (Notion → Cursor, single file)**

Copy, paste, and fill in `PAGE_TITLE`, `<Dept Name>`, and `<Dept_Folder>`:

> Treat **Notion as the source of truth** for this page. > Use the Notion MCP and/or the existing `notion_to_cursor_pull.py` helper. > The Notion page is titled `PAGE_TITLE` and lives under `Knowledge Base → <Dept Name>`. > 1) Find that page in Notion. > 2) Pull its full content and convert it to markdown. > 3) Overwrite the local file `XBTO/Knowledge/<Dept_Folder>/PAGE_TITLE.md` with the new content. > 4) Confirm which file you updated and that the mapping still follows our Knowledge Base rules (department page + KNW/REF filename).

**Example**

> Treat **Notion as the source of truth**. > Use the Notion MCP or `notion_to_cursor_pull.py`. > The Notion page is `KNW_BU_About-XBTO-and-Products` under `Knowledge Base → BU Business`. > 1) Pull its content and convert to markdown, > 2) Overwrite `XBTO/Knowledge/BU_Business/KNW_BU_About-XBTO-and-Products.md`, > 3) Confirm the update.

---

### 2. Cursor → Notion (single file is source of truth)

**Use when**: you have just edited a KNW/REF file in Cursor and want Notion updated for that one file.

**Prompt template (Cursor → Notion, single file)**

> Treat the **Cursor file as the source of truth**. > Use the Notion MCP (do not use the slow full‑tree sync). > Take the full content of `XBTO/Knowledge/<Dept_Folder>/<FILENAME>.md`. > In Notion, go to `Knowledge Base → <Dept Name>`. > Find (or create if missing) a child page titled `<FILENAME>` (without `.md`). > Replace the entire body of that Notion page with the current file content, keeping the title and properties. > Do not touch any `Z_*` or `Working-Files` content.

**Example**

> Treat the **Cursor file as the source of truth**. > Use the Notion MCP. > Take `XBTO/Knowledge/MK_Marketing/KNW_MK_Visual-Identity.md`. > In Notion, under `Knowledge Base → MK Marketing`, find or create a page `KNW_MK_Visual-Identity` and replace its body with the markdown from the file. > Confirm when done and mention the Notion URL you updated.

---

### 3. Cursor → Notion (push entire department folder)

**Use when**: you want to refresh **all KNW/REF files in one department** from Cursor into Notion.

Behind the scenes, the agent should:

- Narrow `sync_scope` in `System/Cursor-Notion-Sync/notion_config.json` to just that folder (e.g. `XBTO/Knowledge/MK_Marketing/`), then
- Run `cursor_to_notion_sync.py --yes` from the repo root.
**Prompt template (Cursor → Notion, department)**

> Treat **Cursor as the source of truth** for this department. > Use the existing sync scripts instead of re‑implementing them. > 1) Update `System/Cursor-Notion-Sync/notion_config.json` so `sync_settings.sync_scope` contains only `"XBTO/Knowledge/<Dept_Folder>/"`. > 2) Keep the existing `include_patterns` and `exclude_patterns` so only `KNW_*.md`, `REF_*.md`, `REF_*.pdf`, and `README_*.md` are synced, and `Z_*` / `Working-Files` folders remain excluded. > 3) From the workspace root, run the sync script to push this folder to Notion. > 4) Ensure each file appears as a child page under `Knowledge Base → <Dept Name>` with the same title as the filename (no extension). > 5) Summarize how many files were updated vs skipped.

**Example (Marketing)**

> Treat **Cursor** as source of truth for Marketing. > Use our existing Notion sync scripts. > 1) Set `sync_scope` to only `"XBTO/Knowledge/MK_Marketing/"`. > 2) Run the sync and push all Marketing `KNW_*/REF_*` files into `Knowledge Base → MK Marketing`. > 3) Do not touch `Z_Inputs` or any `Z_*` folders. > 4) Tell me how many pages were created or updated.

---

### 4. Notion → Cursor (pull many pages from a department)

This is **rare** and should only be used when a lot of editing has happened inside Notion and Cursor is behind.

**Prompt template (Notion → Cursor, department)**

> For this operation, treat **Notion as the temporary source of truth** for `<Dept Name>`. > Use the Notion MCP to: > 1) List all child pages under `Knowledge Base → <Dept Name>`. > 2) For each page whose title starts with `KNW_` or `REF_`, find the matching local file under `XBTO/Knowledge/<Dept_Folder>/` with the same filename (title + `.md`). > 3) Pull the Notion content, convert to markdown, and overwrite the local file. > 4) Skip any pages that do not have a KNW_/REF_ counterpart in the repo. > 5) At the end, show a short table of `{title, direction, status}` for all files you updated or skipped.

**Example**

> Treat **Notion as temporary source of truth** for BU Business. > Use the Notion MCP to sync all KNW_/REF_ pages under `Knowledge Base → BU Business` into their matching files in `XBTO/Knowledge/BU_Business/`. > Overwrite the local files, skip anything without a KNW_/REF_ file, and give me a summary table.

---

### 5. Safety prompts (always include one of these sentences)

Before any sync prompt, include **one of these lines** so the agent cannot guess the direction:

- **Cursor is truth**:
  - “For this operation, **Cursor markdown is the source of truth**. Notion should be updated to match Cursor.”

- **Notion is truth**:
  - “For this operation, **Notion is the source of truth**. Cursor files should be updated to match Notion.”

And always add one of these **guardrails**:

- “Never sync any paths that include `Z_` or `Working-Files`.”
- “Leave `Z_Inputs` and any `Z_*` folders untouched; they are input only.”
---

## Notion Document Formatting Rules

**Golden rule:** Copy entire document → paste into Notion → set title → done. Zero manual cleanup.

### Critical Rules for MD → Notion Copy/Paste

**1. Frontmatter Format** Use bold anchors with double-space line breaks; no YAML delimiters. ``` **File-Type**: Product-Doc **Source-Type**: Other **Last-Updated**: 2025-11-11 **Owner**: Marketing ```

**2. One Sentence Per Line** Keep statements on separate lines for scanning and clean Notion paragraphs.

**3. Bullets for Multi-Sentence Lists** Convert multi-sentence descriptions into bullet lists; bold 1-3 word anchors.

**4. Title Formatting with Colons** Only use `:` when text follows on the same line. If content starts next line, skip colon.

**5. Heading Hierarchy (Title → H1 → H2 → H3 → Bold)**

**GOLDEN RULE: Main document title is BOLD TEXT (not a heading). First content section starts at H1. This prevents wasting H1 on a title and ensures proper visual hierarchy in Notion.**

**For Standard Notion Documents:**

**Main Document Title:**

- **Bold text (`**Document Title**`)**: Main document title (NOT a heading)
- **Why:** Notion has its own page title field. Using H1 for the title wastes the largest heading level and forces all content to start at H2, making documents look condensed and less readable.
- **Rule:** Always use bold text for the main document title. Never use H1 (`#`) for the title.
**Content Hierarchy:**

- **H1 (`#`)**: First major content section (e.g., "Executive Summary", "1. Laws, Regulations and Rule Books", "2. Licensing Regime")
- **H2 (`##`)**: Subsections (e.g., "What This Section Covers", "Why This Matters", "Key Information", "Operational Details")
- **H3 (`###`)**: Detailed breakdowns (as necessary, e.g., "Current Process", "Behavior-Based Rules", "Current Accounts", "KYC/KYB Refresh Process")
- **Bold text (`**Header:**`)**: Granular sub-headers within H3 sections ONLY (as necessary, for very fine-grained organization)
**MANDATORY RULES:** 1. **Main title is bold text**: Never use H1 (`#`) for the main document title. Always use bold text (`**Document Title**`). 2. **First content section is H1**: The first actual content section (after the title) must be H1 (`#`), not H2. 3. **Never skip heading levels**: Never go directly from H1 to H3. Always use H2 for subsections under H1. 4. **Never use bold headers under H2**: If you have bold text that acts as a header (e.g., `**Current Accounts:**`, `**KYC/KYB Refresh Process:**`) sitting directly under an H2 section, you MUST convert it to H3 (`### Current Accounts`, `### KYC/KYB Refresh Process`). 5. **Bold headers only under H3**: Bold text headers (`**Header:**`) can ONLY appear as granular sub-headers within H3 sections, never directly under H2.

**Conversion Rule**: Any bold text that acts as a header (typically ending with `:` or on its own line) that appears directly under an H2 section MUST be converted to H3. Example: `**Current Accounts:**` under `## Key Information` → `### Current Accounts`.

**Example Structure:** ```markdown **File-Type**: Product-Doc **Source-Type**: PRD

---

**ME MLRO Assistant: Complete Knowledge Repository**

# Executive Summary

## What This Covers

## Why This Matters

# 1. Laws, Regulations and Rule Books

## What This Section Covers

## Key Information

### Current Accounts

**Zan Bank:** Client Money Account in AED ```

**For Notion Website Files (files with `_NOTION.md` suffix):** **CRITICAL:** All content headings must start at H1 (`##` in markdown), not H1 (`#`).

**Why:** Notion provides an automatic page title field that you cannot control. If you use H1 (`#`) for the first heading, it creates a dense page with small H2 headings. Starting all content at H1 (`##` in markdown) ensures proper visual hierarchy.

**Rule:** Shift all headings down one level:

- Original H1 (`#`) → H1 (`##` in markdown)
- Original H2 (`##`) → H2 (`###` in markdown)
- Original H3 (`###`) → H3 (`####` in markdown)
- And so on...
**Example:** ```

## Main Heading (H1 in Notion)

### Subsection (H2 in Notion)

#### Detail (H3 in Notion) ```

**6. Line Breaks Between Sections** Leave a blank line before/after headings and horizontal rules to avoid merged blocks.

**7. Paragraph Length** Keep paragraphs ≤2 lines. Break longer thoughts into separate lines or bullets.

**8. Toggles for Supporting Detail** Flag sections intended for Notion toggles via comments (`<!-- Toggle: Sources -->`) or by describing them explicitly.

**9. Bold Anchors on Bullets** Example: ```

- **Current state**: Competitive analysis is manual
```

**10. Lists Limited to 3–7 Items** Longer lists should be grouped or moved into toggles.

### Notion Document Structure

``` **File-Type**: … **Source-Type**: …

---

**Document Title (Bold Text, NOT a Heading)**

# Major Section (H1 - First Content Section)

## Subsection (H2)

### Detailed Breakdown (H3)

- Bullet 1
- Bullet 2
---

# Another Major Section (H1)

## Related Documents

- `file.md` — description
```

**Heading Hierarchy Pattern (Standard Documents):**

- **Bold text (`**Document Title**`):** Main document title (NOT a heading - prevents wasting H1)
- **H1 (`#`):** Major sections (Executive Summary, Competitive Landscape, Key Highlights, SWOT, Recommendations, "1. Laws, Regulations and Rule Books")
- **H2 (`##`):** Subsections (Market positioning, Competitive advantages, Strengths, Immediate actions, "What This Section Covers", "Why This Matters", "Key Information", "Operational Details")
- **H3 (`###`):** Detailed breakdowns (Scale leaders, Network coverage, Fee perception, Homepage messaging, "Current Process", "Behavior-Based Rules")
- **Bold text (`**Header:**`)**: Granular sub-headers within H3 sections (as necessary)
**MANDATORY**: 1. Main title is bold text (never H1) 2. First content section is H1 (not H2) 3. Always follow H1 → H2 → H3 → Bold hierarchy. Never skip levels.

**Heading Hierarchy Pattern (Notion Website Files - `_NOTION.md`):**

- **H1 (`##` in markdown):** Main content headings (appears as H1 in Notion)
- **H2 (`###` in markdown):** Subsections (appears as H2 in Notion)
- **H3 (`####` in markdown):** Detailed breakdowns (appears as H3 in Notion)
**Convert bold headers to H3:**

- `**Scale leaders:**` → `### Scale leaders`
- `**1. Network coverage**` → `### 1. Network coverage`
- `**HIGH: Alert name**` → `### HIGH: Alert name`
### PRD Structure Requirements

1. **Objective** 2. **Problem Statement** 3. **Solution** 4. **User Stories** 5. **Requirements** 6. **Technical Requirements** 7. **Next Steps** 8. **Related Documents** 9. **Version History**

### Checklist Before Copy/Paste

- [ ] No YAML delimiters (`---`)
- [ ] **MANDATORY**: Main document title is bold text (`**Title**`), NOT H1 (`# Title`)
- [ ] **MANDATORY**: First content section starts at H1 (`#`), not H2
- [ ] Heading hierarchy: H1 for major sections, H2 for subsections, H3 for detailed breakdowns (or H1→H2→H3 for `_NOTION.md` website files)
- [ ] **MANDATORY**: Never skip heading levels. Always follow H1 → H2 → H3 → Bold hierarchy
- [ ] **MANDATORY**: No bold headers directly under H2. All bold text headers under H2 must be converted to H3
- [ ] Bold section headers converted to H3 headings (e.g., `**Section:**` → `### Section`) when they appear under H2 sections
- [ ] Bold text headers only used as granular sub-headers within H3 sections (never under H2)
- [ ] One sentence per line
- [ ] Bullets for lists
- [ ] Colon usage follows same-line rule
- [ ] Blank line between sections
- [ ] Paragraphs ≤2 lines
- [ ] Bold anchors on bullets
- [ ] Lists ≤7 items
### Common Mistakes (and Fixes)

| Mistake | Fix | | --- | --- | | Using H1 (`#`) for main document title | **MANDATORY**: Use bold text (`**Title**`) for main title. Never use H1 for title. H1 is wasted on title and forces all content to start at H2, making documents look condensed | | First content section starting at H2 | **MANDATORY**: First content section must be H1 (`#`), not H2. Main title is bold text, so first content section gets H1 | | Paragraph blocks with multiple statements | Break into bullets | | Colon with empty line after | Remove colon or add text on same line | | YAML delimiters | Replace with bold anchors + double-space line breaks | | Bold section headers (`**Section:**`) under H2 | **MANDATORY**: Convert to H3 headings (`### Section`). Never leave bold headers directly under H2 | | Bold section headers (`**Section:**`) under H3 | Can remain as bold text (granular sub-header within H3) | | All sections at H2 level | Use H1 for major sections, H2 for subsections, H3 for detailed breakdowns | | Skipping heading levels (H1 → H3) | **MANDATORY**: Always follow H1 → H2 → H3 → Bold hierarchy. Never skip H2 | | Bold headers directly under H2 | **MANDATORY**: Convert all bold text headers under H2 to H3. Check document for `**Header:**` patterns under H2 sections | | Inconsistent heading hierarchy | Follow Title (bold) → H1 → H2 → H3 → Bold pattern (title → major → subsection → detail → granular) | | Notion website files using H1 (`#`) | Shift all headings down: H1 (`#`) → H1 (`##`), H2 (`##`) → H2 (`###`), etc. |

