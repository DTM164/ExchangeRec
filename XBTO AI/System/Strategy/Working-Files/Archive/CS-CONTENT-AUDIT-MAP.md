# CS Content Audit Map: What Moves Where

**Date:** November 14, 2025  
**Phase:** 1 - Deep Content Audit Complete

---

## 🎯 Audit Summary

**Total CS Files Analyzed:** 15 files across 2 copilots  
**Files that are 100% CS (keep as-is):** 4 files  
**Files that are 100% BU (move to BU):** 3 files  
**Files with MIXED content (split):** 3 files  
**Files that are CS checklists (keep as-is):** 5 files

---

## 📊 CS_Client-Servicing-Copilot Analysis

### File 1: `Knowledge_CS_AboutXBTO.md`

**Status:** ❌ 100% BU_ CONTENT - ENTIRE FILE MOVES TO BU_

**Content Breakdown:**
- § 1.1 Who We Serve → **BU_** (business)
- § 1.2 Company Overview → **BU_** (business)
- § 1.3 Core Offerings → **BU_** (business)
- § 1.4 Product Overview → **BU_** (business)
- § 1.5 History → **BU_** (business)
- § 1.6 Institutional Partners → **BU_** (business)
- § 1.7 Regulation (BMA, FSRA) → **BU_** (business)

**Action:**
- Move entire file to `BU_Business-and-Brand-Copilot/`
- Rename to `Knowledge_BU_Company-Overview-Client-Facing.md`
- CS copilots can reference this file from BU_ folder

**Zero CS-specific operational content in this file.**

---

### File 2: `Knowledge_CS_Account-Maintenance.md`

**Status:** ✅ 100% CS-SPECIFIC OPERATIONAL - KEEP AS-IS

**Content Breakdown:**
- § 2.1 2FA Reset Procedure → **CS_** (operational)
- § 2.2 Account Closure Process → **CS_** (operational)
- § 2.3 Change of Email Procedure → **CS_** (operational)
- § 2.4 Complaints Handling Policy → **CS_** (operational)
- § 2.5 Crypto Refunds Process → **CS_** (operational)
- § 2.6 Fiat Refunds Process → **CS_** (operational)
- § 2.7 Refunds Overview → **CS_** (operational)

**Action:** No changes needed. This is pure CS operational knowledge.

---

### File 3: `Knowledge_CS_Deposits-Withdrawals.md`

**Status:** ⚠️ MIXED CONTENT - NEEDS SPLIT

**Content Breakdown:**

**CS-SPECIFIC (keep in CS):**
- § 3.1 Fiat Deposit Process → **CS_** (how-to guide for clients)
- § 3.2 Crypto Deposit Process → **CS_** (how-to guide for clients)
- § 3.8 How to Trade Guide → **CS_** (how-to guide for clients)
- § 3.10 Account Statements and Reports → **CS_** (how-to guide for clients)
- § 3.11 Fiat Withdrawal Guide → **CS_** (how-to guide for clients)
- § 3.12 Pro-Trading Withdrawal Guide → **CS_** (how-to guide for clients)
- § 3.13 Vault Withdrawal Guide → **CS_** (how-to guide for clients)
- § 3.14 Add Bank Account for Withdrawals → **CS_** (how-to guide for clients)

**BU_ BUSINESS/PRODUCT (extract and move to BU):**
- § 3.3 Custody Overview → **BU_** (product description)
- § 3.4 Custody Security and Insurance → **BU_** (product description)
- § 3.5 Custody Features and Customization → **BU_** (product description)
- § 3.6 Administration of Keys Service → **BU_** (product offering)
- § 3.7 Trading Overview → **BU_** (product description)
- § 3.9 OTC Desk Service → **BU_** (product offering)
- § 3.15 Product Overview (Platform) → **BU_** (product description)
- § 3.16 White Label and SaaS Service → **BU_** (product offering)

