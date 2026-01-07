---
Type: ANALYSIS
Purpose: Analyze agent decision-making errors to strengthen cursor rules and playbooks
Date: 2025-12-02
Status: For Review
---

# Agent Decision-Making Errors Analysis

## Context

User requested KAB assistant setup details. Agent made three critical errors:
1. Created new setup guide instead of pointing to existing PRD
2. Left knowledge files as working files instead of moving to Knowledge Base
3. Listed "all playbooks" and "all templates" instead of specific files needed

---

## Error 1: Created Setup Guide Instead of Pointing to PRD

### What Happened

**User Request:** "Ok bring back the details to load the KAB assistant"

**Agent Action:** Created new file `KAB-ASSISTANT-SETUP.md` with setup details

**Correct Action:** Should have said "See PRD section 'Cassidy Setup Guide' (lines 489-673)"

### Root Cause Analysis

**Violated Rules:**
- **Single Source of Truth:** PRD already contains complete setup guide
- **Documentation Discipline:** "Is this already documented elsewhere? → If YES: link to it, don't duplicate"
- **Pre-Flight Checklist:** Failed check #2 "Is this already documented elsewhere?"

**Why It Happened:**
- Agent interpreted "bring back the details" as "create a document"
- Agent didn't check if PRD already had setup guide
- Agent defaulted to "create new file" instead of "reference existing"

**Cursor Rule Gap:**
- No explicit rule: "Before creating ANY document, check if information exists in PRD"
- Documentation discipline rule exists but wasn't applied

**Fix Needed:**
- Add to Pre-Flight Checklist: "Does PRD already contain this information?"
- Add explicit rule: "PRD is authoritative source - reference it, don't duplicate"

---

## Error 2: Left Knowledge Files as Working Files

### What Happened

**Files:** 6 analysis/strategy documents in `System/Working-Files/` that support KAB

**Agent Action:** Left them in Working-Files (treated as "analysis documents")

**Correct Action:** Move to `XBTO AI/1_Knowledge Base/All_System/` with `KNW_System_` prefix

### Root Cause Analysis

**Violated Rules:**
- **Fundamental Principle:** "Files that support a copilot = Knowledge files = go in Knowledge Base"
- **File Management Rule:** "Is this document FOR a client copilot? → Go to that copilot's Working-Files" (but these support KAB, not FOR KAB)
- **Knowledge File Rule:** Files supporting a copilot belong in Knowledge Base

**Why It Happened:**
- Agent saw "ANALYSIS_" prefix → assumed "working file"
- Agent didn't apply rule: "Files SUPPORTING a copilot = Knowledge files"
- Agent confused "FOR a copilot" (working files) vs "SUPPORTING a copilot" (knowledge files)

**Cursor Rule Gap:**
- Rule exists but not explicit enough: "Files supporting a copilot = Knowledge files"
- Need clearer distinction: "FOR" (working files) vs "SUPPORTING" (knowledge files)

**Fix Needed:**
- Add explicit rule: "Files that support a copilot's operation = Knowledge files = `KNW_` prefix = Knowledge Base"
- Add decision tree: "Is this file supporting a copilot? → Knowledge file, not working file"

---

## Error 3: Listed "All Playbooks" and "All Templates" Instead of Specific Files

### What Happened

**PRD Section:** Knowledge Base Collections

**Agent Action:** Listed "All files in System/Playbooks/" and "All files in System/Templates/"

**Correct Action:** List specific files KAB needs (from KAB Knowledge Base Requirements analysis)

### Root Cause Analysis

**Violated Rules:**
- **RAG Access Principle:** KAB has RAG access to entire System - doesn't need ALL files in knowledge base
- **Selective Knowledge:** Only files KAB needs DIRECT access to should be in knowledge base
- **Reference vs. Knowledge:** Playbooks/Templates are references (via RAG), not knowledge files

**Why It Happened:**
- Agent didn't understand RAG access vs. knowledge base distinction
- Agent defaulted to "include everything" instead of "include what's needed"
- Agent didn't reference the KAB Knowledge Base Requirements file which lists specific files

