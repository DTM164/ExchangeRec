## Purpose

This document is the **single reference** for how to talk to an AI agent (in Cursor or elsewhere) when you want to sync knowledge between:

- **Cursor**: markdown files under `XBTO/Knowledge/...`
- **Notion**: the `Knowledge Base` page and its department sub‑pages

Use these prompts as‑is with light edits. The agent is responsible for choosing the right tools (Notion MCP, sync scripts) and commands. You should **never need to remember specific shell commands**.

---

## Core concepts

- **One Knowledge Base**
  - **Cursor root**: `XBTO/Knowledge`
  - **Notion root**: `Knowledge Base` page

- **Department mapping**
  - `XBTO/Knowledge/BD_Sales` ↔ `Knowledge Base → BD Sales`
  - `XBTO/Knowledge/BU_Business` ↔ `Knowledge Base → BU Business`
  - `XBTO/Knowledge/CS_Operations` ↔ `Knowledge Base → CS Operations`
  - `XBTO/Knowledge/HR_People` ↔ `Knowledge Base → HR People`
  - `XBTO/Knowledge/MK_Marketing` ↔ `Knowledge Base → MK Marketing`
  - `XBTO/Knowledge/RC_Risk-Compliance` ↔ `Knowledge Base → RC Risk Compliance`

- **File mapping**
  - Each `KNW_*.md` / `REF_*.md` file maps to **one Notion page** with the **same title as the filename without extension**.
  - Example: `XBTO/Knowledge/BU_Business/KNW_BU_About-XBTO-and-Products.md`  
    ↔ Notion page `KNW_BU_About-XBTO-and-Products` under `Knowledge Base → BU Business`.

- **Folders that must never sync**
  - Any `Z_*` or `Working-Files` path (for example `Z_Inputs`) is **input / archive only**.
  - These must **not** be created or updated in Notion by sync operations.

- **Direction of truth**
  - Default: **Cursor is source of truth; Notion is the human‑friendly mirror**.
  - Exception: if a human has explicitly edited a Notion page, treat that page as **source of truth for that sync**, pull from Notion into Cursor first, then resume normal flow.

Whenever you ask an AI to sync, you must **state the direction explicitly**: “Cursor → Notion” or “Notion → Cursor”.

---

## Prompt library

### 1. Notion → Cursor (single page is source of truth)

**Use when**: a specific Notion page has been updated by a human and Cursor needs to match it.

**Prompt template (Notion → Cursor, single file)**

Copy, paste, and fill in `PAGE_TITLE`, `<Dept Name>`, and `<Dept_Folder>`:

> Treat **Notion as the source of truth** for this page.  
> Use the Notion MCP and/or the existing `notion_to_cursor_pull.py` helper.  
> The Notion page is titled `PAGE_TITLE` and lives under `Knowledge Base → <Dept Name>`.  
> 1) Find that page in Notion.  
> 2) Pull its full content and convert it to markdown.  
> 3) Overwrite the local file `XBTO/Knowledge/<Dept_Folder>/PAGE_TITLE.md` with the new content.  
> 4) Confirm which file you updated and that the mapping still follows our Knowledge Base rules (department page + KNW/REF filename).

**Example**

> Treat **Notion as the source of truth**.  
> Use the Notion MCP or `notion_to_cursor_pull.py`.  
> The Notion page is `KNW_BU_About-XBTO-and-Products` under `Knowledge Base → BU Business`.  
> 1) Pull its content and convert to markdown,  
> 2) Overwrite `XBTO/Knowledge/BU_Business/KNW_BU_About-XBTO-and-Products.md`,  
> 3) Confirm the update.

---

### 2. Cursor → Notion (single file is source of truth)

**Use when**: you have just edited a KNW/REF file in Cursor and want Notion updated for that one file.

**Prompt template (Cursor → Notion, single file)**

> Treat the **Cursor file as the source of truth**.  
> Use the Notion MCP (do not use the slow full‑tree sync).  
> Take the full content of `XBTO/Knowledge/<Dept_Folder>/<FILENAME>.md`.  
> In Notion, go to `Knowledge Base → <Dept Name>`.  
> Find (or create if missing) a child page titled `<FILENAME>` (without `.md`).  
> Replace the entire body of that Notion page with the current file content, keeping the title and properties.  
> Do not touch any `Z_*` or `Working-Files` content.

