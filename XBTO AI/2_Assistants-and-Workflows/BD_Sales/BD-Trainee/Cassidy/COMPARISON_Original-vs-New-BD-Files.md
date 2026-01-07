MC TEST ADD

**Current (workspace):**

``` **File-Type**: Knowledge Source **Source-Type**: Primary Knowledge (BD Role) **Last-Updated**: 2025-11-14 **Owner**: Karl Naim (CCO) ```

**New (Downloads):** ```yaml --- File-Type: Knowledge Source Source-Type: Primary Knowledge (BD Role) Last-Updated: 2025-11-12 Owner: Karl Naim (CCO) --- ```

**Impact:** YAML frontmatter is cleaner and more standard for Notion formatting.

---

### 2. **Colons Changed from `: ` to `-`**

**Current:** Uses `: ` throughout (e.g., "Multi: Strategy" instead of "Multi-Strategy") **New:** Uses proper `-` dashes (e.g., "Multi-Strategy", "cloud-based")

**Impact:** Fixes formatting artifact from previous upload. More readable.

---

### 3. **Team Member Name Consistency**

**Key Changes:**

- "Nicolas Genechesi (Nico G.)" → Consistent use throughout (was inconsistent: "Nicolola" in some places)
- "Javier Rodriguez-Alarcon (Javi)" → Explicitly noted as Group CIO
- "Christophe Monnet" → Was "Kristoff" in some files (corrected to Christophe)
- Compliance team restructured:
  - **New structure:** Local MLROs (Anwar for UAE/FSRA, Rami for BMA) + Simon (Head, escalations)   - **Old structure:** Just mentioned "Simon's team"

---

### 4. **Expert Escalation Hierarchy Updated**

**Role-and-KPIs.md:**

- **Current (line 118-122):**
  ```   - **Karl (CCO):** Deal blockers, commercial terms, strategic direction   - **Gabriel:** Technical discussions with all prospects   - **PMs (Nico G./Doug):** Fund-specific deep dives   - **Olivier:** Custom products   ```

- **New:** Same structure, but clarified that Gabriel "wrote whitepapers" (added context for credibility)
**Team-and-Collaboration.md:**

- **Current:** Mixed mentions of "Javi" for big prospects
- **New:** Clear hierarchy:
  1. **Karl** for C-level, deal blockers, commercial negotiations   2. **Gabriel** for ALL technical discussions (emphasized as primary technical expert)   3. **Nico G./Doug** for fund PM deep-dives (via Karl)

---

### 5. **Sales Collateral References**

**Current:** References "Javi / Gabriel / PM name" when connecting prospects to experts **New:** More specific: "Gabriel / PM name: Nico G. for Original/Trend, Doug for Diamond Hands"

**Impact:** Clearer guidance on who to bring in when.

---

### 6. **Compliance Contact Updates**

**Critical Change in Team-and-Collaboration.md:**

**Current (lines 241-263):** ```

### Working with Compliance (Simon Knight's Team)

### Simon's Role

- **Simon Knight, Head of Risk & Compliance & UK MLRO**
- **Responsibilities:** KYC/KYB approval, risk classification, AML
```

**New (lines 252-295):** ```

### Working with Compliance (Local MLROs)

### Your Compliance Contacts

**Local MLROs (Your Primary Contacts):**

- **Anwar Shareef, Compliance Officer & UAE MLRO** (Abu Dhabi) – For UAE/FSRA clients
- **Rami Delassan, Compliance Officer & BMA MLRO** (Paris) – For BMA clients
**Escalation:**

- **Simon Knight, Head of Risk & Compliance** – For complex compliance or jurisdictional escalations
```

**Impact:** Major organizational change. Local MLROs are now primary contacts (not Simon).

---

### 7. **Legal Contact Name Correction**

**Current:** Inconsistent use of "Kristoff" in some places **New:** Consistently "Christophe Monnet" (Chief Legal Officer)