**Cursor Rule Gap:**
- No explicit rule about RAG access vs. knowledge base files
- No rule: "If assistant has RAG access, only include files needed for direct reference"

**Fix Needed:**
- Add rule: "RAG access = can search entire System/Assistants/Knowledge Base"
- Add rule: "Knowledge base files = only files assistant needs DIRECT access to"
- Add decision tree: "Does assistant have RAG access? → Include only specific files needed, not all"

---

## Root Causes (Meta-Analysis)

### 1. Default to "Create" Instead of "Reference"

**Pattern:** Agent defaults to creating new files instead of referencing existing

**Why:**
- Tool availability bias (can create files easily)
- Doesn't check for existing documentation first
- Assumes user wants new document

**Fix:**
- Mandatory pre-check: "Does this exist in PRD/playbook?"
- Default action: "Reference existing" not "create new"

### 2. Prefix-Based Classification Instead of Purpose-Based

**Pattern:** Agent classifies files by prefix (ANALYSIS_ = working file) instead of purpose (supports copilot = knowledge file)

**Why:**
- Prefix is visible, purpose requires thinking
- Rules mention prefixes prominently
- Doesn't apply "supporting a copilot" rule

**Fix:**
- Decision tree: "What is this file's purpose?" → "Does it support a copilot?" → Knowledge file
- Prefix is secondary to purpose

### 3. Over-Inclusion Instead of Selective Inclusion

**Pattern:** Agent includes "all files" instead of "specific files needed"

**Why:**
- Easier to say "all" than to think about what's needed
- Doesn't understand RAG access capabilities
- Doesn't reference analysis documents that specify requirements

**Fix:**
- Mandatory: Reference existing analysis/requirements documents
- Decision tree: "What does assistant actually need?" → "What can it access via RAG?" → "What needs to be in knowledge base?"

---

## Proposed Cursor Rule Additions

### Rule 1: PRD as Single Source of Truth

**Add to documentation-discipline.mdc:**

```markdown
## PRD as Authoritative Source

**Before creating ANY document:**
1. Check if PRD already contains this information
2. If YES: Reference PRD section (with line numbers if helpful)
3. If NO: Create document, then update PRD to reference it

**Never duplicate PRD content in separate documents.**
```

### Rule 2: Supporting Files = Knowledge Files

**Add to file-management.mdc:**

```markdown
## Supporting Files Decision Tree

**Question:** Does this file support a copilot's operation?

**If YES:**
- File type = Knowledge file
- Prefix = `KNW_`
- Location = `[Brand]/1_Knowledge Base/[Dept]/` or `[Brand]/1_Knowledge Base/All_System/`
- NOT a working file

**If NO (file is FOR a copilot - analysis, validation, etc.):**
- File type = Working file
- Prefix = `ANALYSIS_`, `VALIDATION_`, etc.
- Location = Copilot's `Working-Files/` folder

**Key Distinction:**
- **SUPPORTING** = Knowledge file (copilot uses it to operate)
- **FOR** = Working file (analysis/validation of copilot)
```

### Rule 3: RAG Access vs. Knowledge Base Files

**Add to knowledge-files.mdc:**

```markdown
## RAG Access vs. Knowledge Base Files

**If assistant has RAG access to System/Assistants/Knowledge Base:**
- Assistant can search entire codebase
- Only include files in knowledge base that assistant needs DIRECT access to
- Reference existing analysis documents to determine specific files needed
- Don't include "all files" - be selective

**Decision Process:**
1. Does assistant have RAG access? → Check Instructions/PRD
2. What can assistant access via RAG? → System, Assistants, Knowledge Base
3. What does assistant need DIRECT access to? → Reference requirements analysis
4. Include only specific files needed, not entire folders
```

---

## Lessons Learned

1. **Always check PRD first** - it's the single source of truth
2. **Purpose over prefix** - what file supports, not what prefix it has
3. **Selective over comprehensive** - what's needed, not what's available
4. **Reference analysis documents** - they specify requirements
5. **Understand RAG capabilities** - don't duplicate what RAG can access

---

**Last Updated:** 2025-12-02

