# Knowledge Base Audit & Cleanup Plan

**Date:** November 14, 2025  
**Purpose:** Identify all knowledge files across copilots and restructure based on hub-and-spoke principle

---

## 🎯 Core Principle: Single Source of Truth

**Each knowledge file should live in ONE location:**
- **Hub (BU_):** Company-wide business knowledge (company info, products, strategy)
- **Hub (HR_):** People, culture, benefits
- **Spoke (BD_):** BD-specific processes (sales, HubSpot, KPIs, team structure for BD)
- **Spoke (CS_):** CS-specific processes (onboarding, servicing, redemptions, operational procedures)

**If multiple copilots need the same knowledge → They reference the hub file, not duplicate it**

---

## 📊 Current State: All Knowledge Files

### 🏢 Hub: Business & Brand (`BU_Business-and-Brand-Copilot/`)

**Files:**
1. ✅ `Knowledge_BU_Company-Overview.md` (soon to be renamed from MK_About-XBTO-and-Products)
2. ✅ `Knowledge_BU_Strategic-Priorities.md` (2025 priorities & pillars)
3. ✅ `Knowledge_BU_Brand-Assets-Location.md`
4. ✅ `Knowledge_BU_Executive-Bios.md`
5. ✅ `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md`
6. ✅ `Knowledge_BU_Messaging-Framework.md`
7. ✅ `Knowledge_BU_Tone-of-Voice.md`
8. ✅ `Knowledge_BU_Visual-Identity.md`

**Content Scope:**
- ✅ Company overview, history, origin of name
- ✅ Business lines (Asset Management, Capital Markets, Digital Asset Platform)
- ✅ Strategic priorities & operating pillars
- ✅ Brand assets, messaging, tone, visual identity
- ✅ Executive bios

**Status:** ✅ Correctly structured

---

### 👥 Hub: People & Culture (`HR_People-and-Culture-Copilot/`)

**Files:**
1. ✅ `Knowledge_HR_Benefits-and-Compensation.md`
2. ✅ `Knowledge_HR_Time-Off-and-Holidays.md`
3. ✅ `Knowledge_HR_Travel-and-Expenses.md`
4. ✅ `Knowledge_HR_Employee-Handbook-USA.md`
5. ✅ `Knowledge_HR_Employee-Handbooks-UK-BDA-UAE.md`
6. ✅ `Knowledge_HR_IT-Security-Vendors.md`
7. ✅ `Knowledge_HR_Culture-Values-and-How-We-Work.md`
8. ✅ `Knowledge_HR_Team-Directory-and-Offices.md`
9. ✅ `Knowledge_HR_Recruiting-Onboarding-Offboarding.md`

**Content Scope:**
- ✅ Benefits, compensation, time off, holidays
- ✅ Travel & expense policies
- ✅ Employee handbooks by jurisdiction
- ✅ IT, security, vendor management
- ✅ Culture, values, how we work
- ✅ Team directory, office locations
- ✅ Recruiting, onboarding, offboarding

**Status:** ✅ Correctly structured

---

### 🎯 Spoke: BD Trainee (`BD_Trainee-Copilot/`)

**Files:**
1. ✅ `Knowledge_00_BD-Onboarding-Curriculum.md`
2. ✅ `Knowledge_BD_HubSpot-Pipeline-Guide.md`
3. ✅ `Knowledge_BD_Professional-Standards.md`
4. ✅ `Knowledge_BD_Quick-Reference-FAQs.md`
5. ✅ `Knowledge_BD_Role-and-KPIs.md`
6. ✅ `Knowledge_BD_Sales-Collateral-Library.md`
7. ✅ `Knowledge_BD_Team-and-Collaboration.md`

**Content Scope:**
- ✅ BD onboarding curriculum (10 modules mapped to 6 knowledge files)
- ✅ HubSpot pipeline guide (BD-specific CRM usage)
- ✅ Professional standards (email templates, tone, brand compliance)
- ✅ Quick reference FAQs (BD-specific)
- ✅ Role definition & KPIs (North Star: AUM raised)
- ✅ Sales collateral library (where to find decks, tearsheets, DDQs)
- ✅ Team structure & collaboration (BD team structure, cross-functional handoffs)