**Example**

> Treat the **Cursor file as the source of truth**.  
> Use the Notion MCP.  
> Take `XBTO/Knowledge/MK_Marketing/KNW_MK_Visual-Identity.md`.  
> In Notion, under `Knowledge Base → MK Marketing`, find or create a page `KNW_MK_Visual-Identity` and replace its body with the markdown from the file.  
> Confirm when done and mention the Notion URL you updated.

---

### 3. Cursor → Notion (push entire department folder)

**Use when**: you want to refresh **all KNW/REF files in one department** from Cursor into Notion.

Behind the scenes, the agent should:

- Narrow `sync_scope` in `System/Cursor-Notion-Sync/notion_config.json` to just that folder (e.g. `XBTO/Knowledge/MK_Marketing/`), then
- Run `cursor_to_notion_sync.py --yes` from the repo root.

**Prompt template (Cursor → Notion, department)**

> Treat **Cursor as the source of truth** for this department.  
> Use the existing sync scripts instead of re‑implementing them.  
> 1) Update `System/Cursor-Notion-Sync/notion_config.json` so `sync_settings.sync_scope` contains only `"XBTO/Knowledge/<Dept_Folder>/"`.  
> 2) Keep the existing `include_patterns` and `exclude_patterns` so only `KNW_*.md`, `REF_*.md`, `REF_*.pdf`, and `README_*.md` are synced, and `Z_*` / `Working-Files` folders remain excluded.  
> 3) From the workspace root, run the sync script to push this folder to Notion.  
> 4) Ensure each file appears as a child page under `Knowledge Base → <Dept Name>` with the same title as the filename (no extension).  
> 5) Summarize how many files were updated vs skipped.

**Example (Marketing)**

> Treat **Cursor** as source of truth for Marketing.  
> Use our existing Notion sync scripts.  
> 1) Set `sync_scope` to only `"XBTO/Knowledge/MK_Marketing/"`.  
> 2) Run the sync and push all Marketing `KNW_*/REF_*` files into `Knowledge Base → MK Marketing`.  
> 3) Do not touch `Z_Inputs` or any `Z_*` folders.  
> 4) Tell me how many pages were created or updated.

---

### 4. Notion → Cursor (pull many pages from a department)

This is **rare** and should only be used when a lot of editing has happened inside Notion and Cursor is behind.

**Prompt template (Notion → Cursor, department)**

> For this operation, treat **Notion as the temporary source of truth** for `<Dept Name>`.  
> Use the Notion MCP to:  
> 1) List all child pages under `Knowledge Base → <Dept Name>`.  
> 2) For each page whose title starts with `KNW_` or `REF_`, find the matching local file under `XBTO/Knowledge/<Dept_Folder>/` with the same filename (title + `.md`).  
> 3) Pull the Notion content, convert to markdown, and overwrite the local file.  
> 4) Skip any pages that do not have a KNW_/REF_ counterpart in the repo.  
> 5) At the end, show a short table of `{title, direction, status}` for all files you updated or skipped.

**Example**

> Treat **Notion as temporary source of truth** for BU Business.  
> Use the Notion MCP to sync all KNW_/REF_ pages under `Knowledge Base → BU Business` into their matching files in `XBTO/Knowledge/BU_Business/`.  
> Overwrite the local files, skip anything without a KNW_/REF_ file, and give me a summary table.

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

## How to use this document in practice

- When you are in a chat with an AI:
  - **Copy the relevant template** from this document.
  - Fill in the placeholders (`<Dept Name>`, `<Dept_Folder>`, `PAGE_TITLE`, `FILENAME`).
  - Paste into the chat.
- If you are designing copilot instructions:
  - Link to this playbook and instruct the copilot to **follow these exact prompt patterns** when performing knowledge sync tasks.

If there is ever confusion about how to sync `XBTO/Knowledge` with the Notion Knowledge Base, **this playbook is the single source of truth**. No other explanation or remembered commands should be necessary.