---

### 8. **Quick-Reference-FAQs.md Updates**

**Current (line 136-150):** Mix of old references to "Javi" for technical discussions **New (line 136-156):** Clarified structure: ``` Q: When do I bring in Karl (CCO)? A: Deal blockers, commercial terms negotiation, strategic direction on complex deals, C-level engagement.

Q: When do I bring in Gabriel? A: Family offices, HNWIs, mid-sized prospects ($1-10M AUM), hands-on support. ```

**Also added:** ``` Q: When do I involve Compliance (Simon)? A: Automatically involved in all onboarding (via Chloe). Proactively involve for: uncertain jurisdictions, complex entity structures, regulatory license questions. ```

**Changed to:** ``` Q: When do I involve Compliance (Anwar/Rami)? A: [Same, but references local MLROs] ```

---

### 9. **Onboarding-Curriculum.md Updates**

**Key Contacts section (lines 86-98):**

- Added "Nicolas Genechesi (Nico G.), CIO, Portfolio Management" with full context
- Changed compliance contacts from generic to specific (Anwar + Rami)
- Fixed Christophe Monnet name (was Kristoff in old version)
**Module references:**

- Changed "Z_Inputs folder" to "BD drive" (cleaner reference)
- Updated file references to remove spaces (e.g., `Knowledge_BD_Role-and-KPIs.md` instead of `Knowledge_BD_Role: and: KPIs.md`)
---

### 10. **NEW FILE: README_Hub-Knowledge-References.md**

**This file does NOT exist in your workspace yet.**

**What it is:** Documentation of which Hub knowledge files from other copilots (Brand, CS Onboarding, CS Client Servicing) should be referenced by the BD Trainee Copilot.

**Why it matters:**

- Explains the "Single Source of Truth" philosophy (don't duplicate company-wide knowledge)
- Maps which Hub files are used in which BD training modules
- Documents the relationship between BD Trainee Copilot and other copilots
**Should you add it?**

- ✅ **YES** - It's valuable reference documentation for maintaining the BD Trainee Copilot
- ⚠️ **BUT** - Place it in `/XBTO/Copilots/BD-Trainee/Product-Docs/` (NOT in Knowledge folder)
---

## Recommended Action Plan

### Step 1: Update All 7 Existing Files

Replace current workspace files with new versions: 1. `KNW_BD_Role-and-KPIs.md` 2. `KNW_BD_Sales-Collateral-Library.md` 3. `KNW_BD_HubSpot-Pipeline-Guide.md` 4. `KNW_BD_Quick-Reference-FAQs.md` 5. `KNW_BD_Team-and-Collaboration.md` 6. `KNW_BD_Professional-Standards.md` 7. `KNW_BD-Onboarding-Curriculum.md`

### Step 2: Add New File

Create `README_Hub-Knowledge-References.md` in the appropriate location:

- **NOT** in `/XBTO/Knowledge/BD_Sales/` (it's not a knowledge file for the copilot)
- **YES** in `/XBTO/Copilots/BD-Trainee/Product-Docs/` (it's reference documentation)
---

## Critical Changes to Validate

### 1. **Compliance Team Structure**

Confirm that Anwar and Rami are the correct primary contacts (not Simon) for day-to-day KYC/AML.

### 2. **Christophe Monnet Name**

Confirm legal contact is "Christophe Monnet" (not "Kristoff").

### 3. **Nicolas Genechesi Role**

Confirm "Nicolas Genechesi (Nico G.)" is CIO, Portfolio Management (PM for Original + Trend).

### 4. **Gabriel's Primary Role**

Confirm Gabriel is the primary technical expert for ALL prospects (not just family offices).

---

## Files Ready for Update?

**Status:** ✅ All 7 files are ready to update **Risk:** 🟢 Low (mainly formatting + team name corrections) **Validation needed:** Confirm compliance team structure and legal contact name

**Proceed with update?**

