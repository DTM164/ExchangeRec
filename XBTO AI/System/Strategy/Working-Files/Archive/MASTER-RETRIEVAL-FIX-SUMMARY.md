# Master-Retrieval Files Fix

**Issue Identified:** November 16, 2025  
**Status:** Fix script ready to execute

---

## 🔴 Problem Identified

**Your observation was correct:**
> "Retrieval files need to go into the copilots. They are specific to and built for copilots, not knowledge."

### What Went Wrong

During Phase 1 migration, one Master-Retrieval file ended up in the wrong location:

```
❌ WRONG: Knowledge/CS_Operations/Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md
✅ RIGHT: Copilots/CS-Client-Servicing/Master-Retrieval.md
```

### Why This Matters

**Master-Retrieval files are:**
- ✅ Copilot-specific **configuration** files
- ✅ Define **HOW** a copilot retrieves knowledge
- ✅ Optimize retrieval for specific use cases
- ✅ Belong in `/Copilots/<CopilotName>/`

**Master-Retrieval files are NOT:**
- ❌ Knowledge content
- ❌ Shared across copilots
- ❌ Departmental assets
- ❌ Belong in `/Knowledge/`

---

## 🔍 Current State Analysis

### Files in CORRECT Location (Copilots)

| Copilot | File Name | Status |
|---------|-----------|--------|
| Business-and-Brand | `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md` | ✅ Correct location, will standardize name |
| CS-Onboarding | `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md` | ✅ Correct location, will standardize name |
| PR-Newsjacking | `SPOKE_MK-Master-Retrieval_PR-Newsjacking.md` | ✅ Correct location, will standardize name |
| RC-Regulatory-BMA | `Knowledge_RC_Master-Retrieval-BMA-Regulations.md` | ✅ Correct location, will standardize name |
| HR-UAE-Employment | `Knowledge_HR_Master-Retrieval-UAE-Employment.md` | ✅ Correct location, will standardize name |
| RC-Policies-and-SOPs | `Knowledge_RC_Master-Retrieval-Risk-Compliance.md` | ✅ Correct location, will standardize name |
| HR-Bermuda-Employment | `Knowledge_HR_Master-Retrieval-Bermuda-Employment.md` | ✅ Correct location, will standardize name |

### Files in WRONG Location (Knowledge)

| Current Location | Should Be | Status |
|------------------|-----------|--------|
| `Knowledge/CS_Operations/Knowledge_CS_Master-Retrieval-CS-Client-Servicing-Copilot.md` | `Copilots/CS-Client-Servicing/Master-Retrieval.md` | ❌ Needs to move |

---

## ✅ What The Fix Does

### 1. Move Misplaced Files
- Moves CS Master-Retrieval from `Knowledge/CS_Operations/` → `Copilots/CS-Client-Servicing/`

### 2. Standardize Naming
**Before (inconsistent):**
- `Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md`
- `SPOKE_MK-Master-Retrieval_PR-Newsjacking.md`
- `Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md`

