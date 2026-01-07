# Strategy: Cassidy AI Platform Overview

**Purpose:** Capture how Cassidy’s native building blocks work (knowledge base, chat, assistants, workflows, integrations) so we can build departmental copilots without relearning the platform.

## Source Links (Primary)
- Cassidy Help Center root – [https://docs.cassidyai.com/en/](https://docs.cassidyai.com/en/)
- Knowledge Base – [https://docs.cassidyai.com/en/collections/9119769-knowledge-base](https://docs.cassidyai.com/en/collections/9119769-knowledge-base)
- Chat – [https://docs.cassidyai.com/en/collections/9119770-chat](https://docs.cassidyai.com/en/collections/9119770-chat)
- Assistants – [https://docs.cassidyai.com/en/collections/9119773-assistants](https://docs.cassidyai.com/en/collections/9119773-assistants)
- Workflows – [https://docs.cassidyai.com/en/collections/9119782-workflows](https://docs.cassidyai.com/en/collections/9119782-workflows)
- Integrations – [https://docs.cassidyai.com/en/collections/9119802-integrations](https://docs.cassidyai.com/en/collections/9119802-integrations)
- Use Cases – [https://docs.cassidyai.com/en/collections/9119784-use-cases](https://docs.cassidyai.com/en/collections/9119784-use-cases)
- Meetings – [https://docs.cassidyai.com/en/collections/13210421-meetings](https://docs.cassidyai.com/en/collections/13210421-meetings)

---

## 1. Platform Pillars

### 1.1 Knowledge Base
- Supports folders/collections with the same structure as our Notion hierarchy; best practice is to sync via integration rather than manual upload to keep Cursor → Notion → Cassidy aligned.
- Accepts markdown, Office docs, PDFs, meeting transcripts, websites, and third-party connectors (Drive, SharePoint, Slack, ServiceNow, Gong, Jira, Box, etc.).
- Semantic search powers answer relevance, so keep files atomic (`KNW_` and `REF_` naming) and verify via Cassidy’s “document verification” workflow before going live.
- Permissions are collection-level; mirror Notion access (Hub knowledge vs. departmental) so assistants only see what they’re allowed to cite.

### 1.2 Chat Interface
- Chats are assistant-specific; users can switch assistants per session and reference knowledge base items inline for transparency.
- Supports attachments (files/images) and data analysis panes, plus restricting search windows (e.g., “last 30 days”).
- Includes collaboration tools: editing previous prompts, sharing chats, running workflows inside a conversation, using writing editor/prompt library, and enabling “Deep Research” for long-form research tasks.

### 1.3 Assistants
- Each assistant bundles: instructions, model settings, attached knowledge collections, optional workflows, and tools (data analysis, web search, image generation, HubSpot connector, etc.).
- Folder-based organization with role-based permissions (teamwide vs. private). Use our naming convention `Assistant_[Dept/UseCase]_Cassidy_Live`.
- Advanced settings control tone, temperature, citation rules, and whether the assistant can call workflows.
- Deployment targets include Cassidy chat, Slack, Teams, Google Chat, website embeds, and API endpoints. Capture deployment metadata in the assistant README when we create one.

### 1.4 Workflows
- Low-code automation engine with triggers (manual, scheduled, Slack, email, calendar, webhook, HubSpot/Salesforce events) and >50 actions (generate text, search knowledge base, scrape web, send email/Slack, run code, export files, request approvals, loop, etc.).
- Supports structured output fields, secret storage, branching, fallback values, and hiding actions from final transcript.
- Workflows can be called from assistants (“Call Workflow”), from chat (“Run workflow”), or externally (Slack/Teams/API). This is how we automate multi-step guidance (e.g., “Prep onboarding pack”).

### 1.5 Integrations
- Native connectors for Google/Microsoft suites, Slack, Teams, HubSpot, Zendesk, ServiceNow, Gong, Box, Jira, Confluence, Coda, etc.
- Browser (Chrome) and Office add-ins bring assistants into user workflow.
- Each integration can be scoped per assistant/workflow; document tokens/owners so revocation doesn’t break production bots.

### 1.6 Use Case Templates
- Cassidy publishes starter blueprints for Marketing, Customer Support, Strategy, Sales/BD, Data Analysis, and HR. Use them as inspiration for assistant scope, not as drop-in content.
- Key HR/internal templates (answer HR questions in chat, auto-reply in Slack, onboarding trainer) map directly to our departmental copilots; reuse their flow but plug in XBTO knowledge.
- Strategy/Sales templates (competitor tracking, RFP drafting, lead scoring) can be converted into workflows + assistants when we need fast prototypes.

### 1.7 Meetings
- Cassidy can record/transcribe meetings, store them as searchable knowledge, and trigger workflows off meeting events (e.g., “Meeting ended → summarize → update CRM”).
- Use meeting transcripts as another ingestion source (aligned with our voice-capture model). After each session, verify and tag transcripts before syncing to the relevant collection.
- Meeting permissions mirror knowledge base controls; only authorized assistants can query transcripts. Document which assistants have meeting access in the registry.

---

## 2. Standard Build Workflow (Cassidy)
1. **Define use case + deployment** – Which department, what user entry point (Cassidy chat vs. Slack vs. embedded), and required tools (knowledge collections, workflows, integrations).
2. **Map knowledge collections** – Confirm Notion page sync path. Only `KNW_` and `REF_` files push; verify duplicates are removed (e.g., MK marketing fix).
3. **Author instructions** – Start from system-level files (`System-Standards.md`, tone override). Store final prompt at `XBTO/Copilots/Cassidy/<Department>/Instructions_<Name>_Cassidy_Live.md`.
4. **Attach workflows/tools** – If the assistant needs actions (HubSpot query, schedule calls, export briefs), configure workflows first and note IDs in the README.
5. **Test in chat** – Use Cassidy’s referencing feature to ensure citations point to the right files, run sample workflows, and verify permissions (try from departmental account).
6. **Log deployment** – Update `XBTO/Copilots/Cassidy/README_Cassidy-Agent-Registry.md` with owner, collections, workflows, integrations, and go-live date.

---

## 3. Naming + File Structure (New Section)
- Root: `XBTO/Copilots/Cassidy/`
- Per assistant:
  - `Cassidy/<Dept-or-UseCase>/Instructions_<Name>_Cassidy_Live.md`
  - `Cassidy/<Dept-or-UseCase>/Knowledge/` for Cassidy-specific routing/Answer Hub prompts (only if needed).
  - `Cassidy/<Dept-or-UseCase>/Working-Files/` for drafts (follows Working-Files rules).
- Registry: `Cassidy/README_Cassidy-Agent-Registry.md` (single source of truth for status, similar to Master Retrieval concept).

---

## 4. Gotchas & Best Practices
- **Large files:** Cassidy can ingest folders, but we should keep files under 2,000-character block chunks just like Notion to avoid API truncation.
- **Duplicate handling:** Delete duplicates in Notion before syncing to Cassidy to prevent conflicting references (example: MK `KNW_MK_Brand-Assets-Location`).
- **Answer Hub vs. standard knowledge:** Use Answer Hubs when we need curated FAQ-style responses; otherwise lean on raw knowledge collections.
- **Workflow governance:** Always document workflows invoked by assistants (name, owner, trigger). Test failure modes (missing variables, unauthorized integration).
- **Permissions:** Align Cassidy collection/assistant permissions with departmental access. HR assistants must not expose internal `KNW_` files to BD, etc.
- **Integrations security:** Use departmental service accounts (e.g., hr@, marketing@) when connecting Slack/HubSpot so auth doesn’t break if an individual leaves.

---

## 5. Implementation Checklist
1. Confirm target use case + owner + deployment channel.
2. Verify relevant Notion knowledge pages are synced (and only contain `KNW_`/`REF_` files).
3. Create assistant folder + instructions file inside `Cassidy/`.
4. Attach knowledge collections, configure tools/workflows, and set permissions.
5. Run validation prompts (onboarding, tricky jurisdiction, etc.).
6. Update registry with all metadata and link back to Notion page.

Once this playbook is in place, every new Cassidy assistant follows the same pattern we already use for CustomGPTs and Gems, ensuring each build compounds instead of starting from scratch.