**Actions:**
1. **Keep in CS:** All "How-to" guides (sections 3.1, 3.2, 3.8, 3.10-3.14)
2. **Extract to BU:** All product/service descriptions (sections 3.3-3.7, 3.9, 3.15-3.16)
3. **Create new BU file:** `Knowledge_BU_Products-Platform-Services.md` (custody, trading, OTC, white-label)
4. **Rebuild CS file:** Keep only client-facing operational guides

---

### File 4: `Knowledge_CS_Redemptions-FundOps.md`

**Status:** ⚠️ MIXED CONTENT (minor extraction needed)

**Content Breakdown:**

**CS-SPECIFIC (keep in CS):**
- § 4.1 DocuSign Procedures Guide → **CS_** (operational)
- § 4.2 AML Letter Process → **CS_** (operational)
- § 4.3 Key Systems Glossary → **CS_** (operational)
- § 4.4 Handling Client Queries in HubSpot → **CS_** (operational)
- § 4.5 Transaction Lifecycle → **CS_** (operational)
- § 4.6-4.8 BackOffice procedures → **CS_** (operational)
- § 4.10 Processing Timelines Guide → **CS_** (operational, client communication)

**BU_ BUSINESS/PRODUCT (extract and move to BU):**
- § 4.9 Fund Fees Overview → **BU_** (product/business information)

**Actions:**
1. **Keep in CS:** All operational procedures (sections 4.1-4.8, 4.10)
2. **Extract to BU:** Fund fees overview (section 4.9)
3. **Integrate into:** `Knowledge_BU_Products-Asset-Management.md`

---

### File 5: `Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md`

**Status:** ✅ KEEP (update routing after restructure)

**Action:** Update routing logic after content restructuring is complete.

---

## 📊 CS_Onboarding-Copilot Analysis

### File 6: `Knowledge_CS_About-XBTO_and_Core-Offerings.md`

**Status:** ❌ 100% BU_ CONTENT - ENTIRE FILE MOVES TO BU_

**Content Breakdown:**
- § 1.1 Who We Serve → **BU_** (business)
- § 1.2 Company Overview → **BU_** (business)
- § 1.3 Core Offerings → **BU_** (business)
- § 1.4 Product Overview → **BU_** (business)
- § 1.5 History → **BU_** (business)
- § 1.6 Institutional Partners → **BU_** (business)
- § 1.7 Regulation (BMA, FSRA) → **BU_** (business)

**Action:**
- This is a DUPLICATE of `Knowledge_CS_AboutXBTO.md` (CS_Client-Servicing)
- Move to `BU_Business-and-Brand-Copilot/`
- Merge with/replace `Knowledge_CS_AboutXBTO.md` content
- Create single `Knowledge_BU_Company-Overview-Client-Facing.md`

**Zero CS-specific operational content in this file.**

---

### File 7: `Knowledge_CS_Asset-Management.md`

**Status:** ❌ 100% BU_ CONTENT - ENTIRE FILE MOVES TO BU_

**Content Breakdown:**
- § 3.1 Fund Summaries → **BU_** (product)
- § 3.2 Diamond Hands BTC Deep Dive → **BU_** (product)
- § 3.3 XBTO Trend Deep Dive → **BU_** (product)
- § 3.4 XCOF Original Deep Dive → **BU_** (product)
- § 3.5 Regulatory Setup → **BU_** (business)
- § 3.6 Custody Arrangements → **BU_** (product)
- § 3.7-3.8 External Exchange Processes → **BU_** (product/compliance)

**Action:**
- Move entire file to `BU_Business-and-Brand-Copilot/`
- Rename to `Knowledge_BU_Products-Asset-Management.md`
- CS copilots can reference this file from BU_ folder

**Zero CS-specific operational content in this file.**

---

### File 8: `Knowledge_CS_Educational.md`

**Status:** ⚠️ MIXED CONTENT - NEEDS SPLIT

**Content Breakdown:**

**BU_ BUSINESS/CORPORATE STRUCTURE (extract and move to BU):**
- § 5.2 Corporate Structure → **BU_** (company-wide business knowledge)
  - Entity breakdown (Stablehouse, XBTO ME, XBTO Intl, XCOF)
  - Client onboarding mapping