**Status:** ✅ Correctly structured (BD-specific operational knowledge)

**Cross-References:**
- References Brand Copilot for messaging, tone, and brand assets
- References HR Copilot for team directory

---

### 📞 Spoke: CS Client Servicing (`CS_Client-Servicing-Copilot/`)

**Files:**
1. ❌ `Knowledge_CS_AboutXBTO.md` → **MOVE TO BU_**
2. ✅ `Knowledge_CS_Account-Maintenance.md`
3. ✅ `Knowledge_CS_Deposits-Withdrawals.md`
4. ✅ `Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md`
5. ✅ `Knowledge_CS_Redemptions-FundOps.md`

**Issues:**
- ❌ `Knowledge_CS_AboutXBTO.md` contains:
  - Company overview
  - Who we serve
  - Core offerings (Asset Management, Capital Markets, Digital Asset Platform)
  - History
  - → **This is business knowledge, belongs in `BU_Company-Overview.md`**

**Status:** ⚠️ Needs cleanup

---

### 📥 Spoke: CS Onboarding & Subscription (`CS_Onboarding-Copilot/`)

**Files:**
1. ❌ `Knowledge_CS_About-XBTO_and_Core-Offerings.md` → **MOVE TO BU_**
2. ❌ `Knowledge_CS_Asset-Management.md` → **MOVE TO BU_ (or create Products file)**
3. 🟡 `Knowledge_CS_Educational.md` → **REVIEW (Corporate structure might belong in BU_)**
4. ✅ `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`
5. ✅ `Knowledge_CS_New-Entity-Fund Subscription-End-to-End-Checklist.md`
6. ✅ `Knowledge_CS_New-Entity-Onboard-to Platform-End-to-End-Checklist.md`
7. ✅ `Knowledge_CS_New-Individual-Fund Subscription-End-to-End-Checklist.md`
8. ✅ `Knowledge_CS_New-Individual-Onboard-to Platform-End-to-End-Checklist.md`
9. ✅ `Knowledge_CS_Onboarding-Eligibility.md`
10. ✅ `Knowledge_CS_Platform-Services-and-Policies.md`

**Issues:**

**1. `Knowledge_CS_About-XBTO_and_Core-Offerings.md`** contains:
- Who we serve
- Company overview
- Core offerings (Asset Management, Capital Markets, Digital Asset Platform)
- History
- → **This is business knowledge, belongs in `BU_Company-Overview.md`**

**2. `Knowledge_CS_Asset-Management.md`** contains:
- Fund summaries (XCOF Original, XBTO Trend, Diamond Hands BTC)
- Fund deep dives (investment objectives, key terms, fees)
- → **This is product knowledge, belongs in `BU_` hub (either in Company-Overview or new Products file)**

**3. `Knowledge_CS_Educational.md`** contains:
- Fiat rails (CS-specific operational) ✅
- **Corporate structure** (company-wide, could be in BU_) 🟡
- Travel Rule (CS-specific operational) ✅
- Account types (CS-specific operational) ✅

**Status:** ⚠️ Needs significant cleanup

---

## 🚨 Files to Move or Consolidate

### Priority 1: Move to BU_ Hub

**From CS_Client-Servicing-Copilot:**
1. ❌ `Knowledge_CS_AboutXBTO.md` → DELETE (content already in `BU_Company-Overview.md`)

**From CS_Onboarding-Copilot:**
1. ❌ `Knowledge_CS_About-XBTO_and_Core-Offerings.md` → DELETE (content already in `BU_Company-Overview.md`)
2. ❌ `Knowledge_CS_Asset-Management.md` → MOVE to `Knowledge_BU_Products.md` (NEW FILE)

### Priority 2: Extract to BU_ Hub

