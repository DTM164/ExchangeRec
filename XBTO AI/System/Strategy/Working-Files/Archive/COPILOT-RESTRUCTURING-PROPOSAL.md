# Copilot Restructuring Proposal

**Date:** November 14, 2025  
**Purpose:** Rename and restructure copilots to accurately reflect their scope and enforce hub-and-spoke modularity

---

## 🎯 The Core Principle

**Each copilot = Mutually exclusive, single source of truth**

No duplication. Clean references. Modular knowledge files that can be reused across copilots.

---

## 📊 Current State vs. Proposed State

### 1. Brand Copilot → **Business & Brand Copilot**

**WHY:** Current "Brand" copilot is too narrow. It actually covers:
- Company overview & history (business context)
- Strategic priorities (business strategy)
- Brand assets (brand identity)
- Messaging & tone (brand execution)

**Current Folder:** `Main/00_Hub_Company-Wide/MK_Brand-Copilot/`  
**Proposed Folder:** `Main/00_Hub_Company-Wide/BUS_Business-and-Brand-Copilot/`

**Current Files:**
- `Knowledge_MK_About-XBTO-and-Products.md`
- `Knowledge_MK_Brand-Assets-Location.md`
- `Knowledge_MK_Executive-Bios.md`
- `Knowledge_MK_Master-Retrieval-Brand-Copilot.md`
- `Knowledge_MK_Messaging-Framework.md`
- `Knowledge_MK_Tone-of-Voice.md`
- `Knowledge_MK_Visual-Identity.md.md`
- `Instructions_MK_Brand-Copilot.md`

**Proposed New Files:**
- `Knowledge_BUS_Company-Overview.md` (rename from About-XBTO-and-Products, add "Origin of Name")
- `Knowledge_BUS_Strategic-Priorities.md` (NEW - extract from HR)
- `Knowledge_BUS_Brand-Assets-Location.md` (keep as-is)
- `Knowledge_BUS_Executive-Bios.md` (keep as-is)
- `Knowledge_BUS_Messaging-Framework.md` (keep as-is)
- `Knowledge_BUS_Tone-of-Voice.md` (keep as-is)
- `Knowledge_BUS_Visual-Identity.md` (keep as-is)
- `Instructions_BUS_Business-and-Brand-Copilot.md` (rename)

---

### 2. HR: People & Benefits Copilot → **People & Culture Copilot**

**WHY:** Current name is too narrow. It actually covers:
- Benefits & compensation (people ops)
- Time off & holidays (people ops)
- Travel & expenses (people ops)
- Employee handbooks (people ops)
- IT, security, vendors (people ops)
- **Culture, values, how we work** (culture)
- Team directory (people)
- Recruiting, onboarding, offboarding (people)

**Current Folder:** `Main/00_Hub_Company-Wide/HR_People-and-Benefits-Copilot/`  
**Proposed Folder:** `Main/00_Hub_Company-Wide/HR_People-and-Culture-Copilot/`

**Current Files:**
- `Knowledge_HR_Benefits-and-Compensation.md` ✅ Keep
- `Knowledge_HR_Time-Off-and-Holidays.md` ✅ Keep
- `Knowledge_HR_Travel-and-Expenses.md` ✅ Keep
- `Knowledge_HR_Employee-Handbook-USA.md` ✅ Keep
- `Knowledge_HR_Employee-Handbooks-UK-BDA-UAE.md` ✅ Keep
- `Knowledge_HR_IT-Security-Vendors.md` ✅ Keep
- `Knowledge_HR_Culture-Values-Strategy.md` ✅ Keep (but rename to `Knowledge_HR_Culture-Values-and-How-We-Work.md`)
- `Knowledge_HR_Team-Directory-and-Offices.md` ✅ Keep
- `Knowledge_HR_Recruiting-Onboarding-Offboarding.md` ✅ Keep
- `Instructions_HR_People-and-Benefits-Copilot.md` (rename to `Instructions_HR_People-and-Culture-Copilot.md`)

**What Moves OUT of HR:**
- ❌ 2025 Priorities & Operating Pillars → Move to Business & Brand

---

## 🔀 Content Migration Plan

### From HR to Business & Brand

**Extract and Create:** `Knowledge_BUS_Strategic-Priorities.md`

