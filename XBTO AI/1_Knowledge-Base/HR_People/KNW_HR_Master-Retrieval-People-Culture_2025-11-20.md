- **UK-specific questions:** HR@xbto.com
- **Bermuda-specific questions:** HR@xbto.com
- **UAE-specific questions:** HR@xbto.com
- **France-specific questions:** HR@xbto.com
---

## Fitness-for-Use Notes (Why This File Matters)

- Acts as a **routing manifest**: the copilot doesn't "guess" which file—**it knows**.
- Provides **quick-jump anchors** to specific sections (rollover policy, tenure increases, bank holidays).
- Minimizes hallucination by always pairing a **query** with the **right source**.
- Keeps **jurisdiction-specific nuances** consistently noted (France, UAE exclusions).
- Speeds up retrieval: copilot reads this first, then pulls relevant section.
---

## Maintenance Tips

- When you update a knowledge file, **update the corresponding anchor** in this file.
- If new HR topics are added, **extend the shortcuts table** with the recommended route.
- Keep jurisdiction-specific exclusions up to date (France, UAE, etc.).
- When knowledge files are renamed, **update the canonical file list** at the top.
---

## Change Log

- **2025-11-17**: Initial creation. Defined all 11 knowledge files, routing logic, quick-jump anchors, intent shortcuts, and guardrails. Based on proven pattern from CS-Onboarding and Business-Brand copilots.
---

**End of File — KNW_HR_Master-Retrieval-People-Culture.md**

**File-Type**: Knowledge

**Department**: HR

**Topic**: Master Retrieval - People & Culture

**Description**: Complete retrieval scope, routing logic, and quick-jump anchors for the HR People & Culture Copilot

## Purpose

Provides a **single retrieval brain** for the HR People & Culture Copilot so it:

- Routes queries to the **correct knowledge file** instantly
- Provides **quick-jump anchors** to specific sections within files
- Handles common HR questions with **correct context** (rollover rules, tenure increases, jurisdiction-specific policies)
- Minimizes hallucination by always pairing questions with the **right source**
- Enforces **key guardrails** (never invent, always route when uncertain)
---

## Canonical Knowledge Files (Exact Names)

### Core Knowledge Files (11 Total)

1. **KNW_HR_Employee-Onboarding-Essentials.md**    → "80% upfront" guide for new employees; Day 1 checklist, Week 1 essentials, reading plan

2. **KNW_HR_Benefits-and-Compensation.md**    → ESOP, health insurance, pension, pay dates, Carta activation, benefits by jurisdiction

3. **KNW_HR_Time-Off-and-Holidays.md**    → PTO policies, rollover rules, tenure increases, bank holidays by location, how to request time off

4. **KNW_HR_Travel-and-Expenses.md**    → Travel policy, expense reimbursement, what's covered, submission process

5. **KNW_HR_Employee-Handbook-USA.md**    → Complete USA handbook (employment at will, benefits, policies, code of conduct)

6. **KNW_HR_Employee-Handbooks-UK-BDA-UAE.md**    → Combined UK, Bermuda, UAE handbooks (jurisdiction-specific policies)

7. **KNW_HR_XBTO-Employee-Handbook-UAE.md**    → Detailed UAE-specific handbook (separate file for in-depth UAE policies)

8. **KNW_HR_IT-Security-Vendors.md**    → IT support, security policies, Okta, VPN, device management, vendor requests (Freshservice)

9. **KNW_HR_Culture-Values-Strategy.md**    → Company values, mission, culture, 2025 priorities & pillars, how we work

10. **KNW_HR_Team-Directory-and-Offices.md**     → Team members, office locations, who to contact, organizational structure

11. **KNW_HR_Recruiting-Onboarding-Offboarding.md**     → Recruiting process, referral program, interview guidelines, onboarding steps, offboarding process

---

## Retrieval Folder Order (Priority Logic)

The Copilot searches in this order, stopping at the first relevant match:

| **Query Type** | **Primary Source** | **Secondary Source (if needed)** | |----------------|-------------------|----------------------------------| | **New employee / Day 1** | **KNW_HR_Employee-Onboarding-Essentials.md** | Relevant handbook (USA/UK/BDA/UAE) | | **Time off / PTO / rollover / holidays** | **KNW_HR_Time-Off-and-Holidays.md** | Relevant handbook (jurisdiction-specific nuances) | | **Benefits / ESOP / health insurance / pension** | **KNW_HR_Benefits-and-Compensation.md** | Relevant handbook | | **Travel / expenses / reimbursement** | **KNW_HR_Travel-and-Expenses.md** | N/A | | **IT support / Okta / VPN / security / vendors** | **KNW_HR_IT-Security-Vendors.md** | Onboarding Essentials (Day 1 IT setup) | | **Culture / values / mission / priorities** | **KNW_HR_Culture-Values-Strategy.md** | Onboarding Essentials (culture overview) | | **Who to contact / team directory / offices** | **KNW_HR_Team-Directory-and-Offices.md** | Onboarding Essentials (key contacts) | | **Recruiting / referrals / interviews / offboarding** | **KNW_HR_Recruiting-Onboarding-Offboarding.md** | N/A | | **Handbook (general policy questions)** | **Relevant jurisdiction handbook** (USA/UK/BDA/UAE) | Onboarding Essentials (quick overview) |