**From `Knowledge_CS_Educational.md`:**
- Extract "Corporate Structure" section → Add to `BU_Company-Overview.md` or create `Knowledge_BU_Corporate-Structure.md`
- Keep fiat rails, Travel Rule, and account types in CS (operational knowledge)

---

## ✅ Proposed Clean Structure

### 🏢 BU_ Hub: Business & Brand

**Existing Files (keep as-is):**
1. `Knowledge_BU_Company-Overview.md` - Company overview, history, origin of name, business lines, who we serve, regulation
2. `Knowledge_BU_Strategic-Priorities.md` - 2025 priorities & pillars
3. `Knowledge_BU_Brand-Assets-Location.md` - Brand asset locations
4. `Knowledge_BU_Executive-Bios.md` - Leadership bios
5. `Knowledge_BU_Messaging-Framework.md` - Brand messaging
6. `Knowledge_BU_Tone-of-Voice.md` - Brand tone
7. `Knowledge_BU_Visual-Identity.md` - Brand visual guidelines
8. `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md` - Retrieval logic

**New Files to Create:**
9. 🆕 `Knowledge_BU_Products.md` - Product knowledge (funds, custody, trading, tokenization)
   - Content source: `Knowledge_CS_Asset-Management.md` (move this entire file here)
   - Expand with full product details from `BU_Company-Overview.md` if needed

10. 🆕 `Knowledge_BU_Corporate-Structure.md` (OPTIONAL)
   - Content source: Extract from `Knowledge_CS_Educational.md`
   - Entities: Stablehouse Ltd, XBTO Middle East Ltd, XBTO International Ltd, XCOF
   - Client onboarding mapping

**Reasoning:**
- BU_ hub should contain ALL company-wide business knowledge
- Products (funds, custody, trading) are business knowledge, not CS-specific
- Corporate structure is company-wide, not CS-specific

---

### 📞 CS_ Spokes: Client Servicing & Onboarding

**CS_Client-Servicing-Copilot (keep):**
1. ✅ `Knowledge_CS_Account-Maintenance.md`
2. ✅ `Knowledge_CS_Deposits-Withdrawals.md`
3. ✅ `Knowledge_CS_Redemptions-FundOps.md`
4. ✅ `Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md`
5. ❌ DELETE: `Knowledge_CS_AboutXBTO.md` (duplicate of BU_ content)

**CS_Onboarding-Copilot (keep):**
1. ✅ `Knowledge_CS_Onboarding-Eligibility.md` (CS-specific: who can be onboarded)
2. ✅ `Knowledge_CS_Platform-Services-and-Policies.md` (CS-specific: platform policies)
3. ✅ `Knowledge_CS_Educational.md` (CS-specific: fiat rails, Travel Rule, account types)
   - **Action:** Remove "Corporate Structure" section, add reference to `BU_Corporate-Structure.md`
4. ✅ `Knowledge_CS_New-Entity-Fund Subscription-End-to-End-Checklist.md`
5. ✅ `Knowledge_CS_New-Entity-Onboard-to Platform-End-to-End-Checklist.md`
6. ✅ `Knowledge_CS_New-Individual-Fund Subscription-End-to-End-Checklist.md`
7. ✅ `Knowledge_CS_New-Individual-Onboard-to Platform-End-to-End-Checklist.md`
8. ✅ `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`
9. ❌ DELETE: `Knowledge_CS_About-XBTO_and_Core-Offerings.md` (duplicate of BU_ content)
10. ❌ MOVE: `Knowledge_CS_Asset-Management.md` → `Knowledge_BU_Products.md`

**Reasoning:**
- CS spokes should ONLY contain CS-specific operational knowledge
- Business/product knowledge belongs in BU_ hub
- CS copilots should REFERENCE BU_ files when clients ask about company/products

---

### 🎯 BD_ Spoke: Business Development

**Status:** ✅ No changes needed

**Files are correctly BD-specific:**
- BD onboarding, role/KPIs, HubSpot guide, sales collateral, team structure
- Already references Brand Copilot for messaging/assets
- No business-wide knowledge duplicated here

---

## 🔄 Cross-Reference Strategy

