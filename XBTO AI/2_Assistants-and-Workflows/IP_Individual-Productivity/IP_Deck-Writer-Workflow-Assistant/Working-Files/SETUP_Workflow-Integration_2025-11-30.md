---
Type: SETUP
Purpose: Exact instructions for configuring workflow integration in Deck Writer Assistant
Date: 2025-11-30
Status: Ready for Implementation
---

# Setup Instructions: Workflow Integration for Deck Writer Assistant

## Overview

The Deck Writer Workflow Assistant needs access to the "IP: Add Slides to Deck" workflow to automatically add generated slides to the user's Google Slides presentation.

---

## Step 1: Add Workflow Tool to Assistant

**In Cassidy Assistant Settings:**

1. Navigate to the Deck Writer Workflow Assistant settings
2. Go to "Tools" or "Actions" section
3. Click "Add Tool" or "Add Action"
4. Select "Run Workflow"

---

## Step 2: Configure Workflow Selection

**Workflow to Run:**
- Select: **"IP: Add Slides to Deck"**

---

## Step 3: Configure When to Use

**When to Use This Workflow:**

Use this workflow when the user is ready to add generated slide content to their Google Slides presentation. Call it after you've created slide content in the required format and the user has provided their Presentation ID.

**Specific Triggers:**
- User explicitly says "add this to my deck" or "create the slides now" or "add these slides"
- User provides a Presentation ID and confirms they want slides generated
- After you've generated slide content in the correct format and user is ready to add it
- User says "let's add slide 1" or similar confirmation

---

## Step 4: Map Input Parameters

**Input Mapping:**

### Parameter 1: Presentation ID
- **Field Name:** `Presentation ID` (or as defined in workflow)
- **How to Provide:** Ask user for their Google Slides Presentation ID
- **When to Ask:** At the start of the conversation or when user first mentions creating a deck
- **Example:** User says "The presentation ID is xyz123" → Use "xyz123"

### Parameter 2: Slide Content
- **Field Name:** `Slide Content` (or as defined in workflow)
- **How to Provide:** Pass the formatted slide content you just generated
- **Format:** All slides with `[Header]` markers (can be 1 or multiple slides)
- **Example:** 
```
[Header]
Title: Q4 2024 Performance Summary
Subtitle: Strong execution across all metrics...
[Column 1]
...
```

---

## Step 5: Verify Configuration

**Checklist:**
- ✅ Workflow "IP: Add Slides to Deck" is selected
- ✅ Input parameters are correctly mapped
- ✅ Assistant has permission to run the workflow
- ✅ Workflow is published/active (not in draft mode)

---

## Expected Behavior

**After Configuration:**

1. **User provides Presentation ID:** "The presentation ID is xyz123"
2. **Assistant creates slide content:** Generates formatted slides
3. **User confirms:** "Add it to my deck" or "Yes, add it"
4. **Assistant calls workflow:** Automatically runs with Presentation ID and Slide Content
5. **Workflow executes:** Adds slides to Google Slides presentation
6. **Assistant confirms:** "I've added [X] slide(s) to your presentation"
7. **Conversation continues:** Assistant asks if user wants to create more slides

---

## Troubleshooting

**If workflow doesn't trigger:**
- Verify workflow is published (not in draft)
- Check assistant has "Run Workflow" permission
- Ensure input parameters match workflow definition exactly
- Confirm user has provided Presentation ID

**If workflow fails:**
- Check Presentation ID format is correct
- Verify slide content has proper `[Header]` markers
- Ensure Google Slides connection is active
- Check workflow logs for specific errors

---

## Notes

- **No Memory Needed:** The workflow doesn't need memory - the assistant maintains conversation context
- **Multiple Slides:** If assistant generates multiple slides at once, workflow will parse and add all of them
- **Continuous Conversation:** User stays in chat interface - workflow runs in background

---

**End of Setup Instructions**