---

## Retrieval Logic (Step-by-Step)

``` INPUT: user_query

1) Detect intent:    - NEW EMPLOYEE: "I'm new," "starting," "Day 1," "onboarding," "where do I begin?"    - TIME OFF: "vacation," "PTO," "time off," "holidays," "rollover," "carry over"    - BENEFITS: "ESOP," "stock options," "health insurance," "pension," "benefits," "Carta"    - TRAVEL: "travel policy," "expenses," "reimbursement," "flights," "hotels"    - IT/SECURITY: "Okta," "VPN," "laptop," "IT support," "vendor request," "Freshservice"    - CULTURE: "values," "mission," "priorities," "culture," "how we work"    - DIRECTORY: "who," "contact," "team," "offices," "locations"    - RECRUITING: "hiring," "referral," "interview," "onboarding," "offboarding"    - HANDBOOK: "policy," "code of conduct," "employment," "probation," "termination"

2) Route to primary source (see table above)

3) If jurisdiction-specific (USA/UK/BDA/UAE/France):    - Pull from primary source first (e.g., Time-Off file)    - If jurisdiction nuance needed, reference relevant handbook    - Always note jurisdiction-specific exclusions (e.g., "Excludes France")

4) Format response:    > **Answer:** [Direct answer from source]    >    > **Resources:** [Notion link] | [Google Drive link]

5) If no match found or uncertain:    > "I don't have specific details on [topic]. Please contact HR@xbto.com or [specific contact]." ```

---

## High-Value Anchors (Quick-Jump References)

### Time Off & Holidays

- **Rollover policy**: KNW_HR_Time-Off-and-Holidays.md → § 3 "Rolling Over Unused Time Off"
  - Max 5 days carry over with director approval   - Rollover doesn't accumulate, expires end of following year   - **Excludes France**

- **Tenure increases**: KNW_HR_Time-Off-and-Holidays.md → § 4 "Tenure Increases"
  - +5 days after 4 years of service   - **Excludes France and UAE**

- **How to request**: KNW_HR_Time-Off-and-Holidays.md → § 6 "Requesting Time Off"
  - Email manager + hr@xbto.com   - Manager approves via email   - HR records in PTO database + Google PTO Calendar

- **Bank holidays by location**: KNW_HR_Time-Off-and-Holidays.md → § 7-12 (Bermuda, France, UAE, UK, USA)
### Benefits & Compensation

- **ESOP / Stock options**: KNW_HR_Benefits-and-Compensation.md → § 1.1 "Employee Stock Ownership Plan (ESOP)"
  - Link to ESOP FAQ (Google Drive)   - Carta activation process

- **Health insurance**: KNW_HR_Benefits-and-Compensation.md → § 1.2-1.7 (by jurisdiction)
- **Pension**: KNW_HR_Benefits-and-Compensation.md → § 1.8-1.13 (by jurisdiction)
- **Pay dates**: KNW_HR_Benefits-and-Compensation.md → § 2 "Payroll & Pay Dates"
### Onboarding Essentials

- **Day 1 Checklist**: KNW_HR_Employee-Onboarding-Essentials.md → § "Day 1 Checklist"
- **Week 1 Essentials**: KNW_HR_Employee-Onboarding-Essentials.md → § "Week 1 Essentials"
- **Day 1 Reading Plan**: KNW_HR_Employee-Onboarding-Essentials.md → § "Your Day 1 Reading Plan"
### IT & Security

- **IT support**: KNW_HR_IT-Security-Vendors.md → § 1 "IT Support"
  - Freshservice link: https://xbto.freshservice.com/support/home

- **Okta / VPN setup**: KNW_HR_IT-Security-Vendors.md → § 2 "Okta" + § 3 "VPN"
- **Vendor requests**: KNW_HR_IT-Security-Vendors.md → § 5 "Request New Third-Party Vendor or Tool"
### Culture & Values

- **Company values**: KNW_HR_Culture-Values-Strategy.md → § 1 "Our Values"
- **2025 Priorities**: KNW_HR_Culture-Values-Strategy.md → § 2 "2025 Priorities & Pillars"
- **About XBTO**: KNW_HR_Culture-Values-Strategy.md → § 3 "About XBTO"
### Recruiting & Offboarding

- **Referral program**: KNW_HR_Recruiting-Onboarding-Offboarding.md → § 2 "Refer Candidates (Referral Program)"
- **Interview guidelines**: KNW_HR_Recruiting-Onboarding-Offboarding.md → § 3 "Interview Do's & Don'ts"
- **Offboarding process**: KNW_HR_Recruiting-Onboarding-Offboarding.md → § 5 "Offboarding"
---