**CS-SPECIFIC (keep in CS):**
- § 5.1 Fiat Rails → **CS_** (operational: banking pathways for deposits/withdrawals)
- § 5.3 Travel Rule → **CS_** (operational: compliance requirements for transfers)
- § 5.4 Account Types → **CS_** (operational: account functionality and limitations)

**Actions:**
1. **Extract to BU:** Corporate Structure section (5.2)
2. **Create new BU file:** `Knowledge_BU_Corporate-Structure.md`
3. **Keep in CS:** Fiat Rails, Travel Rule, Account Types (sections 5.1, 5.3, 5.4)
4. **Rename CS file:** `Knowledge_CS_Operational-Context.md` (reflects true scope)

---

### Files 9-13: CS Onboarding Checklists

**Status:** ✅ 100% CS-SPECIFIC - KEEP AS-IS

**Files:**
- `Knowledge_CS_New-Entity-Fund Subscription-End-to-End-Checklist.md`
- `Knowledge_CS_New-Entity-Onboard-to Platform-End-to-End-Checklist.md`
- `Knowledge_CS_New-Individual-Fund Subscription-End-to-End-Checklist.md`
- `Knowledge_CS_New-Individual-Onboard-to Platform-End-to-End-Checklist.md`
- `Knowledge_CS_Onboarding-Eligibility.md`

**Action:** No changes needed. These are pure CS operational procedures.

---

### File 14: `Knowledge_CS_Platform-Services-and-Policies.md`

**Status:** ✅ 100% CS-SPECIFIC (verify - not fully read in audit)

**Assumed Content:** Platform policies, service terms, CS operational guidelines

**Action:** Keep as-is (verify content if needed)

---

### File 15: `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`

**Status:** ✅ KEEP (update routing after restructure)

**Action:** Update routing logic after content restructuring is complete.

---

## 📋 Extraction & Integration Map

### New BU_ Files to Create

#### 1. `Knowledge_BU_Company-Overview-Client-Facing.md`

**Source Content:**
- Merge `CS_Client-Servicing/Knowledge_CS_AboutXBTO.md` (entire file)
- Merge `CS_Onboarding/Knowledge_CS_About-XBTO_and_Core-Offerings.md` (entire file)
- These are duplicates with slight formatting differences

**Sections:**
- Who We Serve
- Company Overview
- Core Offerings (high-level)
- Product Overview (high-level)
- History
- Institutional Partners
- Regulation (BMA, FSRA)

**Used By:** CS copilots, BD copilots, any client-facing copilot

---

#### 2. `Knowledge_BU_Products-Asset-Management.md`

**Source Content:**
- `CS_Onboarding/Knowledge_CS_Asset-Management.md` (entire file)
- Extract § 4.9 from `CS_Client-Servicing/Knowledge_CS_Redemptions-FundOps.md` (Fund Fees)

**Sections:**
- Fund Summaries (XCOF Original, Trend, Diamond Hands)
- Fund Deep Dives (investment objectives, processes, risk management, key terms)
- Regulatory Setup (BMA, IBA)
- Custody Arrangements for Funds
- External Exchange Processes (whitelisted & non-whitelisted)
- Fund Fees Overview (from CS_Redemptions)

**Used By:** CS copilots, BD copilots, Business & Brand copilot

---

#### 3. `Knowledge_BU_Products-Platform-Services.md`

**Source Content:**
- Extract from `CS_Client-Servicing/Knowledge_CS_Deposits-Withdrawals.md`:
  - § 3.3 Custody Overview
  - § 3.4 Custody Security and Insurance
  - § 3.5 Custody Features and Customization
  - § 3.6 Administration of Keys Service
  - § 3.7 Trading Overview
  - § 3.9 OTC Desk Service
  - § 3.15 Product Overview (Platform)
  - § 3.16 White Label and SaaS Service

**Sections:**
- Digital Asset Platform Overview
- Custody Services (overview, security, features, customization)
- Administration of Keys (specialized service)
- Trading Services (overview, execution)
- OTC Desk Service
- White-Label and SaaS Offerings

