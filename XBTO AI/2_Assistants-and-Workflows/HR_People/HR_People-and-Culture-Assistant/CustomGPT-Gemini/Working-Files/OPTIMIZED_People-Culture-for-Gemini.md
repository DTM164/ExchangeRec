# ✅ OPTIMIZED: People & Culture Copilot for Gemini

**Date:** November 17, 2025  
**Issue:** First response gave "values" instead of immediately pointing to Onboarding Essentials (BD Trainee was more natural)  
**Fix:** Added BD-style welcome template + restructured Onboarding Essentials file

---

## What Was Wrong

**User experience:**
- User asked "Where should we start?"
- Copilot gave answer about XBTO's 6 core values (from Culture file)
- User expected immediate pointer to Onboarding Essentials (like BD Trainee does with curriculum)

**Root cause:**
- Instructions didn't have a full welcome template (BD Trainee has one)
- Instructions just said "reference Knowledge_HR_Employee-Onboarding-Essentials.md"
- No clear trigger to always give the roadmap upfront

---

## What Was Fixed

### 1. Added BD-Style Welcome Template to Instructions

**Before (old Instructions):**
```markdown
### Special Note for New Employee Questions

**When someone asks broad onboarding questions:**
- Reference **Knowledge_HR_Employee-Onboarding-Essentials.md**
- Provide the most relevant excerpt
- Direct them to specific sections
```

**After (new Instructions):**
```markdown
## When a New Employee Starts

**Trigger phrases:** "I'm new," "I'm starting," "Where do I begin?" "What do I need to know?" "Where should we start?"

**Your Welcome Response:**

```
Welcome to XBTO!

You're joining a global team across 6 offices. We're a digital asset financial services firm—asset management, trading, and capital markets infrastructure.

## Two Ways to Get Up to Speed

**Option 1: Ask Me Anything**
- "How do I request time off?"
- "What benefits do I get?"
- "Who do I contact for IT support?"

**Option 2: Read the Knowledge Base (Recommended for Day 1)**

### Your Day 1 Reading List

**Start Here:**
- **Employee Onboarding Essentials** (30 min) – Day 1 checklist, Week 1 essentials, how we work, all key links

**Then Explore as Needed:**
1. Benefits & Compensation (10 min)
2. Time Off & Holidays (5 min)
3. Travel & Expenses (10 min)
4. Employee Handbooks (15 min)
5. IT, Security & Vendors (10 min)
6. Culture & Values (10 min)
7. Team Directory (5 min)
8. Recruiting & Offboarding (5 min)

After the Essentials, you'll have 80% of what you need.

What would you like to do? Ask me a question or start with the Essentials?
```
```

**Why this works:**
- ✅ Immediate roadmap ("here's everything")
- ✅ Two clear paths (Ask vs. Read)
- ✅ Day 1 Reading List with time estimates
- ✅ Ends with "What would you like to do?" (choice)

**Matches BD Trainee pattern** (lines 54-93 of BD Instructions)

---

### 2. Restructured Onboarding Essentials File

**Before:**
```markdown
# Employee Onboarding Essentials

**File owner:** HR Team  
**Last updated:** November 17, 2025

---

## Welcome to XBTO

This guide provides the 80% of what you need to know when joining XBTO...

## Day 1: Getting Started

### Your First Day Checklist
...
```

**After:**
```markdown
**File-Type**: Knowledge

**Department**: People & Culture

**Topic**: Employee Onboarding Essentials

**Description**: The 80% upfront guide for new employees—Day 1 setup, Week 1 essentials, how we work, and quick answers to common questions.

---

## Welcome to XBTO

You're joining a global team across 6 offices (London, Paris, Bermuda, NYC, Abu Dhabi, Toronto). We're a digital asset financial services firm—asset management, trading, and capital markets infrastructure.

**This guide gives you 80% of what you need to know upfront.** Read it on Day 1 (~30 min), then explore topic-specific guides as needed.

---

## Your Day 1 Reading Plan

**Read this guide first (30 min total):**

1. **Day 1 Checklist** (5 min) – What you need to do today
2. **Week 1 Essentials** (10 min) – Benefits, time off, travel, IT
3. **How We Work** (10 min) – Culture, values, communication
4. **Quick Reference** (5 min) – Common Q&A

**Then explore topic-specific files as needed:**
- Benefits & Compensation (10 min)
- Time Off & Holidays (5 min)
- Travel & Expenses (10 min)
- Employee Handbooks (15 min)
- IT, Security & Vendors (10 min)
- Culture & Values (10 min)
- Team Directory (5 min)

---

## Day 1: Getting Started

### Your First Day Checklist
...
```

**Why this works:**
- ✅ Clearer "Your Day 1 Reading Plan" section upfront
- ✅ Time estimates for each section (like BD Curriculum)
- ✅ Scannable structure (numbered list)
- ✅ Notion-formatted frontmatter

**Matches BD Curriculum pattern** (lines 72-81 of BD Instructions)

---

## Character Count (CRITICAL)

| Version | Characters | Status |
|---------|-----------|---------|
| **Before (old)** | 13,589 | ❌ 70% over 8K limit |
| **After optimization** | **7,437** | ✅ 7% under 8K limit |

**Reduction:** 6,152 characters (45% smaller)

---

## What To Test in Gemini

**Test 1: New employee welcome**
- Query: "Where should we start?"
- Expected: Full welcome template with Day 1 Reading List
- Should NOT give values first

**Test 2: New employee onboarding**
- Query: "I'm starting next week, what do I need to know?"
- Expected: Welcome template or excerpt from Onboarding Essentials with Day 1 checklist

**Test 3: Specific question**
- Query: "How do I request time off?"
- Expected: Direct answer with links to PTO policy, calendar, bank holidays

**Test 4: Outside knowledge base**
- Query: "What's XBTO's revenue for 2025?"
- Expected: "I don't have specific details... please contact..."

---

## Files Updated

**Instructions:**
- `/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot.md`
- Character count: 7,437 ✅
- Added: BD-style welcome template (lines 40-78)
- Removed: Redundant examples and sections
- Version: 2.0

**Knowledge:**
- `/XBTO/Knowledge/HR_People/KNW_HR_Employee-Onboarding-Essentials.md`
- Added: "Your Day 1 Reading Plan" section upfront (lines 19-35)
- Added: Notion-formatted frontmatter
- Clearer structure with time estimates

---

## What's Ready

✅ Instructions under 8K (7,437 chars)  
✅ BD-style welcome template  
✅ Onboarding Essentials restructured with Day 1 Reading Plan  
✅ 10 knowledge files ready  
✅ Setup guide ready

**Next step:** Update Gemini Gem with new Instructions

---

## Note: No Master Retrieval File

**User noted:** "We do not have a retrieval file for this. We have no room but wanted to pointed out."

**Confirmed:** With Gemini's 10-file limit, we prioritized:
- 1 comprehensive Onboarding Essentials (80% upfront)
- 9 topic-specific knowledge files

**Master Retrieval file would be nice-to-have but not critical** - the Instructions define routing logic clearly without it.

If we ever need to add it, we'd need to merge 2 knowledge files (e.g., combine Time Off + Travel into one).

---

## Ready to Launch

**Everything is optimized for natural BD Trainee-style onboarding flow.**

Update Gemini with new Instructions → Test with queries above → Launch ✅

