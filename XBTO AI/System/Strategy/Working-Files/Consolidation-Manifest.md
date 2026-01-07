# Legacy Folder Consolidation Manifest

**File-Type:** Consolidation Plan  
**Last-Updated:** 2025-11-17  
**Owner:** MC

Goal: migrate all content from `/Docs`, `/System/Best-Practices`, `/System/Templates` into the canonical System Standards → Playbooks → Strategy hierarchy, leaving the legacy folders empty without losing valuable knowledge.

---

## 1. Inventory & Disposition

### 1.1 `/Docs`

| Legacy file | Size | Summary | Disposition | Target location | Action required | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `Docs/Base-Copilot-Template.md` | 2.1 KB | Skeleton instructions doc | Merge | `Playbook_Instructions.md` (Templates section) | Embed as “Base Instruction Template”; remove legacy file. | Update `Operating-System-Guide.md` reference. |
| `Docs/CURSOR_WORKFLOW_GUIDE.md` | 2.3 KB | Cursor usage workflow | Merge | `Playbook_File-Management.md` (Cursor Ops) | Convert bullets into workflow subsection. | |
| `Docs/Copilot-Registry.md` | 2.9 KB | Registry structure | Merge | `Playbook_Knowledge.md` (Retrieval Spine) | Add registry table as example + link to actual registry. | |
| `Docs/Cursor System Prompt.md` | 2.6 KB | Deprecated system prompt | Archive | `/System/Working-Files/Legacy_Prompts.md` | Move file, annotate superseded by `System_XBTO-Copilot-Standards.md`. | Legacy reference only. |
| `Docs/QUICK_START.md` | 2.2 KB | Quick start tasks | Merge | `Playbook_Instructions.md` intro | Fold into “Quick Start Checklist”. | |
| `Docs/README.md` | 2.1 KB | Docs overview | Archive | `/System/Working-Files/Docs-Readme.md` | Move file, add note “Replaced by Operating-System-Guide.md”. | |
| `Docs/STARTER-PROMPT-BD-TRAINEE-COPILOT.md` | 11 KB | BD start prompt | Merge | `Playbook_Instructions.md` (Appendix: Case Studies) | Embed as BD example; keep cross-links sanitized. | |
| `Docs/STARTER-PROMPT-HR-GENERAL-ONBOARDING.md` | 14 KB | HR prompt | Merge | `Playbook_Instructions.md` (Appendix) | Same as above for HR. | |
| `Docs/STARTER-PROMPT-SYNC-SYSTEM.md` | 3.8 KB | Sync prompt | Merge | `Playbook_Notion-Cursor-Sync.md` (Getting Started) | Insert under “Starter Prompt.” | |
| `Docs/SYSTEM_WALKTHROUGH.md` | 12 KB | OS walkthrough | Move to Strategy | `Strategy_AI-Operating-System-Overview.md` | Merge relevant sections; cite history. | |

### 1.2 `/System/Best-Practices`

