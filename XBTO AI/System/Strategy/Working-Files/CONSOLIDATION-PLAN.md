# Docs/Best-Practices/Templates Consolidation Plan

**Goal:** Zero files in Docs, Best-Practices, Templates folders. Everything systematically organized into Playbooks or Strategy.

**Total files to consolidate:** 44 files

---

## Consolidation Map

### Strategy Docs (2 files)

**Target:** `/System/Standards-and-Playbooks/Strategy_[Name].md`

| Source File | Destination | Action |
|-------------|-------------|--------|
| `Docs/SYSTEM_WALKTHROUGH.md` | `Strategy_System-Overview.md` | NEW - System architecture overview |
| `Docs/Copilot-Registry.md` + `Templates/Copilot-Registry.md` | `Strategy_Copilot-Registry.md` | NEW - Active copilot registry |

---

### Playbook_Instructions.md (8 files to merge)

**Target:** `/System/Standards-and-Playbooks/Playbook_Instructions.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Best-Practices/Instructions-File-Standards.md` | "File Standards" | Core rules already exist, merge gotchas |
| `Best-Practices/ChatGPT-Project-Setup-Guide.md` | "ChatGPT Setup Process" | Add to deployment section |
| `Best-Practices/ChatGPT-Project-Setup-Checklist.md` | "Pre-Launch Checklist" | Merge with existing checklist |
| `Best-Practices/ChatGPT-UI-Reference-Guide.md` | "Platform-Specific Notes" | Add ChatGPT UI quirks |
| `Best-Practices/ChatGPT-Projects-Actions-Validation.md` | "Actions Validation" | Technical validation rules |
| `Best-Practices/ChatGPT-Project-Knowledge-Limitations.md` | "Platform Limitations" | File limits, character counts |
| `Templates/Copilot-Validation-Checklist.md` | "Pre-Launch Checklist" | Merge with existing |
| `Templates/System-Level-Files-Setup.md` | "System Dependencies" | Already covered, archive |

---

### Playbook_Knowledge.md (8 files to merge)

**Target:** `/System/Standards-and-Playbooks/Playbook_Knowledge.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Templates/Master-Retrieval-Template.md` | "Master Retrieval Pattern" | Add template to existing section |
| `Templates/Knowledge-Index-Template.md` | "Knowledge Manifest Template" | Add to manifest section |
| `Templates/Cross-Copilot-Knowledge-Reference-Template.md` | "Cross-Copilot References" | Pattern for shared knowledge |
| `Templates/Knowledge-Capture-Guide.md` | "Knowledge Extraction Process" | How to extract from SMEs |
| `Templates/YAML-Frontmatter-Template.md` | "Frontmatter Standards" | Add to formatting section |
| `Best-Practices/Notion-Document-Formatting-Rules.md` | "Notion-Specific Formatting" | Notion copy-paste rules |
| `Docs/Base-Copilot-Template.md` | Archive | Superseded by formulas |
| `Best-Practices/README.md` | Archive | General overview, not needed |

---

### Playbook_Patterns.md (5 files to merge)

**Target:** `/System/Standards-and-Playbooks/Playbook_Patterns.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Templates/Copilot-Formulas.md` | "Copilot Formulas" | Already exists, verify completeness |
| `Templates/Copilot-Creation-Workflow.md` | "Creation Workflow" | Step-by-step build process |
| `Templates/Copilot-Metrics-Framework.md` | "Success Metrics" | How to measure copilot effectiveness |
| `Templates/Copilot-Product-Workflow-Guide.md` | "Product Development Process" | PRD → Build → Launch workflow |
| `Templates/Initial-Brief-Template.md` + `Product-Spec-Template.md` + `PRD-Template.md` | "Product Doc Templates" | Reference templates (might keep as examples) |

---

### Playbook_File-Management.md (5 files to merge)

**Target:** `/System/Standards-and-Playbooks/Playbook_File-Management.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Templates/Copilot-Folder-Structure-Standard.md` | "Folder Structure Standard" | Already exists, verify |
| `Templates/Copilot-Folder-Structure-Quick-Reference.md` | "Quick Reference Diagram" | Visual folder tree |
| `Templates/Department-Code-Mapping.md` | "Department Codes" | HR_, BD_, CS_ prefix mapping |
| `Templates/Workspace-Structure-Reference.md` | "Workspace Layout" | Root-level organization |
| `Templates/File-Change-Tracking-Standard.md` | "Version Control Standards" | _Live, _v1, _v2 conventions |

