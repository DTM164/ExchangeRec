- HR People & Culture Copilot (10 files: Onboarding Essentials + 9 topic files)
- Business & Brand Copilot (8 files: Master Retrieval + 7 topic files)
- Next Actions / Productivity Copilot (5-8 files)
**Key constraints:**

- **10-file limit:** Design knowledge structure accordingly (embed Quick Links in files, not separate file)
- **No clickable file links:** Always use external URLs (Notion, Google Drive)
- **System standards:** Embed core rules in Instructions (don't waste a file slot)
---

## When to Use ChatGPT

**✅ USE CHATGPT FOR:**

- **Department-specific copilots** (BD, CS, Marketing, Finance, etc.)
- **Role-based access** (not everyone needs BD-specific knowledge)
- **Complex workflows** (API integrations, Actions, Notion automation)
- **More than 10 knowledge files** (up to 20 files available)
**Examples:**

- BD Trainee Copilot (7 knowledge files + system standards file)
- CS Onboarding Copilot (5+ files with Actions for Notion)
- Marketing Campaign Copilot (15+ files with brand assets)
**Key constraints:**

- **8K instruction limit:** Keep Instructions concise, move details to Knowledge files
- **Role-based access:** Set up with department-specific email (e.g., bdcs@xbto.com)
- **System standards:** Upload `System-Standards.md` to Knowledge, reference in Instructions
---

## How to Handle System Standards by Platform

### For Gemini Copilots

**DON'T upload System-Standards.md as a knowledge file** (wastes 1 of 10 slots)

**DO embed core system rules in Instructions:**

```markdown

## System Standards (Inherited)

**Never invent:** If you don't know XBTO-specific information, say so and route to the right contact.

**Tone:** Confident, human, expert. Sentence case only, short paragraphs, bold 1-2 word anchors.

**Routing:** When a question is outside your scope, acknowledge it, explain why, and provide a link to the right copilot or contact.

[Continue with copilot-specific instructions...] ```

**Why:** Gemini has larger instruction capacity (32K) but tight file limit (10). Use instructions for rules, files for knowledge.

---

### For ChatGPT Copilots

**DO upload System-Standards.md to Knowledge**

**DO reference it in Instructions:**

```markdown **System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md

[Continue with copilot-specific instructions...] ```

**Why:** ChatGPT has tight instruction limit (8K) but higher file limit (20). Use a file for system rules, keep Instructions lean.

---

## Platform-Specific Design Patterns

### Gemini Pattern: Embed Quick Links in Knowledge Files

**Problem:** Need Quick Links + 10 topic files = 11 files (over Gemini's 10-file limit)

**Solution:** Embed Quick Links as sections at the END of each knowledge file

**Example (HR Benefits file):** ```markdown

## Benefits Overview

[content...]

## ESOP Details

[content...]

---

## Quick Links

**Benefits & Compensation:**

- [Employee Benefits (Full Guide)](https://notion.so/...)
- [ESOP FAQ](https://drive.google.com/...)
- [Team Directory](https://notion.so/...)
```

**Result:** 10 files total (no separate Quick Links file needed)

---

### ChatGPT Pattern: Master Retrieval File + System Standards

**Pattern:** Use 2 of 20 file slots for system files, 18 for domain knowledge

**File structure:** 1. `System-Standards.md` (system rules) 2. `Hub_Master_Retrieval_[Dept].md` (routing logic) 3-20. Domain knowledge files

**Why:** ChatGPT can handle more files, so use them for robust routing and system standards

---

## ChatGPT Projects vs Custom GPTs

### Projects (Multi-Chat Workflows)

**Use Cases:**

- Multi-step workflows (Task 1 → Task 2 → Task 3)
- Shared knowledge across multiple chats
- Agent Mode for autonomous research
**Limitations:**

- ❌ **No Actions/API integrations** (Projects don't support OpenAPI schemas)
- ❌ **No automatic knowledge base updates** (chat outputs NOT auto-saved to Project files)
- ✅ Web browsing, code interpreter available
**Workaround for API needs:**

- Use external scripts (Python) to update Notion
- Use Custom GPTs instead of Projects
- Manual copy/paste to external systems
### Custom GPTs (Single Copilot)

**Use Cases:**

- Department-specific copilots with specialized knowledge
- API integrations (Notion, Gmail, Calendar, etc.)
- Public or team-shared copilots
**Capabilities:**

- ✅ **Full Actions support** (OpenAPI schemas for API integration)
- ✅ Up to 20 knowledge files
- ✅ Web browsing, code interpreter, image generation
**Key Constraint:**

- Single-chat interface (not multi-chat workflow)
---

## ChatGPT Project Setup (Step-by-Step)

**When to use:** Multi-chat workflows requiring shared knowledge

### Prerequisites

- ChatGPT Plus or Team subscription (required for Agent Mode)
- Knowledge files prepared
- Instructions file ready
### Step 1: Create Project

1. Open ChatGPT → **Projects** (left sidebar) 2. Click **New project** 3. Name: `[Copilot Name] — [Purpose]` 4. Click **Create**

### Step 2: Add Instructions

1. In Project → **Instructions** tab 2. Copy instructions from `Instructions_[Copilot-Name]_Live.md` 3. Paste into Instructions field 4. Click **Save**

### Step 3: Upload Knowledge Files

1. In Project → **Knowledge** tab 2. Upload in order:    - `System-Standards.md` (if using ChatGPT)    - All copilot knowledge files 3. **Note:** Projects have file limits (prioritize essential files)

### Step 4: Create Chats

1. In Project → **New Chat** 2. Rename chat: `Task 1 — [Task Name]` 3. Top-left: Select **ChatGPT 5** model 4. Click **+** button → Select **Agent mode** (if needed) 5. Repeat for each task

**Model Selection:**

- **ChatGPT 5**: Autonomous research, complex reasoning
- **GPT-4o**: Fast web browsing, code execution
### Important Limitation

**Chat outputs are NOT automatically saved to Project knowledge base.**

**What this means:**

- Outputs appear in chat only
- Manual upload required to add files to Project
- No API exists to programmatically update Projects
**Recommended approach:**

- Use Projects for static reference files (system standards, templates)
- Use external storage (Notion) for dynamic outputs
- Manual archive to Projects only if needed for historical records
---

## Decision Checklist (Pre-Flight)

**Before building a copilot, answer these questions:**

``` □ Who needs access?   - Everyone → Gemini   - Specific departments → ChatGPT

□ How many knowledge files?   - ≤ 10 files → Gemini   - > 10 files → ChatGPT

□ Do you need API integrations?   - No → Gemini   - Yes → ChatGPT

□ How complex are the instructions?   - ≤ 8K chars → Either platform   - > 8K chars → Gemini (larger instruction capacity)

□ Do you need role-based access control?   - No → Gemini   - Yes → ChatGPT ```

---

## Decision Matrix

| Copilot Type | Platform | Why | |--------------|----------|-----| | HR People & Culture | Gemini | Company-wide, 10 files, no API needed | | BD Trainee | ChatGPT | Department-specific, role-based access | | Business & Brand | Gemini | Company-wide, 8 files, verbatim retrieval | | CS Onboarding | ChatGPT | Department-specific, Notion Actions | | Next Actions | Gemini | Company-wide, 5-8 files, productivity tool | | Marketing | ChatGPT | Department-specific, 15+ files, brand assets |

---

## Common Platform Mistakes

### Mistake 1: Wasting Gemini File Slots on System Standards

**❌ BAD:** ``` Gemini knowledge files (11 total): 1. System-Standards.md ← WASTES A SLOT 2-11. Domain knowledge files ← OVER LIMIT ```

**✅ GOOD:** ``` Gemini knowledge files (10 total): 1-10. Domain knowledge files only (System standards embedded in Instructions) ```

---

### Mistake 2: Bloated ChatGPT Instructions

**❌ BAD:** ``` ChatGPT Instructions: 12,000 chars (over 8K limit)

- Full system standards embedded
- Long examples
- Detailed policies
```

**✅ GOOD:** ``` ChatGPT Instructions: 6,000 chars

- Reference to System-Standards.md (in Knowledge)
- Copilot-specific behavior only
- Short examples
```

---

### Mistake 3: Building Company-Wide Copilot in ChatGPT

**Problem:** Company-wide copilots in ChatGPT require sharing login credentials or paid accounts for everyone

**Solution:** Use Gemini for company-wide copilots (everyone has free access via Google Workspace)

---

### Mistake 4: Separate Quick Links File in Gemini

**Problem:** Quick Links file + 10 topic files = 11 files (over Gemini limit)

**Solution:** Embed Quick Links as sections in each topic file

---

## Validation

**After choosing platform, verify:**

``` ✅ File count fits platform limit ✅ Instruction size fits platform limit ✅ Access method works for target users ✅ System standards handled correctly per platform ✅ If Gemini: Quick Links embedded in files (not separate) ✅ If ChatGPT: Actions configured if needed ```

---

**When to update this playbook:**

- New platform constraints discovered
- New design pattern emerges
- Common mistake identified
**Related playbooks:**

- Playbook_Instructions.md (how to write instructions per platform)
- Playbook_Knowledge.md (how to structure files per platform)
**Last Updated:** November 17, 2025

**Purpose:** Choose the right platform for each copilot

**Critical Decision:** Wrong platform = rebuild from scratch

## The Core Question

**Before building ANY copilot, answer:** Should this be Gemini or ChatGPT?

---

## Platform Comparison

| Feature | Gemini | ChatGPT | |---------|--------|---------| | **Instruction Size** | Up to 32K chars (aim for ≤8K for performance) | ~8K chars total (Description + Instructions combined) | | **Knowledge Files** | **10 files max (HARD LIMIT)** | Up to 20 files | | **File Links** | Cannot generate clickable file links in responses | Can reference uploaded files | | **Best For** | Company-wide copilots (everyone has @xbto.com Google access) | Department-specific copilots (role-based access) | | **Actions/Integrations** | Limited | Full API integration (Notion, etc.) | | **System Standards** | Embed in Instructions | Upload as Knowledge file | | **Access** | Free for all @xbto.com users via Google Workspace | Requires paid accounts or shared credentials |

---

## When to Use Gemini

**✅ USE GEMINI FOR:**

- **Company-wide copilots** (HR, Business & Brand, Next Actions, etc.)
- **Copilots everyone needs access to** (all employees have Google Workspace accounts)
- **Simple knowledge retrieval** (no complex API integrations needed)
- **10 files or fewer** (hard limit on knowledge files)
**Examples:**

- HR People & Culture Copilot (10 files: Onboarding Essentials + 9 topic files)
- Business & Brand Copilot (8 files: Master Retrieval + 7 topic files)
- Next Actions / Productivity Copilot (5-8 files)
**Key constraints:**

- **10-file limit:** Design knowledge structure accordingly (embed Quick Links in files, not separate file)
- **No clickable file links:** Always use external URLs (Notion, Google Drive)
- **System standards:** Embed core rules in Instructions (don't waste a file slot)
---

## When to Use ChatGPT

**✅ USE CHATGPT FOR:**

- **Department-specific copilots** (BD, CS, Marketing, Finance, etc.)
- **Role-based access** (not everyone needs BD-specific knowledge)
- **Complex workflows** (API integrations, Actions, Notion automation)
- **More than 10 knowledge files** (up to 20 files available)
**Examples:**

- BD Trainee Copilot (7 knowledge files + system standards file)
- CS Onboarding Copilot (5+ files with Actions for Notion)
- Marketing Campaign Copilot (15+ files with brand assets)
**Key constraints:**

- **8K instruction limit:** Keep Instructions concise, move details to Knowledge files
- **Role-based access:** Set up with department-specific email (e.g., bdcs@xbto.com)
- **System standards:** Upload `System-Standards.md` to Knowledge, reference in Instructions
---

## How to Handle System Standards by Platform

### For Gemini Copilots

**DON'T upload System-Standards.md as a knowledge file** (wastes 1 of 10 slots)

**DO embed core system rules in Instructions:**

```markdown

## System Standards (Inherited)

**Never invent:** If you don't know XBTO-specific information, say so and route to the right contact.

**Tone:** Confident, human, expert. Sentence case only, short paragraphs, bold 1-2 word anchors.

**Routing:** When a question is outside your scope, acknowledge it, explain why, and provide a link to the right copilot or contact.

[Continue with copilot-specific instructions...] ```

**Why:** Gemini has larger instruction capacity (32K) but tight file limit (10). Use instructions for rules, files for knowledge.

---

### For ChatGPT Copilots

**DO upload System-Standards.md to Knowledge**

**DO reference it in Instructions:**

```markdown **System Dependencies:** Inherits all tone, behavior, and formatting rules from System-Standards.md

[Continue with copilot-specific instructions...] ```

**Why:** ChatGPT has tight instruction limit (8K) but higher file limit (20). Use a file for system rules, keep Instructions lean.

---

## Platform-Specific Design Patterns

### Gemini Pattern: Embed Quick Links in Knowledge Files

**Problem:** Need Quick Links + 10 topic files = 11 files (over Gemini's 10-file limit)

**Solution:** Embed Quick Links as sections at the END of each knowledge file

**Example (HR Benefits file):** ```markdown

## Benefits Overview

[content...]

## ESOP Details

[content...]

---

## Quick Links

**Benefits & Compensation:**

- [Employee Benefits (Full Guide)](https://notion.so/...)
- [ESOP FAQ](https://drive.google.com/...)
- [Team Directory](https://notion.so/...)
```

**Result:** 10 files total (no separate Quick Links file needed)

---

### ChatGPT Pattern: Master Retrieval File + System Standards

**Pattern:** Use 2 of 20 file slots for system files, 18 for domain knowledge

**File structure:** 1. `System-Standards.md` (system rules) 2. `Hub_Master_Retrieval_[Dept].md` (routing logic) 3-20. Domain knowledge files

**Why:** ChatGPT can handle more files, so use them for robust routing and system standards

---

## ChatGPT Projects vs Custom GPTs

### Projects (Multi-Chat Workflows)

**Use Cases:**

- Multi-step workflows (Task 1 → Task 2 → Task 3)
- Shared knowledge across multiple chats
- Agent Mode for autonomous research
**Limitations:**

- ❌ **No Actions/API integrations** (Projects don't support OpenAPI schemas)
- ❌ **No automatic knowledge base updates** (chat outputs NOT auto-saved to Project files)
- ✅ Web browsing, code interpreter available
**Workaround for API needs:**

- Use external scripts (Python) to update Notion
- Use Custom GPTs instead of Projects
- Manual copy/paste to external systems
### Custom GPTs (Single Copilot)

**Use Cases:**

- Department-specific copilots with specialized knowledge
- API integrations (Notion, Gmail, Calendar, etc.)
- Public or team-shared copilots
**Capabilities:**

- ✅ **Full Actions support** (OpenAPI schemas for API integration)
- ✅ Up to 20 knowledge files
- ✅ Web browsing, code interpreter, image generation
**Key Constraint:**

- Single-chat interface (not multi-chat workflow)
---

## ChatGPT Project Setup (Step-by-Step)

**When to use:** Multi-chat workflows requiring shared knowledge

### Prerequisites

- ChatGPT Plus or Team subscription (required for Agent Mode)
- Knowledge files prepared
- Instructions file ready
### Step 1: Create Project

1. Open ChatGPT → **Projects** (left sidebar) 2. Click **New project** 3. Name: `[Copilot Name] — [Purpose]` 4. Click **Create**

### Step 2: Add Instructions

1. In Project → **Instructions** tab 2. Copy instructions from `Instructions_[Copilot-Name]_Live.md` 3. Paste into Instructions field 4. Click **Save**

### Step 3: Upload Knowledge Files

1. In Project → **Knowledge** tab 2. Upload in order:    - `System-Standards.md` (if using ChatGPT)    - All copilot knowledge files 3. **Note:** Projects have file limits (prioritize essential files)

### Step 4: Create Chats

1. In Project → **New Chat** 2. Rename chat: `Task 1 — [Task Name]` 3. Top-left: Select **ChatGPT 5** model 4. Click **+** button → Select **Agent mode** (if needed) 5. Repeat for each task

**Model Selection:**

- **ChatGPT 5**: Autonomous research, complex reasoning
- **GPT-4o**: Fast web browsing, code execution
### Important Limitation

**Chat outputs are NOT automatically saved to Project knowledge base.**

**What this means:**

- Outputs appear in chat only
- Manual upload required to add files to Project
- No API exists to programmatically update Projects
**Recommended approach:**

- Use Projects for static reference files (system standards, templates)
- Use external storage (Notion) for dynamic outputs
- Manual archive to Projects only if needed for historical records
---

## Decision Checklist (Pre-Flight)

**Before building a copilot, answer these questions:**

``` □ Who needs access?   - Everyone → Gemini   - Specific departments → ChatGPT

□ How many knowledge files?   - ≤ 10 files → Gemini   - > 10 files → ChatGPT

□ Do you need API integrations?   - No → Gemini   - Yes → ChatGPT

□ How complex are the instructions?   - ≤ 8K chars → Either platform   - > 8K chars → Gemini (larger instruction capacity)

□ Do you need role-based access control?   - No → Gemini   - Yes → ChatGPT ```

---

## Decision Matrix

| Copilot Type | Platform | Why | |--------------|----------|-----| | HR People & Culture | Gemini | Company-wide, 10 files, no API needed | | BD Trainee | ChatGPT | Department-specific, role-based access | | Business & Brand | Gemini | Company-wide, 8 files, verbatim retrieval | | CS Onboarding | ChatGPT | Department-specific, Notion Actions | | Next Actions | Gemini | Company-wide, 5-8 files, productivity tool | | Marketing | ChatGPT | Department-specific, 15+ files, brand assets |

---

## Common Platform Mistakes

### Mistake 1: Wasting Gemini File Slots on System Standards

**❌ BAD:** ``` Gemini knowledge files (11 total): 1. System-Standards.md ← WASTES A SLOT 2-11. Domain knowledge files ← OVER LIMIT ```

**✅ GOOD:** ``` Gemini knowledge files (10 total): 1-10. Domain knowledge files only (System standards embedded in Instructions) ```

---

### Mistake 2: Bloated ChatGPT Instructions

**❌ BAD:** ``` ChatGPT Instructions: 12,000 chars (over 8K limit)

- Full system standards embedded
- Long examples
- Detailed policies
```

**✅ GOOD:** ``` ChatGPT Instructions: 6,000 chars

- Reference to System-Standards.md (in Knowledge)
- Copilot-specific behavior only
- Short examples
```

---

### Mistake 3: Building Company-Wide Copilot in ChatGPT

**Problem:** Company-wide copilots in ChatGPT require sharing login credentials or paid accounts for everyone

**Solution:** Use Gemini for company-wide copilots (everyone has free access via Google Workspace)

---

### Mistake 4: Separate Quick Links File in Gemini

**Problem:** Quick Links file + 10 topic files = 11 files (over Gemini limit)

**Solution:** Embed Quick Links as sections in each topic file

---

## Validation

**After choosing platform, verify:**

``` ✅ File count fits platform limit ✅ Instruction size fits platform limit ✅ Access method works for target users ✅ System standards handled correctly per platform ✅ If Gemini: Quick Links embedded in files (not separate) ✅ If ChatGPT: Actions configured if needed ```

---

**When to update this playbook:**

- New platform constraints discovered
- New design pattern emerges
- Common mistake identified
**Related playbooks:**

- Playbook_Instructions.md (how to write instructions per platform)
- Playbook_Knowledge.md (how to structure files per platform)
