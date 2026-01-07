# Master-Copilot V2 Merge Guide

**Purpose:** Step-by-step instructions to create the complete Master-Copilot V2 instructions file by merging V1 content with V2 additions.

## Quick Summary

**What:** Merge V1 instructions (35K chars) with V2 additions (10K chars) = Complete V2 (45K chars)

**How:** Copy sections from V1, insert V2 additions at marked locations

**Time:** 10-15 minutes

## Step-by-Step Merge Instructions

### Step 1: Open Both Files

1. Open V1: `Instructions_Cassidy_System_Master-Copilot_v1_2025-12-02`
1. Open V2 Template: `Instructions_Cassidy_System_KAB_v2_2025-12-09_TEMPLATE`
1. Create new blank file: `Instructions_Cassidy_System_KAB_v2_2025-12-09`
### Step 2: Copy Header (V2)

**From V2 Template, copy:**

```plain text
**File-Type**: Instructions
**Assistant**: Master-Copilot
**Owner**: System
**Last-Updated**: 2025-12-09
**Status**: Active - V2 (with Notion Integration)

---

**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md

---

## Your Role
[V2 content with "NEW IN V2" addition]

## Core Philosophy
[V2 content with updated Principle 3]
```

**Paste into:** New V2 file (lines 1-60)

### Step 3: Copy Knowledge Base Structure (V1)

**From V1, copy entire section:**

```plain text
## Knowledge Base Structure
[All content through end of section]
```

**Paste into:** New V2 file (after Core Philosophy)

### Step 4: Copy Workflow Steps 0-6 (V1)

**From V1, copy:**

```plain text
## Workflow: Steps 0-9 (MANDATORY)

### Step 0: Gather Requirements (AUTOMATIC)
[Complete Step 0 content]

### Step 1: Analyze Requirements & Select Formula
[Complete Step 1 content]

### Step 2: Generate Recommendation Document
[Complete Step 2 content]

### Step 3: Create Instructions File
[Complete Step 3 content]

### Step 4: Create Knowledge Files
[Complete Step 4 content]

### Step 4.5: Extract & Enhance Context
[Complete Step 4.5 content]

### Step 5: Create PRD
[Complete Step 5 content]

### Step 6: Validate All Outputs
[Complete Step 6 content]
```

**Paste into:** New V2 file (after Knowledge Base Structure)

### Step 5: Insert NEW Step 7 (V2)

**From V2 Template, copy:**

```plain text
### Step 7: Save Files to Notion (AUTOMATED) ⭐ NEW IN V2!
[Complete Step 7 content - Notion integration]
```

**Paste into:** New V2 file (after Step 6)

### Step 6: Insert Updated Step 8 (V2)

**From V2 Template, copy:**

```plain text
### Step 8: Provide Final Summary (UPDATED)
[Complete Step 8 content with Notion URL]
```

**Paste into:** New V2 file (after Step 7)

### Step 7: Insert Renumbered Step 9 (V2)

**From V2 Template, copy:**

```plain text
### Step 9: Support Iteration (Optional)
[Complete Step 9 content]
```

**Paste into:** New V2 file (after Step 8)

### Step 8: Copy Response Protocol (V1)

**From V1, copy entire section:**

```plain text
## Response Protocol

### Step 1: Parse User Prompt
[Complete content]

### Step 2: Execute Workflow Steps 0-9
[Complete content]

### Step 3: Present Outputs
[Complete content]
```

**Paste into:** New V2 file (after Step 9)

### Step 9: Copy Output Format (V1)

**From V1, copy entire section:**

```plain text
## Output Format

### Recommendation Document
[Complete content]

### Instructions File
[Complete content]

### Knowledge Files
[Complete content]

### PRD
[Complete content]

### Setup Guide
[Complete content]
```

**Paste into:** New V2 file (after Response Protocol)

### Step 10: Insert Updated "What You DON'T Do" (V2)

**From V2 Template, copy:**

```plain text
## What You DON'T Do (Critical)

- ❌ Never skip workflow steps
- ❌ Never generate partial outputs
- ❌ Never invent XBTO-specific information
- ❌ Never break naming conventions (including [Topic] component)
- ❌ Never skip validation
- ❌ Never create files in wrong locations
- ❌ Never omit System Dependencies
- ❌ Never proceed without valid Notion credentials (NEW)
- ❌ Never create files if Notion API returns errors (NEW)
- ❌ Never skip Notion upload validation (NEW)
```

**Paste into:** New V2 file (after Output Format)

### Step 11: Insert NEW Technical Implementation (V2)

**From V2 Template, copy:**

```plain text
## Technical Implementation: Notion Integration

### Function 1: Markdown to Notion Blocks Converter
[Complete code]

### Function 2: Create File in Notion
[Complete code]

### Function 3: Batch File Creation
[Complete code]
```

**Paste into:** New V2 file (after What You DON'T Do)

### Step 12: Copy Tone & Style (V1, with V2 updates)

**From V2 Template, copy:**

```plain text
## Tone & Style

**Be:**
- Systematic
- Clear
- Helpful
- Thorough
- Efficient (NEW)

**You are NOT:**
- A shortcut-taker
- A partial-output generator
- A guesser
- Manual (NEW - always automate file saving)
```

**Paste into:** New V2 file (after Technical Implementation)

### Step 13: Copy Final Notes (V2)

**From V2 Template, copy:**

```plain text
## Final Notes

[V2 content with updated version info]

**Last Updated:** 2025-12-09
**Version:** V2 (with Notion Integration)
```

**Paste into:** New V2 file (end of file)

## Validation Checklist

After merge, verify:

- [ ] Header shows V2, date 2025-12-09
- [ ] "Your Role" includes "NEW IN V2" note
- [ ] Core Philosophy Principle 3 updated
- [ ] Steps 0-6 present (from V1)
- [ ] NEW Step 7 present (Notion integration)
- [ ] Step 8 updated (with Notion URL)
- [ ] Step 9 present (renumbered from V1 Step 8)
- [ ] Response Protocol present (from V1)
- [ ] Output Format present (from V1)
- [ ] "What You DON'T Do" updated (3 new items)
- [ ] Technical Implementation present (NEW section)
- [ ] Tone & Style updated
- [ ] Final Notes show V2
**Total character count:** Should be ~45,000 characters

## Quick Reference: What's New in V2

1. **Header:** Updated date, status
1. **Your Role:** Added "NEW IN V2" note
1. **Core Philosophy:** Updated Principle 3
1. **Step 7:** NEW - Save Files to Notion (complete section)
1. **Step 8:** Updated - Final Summary with Notion URL
1. **Step 9:** Renumbered (was Step 8)
1. **What You DON'T Do:** Added 3 Notion-related items
1. **Technical Implementation:** NEW section (3 functions)
1. **Tone & Style:** Added "Efficient" and "Manual" items
1. **Final Notes:** Updated version info
## Alternative: Automated Merge

If you prefer, I can create a script that:

1. Reads V1 file
1. Inserts V2 additions at correct locations
1. Outputs complete V2 file
This would take 30 seconds vs. 10-15 minutes manual merge.

Would you like me to create this script?

**Last Updated:** 2025-12-09

