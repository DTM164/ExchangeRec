# Cassidy Assistant & Workflow Registry

Use this file to track every Cassidy build (assistants, workflows, deployments). Update it whenever we add/delete/modify an agent so the AI Ops team and department heads can see what’s live without checking Cassidy directly.

## Table Schema
| Assistant / Workflow | Department / Use Case | Owner | Knowledge Collections | Workflows / Tools | Deployments (Chat/Slack/etc.) | Status | Notes |
|----------------------|-----------------------|-------|------------------------|-------------------|-------------------------------|--------|-------|
| `Assistant_<Name>_Cassidy_Live` | e.g., People & Culture | Accountable owner (email) | Linked Notion collections synced to Cassidy | Linked workflow IDs, HubSpot connector, etc. | Cassidy Chat / Slack / Teams / Embed / API | Draft / Testing / Live | Guardrails, pending actions |

## Conventions
- **Naming:** `Assistant_<Dept-Or-UseCase>_Cassidy_Live.md` for prompts, `Workflow_<Name>_Cassidy.md` for workflow specs stored under each subfolder’s `Knowledge/` or `Working-Files/`.
- **Structure:** For each assistant create `Cassidy/<Dept>/<files>` mirroring CustomGPT/Gemini folders.
- **Knowledge:** Only link Notion collections that already contain curated `KNW_`/`REF_` files (synced via Cursor → Notion). Document the collection name exactly as it appears in Cassidy.
- **Workflows:** Note trigger, owner, and integrations (e.g., HubSpot, Slack). If an assistant can “Call Workflow,” list the workflow name and its purpose.
- **Deployments:** Specify where it’s surfaced (Cassidy web, Slack, Teams, embed, API). Include app IDs or channel names if relevant.
- **Status tags:** `Draft` (prompting WIP), `Testing` (available to AI Ops only), `Live` (department-wide), `Maintenance` (temporarily disabled).

## Active / Planned Entries
| Assistant / Workflow | Department / Use Case | Owner | Knowledge Collections | Workflows / Tools | Deployments | Status | Notes |
|----------------------|-----------------------|-------|-----------------------|-------------------|-------------|--------|-------|
| `Assistant_MK_Social-Media-LinkedIn_Cassidy_Live` | Marketing – LinkedIn post creation | Daniela Di Noi / David Dos Santos | General Knowledge → Knowledge Base → MK Marketing (all KNW/REF files) | Tools: Web Search, Data Analysis, Workflows, Image Gen. Planned workflows: `Workflow_LinkedIn-Post-Packager`, `Workflow_LinkedIn-Performance-Snapshot`, `Workflow_LinkedIn-API-Draft` | Cassidy Chat (default), Slack (`#marketing-core`, `#bd-main`), API (future LinkedIn scheduler) | Draft | Instructions created 2025-11-21; enable knowledge search + tools, then test before going live. |
| `Assistant_Individual-Productivity_Deck-Builder_Cassidy_Live` | Individual Productivity – Deck Architect | MC | System Knowledge (KNW_Deck-System_Templates) | None | Cassidy Chat | Draft | Standardizes slide creation using 'Lego block' templates. |

> **Action:** When you create the first Cassidy assistant, duplicate the table row, fill in the metadata, and link to the corresponding instruction file in this folder.