**After (consistent):**
- `Master-Retrieval.md` (in each copilot's folder)

**Why standardize?**
- ✅ Simpler naming
- ✅ Consistent across all copilots
- ✅ Folder path already indicates copilot name
- ✅ Easier to reference in documentation

### 3. Organize Root-Level Files

**Files to move:**
- `Base-Copilot-Template.md` → `System/Templates/`
- `Cursor System Prompt.md` → `Docs/`

---

## 🎯 Final Structure (After Fix)

### Knowledge Folder (ONLY Knowledge Content)
```
Knowledge/
├── BU_Business/
│   ├── Knowledge_BU_About-XBTO-and-Products.md        ✅ Knowledge
│   ├── Knowledge_BU_Corporate-Structure.md            ✅ Knowledge
│   └── Knowledge_BU_Strategic-Priorities.md           ✅ Knowledge
│
├── CS_Operations/
│   ├── Knowledge_CS_Account-Maintenance.md            ✅ Knowledge
│   ├── Knowledge_CS_Deposits-Withdrawals-Client-Guides.md  ✅ Knowledge
│   ├── Knowledge_CS_Operational-Context.md            ✅ Knowledge
│   └── Knowledge_CS_Redemptions-FundOps.md            ✅ Knowledge
│   # NO Master-Retrieval files here! ✅
```

### Copilots Folder (Config + Master-Retrieval)
```
Copilots/
├── CS-Client-Servicing/
│   ├── Instructions_CS_Client-Servicing.md            ✅ Config
│   ├── Master-Retrieval.md                            ✅ Config (moved here!)
│   └── Knowledge-Manifest.md                          ✅ Config
│
├── Business-and-Brand/
│   ├── Instructions_BU_Business-and-Brand-Copilot.md  ✅ Config
│   ├── Master-Retrieval.md                            ✅ Config (renamed!)
│   └── Knowledge-Manifest.md                          ✅ Config
│
└── (all other copilots follow same pattern)
```

---

## 🚀 How to Execute the Fix

### Quick Execution:
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots"
chmod +x FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh
./FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh
```

### Safe Execution (Dry Run First):
```bash
# Edit script: Set DRY_RUN=true
nano FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh

# Run dry run to preview
./FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh

# Review output, then set DRY_RUN=false and run for real
```

---

## 📋 Post-Fix Validation Checklist

After running the fix script:

- [ ] **No Master-Retrieval files in `/Knowledge/` folders**
  ```bash
  find Knowledge/ -name "*Master-Retrieval*"
  # Should return nothing
  ```

- [ ] **All Master-Retrieval files named consistently**
  ```bash
  find Copilots/ -name "Master-Retrieval.md"
  # Should show all copilots with retrieval files
  ```

- [ ] **CS Master-Retrieval in correct location**
  ```bash
  ls Copilots/CS-Client-Servicing/Master-Retrieval.md
  # Should exist
  ```

- [ ] **Root files organized**
  ```bash
  ls System/Templates/Base-Copilot-Template.md
  ls Docs/Cursor\ System\ Prompt.md
  # Both should exist
  ```

---

## 🔧 Updated Phase 2 Script

**Note:** The Phase 2 migration script has been updated to correctly handle Master-Retrieval files going forward:

1. ✅ Master-Retrieval files now stay in `/Copilots/`
2. ✅ Only true knowledge content goes to `/Knowledge/`
3. ✅ Copilot-specific configs (Instructions, Master-Retrieval, Manifests) stay in `/Copilots/`

---

## 💡 Design Principle Clarified

### The Distinction:

**Knowledge Files** → `/Knowledge/<Department>/`
- **What:** Content, information, policies, procedures
- **Examples:** Team structure, HubSpot guide, professional standards
- **Shared:** Can be used by multiple copilots
- **Owner:** Department (BU, MK, HR, CS, BD, RC, PT)

**Config Files** → `/Copilots/<CopilotName>/`
- **What:** How to configure/optimize THIS copilot
- **Examples:** Instructions, Master-Retrieval, Knowledge-Manifest, Schemas
- **Shared:** NO - specific to one copilot
- **Owner:** Copilot itself

**Clear Rule:**
> "If it's about the copilot (how it works, how it retrieves, what it knows), it goes in `/Copilots/`.  
> If it's knowledge the copilot uses (content, information), it goes in `/Knowledge/`."

---

## ✅ Summary

**What was wrong:**
- 1 Master-Retrieval file in `/Knowledge/` (should be in `/Copilots/`)
- Inconsistent Master-Retrieval naming
- Root-level template files not organized

**What the fix does:**
- Moves CS Master-Retrieval to correct location
- Standardizes all Master-Retrieval files to `Master-Retrieval.md`
- Organizes root-level files into `System/Templates/` and `Docs/`

**Result:**
- ✅ Clean separation: Knowledge content vs. Copilot config
- ✅ Consistent naming across all copilots
- ✅ Scalable architecture maintained

---

**Ready to run the fix?** Execute `FIX-MASTER-RETRIEVAL-AND-ROOT-FILES.sh` 🚀

---

**End of Fix Summary**


