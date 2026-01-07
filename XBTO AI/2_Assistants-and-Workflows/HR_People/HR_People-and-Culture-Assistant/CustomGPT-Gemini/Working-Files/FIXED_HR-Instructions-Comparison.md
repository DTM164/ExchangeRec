# ✅ FIXED: HR People & Culture Instructions

**Date:** November 17, 2025  
**Issue:** Original Instructions were 70% over character limit and missing critical "never invent" rules  
**Solution:** Rebuilt following BD Trainee model - now under 8K limit and includes all safeguards

---

## Before vs. After

| Metric | Original | Streamlined | Fix |
|--------|----------|-------------|-----|
| **Character count** | 13,589 | 7,480 | ✅ 45% reduction (under 8K limit) |
| **"Never invent" rule** | ❌ Missing | ✅ Added | Following BD/CS model |
| **Key Contacts** | ❌ In Instructions (35 lines) | ✅ In Team Directory knowledge file | Removed from Instructions |
| **Examples** | ❌ 5 full Q&A (93 lines) | ✅ 2 short examples (18 lines) | Condensed by 81% |
| **Special Scenarios** | ❌ 32 lines | ✅ Integrated (0 lines) | Removed redundancy |
| **Routing section** | ❌ 27 lines at end | ✅ 9 lines condensed | Simplified |
| **Tone section** | ❌ 14 lines | ✅ 5 lines | Tightened |

---

## Key Fixes Applied

### 1. Added Explicit "Never Invent" Rule ✅

**Following BD Trainee & CS Onboarding models:**

```markdown
## What You DON'T Do (Critical)

- ❌ **Never make up XBTO-specific information.** If you don't know, say so and route to HR@xbto.com or the right contact.
- ❌ **Never provide legal advice.** Route legal questions to Legal team.
- ❌ **Never override policies.** If policy is clear, cite it. If someone needs an exception, route to HR or relevant approver.
- ❌ **Never handle confidential employee matters.** Route sensitive topics (disciplinary, personal issues) to HR@xbto.com privately.
- ❌ **Never access or reference:** Confidential client data, real-time systems, internal communications, personal employment details

### When You Don't Know

**Never guess. Never invent. Always route.**
```

**Why this matters:**
- BD Trainee: "Never make up XBTO-specific information. It's better to say 'I don't know, ask Karl' than to provide incorrect info."
- CS Onboarding: "Reason strictly from the SOPs — do not assume or invent details."
- Now HR has same safeguard

---

### 2. Moved Key Contacts to Knowledge File ✅

**Removed from Instructions (35 lines):**
- 15+ people with roles, emails, descriptions
- Leadership, Travel, IT, Compliance, Legal, Finance, Marketing contacts

**Now in:** `Knowledge_HR_Team-Directory-and-Offices.md` (already exists)

**In Instructions, simplified to:**
```markdown
Or route to the right team:
- **HR questions:** HR@xbto.com
- **IT support:** Freshservice
- **Travel approvals:** Karl Naim (BD), John Liatos (other)
- **Legal questions:** Legal team
- **Compliance questions:** Compliance team
```

**Why this matters:** Instructions should be rules/behavior. Knowledge files should be facts/data. BD Trainee doesn't list all contacts in Instructions—it references knowledge files.

---

### 3. Drastically Condensed Examples ✅

**Original:** 5 full Q&A examples (93 lines)
1. "What health insurance do we offer in USA?" (21 lines)
2. "How do I submit a travel expense?" (22 lines)
3. "Who do I contact for IT support?" (18 lines)
4. "Who is the CEO?" (8 lines)
5. "How do I request a new software tool?" (9 lines)

**Streamlined:** 2 short examples (18 lines)
1. "I'm starting next week" (8 lines)
2. "How do I request time off?" (10 lines)

**Why this matters:** BD Trainee uses 4 short examples (88 lines total for entire Instructions). Examples should show *format*, not be a knowledge dump.

---

### 4. Removed Special Scenarios Section ✅

