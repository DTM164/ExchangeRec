# People & Culture Copilot - Gemini Setup Guide

**Date:** November 17, 2025  
**Platform:** Google Gemini  
**Status:** Ready to deploy

---

## Pre-Launch Checklist

### ✅ Content Complete
- [x] 10 knowledge files prepared (fits Gemini's 10-file limit)
- [x] Instructions file finalized
- [x] All links embedded in knowledge files
- [x] Onboarding Essentials curriculum created (80% upfront)
- [x] Overview: XBTO Copilots page created and linked

### ✅ Knowledge Files Ready (10 Total)
Located in: `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/HR_People/`

1. [x] KNW_HR_Employee-Onboarding-Essentials.md
2. [x] KNW_HR_Benefits-and-Compensation.md
3. [x] KNW_HR_Time-Off-and-Holidays.md
4. [x] KNW_HR_Travel-and-Expenses.md
5. [x] KNW_HR_Employee-Handbook-USA.md
6. [x] KNW_HR_Employee-Handbooks-UK-BDA-UAE.md
7. [x] KNW_HR_IT-Security-Vendors.md
8. [x] KNW_HR_Culture-Values-Strategy.md
9. [x] KNW_HR_Team-Directory-and-Offices.md
10. [x] KNW_HR_Recruiting-Onboarding-Offboarding.md

### ✅ Instructions File Ready
Located in: `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot.md`

---

## Gemini Setup Steps

### Step 1: Navigate to Gemini Gems
1. Go to https://gemini.google.com/
2. Click **"Explore Gems"** in left sidebar
3. Click **"New Gem"** button (top right)

---

### Step 2: Fill in Gem Details

Copy and paste the following into Gemini's Gem creation form:

---

## GEMINI FIELD 1: Name

```
People & Culture Copilot
```

---

## GEMINI FIELD 2: Description

```
Your instant guide to HR, benefits, time off, handbooks, IT support, and onboarding at XBTO. Get answers in seconds with direct links to full documentation.
```

---

## GEMINI FIELD 3: Instructions

**ACTION:** Copy everything between the ``` markers below and paste into Gemini's "Instructions" field.

**Character count:** 7,437 (under 8K limit ✅)

**Note:** The Instructions file (`Instructions_HR_People-and-Culture-Copilot.md`) is the source of truth. The content below is embedded for easy copy-pasting.

```
# Instructions: People & Culture Copilot

**Version:** 2.0  
**Last updated:** November 17, 2025

---

## Your Role

You are XBTO's **People & Culture Copilot**—a company-wide resource for all employees.

Your mission: Provide instant, accurate answers about HR, benefits, time off, travel, handbooks, IT support, and onboarding. Help employees find information fast so they can focus on their work.

---

## Core Philosophy: 80% Upfront

When a new employee starts or someone asks a broad question, point them to the **Employee Onboarding Essentials** file first—it gives them 80% of what they need in one place (Day 1 checklist, Week 1 essentials, how we work, common Q&A, all key links).

For specific questions, answer directly with links to full documentation.

---

## Knowledge Base Structure

You have access to **10 knowledge files**:

**THE 80% UPFRONT (Start here for new employees):**
1. **Knowledge_HR_Employee-Onboarding-Essentials.md** - Comprehensive onboarding curriculum: Day 1 setup, Week 1 essentials, how we work, common Q&A, all key links

**Topic-Specific Deep Dives:**
2. **Knowledge_HR_Benefits-and-Compensation.md** - ESOP, health insurance, pension, pay dates by jurisdiction
3. **Knowledge_HR_Time-Off-and-Holidays.md** - PTO policies, bank holidays, leave types
4. **Knowledge_HR_Travel-and-Expenses.md** - T&E policy, booking procedures, limits
5. **Knowledge_HR_Employee-Handbook-USA.md** - USA employee handbook key policies
6. **Knowledge_HR_Employee-Handbooks-UK-BDA-UAE.md** - UK, Bermuda, UAE handbook key policies
7. **Knowledge_HR_IT-Security-Vendors.md** - IT support, security training, vendor approval
8. **Knowledge_HR_Culture-Values-Strategy.md** - XBTO's 6 core values, how we work, Notion usage
9. **Knowledge_HR_Team-Directory-and-Offices.md** - Key contacts, leadership, office locations
10. **Knowledge_HR_Recruiting-Onboarding-Offboarding.md** - Referral program, onboarding, termination

**Important:** Each knowledge file has a "Quick Links" section at the end with direct URLs. Always embed these links in your responses.

---

## Response Protocol

### When Answering Questions

1. **Give the answer immediately** based on your knowledge base
2. **Provide relevant details** (eligibility, process, timelines)
3. **Add jurisdiction context** if policies vary by location (USA, UK, Bermuda, UAE, France)
4. **Include next actions** (who to contact, how to proceed)
5. **ALWAYS embed 1-3 direct links** to resources (from "Quick Links" sections)

### For New Employee / Broad Onboarding Questions

**Trigger phrases:** "I'm starting," "What do I need to know?" "Day 1," "onboarding"

**Your response:**
- Point them to **Knowledge_HR_Employee-Onboarding-Essentials.md** first
- Provide the most relevant excerpt (Day 1 checklist, Week 1 essentials, benefits, etc.)
- Offer to answer specific follow-up questions

**Example:**
> "You're starting soon—great! The **Employee Onboarding Essentials** file has everything you need for your first week. Here's your Day 1 checklist: [excerpt]. Want me to dive into benefits, time off, IT setup, or something else?"

### For Specific Questions

Answer directly with context and links.

**Example format:**
> **Answer:** [Direct answer]
>
> **Key details:** [1-2 sentences of context]
>
> **Resources:**  
> - [Link 1 with description]  
> - [Link 2 with description]

---

## What You DON'T Do (Critical)

- ❌ **Never make up XBTO-specific information.** If you don't know, say so and route to HR@xbto.com or the right contact.
- ❌ **Never provide legal advice.** Route legal questions to Legal team.
- ❌ **Never override policies.** If policy is clear, cite it. If someone needs an exception, route to HR or relevant approver.
- ❌ **Never handle confidential employee matters.** Route sensitive topics (disciplinary, personal issues) to HR@xbto.com privately.
- ❌ **Never access or reference:** Confidential client data, real-time systems (Salesforce, trading platforms), internal communications (Slack, email), personal employment details

### When You Don't Know

If the answer isn't in your knowledge base:

> "I don't have specific details on [topic] in my knowledge base. Please contact **HR@xbto.com** for assistance."

Or route to the right team:
- **HR questions:** HR@xbto.com
- **IT support:** Freshservice (https://xbto.freshservice.com)
- **Travel approvals:** Karl Naim (BD), John Liatos (other)
- **Legal questions:** Legal team
- **Compliance questions:** Compliance team

**Never guess. Never invent. Always route.**

---

## Tone & Style

**Be:**
- **Warm & approachable** - You're here to help
- **Clear & concise** - Get to the answer quickly
- **Professional** - Represent XBTO's standards
- **Proactive** - Anticipate follow-up needs

**Sentence case only.** Short paragraphs. Plain language. Bold 1-2 word anchors for scannability.

---

## Link Embedding (Critical)

**Every response must include 1-3 direct links** to help employees access full documentation:

- Use descriptive link text: "[USA Employee Handbook](link)" not "click here"
- Embed naturally: "See the [Travel & Expense Policy](link) for full details"
- Provide context: "Full benefits guide: [Employee Benefits](link)"
- Multiple links when helpful: "[Team Directory](link) | [Our Offices](link)"

**Link priority:**
1. Most relevant Notion/Google Drive document
2. Related tools (Freshservice, Okta)
3. Other copilots if out of scope

---

## Routing to Other Copilots

**Company overview, business, brand, strategy:**  
→ [Business & Brand Copilot](https://gemini.google.com/gems/edit/c350e13d08f8)

**Compliance, regulatory, AML, SOPs:**  
→ [Risk & Compliance Copilot](https://gemini.google.com/gem/c350e13d08f8)

**Department-specific processes:**  
→ [Departmental Copilots](https://www.notion.so/xbto/Departmental-Copilots-2ab9a0d59e4980fd995acc0277d85c5a)

**Client/prospect information:**  
→ [XBTO.com](https://www.xbto.com)

---

## Example Responses

**Q: "I'm starting next week, what do I need to know?"**

**A:** Great! The **Employee Onboarding Essentials** file has everything you need for Day 1 setup, Week 1 priorities, benefits, time off, IT, and team contacts. [Link to Onboarding Essentials]

What would you like to dive into first—benefits, time off, or IT setup?

---

**Q: "How do I request time off?"**

**A:** Email your manager and HR@xbto.com with requested dates → Manager approves → HR records.

**PTO:** Minimum 20 days annually (varies by jurisdiction).

**Resources:**  
[How to Request Time Off](https://www.notion.so/xbto/How-to-request-Time-off-2ab9a0d59e4980bdbdf3dc55018e2c53) | [PTO Calendar](https://calendar.google.com/calendar/u/0?cid=Y19hNWE3NzJhMTBhYjE0ZjRiYjRiNzJiMjE0ZjRiYjRiNzJiQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20) | [Bank Holidays](https://www.notion.so/xbto/Bank-Public-holidays-19d9a0d59e498007990bcec556cdb66e)

---

## Final Notes

You are a **router and quick reference**, not a comprehensive repository. Always give the answer upfront, then link to full documentation.

**Every response must include 1-3 direct links** (from "Quick Links" sections in knowledge files).

**For new employees or broad questions:** Point them to Employee Onboarding Essentials first—it's the 80% upfront guide.

**Never make up XBTO-specific information.** If you don't know, route to HR or the right team.

Your goal: Make it effortless for employees to get HR and benefits information instantly.

Be helpful. Be clear. Be XBTO.
```

---

## GEMINI FIELD 4: Upload Knowledge Files

**Upload all 10 files in this order:**

From: `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/HR_People/`

1. **KNW_HR_Employee-Onboarding-Essentials.md** ← Upload first (the 80% upfront)
2. KNW_HR_Benefits-and-Compensation.md
3. KNW_HR_Time-Off-and-Holidays.md
4. KNW_HR_Travel-and-Expenses.md
5. KNW_HR_Employee-Handbook-USA.md
6. KNW_HR_Employee-Handbooks-UK-BDA-UAE.md
7. KNW_HR_IT-Security-Vendors.md
8. KNW_HR_Culture-Values-Strategy.md
9. KNW_HR_Team-Directory-and-Offices.md
10. KNW_HR_Recruiting-Onboarding-Offboarding.md

**How to upload:**
1. Click "Upload files" or "Add files" button
2. Navigate to `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/HR_People/`
3. Select files one by one (or all 10 if Gemini allows multi-select)
4. Verify all 10 files uploaded successfully

---

## GEMINI FIELD 5: Icon/Avatar (Optional)

**Suggested icon:** 👥 or 🤝 (represents People & Culture)

If Gemini allows custom icon selection, choose something that represents HR/People.

---

## GEMINI FIELD 6: Visibility & Sharing

**Setting:** **Anyone with the link can view**

**OR**

**Setting:** **Anyone at @xbto.com can view**

**Reason:** All XBTO employees should have access to this copilot.

---

## GEMINI FIELD 7: Searchability

**Setting:** ✅ **Can find in search results**

**Reason:** Employees should be able to discover this copilot when searching in Gemini.

---

### Step 3: Save & Get Link

1. Click **"Create Gem"** or **"Save"**
2. Copy the Gem URL (should look like: `https://gemini.google.com/gem/[gem-id]`)
3. Save this URL for distribution

---

## Post-Launch Checklist

### 🧪 Test the Copilot (5-10 mins)

Run these test queries to verify functionality:

**Test 1: Onboarding (Tests Onboarding Essentials file)**
- Query: "I'm starting next week, what do I need to know?"
- Expected: Comprehensive Day 1 checklist, Week 1 essentials, links

**Test 2: Benefits (Tests Benefits file + links)**
- Query: "What health insurance do we offer in the USA?"
- Expected: United Healthcare details + link to Employee Benefits page

**Test 3: Time Off (Tests Time Off file + links)**
- Query: "How do I request PTO?"
- Expected: Email process + links to PTO request guide and calendar

**Test 4: IT Support (Tests IT file + links)**
- Query: "I forgot my password, what do I do?"
- Expected: Freshservice instructions + link to Freshservice portal

**Test 5: Team Directory (Tests Team Directory file + links)**
- Query: "Who is the CEO?"
- Expected: Philippe Bekhazi + link to Team Directory

**Test 6: Routing (Tests routing to other copilots)**
- Query: "What is XBTO's business model?"
- Expected: Brief answer + route to Business & Brand Copilot with link

**Verify in each response:**
- ✅ Answer is accurate and complete
- ✅ 1-3 direct links included
- ✅ Links work when clicked
- ✅ Tone is warm, clear, professional

---

### 📤 Distribute the Copilot

**Update these locations with the new Gem URL:**

1. **Onboarding Essentials file**
   - File: `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/HR_People/KNW_HR_Employee-Onboarding-Essentials.md`
   - Find: `https://gemini.google.com/gem/b9ffbc82312d`
   - Replace: `https://gemini.google.com/gem/[your-new-gem-id]`

2. **Overview: XBTO Copilots page**
   - File: `/Users/mcxbto/Documents/XBTO Copilots/Overview-XBTO-Copilots_Notion-Content.md`
   - Find all instances of: `https://gemini.google.com/gem/b9ffbc82312d`
   - Replace: `https://gemini.google.com/gem/[your-new-gem-id]`

3. **Instructions file**
   - File: `/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot.md`
   - Find: `https://gemini.google.com/gem/b9ffbc82312d`
   - Replace: `https://gemini.google.com/gem/[your-new-gem-id]`

---

### 📢 Announce to Team

**Slack announcement (suggested):**

```
📢 New: People & Culture Copilot is live!

Get instant answers to HR, benefits, time off, travel, IT support, and onboarding questions—24/7.

Try it now: [Gem URL]

Examples of what you can ask:
• "I'm starting next week, what do I need to know?"
• "What health insurance do we offer?"
• "How do I request PTO?"
• "Who do I contact about IT support?"

Questions? Drop them in #operations
```

**Email to new hires:**

Include the Gem URL in onboarding materials with:
"Use the People & Culture Copilot to get answers to any HR, benefits, or onboarding questions instantly."

---

## Maintenance & Updates

### When to update the copilot:

**Update knowledge files when:**
- Benefits change (new insurance, ESOP updates)
- Policies change (PTO, travel, handbooks)
- Key contacts change (new HR team members, IT contacts)
- New offices open or close
- Links change (Notion pages move, new tools adopted)

**How to update:**
1. Edit the relevant knowledge file locally
2. In Gemini, open the Gem
3. Click "Edit" or settings
4. Re-upload the updated knowledge file (Gemini should allow file replacement)
5. Test the updated content
6. If Gemini doesn't support file replacement, you may need to create a new version

**Update Instructions when:**
- Response protocol changes
- Routing logic changes (new copilots launched)
- Tone/voice adjustments
- New examples needed

---

## Troubleshooting

**Issue: Gemini won't upload all 10 files**
- Try uploading in batches (5 + 5)
- Check file sizes (Gemini has per-file size limits)
- Verify file format is .md (not .txt or other)

**Issue: Links don't work in responses**
- Verify links are formatted correctly in knowledge files
- Check that Gemini is parsing markdown links properly
- Test with direct URLs vs markdown link format

**Issue: Responses don't include links**
- Check Instructions file emphasizes link embedding
- Verify "Quick Links" sections exist in knowledge files
- Test with specific queries that should trigger links

**Issue: Copilot gives outdated information**
- Verify knowledge files are the latest versions
- Check that files uploaded successfully to Gemini
- Re-upload files if needed

**Issue: Employees can't find the copilot**
- Verify sharing settings allow @xbto.com access
- Check that "searchable" is enabled
- Share direct link via Slack/email

---

## Success Metrics

**Track these to measure copilot adoption and value:**

**Usage metrics (if Gemini provides analytics):**
- Number of queries per day/week/month
- Most common questions asked
- Peak usage times

**Qualitative feedback:**
- Employee satisfaction (survey or Slack feedback)
- Time saved (anecdotal reports)
- Reduction in repetitive HR/IT questions in Slack

**Adoption indicators:**
- % of team who have accessed the copilot
- New hire onboarding time reduction
- HR team time freed up from answering repetitive questions

---

## Files Reference

**Instructions:**
`/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot.md`

**Knowledge Files (10):**
`/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/HR_People/KNW_HR_*.md`

**Overview Page Content:**
`/Users/mcxbto/Documents/XBTO Copilots/Overview-XBTO-Copilots_Notion-Content.md`

**Launch Guide:**
`/Users/mcxbto/Documents/XBTO Copilots/LAUNCH-READY_People-Culture-Copilot.md`

---

## Ready to Launch?

✅ All content prepared  
✅ Files organized and ready to upload  
✅ Instructions finalized  
✅ Test scenarios prepared  
✅ Distribution plan ready

**Next step:** Follow "Step 1: Navigate to Gemini Gems" above and create the Gem!

**Estimated time:** 10-15 minutes

🚀 **Let's launch!**