**Content to Extract from current HR file:**
```
## 2025 Priorities

### Priority 1: Become the Leading Active Crypto Asset Manager
Drive industry leadership through institutionalization, expertise, and consistent risk-adjusted performance.

### Priority 2: Build a Thriving and Profitable Capital Markets Business
First EMM, then DMM capturing large tokens.

### Priority 3: Unlock New Markets via Regulatory Expansion
**Now:** Solidify BMA and lock-in FSRA.  
**Next:** Find easiest path to market for our AM arm: UK, Europe, Switzerland, and path back to US.

### Priority 4: Drive Innovation and Build Tomorrow's Products
- Performance: Alpha
- New funds for our fund management business (Private Credit fund, US feeder)
- Build A-Z tokenization offering
- Continue building Treasury and Market Making services
- Structured Products offering

## Operating Pillars

### Pillar 1: Client Experience & Satisfaction
1. **Service:** Client-first communication, responsiveness and service
2. **Experience:** Seamless onboarding, trading, settlement, reporting
3. **Brand:** Consistent brand experience, optimal UI and distinctive identity

### Pillar 2: Top Execution
1. **Best Alpha:** Deliver systematic risk-adjusted returns across funds
2. **Best Products & Technology:** From good foundations to great delivery
3. **Focused on Performance:** Execute for results - quality and speed

### Pillar 3: Culture of Excellence
1. **Win Together as One Team:** Strong collaboration, communication, and personal accountability
2. **Empowered to Deliver:** Own your work, aligned on clear goals
3. **Top Talent:** Add critical roles/functions to support teams. Right talent in the right place

> **💡 Embed proportionate risk management and compliance in every aspect of our operations**
```

**Add to Business & Brand:** `Knowledge_MK_About-XBTO-and-Products.md`

**Content to Add:**
```
### About XBTO: The Origin of Our Name

XBTO is a tribute to Bitcoin's revolutionary beginnings and our deep connection to its pioneering spirit. 

Originally branded as "XBT Opps," our name comes from Bitcoin's ISO ticker symbol, XBT, while "Opps" stands for opportunities. 

This name captures our commitment to driving innovation in digital assets - just as Bitcoin did at its inception.
```

---

## 📂 Folder Renaming Actions

### Option A: Rename Folders (Recommended for Clean Architecture)

1. Rename: `MK_Brand-Copilot/` → `BUS_Business-and-Brand-Copilot/`
2. Rename: `HR_People-and-Benefits-Copilot/` → `HR_People-and-Culture-Copilot/`

### Option B: Keep Folder Names, Update File Prefixes Only

1. Keep: `MK_Brand-Copilot/` but update all file prefixes `MK_` → `BUS_`
2. Keep: `HR_People-and-Benefits-Copilot/` but update instructions title

**Recommendation:** Option A for clarity, but Option B if folder renaming is disruptive to existing workflows.

---

## 🚀 Implementation Steps

### Phase 1: Business & Brand Copilot

1. ✅ Add "Origin of Our Name" to `Knowledge_MK_About-XBTO-and-Products.md`
2. ✅ Create `Knowledge_BUS_Strategic-Priorities.md` with 2025 Priorities & Pillars
3. 🔄 Decide: Rename folder or just update file prefixes
4. 🔄 Update `Instructions` file to reflect broader scope (Business + Brand)

### Phase 2: People & Culture Copilot

1. ✅ Remove Section 6 (About XBTO) from Culture file - DONE
2. ✅ Remove 2025 Priorities & Pillars from Culture file - DONE
3. ✅ Update Culture file title to "Culture, Values & How We Work" - DONE
4. 🔄 Rename file: `Knowledge_HR_Culture-Values-Strategy.md` → `Knowledge_HR_Culture-Values-and-How-We-Work.md`
5. 🔄 Decide: Rename folder or just update instructions
6. 🔄 Update `Instructions` file to reflect broader scope (People + Culture)

### Phase 3: Cross-References

1. Update all HR files to reference Business & Brand Copilot for company/strategy info
2. Update all Business & Brand files to reference HR Copilot for people/culture info
3. Update BD Trainee Copilot to reference both correctly

---

## ❓ Open Questions

1. **Folder renaming:** Option A (full rename) or Option B (keep folders, update files)?
2. **File prefixes:** Should Business & Brand use `BUS_` or `BB_` or keep `MK_`?
3. **Should "Our Values" live in both copilots?**
   - HR: Employee culture perspective
   - Business & Brand: External recruiting/brand perspective
   - Or just one location?

---

**Next Steps:** Await user confirmation on approach, then execute systematically.