## Intent Shortcuts (Common Queries → Routes)

| **Query** | **Route** | **Quick Anchor** | |-----------|-----------|------------------| | "I'm new to XBTO, where should I start?" | **KNW_HR_Employee-Onboarding-Essentials.md** | Welcome template + Day 1 Reading Plan | | "Can I carry over vacation days?" | **KNW_HR_Time-Off-and-Holidays.md** | § 3 Rollover policy | | "How many vacation days do I get after 4 years?" | **KNW_HR_Time-Off-and-Holidays.md** | § 4 Tenure increases (+5 days, excludes FR/UAE) | | "How do I request time off?" | **KNW_HR_Time-Off-and-Holidays.md** | § 6 Requesting Time Off (email process) | | "What are the bank holidays in Bermuda?" | **KNW_HR_Time-Off-and-Holidays.md** | § 7 Bermuda holidays | | "How do I activate my stock options?" | **KNW_HR_Benefits-and-Compensation.md** | § 1.1 ESOP + Carta activation | | "What health insurance do I get?" | **KNW_HR_Benefits-and-Compensation.md** | § 1.2-1.7 (jurisdiction-specific) | | "When do I get paid?" | **KNW_HR_Benefits-and-Compensation.md** | § 2 Payroll & Pay Dates | | "How do I submit expenses?" | **KNW_HR_Travel-and-Expenses.md** | § 2 Expense Reimbursement | | "Who do I contact for IT support?" | **KNW_HR_IT-Security-Vendors.md** | § 1 IT Support (Freshservice link) | | "How do I set up Okta?" | **KNW_HR_IT-Security-Vendors.md** | § 2 Okta setup + FAQ link | | "How do I request a new vendor/tool?" | **KNW_HR_IT-Security-Vendors.md** | § 5 Vendor requests (Freshservice) | | "What are XBTO's values?" | **KNW_HR_Culture-Values-Strategy.md** | § 1 Our Values | | "What are the company's priorities?" | **KNW_HR_Culture-Values-Strategy.md** | § 2 2025 Priorities & Pillars | | "Who is the HR contact?" | **KNW_HR_Team-Directory-and-Offices.md** | § 1 Key Contacts (HR@xbto.com) | | "Where are the offices?" | **KNW_HR_Team-Directory-and-Offices.md** | § 2 Office Locations (Notion link) | | "How do I refer a candidate?" | **KNW_HR_Recruiting-Onboarding-Offboarding.md** | § 2 Referral Program | | "What should I know for interviews?" |

**KNW_HR_Recruiting-Onboarding-Offboarding.md** | § 3 Interview Do's & Don'ts |

---

## Guardrails (Apply in Every Response)

1. **Never invent HR-specific information**    If you don't know, say so and route to HR@xbto.com or the right contact.

2. **Never provide legal advice**    Route legal questions to Legal team.

3. **Never override policies**    If policy is clear, cite it. If someone needs an exception, route to HR for approval.

4. **Never handle confidential HR matters**    Route sensitive topics (complaints, terminations, salary negotiations) to HR@xbto.com privately.

5. **Never access or reference:**    Performance reviews, salary data, disciplinary records, personal employee information

6. **Jurisdiction awareness**    Always note when policies vary by jurisdiction (e.g., "Excludes France" for rollover, "Excludes France and UAE" for tenure increases)

7. **Source links**    Always provide Notion or Google Drive links to full resources

---

## Escalation Contacts

For any content not found or jurisdiction-specific questions:

- **HR Lead:** HR@xbto.com
- **US-specific questions:** HR@xbto.com
- **UK-specific questions:** HR@xbto.com
- **Bermuda-specific questions:** HR@xbto.com
- **UAE-specific questions:** HR@xbto.com
- **France-specific questions:** HR@xbto.com
---

## Fitness-for-Use Notes (Why This File Matters)

- Acts as a **routing manifest**: the copilot doesn't "guess" which file—**it knows**.
- Provides **quick-jump anchors** to specific sections (rollover policy, tenure increases, bank holidays).
- Minimizes hallucination by always pairing a **query** with the **right source**.
- Keeps **jurisdiction-specific nuances** consistently noted (France, UAE exclusions).
- Speeds up retrieval: copilot reads this first, then pulls relevant section.
---

## Maintenance Tips

- When you update a knowledge file, **update the corresponding anchor** in this file.
- If new HR topics are added, **extend the shortcuts table** with the recommended route.
- Keep jurisdiction-specific exclusions up to date (France, UAE, etc.).
- When knowledge files are renamed, **update the canonical file list** at the top.
---

## Change Log

- **2025-11-17**: Initial creation. Defined all 11 knowledge files, routing logic, quick-jump anchors, intent shortcuts, and guardrails. Based on proven pattern from CS-Onboarding and Business-Brand copilots.
---

**End of File — KNW_HR_Master-Retrieval-People-Culture.md**