### When CS Copilots Need Company/Product Info:

**Instead of duplicating content, CS copilots should:**

**For company overview questions:**
- "For company overview, history, and business lines, see the Business & Brand Copilot or `Knowledge_BU_Company-Overview.md`"

**For product/fund questions:**
- "For detailed fund information, investment strategies, and product features, see the Business & Brand Copilot or `Knowledge_BU_Products.md`"

**For strategic questions:**
- "For XBTO's strategic priorities and operating pillars, see `Knowledge_BU_Strategic-Priorities.md`"

---

## 📋 Action Plan

### Phase 1: Create New BU_ Files

1. 🆕 Create `Knowledge_BU_Products.md`
   - Move entire content from `Knowledge_CS_Asset-Management.md`
   - Expand with full product details if needed
   - Structure: Asset Management (funds), Digital Asset Platform (custody, trading), Capital Markets (market making, tokenization)

2. 🆕 (OPTIONAL) Create `Knowledge_BU_Corporate-Structure.md`
   - Extract "Corporate Structure" section from `Knowledge_CS_Educational.md`
   - Add entity details, licensing, client onboarding mapping

### Phase 2: Delete Duplicate Files

1. ❌ Delete `Main/01_Spoke_BD-and-Client-Services/CS_Client-Servicing-Copilot/Knowledge_CS_AboutXBTO.md`
2. ❌ Delete `Main/01_Spoke_BD-and-Client-Services/CS_Onboarding-Copilot/02_AI-Knowledge-Base_and_Instructions/Knowledge_CS_About-XBTO_and_Core-Offerings.md`
3. ❌ Delete `Main/01_Spoke_BD-and-Client-Services/CS_Onboarding-Copilot/02_AI-Knowledge-Base_and_Instructions/Knowledge_CS_Asset-Management.md`

### Phase 3: Update CS Files to Reference BU_

1. Update `Knowledge_CS_Educational.md`:
   - Remove "Corporate Structure" section
   - Add reference: "For corporate structure and entity details, see `Knowledge_BU_Corporate-Structure.md`"

2. Update `Instructions_CS_Client-Servicing.md`:
   - Add cross-reference to BU_ hub for company/product questions

3. Update `Instructions_CS_Onboarding-and-Subscription-Copilot.md`:
   - Add cross-reference to BU_ hub for company/product questions

### Phase 4: Update Master Retrieval Files

1. Update `Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md`:
   - Remove routing to deleted `Knowledge_CS_AboutXBTO.md`
   - Add routing to `Knowledge_BU_Company-Overview.md` and `Knowledge_BU_Products.md`

2. Update `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`:
   - Remove routing to deleted files
   - Add routing to BU_ hub files

---

## 🎯 Expected Outcome

### Clean Hub-and-Spoke Architecture:

**BU_ Hub (Business & Brand):**
- Company overview, history, business lines
- Strategic priorities
- Products (funds, custody, trading, tokenization)
- Corporate structure
- Brand assets, messaging, tone, visual identity

**HR_ Hub (People & Culture):**
- Benefits, time off, travel
- Employee handbooks
- IT, security, vendors
- Culture, values, how we work
- Team directory, recruiting

**BD_ Spoke:**
- BD-specific operational knowledge (onboarding, KPIs, HubSpot, sales collateral)
- References BU_ for company/product info
- References HR_ for team directory

**CS_ Spokes:**
- CS-specific operational knowledge (onboarding, servicing, eligibility, checklists)
- References BU_ for company/product info
- References HR_ for team directory

---

## ✅ Benefits of Clean Structure

1. **Single source of truth:** Company/product info lives in ONE place (BU_ hub)
2. **No duplication:** Easier to maintain and update
3. **Clear ownership:** Each copilot owns its domain
4. **Scalable:** Easy to add new spokes without duplicating hub content
5. **Efficient:** Smaller spoke files, faster retrieval
6. **Modular:** Hub files can be referenced by any spoke

---

**Ready to execute cleanup once you confirm the approach!** 🚀

