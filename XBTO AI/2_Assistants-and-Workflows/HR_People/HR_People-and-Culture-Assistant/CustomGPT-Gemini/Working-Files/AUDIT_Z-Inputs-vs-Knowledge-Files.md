# Audit: Z.Inputs vs Active Knowledge Files

**Date:** November 17, 2025  
**Purpose:** Verify all critical content from Z.Inputs is integrated into active KNW_ knowledge files

---

## Summary

✅ **All critical content is integrated**  
⚠️ **Files uploaded to ChatGPT/Gemini were OLD versions (Nov 14) instead of current versions (Nov 17)**

---

## Z.Inputs Files Audit

| **Z.Inputs Source File** | **Status** | **Integrated Into** | **Notes** |
|--------------------------|------------|---------------------|-----------|
| **Global_XBTO Time Off Policy.md** | ✅ **INTEGRATED** | KNW_HR_Time-Off-and-Holidays.md | **CRITICAL:** User uploaded OLD version (199 lines, Nov 14) to ChatGPT/Gemini. Current version has 307 lines with full rollover policy. **RE-UPLOAD REQUIRED.** |
| **Global_Work From Home and Work Mode Policy.md** | ✅ **INTEGRATED** | KNW_HR_Employee-Handbooks-UK-BDA-UAE.md + KNW_HR_Employee-Handbook-USA.md | Integrated into relevant handbooks |
| **How to activate Carta** | ✅ **INTEGRATED** | KNW_HR_Benefits-and-Compensation.md + KNW_HR_Employee-Onboarding-Essentials.md | Carta activation in Benefits file, referenced in Onboarding Essentials |
| **How to request Time off** | ✅ **INTEGRATED** | KNW_HR_Time-Off-and-Holidays.md | § 6 "Requesting Time Off" |
| **How we use Notion** | ✅ **INTEGRATED** | KNW_HR_IT-Security-Vendors.md + KNW_HR_Employee-Onboarding-Essentials.md | Quick Links section points to Notion page |
| **Interview Do's & Don'ts** | ✅ **INTEGRATED** | KNW_HR_Recruiting-Onboarding-Offboarding.md | § 3 "Interview Do's & Don'ts" |
| **Our values** | ✅ **INTEGRATED** | KNW_HR_Culture-Values-Strategy.md | § 1 "Our Values" |
| **Refer candidates (Referral Program)** | ✅ **INTEGRATED** | KNW_HR_Recruiting-Onboarding-Offboarding.md | § 2 "Refer Candidates" |
| **Request New Third Party Vendor or Tool** | ✅ **INTEGRATED** | KNW_HR_IT-Security-Vendors.md | § 5 "Request New Vendor/Tool" with Freshservice link |
| **XBTO Travel & Expense Policy** | ✅ **INTEGRATED** | KNW_HR_Travel-and-Expenses.md | Full policy with Notion link |
| **XBTO USA Employee Handbook** | ✅ **INTEGRATED** | KNW_HR_Employee-Handbook-USA.md | Full handbook content |
| **UK_XBTO Employee Handbook** | ✅ **INTEGRATED** | KNW_HR_Employee-Handbooks-UK-BDA-UAE.md | UK handbook in combined file |
| **Bermuda_Employee Handbook** | ✅ **INTEGRATED** | KNW_HR_Employee-Handbooks-UK-BDA-UAE.md | Bermuda handbook in combined file |
| **2025 priorities & pillars** | ✅ **INTEGRATED** | KNW_HR_Culture-Values-Strategy.md | § 2 "2025 Priorities & Pillars" |
| **Bank Public holidays** | ✅ **INTEGRATED** | KNW_HR_Time-Off-and-Holidays.md | § 7-12 (by location) |
| **Employee benefits** | ✅ **INTEGRATED** | KNW_HR_Benefits-and-Compensation.md | Full benefits breakdown by jurisdiction |
| **[Old] Mandatory training** | ❌ **DEPRECATED** | N/A | Marked as [Old], not needed |
| **[Old] Security** | ❌ **DEPRECATED** | N/A | Marked as [Old], not needed |
| **PDF files (ESOP FAQs, Handbooks, etc.)** | ✅ **REFERENCED** | REF_ placeholder pages created in Notion | PDFs referenced with links in knowledge files |

---

## Critical Issue Identified

### **User Uploaded OLD Files to ChatGPT/Gemini**

**Problem:**  
The Downloads folder contains `KNW_HR_Time-Off-and-Holidays.md` (199 lines, dated Nov 14) which is an OLD version missing critical content:
- Rollover policy is incomplete
- Missing detailed sections
- Says "[Global Time Off Policy - LINK NEEDED]"

