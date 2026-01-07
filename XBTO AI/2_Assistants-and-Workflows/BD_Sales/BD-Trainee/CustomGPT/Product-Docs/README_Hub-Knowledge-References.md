# Hub Knowledge References for BD Trainee Copilot

**Purpose:** Document which Hub knowledge files from other copilots should be referenced (not duplicated) for BD Trainee Copilot.

---

## Philosophy: Single Source of Truth

The BD Trainee Copilot **does NOT duplicate** company-wide or client-services knowledge.  
Instead, it **references** Hub knowledge files maintained by other copilots.

**Benefits:**
- ✅ No duplication (easier maintenance)
- ✅ Single source of truth (updates propagate automatically)
- ✅ Cross-copilot consistency
- ✅ BD-specific knowledge stays focused on BD role

---

## Hub Knowledge Files to Reference

### From Brand Copilot (`Main/00_Hub_Company-Wide/01_Brand/Brand-Copilot/Knowledge/`)

These files provide company overview, products, messaging, and brand guidelines:

1. **`Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md`**
   - **Used in:** Module 2 (XBTO Overview), Module 3 (Asset Management Deep Dive)
   - **Covers:** Company history, business lines, target clients, regulatory licenses, asset management strategies, platform services

2. **`Hub_XBTO-Messaging-Framework.md`**
   - **Used in:** Module 10 (Professional Standards - how to talk about XBTO)
   - **Covers:** Core messages, value propositions, positioning

3. **`Hub_XBTO-Tone-of-Voice-Guide.md`**
   - **Used in:** Module 10 (Professional Standards - communication tone)
   - **Covers:** How to communicate with clients, tone guidelines

4. **`Hub_Visual-Identity.md`**
   - **Used in:** Module 1 (Welcome & Setup - email signatures, presentation branding)
   - **Covers:** Logo usage, colors, fonts, visual standards

5. **`Hub_Where-to-Find-Brand-Assets.md`**
   - **Used in:** Module 1 (Welcome & Setup - where to get logos), Module 8 (Sales Collateral - customizing decks)
   - **Covers:** Links to logos, templates, brand assets