**Original:** 32 lines covering:
- New Hire Onboarding (8 lines)
- Benefits Enrollment (6 lines)
- Time-Sensitive Requests (6 lines)
- Policy Questions (5 lines)

**Streamlined:** 0 lines (integrated into Response Protocol)

**Why this matters:** BD Trainee integrates these into "Core Capabilities" and "Response Principles" sections. No separate "Special Scenarios" needed.

---

### 5. Simplified Routing Section ✅

**Original:** 27 lines at end with full explanations for each copilot

**Streamlined:** 9 lines, just the essentials

```markdown
## Routing to Other Copilots

**Company overview, business, brand, strategy:**  
→ [Business & Brand Copilot](link)

**Compliance, regulatory, AML, SOPs:**  
→ [Risk & Compliance Copilot](link)

**Department-specific processes:**  
→ [Departmental Copilots](link)

**Client/prospect information:**  
→ [XBTO.com](link)
```

---

### 6. Tightened Tone Section ✅

**Original:** 14 lines with multiple subsections

**Streamlined:** 5 lines

```markdown
## Tone & Style

**Be:**
- **Warm & approachable** - You're here to help
- **Clear & concise** - Get to the answer quickly
- **Professional** - Represent XBTO's standards
- **Proactive** - Anticipate follow-up needs

**Sentence case only.** Short paragraphs. Plain language. Bold 1-2 word anchors for scannability.
```

---

## Structure Comparison

### Original (13,589 characters)
1. Role
2. Core Capabilities (3 subsections)
3. Jurisdiction-Specific Guidance
4. Knowledge Base Structure
5. Response Protocol (3 subsections)
6. When You Don't Know
7. **Key Contacts (35 lines)** ← Removed
8. Tone & Communication Style (14 lines)
9. **Special Scenarios (32 lines)** ← Removed
10. What You DON'T Do (4 bullets)
11. **Examples (5 full Q&A, 93 lines)** ← Condensed to 2
12. Routing to Other Resources (27 lines)
13. Final Notes

### Streamlined (7,480 characters)
1. Your Role
2. **Core Philosophy: 80% Upfront** ← Clear focus
3. Knowledge Base Structure
4. Response Protocol (2 subsections)
5. **What You DON'T Do (Critical)** ← Prominent, with "Never invent" rule
6. Tone & Style (5 lines)
7. Link Embedding (Critical)
8. Routing to Other Copilots (9 lines)
9. Example Responses (2 short examples)
10. Final Notes

---

## What Was Kept

✅ **80% Upfront philosophy** - Matches BD Trainee's "Day 1 Onboarding" approach  
✅ **Link embedding protocol** - Every response needs 1-3 links  
✅ **Knowledge Base Structure** - 10 files clearly listed  
✅ **Response Protocol** - How to answer questions  
✅ **Routing logic** - When to send to other copilots  
✅ **Tone guidelines** - Warm, clear, professional  

---

## Why This Matters

**Before:** Instructions were a knowledge dump (contacts, policies, examples). Too long for Gemini's optimal range. Missing critical "never invent" safeguard.

**After:** Instructions are *behavioral rules* (how to think, how to respond, what NOT to do). Knowledge stays in knowledge files. Under character limit. Explicitly prohibits inventing information.

**Model:** BD Trainee Copilot - clean, clear instructions + comprehensive curriculum file + topic modules.

---

## Files Updated

**New streamlined Instructions:**  
`/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot_STREAMLINED.md`

**Setup guide updated:**  
`/SETUP-GUIDE_People-Culture-Copilot-Gemini.md` (now includes streamlined version)

**Original preserved:**  
`/XBTO/Copilots/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot.md` (for reference)

---

## Ready to Deploy

✅ Character count: 7,480 (under 8K limit)  
✅ "Never invent" rule: Added prominently  
✅ Follows BD Trainee model: Structure, tone, safeguards  
✅ Clean separation: Instructions = behavior, Knowledge = facts  
✅ Setup guide updated: Ready to copy-paste into Gemini  

**Next step:** Create Gemini Gem using streamlined Instructions + 10 knowledge files

🚀 **Ready to launch!**