---

### Playbook_AI-Collaboration.md (3 files to merge)

**Target:** `/System/Standards-and-Playbooks/Playbook_AI-Collaboration.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Docs/CURSOR_WORKFLOW_GUIDE.md` | "Cursor Workflow" | How to use Cursor features |
| `Docs/QUICK_START.md` | "Quick Start Guide" | 5-minute intro for new users |
| `Docs/Cursor System Prompt.md` | "Cursor Configuration" | System prompt for Cursor AI |

---

### Playbook_Notion-Integration.md (6 files to merge) - NEW PLAYBOOK

**Target:** `/System/Standards-and-Playbooks/Playbook_Notion-Integration.md`

| Source File | Section to Add | Notes |
|-------------|----------------|-------|
| `Best-Practices/Notion-Document-Formatting-Rules.md` | "Formatting for Notion" | Copy-paste rules |
| `Best-Practices/Notion-API-Quick-Reference.md` | "API Reference" | Common API calls |
| `Best-Practices/Notion-API-Schema-Template-for-ChatGPT-Actions.md` | "ChatGPT Actions Schema" | OpenAPI schema for Notion |
| `Best-Practices/Workflow-Validation-ChatGPT-Notion.md` | "Validation Workflow" | Testing ChatGPT → Notion integration |
| `Best-Practices/Notion-API-Update-Guide.md` | "API Maintenance" | How to update schemas |
| `Best-Practices/Notion-Integration-Setup-Guidelines.md` | "Setup Guide" | Initial Notion integration |

---

### Archive / Delete (7 files)

**Target:** `/System/Working-Files/Consolidated-2025-11-17/`

| File | Reason | Action |
|------|--------|--------|
| `Docs/STARTER-PROMPT-BD-TRAINEE-COPILOT.md` | Contextual help, superseded by playbooks | Archive |
| `Docs/STARTER-PROMPT-HR-GENERAL-ONBOARDING.md` | Contextual help, superseded by playbooks | Archive |
| `Docs/STARTER-PROMPT-SYNC-SYSTEM.md` | Contextual help, superseded by playbooks | Archive |
| `Docs/README.md` | General overview, not needed | Archive |
| `Best-Practices/README.md` | General overview, not needed | Archive |
| `Templates/Schema-Variables-System.md` | Technical doc, belongs in Cursor-Notion-Sync folder | Move to `/System/Cursor-Notion-Sync/` |
| `Docs/Base-Copilot-Template.md` | Superseded by Copilot Formulas | Archive |

---

## Execution Plan

### Phase 1: Create New Files (5 files)
1. `Strategy_System-Overview.md` (from SYSTEM_WALKTHROUGH.md)
2. `Strategy_Copilot-Registry.md` (from Copilot-Registry.md x2)
3. `Playbook_Notion-Integration.md` (NEW - consolidate 6 Notion files)

### Phase 2: Merge Into Existing Playbooks (6 playbooks)
1. `Playbook_Instructions.md` ← 8 files
2. `Playbook_Knowledge.md` ← 8 files
3. `Playbook_Patterns.md` ← 5 files
4. `Playbook_File-Management.md` ← 5 files
5. `Playbook_AI-Collaboration.md` ← 3 files

### Phase 3: Archive Old Files
1. Create `/System/Working-Files/Consolidated-2025-11-17/`
2. Move all 44 source files to archive
3. Verify Docs, Best-Practices, Templates folders are empty

### Phase 4: Cleanup
1. Delete empty Docs, Best-Practices, Templates folders
2. Update Operating-System-Guide.md to reflect new structure
3. Test: Can you build a copilot using only playbooks?

---

## Success Criteria

**Before:**
- Docs/ (10 files)
- Best-Practices/ (13 files)
- Templates/ (21 files)
- **Total:** 44 scattered files

**After:**
- Strategy docs: 3 files (Overview, Registry, AI Operating System)
- Playbooks: 7 files (Instructions, Knowledge, Patterns, File Management, AI Collaboration, Notion Integration, + existing ones)
- Archive: 44 files in timestamped folder
- **Total:** Zero files in Docs/Best-Practices/Templates

---

## Time Estimate

- Phase 1 (Create new files): 2 hours
- Phase 2 (Merge into playbooks): 4 hours
- Phase 3 (Archive): 30 minutes
- Phase 4 (Cleanup): 30 minutes

**Total:** ~7 hours for complete consolidation