6. **`Hub_Executive-Bios.md`**
   - **Used in:** Module 2 (XBTO Overview - who's who in leadership)
   - **Covers:** Phil, Javi, Karl, Simon, Kristoff, and other executives

---

### From CS Onboarding Copilot (`Main/10_Spoke_BD-and-Client-Services/CS-Onboarding-Copilot/Knowledge/`)

These files provide detailed client onboarding checklists and procedures:

1. **`Hub_Section1_AboutXBTOandCoreOfferings.md`**
   - **Used in:** Module 2 (XBTO Overview), Module 3 (Asset Management)
   - **Covers:** Company overview, core offerings (overlaps with Brand Copilot but may have CS-specific details)

2. **`Hub_Section 2_OnboardingEligibility.md`**
   - **Used in:** Module 7 (Client Onboarding Flows - prohibited jurisdictions, professional investor criteria)
   - **Covers:** Who can onboard, prohibited jurisdictions, eligibility requirements

3. **`Hub_Section3_AssetManagement.md`**
   - **Used in:** Module 3 (Asset Management Deep Dive - fund details, strategies, performance)
   - **Covers:** Fund structures, share classes, performance, fees, PMs

4. **`Hub_Section4_PlatformServicesandPolicies.md`**
   - **Used in:** Module 4 (Technology & Operations - custody, trading, platform)
   - **Covers:** Platform features, custody options, trading services, policies

5. **`New-Individual_Fund Subscription_End-to-End-Checklist.md`**
   - **Used in:** Module 7 (Client Onboarding Flows - individual fund subscription process)
   - **Covers:** Step-by-step onboarding for individuals

6. **`New-Entity_Fund Subscription_End-to-End-Checklist.md`**
   - **Used in:** Module 7 (Client Onboarding Flows - entity fund subscription process)
   - **Covers:** Step-by-step onboarding for entities

7. **`New-Individual_Onboard-to Platform_End-to-End-Checklist.md`**
   - **Used in:** Module 7 (Client Onboarding Flows - individual platform onboarding)
   - **Covers:** Platform account creation for individuals

8. **`New-Entity_Onboard-to Platform_End-to-End-Checklist.md`**
   - **Used in:** Module 7 (Client Onboarding Flows - entity platform onboarding)
   - **Covers:** Platform account creation for entities

---

### From CS Client Servicing Copilot (`Main/10_Spoke_BD-and-Client-Services/CS-Client-Servicing-Copilot/Knowledge/`)

These files provide detailed HubSpot guides and back-office procedures (beyond BD pipeline management):

1. **HubSpot Guides (in `Z_Inputs/`):**
   - `Spoke_Hubspot_CRM_Overview.md.docx`
   - `Spoke_Hubspot_BestPractices_Guide.md.docx`
   - `Spoke_Hubspot_ReportingAndDashboards_Guide.md.docx`
   - `Spoke_Hubspot_TicketManagement_Guide.zip`
   - **Used in:** Module 6 (HubSpot & Pipeline Management - advanced features beyond basic pipeline)
   - **Note:** BD Trainee Copilot covers BD-specific HubSpot workflows (pipeline, deals, contacts). For advanced HubSpot features (ticket management, knowledge base, detailed reporting), refer trainees to CS Client Servicing Copilot.

2. **Client Procedures (in `Z_Inputs/`):**
   - Various back-office procedures (withdrawals, account maintenance, etc.)
   - **Used in:** Module 7 (Client Onboarding Flows - if trainee needs to understand back-office workflows)
   - **Note:** BD's role ends at deal handoff to Client Services. These files are for reference only if trainee has specific client questions.

---

## How to Reference Hub Files in BD Trainee Copilot

### In Curriculum (`00_BD-Onboarding-Curriculum.md`)

**Current approach:** Curriculum mentions Hub files in "Resources to Review" sections but does NOT copy/paste their content.

**Example:**
```
**Resources to Review:**
- `Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md` (full company overview)
- XBTO Overview Deck (in Z_Inputs folder)
- `Hub_Executive-Bios.md` (know the leadership team)
```

**Why:** Trainee knows where to find detailed information, but curriculum provides digestible summaries for onboarding.

---

### In Copilot Instructions

**Current approach:** Instructions tell the copilot to reference other copilots when needed, not to duplicate their knowledge.

**Example from Instructions:**
```
**When trainee asks about topics covered in Hub files:**
1. Check if the answer is in your BD-specific knowledge first
2. If it requires Brand or CS knowledge, say: "That's covered in the [Brand/CS Onboarding/CS Client Servicing] Copilot. Let me summarize for you..." and provide a brief answer based on curriculum references
3. For detailed onboarding checklists, direct trainee to CS Onboarding Copilot: "For the full step-by-step checklist, use the CS Onboarding Copilot. Would you like me to give you the high-level overview here?"
```

**Why:** Copilot provides "just enough" information for BD context, then directs trainee to authoritative source for deep dives.

---

## Implementation: Symbolic Links vs. Direct References

### Option 1: Symbolic Links (Not Recommended for ChatGPT Custom GPTs)
- Create symlinks in BD Trainee Knowledge folder pointing to Hub files
- **Problem:** ChatGPT Custom GPTs don't handle symlinks well (may not resolve or upload)

### Option 2: Copy-Paste Hub Files (Not Recommended)
- Copy Hub files into BD Trainee Knowledge folder
- **Problem:** Duplication, maintenance nightmare, out-of-sync issues

### Option 3: Reference by Name in Instructions (RECOMMENDED)
- BD Trainee Copilot has its own BD-specific knowledge files
- Instructions tell copilot: "For [topic], reference [other copilot]"
- Copilot provides summaries from BD curriculum, then directs trainee to other copilots for details
- **Benefit:** Clean separation, no duplication, clear copilot boundaries

**Current Implementation:** Option 3 (Reference by Name)

---

## Updating Hub Files (Maintenance)

**If a Hub file is updated** (e.g., new fund added to Asset Management):

1. **No action needed in BD Trainee Copilot Knowledge files** (we don't duplicate Hub content)
2. **Review BD Curriculum** (`00_BD-Onboarding-Curriculum.md`):
   - Check if Module 3 (Asset Management) summary needs updating
   - If yes, update the summary in curriculum
   - If no, curriculum is still accurate (it provides high-level overview, not exhaustive details)
3. **Test BD Trainee Copilot:**
   - Ask: "What are XBTO's three flagship funds?"
   - Copilot should reference the curriculum summary
   - If trainee asks for more details, copilot should say: "For full fund details, check the CS Onboarding Copilot or Brand Copilot"

**Key Insight:** BD Trainee Copilot provides **onboarding-level knowledge** (enough to get started), not **reference-level knowledge** (exhaustive details). For exhaustive details, trainee uses Brand or CS copilots.

---

## Summary: BD Trainee Copilot Knowledge Architecture

**BD-Specific Knowledge (Created for this copilot):**
1. `00_BD-Onboarding-Curriculum.md` - 10-module guided journey
2. `BD_Role-and-KPIs.md` - Your job, success metrics
3. `BD_HubSpot-Pipeline-Guide.md` - CRM workflows for BD
4. `BD_Sales-Collateral-Library.md` - Where to find materials, how to customize
5. `BD_Team-and-Collaboration.md` - Who to bring in when
6. `BD_Professional-Standards.md` - Communication, expenses, travel, admin
7. `BD_Quick-Reference-FAQs.md` - Instant answers to common questions

**Hub Knowledge (Referenced from other copilots):**
- **Brand Copilot:** Company overview, products, messaging, brand assets
- **CS Onboarding Copilot:** Onboarding checklists, eligibility, fund details
- **CS Client Servicing Copilot:** Advanced HubSpot, back-office procedures

**Relationship:**
- BD Trainee Copilot = **Onboarding mentor** (guided curriculum, contextual answers, BD-specific workflows)
- Brand Copilot = **Company knowledge base** (official info on company, products, brand)
- CS Onboarding Copilot = **Client onboarding expert** (detailed checklists, processes)
- CS Client Servicing Copilot = **Operational expert** (advanced tools, back-office procedures)

**User Experience:**
- Trainee starts with BD Trainee Copilot for onboarding
- When needing deep dives, switches to Brand or CS copilots
- All copilots work together as an integrated system (not siloed)

---

**This architecture ensures BD Trainee Copilot stays focused, maintainable, and consistent with the rest of the copilot ecosystem.**