**Current workspace version:**  
- 307 lines, dated Nov 17
- Complete rollover policy (§ 3)
- Tenure increases (§ 4)
- Full bank holidays by location

**Impact:**  
ChatGPT/Gemini copilot CANNOT answer rollover questions correctly because it has the old file.

**Fix:**  
User must RE-UPLOAD all KNW_ files from workspace (not Downloads) to both ChatGPT and Gemini.

---

## Files That Should Be Uploaded (12 Total)

### Gemini (10 files - fits 10-file limit)

Upload these files in this order:

1. **KNW_HR_Master-Retrieval-People-Culture.md** ← **NEW - CRITICAL**
2. KNW_HR_Employee-Onboarding-Essentials.md
3. KNW_HR_Benefits-and-Compensation.md
4. KNW_HR_Time-Off-and-Holidays.md ← **RE-UPLOAD (current 307-line version)**
5. KNW_HR_Travel-and-Expenses.md
6. KNW_HR_Employee-Handbook-USA.md
7. KNW_HR_Employee-Handbooks-UK-BDA-UAE.md
8. KNW_HR_IT-Security-Vendors.md
9. KNW_HR_Culture-Values-Strategy.md
10. KNW_HR_Team-Directory-and-Offices.md

**Excluded from Gemini (to stay under 10-file limit):**
- KNW_HR_Recruiting-Onboarding-Offboarding.md (covered in Onboarding Essentials)
- KNW_HR_XBTO-Employee-Handbook-UAE.md (covered in combined handbooks file)

### ChatGPT (13 files - under 20-file limit)

Upload these files in this order:

1. System-Standards.md (from /System/Standards-and-Playbooks/)
2. **KNW_HR_Master-Retrieval-People-Culture.md** ← **NEW - CRITICAL**
3. KNW_HR_Employee-Onboarding-Essentials.md
4. KNW_HR_Benefits-and-Compensation.md
5. KNW_HR_Time-Off-and-Holidays.md ← **RE-UPLOAD (current 307-line version)**
6. KNW_HR_Travel-and-Expenses.md
7. KNW_HR_Employee-Handbook-USA.md
8. KNW_HR_Employee-Handbooks-UK-BDA-UAE.md
9. KNW_HR_XBTO-Employee-Handbook-UAE.md
10. KNW_HR_IT-Security-Vendors.md
11. KNW_HR_Culture-Values-Strategy.md
12. KNW_HR_Team-Directory-and-Offices.md
13. KNW_HR_Recruiting-Onboarding-Offboarding.md

---

## Master Retrieval File

**NEW FILE CREATED:**  
`KNW_HR_Master-Retrieval-People-Culture.md`

**Purpose:**  
- Speeds up retrieval by providing routing logic
- Quick-jump anchors to specific sections (rollover policy, tenure increases, etc.)
- Intent shortcuts (query → file mapping)
- Guardrails for HR-specific responses

**Impact:**  
Based on proven pattern from CS-Onboarding and Business-Brand copilots. Should significantly improve:
- **Retrieval speed** (copilot knows where to look)
- **Retrieval accuracy** (correct file + correct section)
- **Consistency** (always pairs query with right source)

**This file MUST be uploaded as file #1 to both Gemini and ChatGPT.**

---

## Next Steps

1. **Update Setup Guides**  
   Add Master Retrieval file to both Gemini and ChatGPT setup guides (file #1)

2. **Re-Upload All Files**  
   User must delete old files from ChatGPT/Gemini and re-upload current versions from workspace

3. **Test Critical Queries**  
   After re-upload, test:
   - "Can I carry over vacation days?" → Should get correct answer (5 days with approval, excludes France)
   - "How many vacation days do I get after 4 years?" → Should get +5 days (excludes France/UAE)
   - "What are the bank holidays in UAE?" → Should get full UAE holidays list

4. **Update Playbook_Knowledge.md**  
   Add Master Retrieval pattern as mandatory for all copilots

---

## Verification Checklist

Before declaring "ready to launch":

- [ ] Master Retrieval file created ✅
- [ ] Master Retrieval file moved to /XBTO/Knowledge/HR_People/ ✅
- [ ] Setup guides updated with Master Retrieval as file #1
- [ ] All KNW_ files in workspace are current (Nov 17 versions)
- [ ] User re-uploads all files to ChatGPT
- [ ] User re-uploads all files to Gemini
- [ ] Test critical queries (rollover, tenure, holidays)
- [ ] No hallucinations, all answers cite correct sources
- [ ] Playbook_Knowledge.md updated with Master Retrieval pattern

---

**Status:** Master Retrieval created ✅ | Setup guides need update | Re-upload required

