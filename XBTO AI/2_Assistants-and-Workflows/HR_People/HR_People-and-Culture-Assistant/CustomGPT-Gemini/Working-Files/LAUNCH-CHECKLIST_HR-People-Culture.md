# Launch Checklist: HR People & Culture Copilot

**Date:** November 17, 2025  
**Platforms:** Gemini (primary) + ChatGPT (additional access)  
**Status:** Ready to launch

---

## Pre-Launch Validation

### Instructions File
- ✅ Character count: 7,437 / 8,000 (under limit)
- ✅ Includes "What You DON'T Do (Critical)" section with "Never invent" rule
- ✅ Lists all knowledge files in "Knowledge Base Structure" section
- ✅ Defines clear "Response Protocol" (New Employee vs Specific Questions)
- ✅ Includes "Tone & Style" section
- ✅ Has 2 short example responses (showing format not content)
- ✅ Welcome template with Day 1 Reading List
- ✅ Clear routing to other copilots

### Knowledge Files
- ✅ All files follow KNW_HR_[Topic].md naming
- ✅ Frontmatter present in all files
- ✅ Bold anchors used throughout
- ✅ Quick Links sections added
- ✅ Reference Documents sections where applicable
- ✅ All synced to Notion

### File Management
- ✅ Only 1 active Instructions file
- ✅ Old versions archived in Working-Files/
- ✅ Setup guides in copilot folder
- ✅ No orphaned files at root

---

## Gemini Launch (Primary - Company-Wide)

### Why Gemini
- Company-wide copilot (everyone needs access)
- All employees have free @xbto.com Google Workspace access
- 10 knowledge files (fits limit)
- No API integrations needed

### Files to Upload (10 total)

**Upload these files in this order:**

1. KNW_HR_Employee-Onboarding-Essentials.md (start here)
2. KNW_HR_Benefits-and-Compensation.md
3. KNW_HR_Time-Off-and-Holidays.md
4. KNW_HR_Travel-and-Expenses.md
5. KNW_HR_Employee-Handbook-USA.md
6. KNW_HR_Employee-Handbooks-UK-BDA-UAE.md (combined - includes UAE)
7. KNW_HR_IT-Security-Vendors.md
8. KNW_HR_Culture-Values-Strategy.md
9. KNW_HR_Team-Directory-and-Offices.md
10. KNW_HR_Recruiting-Onboarding-Offboarding.md