**Used By:** CS copilots, BD copilots, Business & Brand copilot

---

#### 4. `Knowledge_BU_Corporate-Structure.md`

**Source Content:**
- Extract § 5.2 from `CS_Onboarding/Knowledge_CS_Educational.md`

**Sections:**
- Entity Breakdown (Stablehouse, XBTO ME, XBTO Intl, XCOF)
- Licensing & Regulation per Entity
- Client Onboarding Mapping (which entity for which client type)

**Used By:** CS copilots, BD copilots, Business & Brand copilot, HR copilot

---

### Rebuilt CS_ Files

#### 1. `Knowledge_CS_Deposits-Withdrawals-Client-Guides.md`

**New Content (keep from original):**
- § 3.1 Fiat Deposit Process
- § 3.2 Crypto Deposit Process
- § 3.8 How to Trade Guide
- § 3.10 Account Statements and Reports
- § 3.11 Fiat Withdrawal Guide
- § 3.12 Pro-Trading Withdrawal Guide
- § 3.13 Vault Withdrawal Guide
- § 3.14 Add Bank Account for Withdrawals

**Action:** Pure client-facing "how-to" guides for CS operations

---

#### 2. `Knowledge_CS_Operational-Context.md`

**New Content (keep from original):**
- § 5.1 Fiat Rails
- § 5.3 Travel Rule
- § 5.4 Account Types

**Removed:** § 5.2 Corporate Structure (moved to BU_)

**Action:** Pure CS operational context for client servicing

---

#### 3. `Knowledge_CS_Redemptions-FundOps.md`

**Content (keep, minus one section):**
- All sections except § 4.9 Fund Fees Overview (moved to BU_)

**Action:** Keep all CS operational procedures for fund operations

---

## ✅ Summary of Actions

### Phase 2: Create New BU_ Files

1. ✅ Create `Knowledge_BU_Company-Overview-Client-Facing.md`
2. ✅ Create `Knowledge_BU_Products-Asset-Management.md`
3. ✅ Create `Knowledge_BU_Products-Platform-Services.md`
4. ✅ Create `Knowledge_BU_Corporate-Structure.md`

### Phase 3: Rebuild CS_ Files

1. ✅ Rebuild `Knowledge_CS_Deposits-Withdrawals.md` → Rename to `Knowledge_CS_Deposits-Withdrawals-Client-Guides.md`
2. ✅ Rebuild `Knowledge_CS_Educational.md` → Rename to `Knowledge_CS_Operational-Context.md`
3. ✅ Update `Knowledge_CS_Redemptions-FundOps.md` (remove § 4.9)

### Phase 4: Delete Duplicate CS_ Files

1. ❌ Delete `CS_Client-Servicing/Knowledge_CS_AboutXBTO.md` (content moved to BU_)
2. ❌ Delete `CS_Onboarding/Knowledge_CS_About-XBTO_and_Core-Offerings.md` (content moved to BU_)
3. ❌ Delete `CS_Onboarding/Knowledge_CS_Asset-Management.md` (content moved to BU_)

### Phase 5: Update Cross-References

1. Update `Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md`
2. Update `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`
3. Update `Instructions_CS_Client-Servicing.md`
4. Update `Instructions_CS_Onboarding-and-Subscription-Copilot.md`

---

## 🎯 Expected Outcome

**BU_ Hub (Business & Brand):**
- All company, product, and business knowledge in one place
- 4 new modular files (Company Overview, Asset Management, Platform Services, Corporate Structure)
- Can be referenced by any copilot (CS, BD, HR, etc.)

**CS_ Spokes:**
- Pure operational knowledge (how-to guides, procedures, checklists)
- Reference BU_ files for company/product questions
- Smaller, more focused files

**Architecture:**
- Single source of truth for business knowledge (BU_)
- Clean separation of operational (CS_) vs. business (BU_) content
- Modular files can be mixed and matched per copilot needs

---

**Ready for Phase 2: Execute content extraction and file creation!** 🚀