| Legacy file | Size | Summary | Disposition | Target location | Action required | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ChatGPT-Project-Knowledge-Limitations.md` | 6.1 KB | Guidance on scope limits | Merge | `Playbook_Knowledge.md` (Scope & Routing) | Integrate bullet list; add to citations section. | |
| `ChatGPT-Project-Setup-Checklist.md` | 3.5 KB | Setup checklist | Merge | `Playbook_Instructions.md` (Pre-Flight) | Map steps into new pre-flight table. | |
| `ChatGPT-Project-Setup-Guide.md` | 7.3 KB | Detailed setup guide | Merge | `Playbook_Instructions.md` & `Playbook_Knowledge.md` | Break into relevant sections; remove duplication. | |
| `ChatGPT-Projects-Actions-Validation.md` | 4.3 KB | Action validation steps | Merge | `Playbook_File-Management.md` (Validation) | Add as “Action Validation Checklist.” | |
| `ChatGPT-UI-Reference-Guide.md` | 6.9 KB | UI tips | Merge | `Playbook_File-Management.md` (Cursor Ops) | Summarize into UI quick-reference section. | |
| `Instructions-File-Standards.md` | 4.6 KB | Instructions formatting standards | Merge | `System_XBTO-Copilot-Standards.md` + `Playbook_Instructions.md` | Extract unique rules; delete duplicates (see conflict report). | |
| `Notion-API-Quick-Reference.md` | 2.4 KB | Notion API endpoints | Merge | `Playbook_Notion-API.md` | Append to API reference. | |
| `Notion-API-Schema-Template-for-ChatGPT-Actions.md` | 10 KB | Schema template | Merge | `Playbook_Notion-API.md` template section | Replace legacy template. | |
| `Notion-API-Update-Guide.md` | 6.8 KB | Update procedures | Merge | `Playbook_Notion-API.md` (Update workflow) | | |
| `Notion-Document-Formatting-Rules.md` | 10 KB | Formatting guide | Merge | `Playbook_Notion-Cursor-Sync.md` (Formatting) | | |
| `Notion-Integration-Setup-Guidelines.md` | 8.6 KB | Integration setup | Merge | `Playbook_Notion-API.md` (Setup) | | |
| `README.md` | 2.8 KB | Folder overview | Archive | `/System/Working-Files/Best-Practices-Readme.md` | | |
| `Workflow-Validation-ChatGPT-Notion.md` | 5.1 KB | Validation workflow | Merge | `Playbook_Notion-Cursor-Sync.md` (Validation) | | |

### 1.3 `/System/Templates`

| Legacy file | Size | Summary | Disposition | Target location | Action required | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `Copilot-Creation-Workflow.md` | 18 KB | End-to-end workflow | Merge | `Playbook_Copilot-Patterns.md` | Integrate as “Creation Workflow” chapter. | |
| `Copilot-Folder-Structure-Quick-Reference.md` | 3.1 KB | Folder quick reference | Merge | `Playbook_File-Management.md` | Add as quick card. | |
| `Copilot-Folder-Structure-Standard.md` | 9.7 KB | Detailed folder standard | Merge | `Playbook_File-Management.md` | Replace existing folder section. | |
| `Copilot-Formulas.md` | 10 KB | Formula catalog | Merge | `Playbook_Copilot-Patterns.md` | Map formulas to patterns. | |
| `Copilot-Metrics-Framework.md` | 9.2 KB | Metrics guidance | New playbook | `Playbook_Copilot-Metrics.md` (new) | Create dedicated playbook; link in INDEX. | Valuable gap currently. |
| `Copilot-Product-Workflow-Guide.md` | 3.7 KB | Product workflow | Merge | `Playbook_Platform-Selection.md` or `Playbook_Copilot-Patterns.md` | Determine best fit; likely Patterns. | |
| `Copilot-Registry.md` | 6.4 KB | Registry template | Merge | `Playbook_Knowledge.md` (Registry) | Duplicate of Docs version. | |
| `Copilot-Validation-Checklist.md` | 4.3 KB | Validation checklist | Merge | `Playbook_Instructions.md` (Validation) | | |
| `Cross-Copilot-Knowledge-Reference-Template.md` | 4.5 KB | Cross-reference template | Merge | `Playbook_Knowledge.md` | Add as template appendix. | |
| `Department-Code-Mapping.md` | 2.4 KB | Dept codes | Merge | `Playbook_File-Management.md` (Naming) | Provide mapping table. | |
| `File-Change-Tracking-Standard.md` | 2.5 KB | Change tracking | Merge | `Playbook_File-Management.md` + `System Standards` | Align rules; see conflict. | |
| `Initial-Brief-Template.md` | 2.5 KB | Brief template | Merge | `Playbook_Instructions.md` (Templates) | | |
| `Knowledge-Capture-Guide.md` | 6.2 KB | Capture guide | Merge | `Playbook_Knowledge.md` | | |
| `Knowledge-Index-Template.md` | 2.6 KB | Index template | Merge | `Playbook_Knowledge.md` | | |
| `Master-Retrieval-Template.md` | 2.6 KB | Retrieval template | Merge | `Playbook_Knowledge.md` | Already referenced; confirm no format drift. |
| `PRD-Template.md` | 5.4 KB | PRD template | Strategy | `Strategy_AI-Operating-System-Overview.md` appendix | Move to strategy-level docs. | |
| `Product-Spec-Template.md` | 8.4 KB | Product spec | Strategy | `Strategy_AI-Operating-System-Overview.md` | | |
| `Schema-Variables-System.md` | 3.2 KB | Schema variables | Merge | `Playbook_Notion-API.md` | | |
| `System-Level-Files-Setup.md` | 4.4 KB | System file setup | Merge | `Playbook_Instructions.md` (System inheritance) | | |
| `Workspace-Structure-Reference.md` | 9.0 KB | Workspace layout | Merge | `Playbook_File-Management.md` + `Operating-System-Guide.md` | Provide canonical structure diagrams. | |
| `YAML-Frontmatter-Template.md` | 0.25 KB | Frontmatter snippet | Merge | `System Standards` + `Playbook_File-Management.md` | Inline snippet already referenced; ensure consistent. | |

---

## 2. Conflict Report

| Legacy content | Current rule | Conflict | Resolution |
| --- | --- | --- | --- |
| `Instructions-File-Standards.md` restates formatting rules but includes Title Case allowances | `System_XBTO-Copilot-Standards.md` forbids Title Case except titles | Legacy doc conflicts (allows Title Case headings) | When merging, retain stricter System Standard. Note conflict in commit and archive legacy version. |
| `File-Change-Tracking-Standard.md` suggests partial diffs acceptable | System Standards require full-file return | Remove partial diff guidance; replace with “return entire file.” |
| `Cursor System Prompt.md` contains legacy tone instructions (emojis acceptable) | System Standards ban emojis | Archive legacy prompt with note “superseded.” |
| `Copilot-Metrics-Framework.md` references KPIs not present elsewhere | No current playbook dedicated to metrics | Need new playbook; treat as gap rather than conflict. |

---

## 3. Gap Analysis

| Gap | Source | Proposed addition |
| --- | --- | --- |
| No centralized Copilot Metrics guidance | `Copilot-Metrics-Framework.md` | Create `Playbook_Copilot-Metrics.md` covering KPI taxonomy, reporting cadence, integration with Copilot Registry. |
| Limited documentation of Cursor UI workflows | `CURSOR_WORKFLOW_GUIDE.md`, `ChatGPT-UI-Reference-Guide.md` | Consolidate into new “Cursor Ops” section of `Playbook_File-Management.md`. |
| Retrieval registry templates scattered | `Copilot-Registry.md`, `Cross-Copilot-Knowledge-Reference-Template.md`, `Knowledge-Index-Template.md` | Build “Registry Toolkit” appendix in `Playbook_Knowledge.md`. |
| Strategy-level briefs (PRD/Product Spec) lack integration with current Strategy doc | `PRD-Template.md`, `Product-Spec-Template.md`, `SYSTEM_WALKTHROUGH.md` | Merge into `Strategy_AI-Operating-System-Overview.md` plus optional `Strategy_Copilot-Product-Docs.md`. |

---

## 4. Execution Checklist

1. **Back up** `/Docs`, `/System/Best-Practices`, `/System/Templates` to `/System/Working-Files/Legacy-{folder}.zip`.  
2. **Docs folder**  
   - Merge templates/prompts into `Playbook_Instructions.md`.  
   - Move strategy items to `Strategy_AI-Operating-System-Overview.md`.  
   - Archive deprecated files.  
3. **Best-Practices folder**  
   - Sequentially merge Notion/API guides into `Playbook_Notion-API.md` + `Playbook_Notion-Cursor-Sync.md`.  
   - Fold ChatGPT setup docs into Instruction/Knowledge playbooks.  
   - Archive README.  
4. **Templates folder**  
   - Merge structural templates into File-Management/Knowledge playbooks.  
- Promote `Copilot-Metrics-Framework.md` to new `Playbook_Copilot-Metrics.md` (update `Operating-System-Guide.md`).  
   - Move PRD/Product Spec to Strategy doc.  
5. **Update `Operating-System-Guide.md`** – add entries for Enforcement Protocol, new metrics playbook, registry toolkit, etc.  
6. **Spot-check** each updated playbook for YAML frontmatter + links.  
7. **Delete/empty legacy folders** once all content migrated and archived.  
8. **Log completion** in `TEMPLATES-CLEANUP-PLAN.md` + Rules Health Log.

---

## 5. Success Criteria

- `/Docs`, `/System/Best-Practices`, `/System/Templates` contain zero files (only empty folders or removed).  
- All valuable content accessible through System Standards/playbooks/strategy hierarchy.  
- `Operating-System-Guide.md` and `CONSOLIDATION-PLAN.md` reference new locations.  
- Gap (metrics playbook) created and linked.  
- Conflict resolutions documented in commit history + Working-Files.

--- 