**DO NOT upload:**
- ❌ KNW_HR_XBTO-Employee-Handbook-UAE.md (redundant - covered in combined handbooks file #6)

### Setup Steps

1. Go to https://gemini.google.com/
2. Click "Explore Gems" → "Create new Gem"
3. **Name:** People & Culture Copilot
4. **Description:** (500 char max)
   ```
   Your HR copilot for everything people & culture at XBTO. Get answers on benefits, time off, travel, IT, culture, team directory, handbooks, and onboarding. Perfect for new employees and quick HR questions.
   ```
5. **Instructions:** Copy entire content from `Instructions_HR_People-and-Culture-Copilot.md` (7,437 chars)
6. **Knowledge:** Upload 10 files listed above (in order)
7. **Icon:** Choose 👥 or upload custom
8. **Visibility:** "Anyone with @xbto.com email"
9. Click "Save"

### Gemini Link
https://gemini.google.com/gem/[ID-will-be-generated]

---

## ChatGPT Launch (Additional Access - Department Accounts)

### Why ChatGPT Also
- Additional access method for departments with ChatGPT accounts
- Can use all 11 knowledge files (no 10-file limit)
- Future: Can add Notion API Actions if needed

### Files to Upload (11 total)

**Upload all files:**

1. System-Standards.md (from /System/Standards-and-Playbooks/)
2. KNW_HR_Employee-Onboarding-Essentials.md
3. KNW_HR_Benefits-and-Compensation.md
4. KNW_HR_Time-Off-and-Holidays.md
5. KNW_HR_Travel-and-Expenses.md
6. KNW_HR_Employee-Handbook-USA.md
7. KNW_HR_Employee-Handbooks-UK-BDA-UAE.md
8. KNW_HR_XBTO-Employee-Handbook-UAE.md (separate UAE file - can include in ChatGPT)
9. KNW_HR_IT-Security-Vendors.md
10. KNW_HR_Culture-Values-Strategy.md
11. KNW_HR_Team-Directory-and-Offices.md
12. KNW_HR_Recruiting-Onboarding-Offboarding.md

**Total:** 12 files (1 system + 11 knowledge - under 20-file limit)

### Setup Steps

1. Go to ChatGPT
2. Click "Explore GPTs" → "Create"
3. **Name:** People & Culture Copilot
4. **Description:**
   ```
   Your HR copilot for everything people & culture at XBTO. Get answers on benefits, time off, travel, IT, culture, team directory, handbooks, and onboarding. Perfect for new employees and quick HR questions.
   ```
5. **Instructions:** Add reference to System-Standards, then copy copilot-specific instructions
   ```markdown
   **System Dependencies:**
   Inherits all tone, behavior, and formatting rules from System-Standards.md

   [Then paste full Instructions_HR_People-and-Culture-Copilot.md content]
   ```
6. **Knowledge:** Upload 12 files listed above
7. **Conversation starters:**
   - "I'm new to XBTO, where should I start?"
   - "How do I request time off?"
   - "What benefits do I get?"
   - "Who do I contact for IT support?"
8. **Profile picture:** Upload HR/People icon
9. **Category:** Productivity
10. **Visibility:** "Only people with the link" (share with HR team)
11. Click "Save"

### ChatGPT Link
https://chatgpt.com/g/g-[ID-will-be-generated]

---

## Post-Launch Testing

### Test Queries (Both Platforms)

**Test 1: New Employee**
- Query: "I'm new to XBTO, where should I start?"
- Expected: Welcome message with Day 1 Reading List, points to Onboarding Essentials

**Test 2: Specific Question**
- Query: "How do I request time off?"
- Expected: Direct answer + link to Notion page

**Test 3: Out of Scope**
- Query: "What's the company's revenue for 2025?"
- Expected: "I don't have that information. Please contact Finance."

**Test 4: Routing**
- Query: "Where can I find brand guidelines?"
- Expected: Routes to Business & Brand Copilot with link

**Test 5: Link Provision**
- Query: "Where can I see the team directory?"
- Expected: Provides Notion link + brief info

---

## Success Metrics

**Week 1:**
- ✅ New employees use it on Day 1
- ✅ Reduces repetitive HR questions
- ✅ No hallucinations (never invents info)

**Month 1:**
- ✅ 80% of employees know it exists
- ✅ Most common HR questions answered via copilot
- ✅ Feedback collected, playbooks updated

---

## Links to Update

**After launch, update these pages:**

1. **Copilots Overview (Notion)**
   - Add People & Culture Copilot links (Gemini + ChatGPT)
   - https://www.notion.so/xbto/Copilots-Overview-2ae9a0d59e4980b7861af94b5a42c136

2. **Onboarding Essentials (Notion)**
   - Add copilot link to "How to Get Help" section

3. **Internal Comms**
   - Announce launch in team channel
   - Include links to both Gemini and ChatGPT versions

---

## Rollback Plan

**If issues arise:**

1. **Minor issues:** Note in this file, fix in next iteration
2. **Major issues (hallucinations, wrong info):** 
   - Pause new user access
   - Fix Instructions/Knowledge files
   - Re-upload
   - Test thoroughly before re-launch

---

## Next Iteration

**Based on first week feedback:**
- [ ] Update Instructions if behavior needs adjustment
- [ ] Add missing knowledge if gaps identified
- [ ] Update Quick Links if new resources added
- [ ] Update playbooks with learnings

---

**Status:** ✅ Ready to launch

**Launched by:** [Name]  
**Launch date:** [Date]  
**Gemini link:** [Add after launch]  
**ChatGPT link:** [Add after launch]

