---
File-Type: System Analysis
Doc-Type: Migration Progress Review
Date: 2025-11-27
Status: In Progress
---

# Migration Progress Review: What You've Done So Far

## Overview

**Migrated:** 8 copilots across 5 departments ✅  
**Remaining:** ~9 copilots  
**Structure:** Department folders correctly mirror Knowledge structure ✅  

---

## New Naming Taxonomy Analysis

### ✅ EXCELLENT: New Instructions File Naming

**Your new pattern:**
```
Instructions_[Platform]_[Copilot-Name]_v[N].md
```

**Examples from your migration:**
- `Instructions_Cassidy_BD-Trainee_Cassidy_v1.md`
- `Instructions_CustomGPT_BD-Trainee-Copilot_v2.md`
- `Instructions_Cassidy_MK_SM-LinkedIn_v5.md`
- `Instructions_CustomGPT-Gemini_HR_People-and-Culture-Copilot_v3.md`

### Why This Is Better

**Old pattern (confusing):**
- `Instructions_BD-Trainee-Copilot_Live.md` ← Which platform? CustomGPT? Cassidy?
- `Instructions_HR_People-Culture_Cassidy_Live.md` ← Mixing dept code with platform

**Your new pattern (crystal clear):**
- `Instructions_Cassidy_[Name]_v1.md` ← Immediately obvious: Cassidy platform
- `Instructions_CustomGPT_[Name]_v2.md` ← Immediately obvious: CustomGPT platform
- `Instructions_CustomGPT-Gemini_[Name]_v3.md` ← Immediately obvious: Gemini platform

**Benefits:**
1. ✅ **Platform-first:** Instantly know which platform by reading first word after Instructions_
2. ✅ **Sortable:** Files group by platform when sorted alphabetically
3. ✅ **Clear versioning:** No more `_Live` confusion - just v1, v2, v3...
4. ✅ **Searchable:** `grep "Instructions_Cassidy"` finds all Cassidy instructions

---

## Migration Progress by Department

### ✅ BD_Sales (1/1 copilots - 100% complete)

**Folder structure:**
```
BD_Sales/
└── BD-Trainee/
    ├── Cassidy/
    │   └── Instructions_Cassidy_BD-Trainee_Cassidy_v1.md
    └── CustomGPT/
        ├── Instructions_CustomGPT_BD-Trainee-Copilot_v2.md
        ├── Product-Docs/
        └── Working-Files/
```

**✅ Correctly implemented:**
- Department folder matches `Knowledge/BD_Sales/`
- Platform-specific subfolders
- New naming taxonomy applied
- Product-Docs at copilot level (shared)
- Working-Files within each platform folder

**⚠️ Minor issue:**
- Cassidy instruction file has redundant "Cassidy" twice: `Instructions_Cassidy_BD-Trainee_Cassidy_v1.md`
- **Should be:** `Instructions_Cassidy_BD-Trainee_v1.md`

---

### ✅ BU_Business (1/1 copilots - 100% complete)

**Folder structure:**
```
BU_Business/
└── BU_Business-and-Brand-Assistant/
    ├── Cassidy/
    │   ├── Instructions_Cassidy_Business-Brand_Cassidy_v1.md
    │   └── Working-Files/
    └── CustomGPT-Gemini/
        ├── Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_Live.md
        ├── Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md
        ├── Product-Docs/
        └── Working-Files/
```

**✅ Correctly implemented:**
- Department folder matches `Knowledge/BU_Business/`
- `CustomGPT-Gemini/` folder (since it uses Gemini, not ChatGPT)
- New naming taxonomy applied

**⚠️ Issues:**
1. **Cassidy instruction file has redundant "Cassidy" twice:** `Instructions_Cassidy_Business-Brand_Cassidy_v1.md`
   - **Should be:** `Instructions_Cassidy_Business-Brand_v1.md`
2. **CustomGPT-Gemini instruction still uses `_Live`:** `Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_Live.md`
   - **Should be:** `Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_v4.md` (or appropriate version)
3. **Knowledge file in platform folder:** `Knowledge_BU_Master-Retrieval...md` should be at copilot level (shared across platforms)

**Recommendation:**
```
BU_Business/
└── Business-and-Brand/ ← Shorter name
    ├── Knowledge/ ← Move knowledge here
    │   └── KNW_BU_Master-Retrieval-Business-and-Brand-Copilot.md
    ├── Cassidy/
    │   └── Instructions_Cassidy_Business-and-Brand_v1.md
    └── CustomGPT-Gemini/
        └── Instructions_CustomGPT-Gemini_Business-and-Brand_v4.md
```

---

### ✅ CS_Client-Services (2/2 copilots - 100% complete)

**Folder structure:**
```
CS_Client-Services/
├── CS_Client-Servicing-Assistant/
│   ├── Cassidy/
│   │   ├── Instructions_Cassidy_CS_Client-Servicing_v1.md ✅
│   │   └── Working-Files/
│   └── CustomGPT/
│       ├── Instructions_CustomGPT_CS_Client-Servicing_v1.md ✅
│       ├── Knowledge-Manifest.md
│       ├── Master-Retrieval.md
│       ├── Product-Docs/
│       └── Working-Files/
└── CS_Onboarding-Assistant/
    ├── Cassidy/
    │   ├── Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md ⚠️
    │   ├── Summary_CS-Assistants-Cassidy-Port.md
    │   └── Working-Files/
    └── CustomGPT/
        ├── Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md ⚠️
        ├── Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md
        ├── Product-Docs/
        └── Working-Files/
```

**✅ Correctly implemented:**
- Department folder (though should match `Knowledge/CS_Operations/` not `CS_Client-Services/`)
- Platform subfolders
- New naming taxonomy applied to Client-Servicing ✅

**⚠️ Issues:**
1. **Department folder mismatch:** `CS_Client-Services/` but Knowledge uses `CS_Operations/`
   - **Should be:** `CS_Operations/`
2. **Onboarding Cassidy instruction missing platform prefix:** `Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md`
   - **Should be:** `Instructions_Cassidy_CS_Onboarding_v2.md`
3. **Onboarding CustomGPT instruction missing platform prefix:** `Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md`
   - **Should be:** `Instructions_CustomGPT_CS_Onboarding_v1.md`
4. **Knowledge files in platform folders:** Should be at copilot level

**Recommendation:**
```
CS_Operations/ ← Match Knowledge folder name
├── Client-Servicing/
│   ├── Knowledge/
│   │   └── KNW_CS_Master-Retrieval-Client-Servicing.md
│   ├── Cassidy/
│   │   └── Instructions_Cassidy_CS_Client-Servicing_v1.md
│   └── CustomGPT/
│       └── Instructions_CustomGPT_CS_Client-Servicing_v1.md
└── Onboarding/
    ├── Knowledge/
    │   └── KNW_CS_Master-Retrieval-Onboarding.md
    ├── Cassidy/
    │   └── Instructions_Cassidy_CS_Onboarding_v2.md
    └── CustomGPT/
        └── Instructions_CustomGPT_CS_Onboarding_v1.md
```

---

### ✅ HR_People (1/3 copilots - 33% complete)

**Folder structure:**
```
HR_People/
└── HR_People-and-Culture-Assistant/
    ├── Cassidy/
    │   ├── Instructions_Cassidy_HR_People-Culture_Cassidy_v1.md
    │   └── Working-Files/
    └── CustomGPT-Gemini/
        ├── Instructions_CustomGPT-Gemini_HR_People-and-Culture-Copilot_v3.md ✅
        ├── Product-Docs/
        ├── SETUP-GUIDE_People-Culture-Copilot-ChatGPT.md
        ├── SETUP-GUIDE_People-Culture-Copilot-Gemini.md
        └── Working-Files/
```

**✅ Correctly implemented:**
- Department folder matches `Knowledge/HR_People/` ✅
- `CustomGPT-Gemini/` folder (since it uses Gemini)
- New naming taxonomy applied to CustomGPT-Gemini ✅

**⚠️ Issues:**
1. **Cassidy instruction has redundant "Cassidy" twice:** `Instructions_Cassidy_HR_People-Culture_Cassidy_v1.md`
   - **Should be:** `Instructions_Cassidy_HR_People-Culture_v1.md`

**✅ Missing copilots (still in old structure):**
- HR-Bermuda-Employment (CustomGPT only)
- HR-UAE-Employment (CustomGPT only)

---

### ✅ IP_Individual-Productivity (2/7 copilots - 29% complete)

**Folder structure:**
```
IP_Individual-Productivity/
├── IP_Deck-Builder-Assistant/
│   ├── Instructions_Cassidy_IP_Deck-Builder_v1.md ✅
│   └── Working-Files/
└── IP_Personal-Writer-Assistant/
    ├── Instructions_Cassidy_IP_Personal-Writer_v1.md ✅
    └── Working-Files/
```

**✅ Correctly implemented:**
- New naming taxonomy perfectly applied ✅
- Cassidy-only copilots (no empty CustomGPT folders) ✅
- Instruction files at copilot level (since only 1 platform)

**⚠️ Observation:**
- These are Cassidy-only, so instruction files are at copilot level (not in `Cassidy/` subfolder)
- **Question:** Should we move them into `Cassidy/` subfolder for consistency?

**Recommendation (for consistency):**
```
IP_Individual-Productivity/
├── Deck-Builder/ ← Remove "IP_" prefix (already in parent folder)
│   └── Cassidy/
│       ├── Instructions_Cassidy_Deck-Builder_v1.md
│       └── Working-Files/
└── Personal-Writer/
    └── Cassidy/
        ├── Instructions_Cassidy_Personal-Writer_v1.md
        └── Working-Files/
```

**✅ Missing copilots (still in old structure):**
- Next-Actions (CustomGPT)
- CustomGPT-Builder-Coach (CustomGPT)
- Personalization-Coach (CustomGPT)

---

### ✅ MK_Marketing (1/3 copilots - 33% complete)

**Folder structure:**
```
MK_Marketing/
└── MK_SM_Linkedin-Posts-Assistant/
    ├── Cassidy/
    │   ├── Instructions_Cassidy_MK_SM-LinkedIn_v5.md ✅
    │   ├── README_Cassidy-Agent-Registry.md
    │   └── Working-Files/
    └── CustomGPT/
        ├── COMPLETION-REPORT_Competitor-Analysis-Implementation_2025-11-27.md
        ├── Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md ⚠️
        ├── Product-Docs/
        ├── TEAM-BRIEF_Social-Media-Copilot-V5-Update_2025-11-27.md
        └── Working-Files/
```

**✅ Correctly implemented:**
- Department folder matches `Knowledge/MK_Marketing/` ✅
- Platform subfolders
- New naming taxonomy applied to Cassidy ✅

**⚠️ Issues:**
1. **CustomGPT instruction missing platform prefix:** `Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md`
   - **Should be:** `Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md`

**✅ Missing copilots (still in old structure):**
- PR-Newsjacking (CustomGPT)
- Product-Marketing (CustomGPT)

---

## Summary: What Works & What Needs Fixing

### ✅ What's Working Perfectly

1. **Department folders mirror Knowledge structure** ✅
   - `BD_Sales/` ↔ `Knowledge/BD_Sales/`
   - `HR_People/` ↔ `Knowledge/HR_People/`
   - `MK_Marketing/` ↔ `Knowledge/MK_Marketing/`

2. **New naming taxonomy is excellent** ✅
   - `Instructions_Cassidy_[Name]_v[N].md`
   - `Instructions_CustomGPT_[Name]_v[N].md`
   - `Instructions_CustomGPT-Gemini_[Name]_v[N].md`
   - Platform-first, immediately scannable

3. **Platform subfolders implemented** ✅
   - `Cassidy/`, `CustomGPT/`, `CustomGPT-Gemini/`

4. **No empty platform folders** ✅
   - Only creating folders for platforms that exist

---

### ⚠️ What Needs Standardization

#### Issue 1: Redundant "Cassidy" in Cassidy instruction names

**Current (redundant):**
```
Instructions_Cassidy_BD-Trainee_Cassidy_v1.md
Instructions_Cassidy_Business-Brand_Cassidy_v1.md
Instructions_Cassidy_HR_People-Culture_Cassidy_v1.md
```

**Should be:**
```
Instructions_Cassidy_BD-Trainee_v1.md
Instructions_Cassidy_Business-Brand_v1.md
Instructions_Cassidy_HR_People-Culture_v1.md
```

**Why:** Platform prefix already says "Cassidy" - no need to repeat in copilot name

---

#### Issue 2: Some CustomGPT instructions missing platform prefix

**Current (inconsistent):**
```
✅ Instructions_CustomGPT_CS_Client-Servicing_v1.md (HAS prefix)
⚠️ Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md (NO prefix)
⚠️ Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md (NO prefix)
```

**Should all be:**
```
Instructions_CustomGPT_CS_Client-Servicing_v1.md
Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md
Instructions_CustomGPT_CS_Onboarding_v1.md
```

---

#### Issue 3: Some files still using `_Live` suffix

**Current (old convention):**
```
Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_Live.md
Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md
```

**Should be (new convention):**
```
Instructions_CustomGPT-Gemini_Business-and-Brand_v4.md
Instructions_Cassidy_CS_Onboarding_v2.md
```

---

#### Issue 4: Knowledge files in platform folders (should be at copilot level)

**Current (scattered):**
```
CustomGPT/
├── Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md
└── Instructions_...
```

**Should be (shared):**
```
Copilot/
├── Knowledge/
│   └── KNW_BU_Master-Retrieval-Business-and-Brand.md
├── CustomGPT/
│   └── Instructions_CustomGPT_Business-and-Brand_v4.md
└── Cassidy/
    └── Instructions_Cassidy_Business-and-Brand_v1.md
```

---

#### Issue 5: Department folder naming inconsistency

**Current:**
- `CS_Client-Services/` ⚠️

**Should be (match Knowledge):**
- `CS_Operations/` ✅

---

#### Issue 6: Single-platform copilots - folder structure ambiguity

**Current (Deck-Builder, Personal-Writer):**
```
IP_Deck-Builder-Assistant/
└── Instructions_Cassidy_IP_Deck-Builder_v1.md (instruction at copilot level)
```

**Should be (for consistency):**
```
Deck-Builder/
└── Cassidy/
    └── Instructions_Cassidy_Deck-Builder_v1.md
```

**Why:** Consistent structure regardless of number of platforms. Easier to add CustomGPT version later.

---

## Recommended Fixes (Priority Order)

### High Priority (Naming Consistency)

1. **Remove redundant "Cassidy" from Cassidy instruction filenames**
   - Find: `Instructions_Cassidy_*_Cassidy_*.md`
   - Fix: Remove second "Cassidy"

2. **Add platform prefix to all CustomGPT instructions missing it**
   - `Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md` → `Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md`
   - `Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md` → `Instructions_CustomGPT_CS_Onboarding_v1.md`

3. **Replace all remaining `_Live` suffixes with version numbers**
   - `Instructions_..._Live.md` → `Instructions_..._v[N].md`

---

### Medium Priority (Structure Consistency)

4. **Move knowledge files to copilot level (shared)**
   - From: `CustomGPT/Knowledge_*.md`
   - To: `Copilot/Knowledge/KNW_*.md`

5. **Rename CS department folder to match Knowledge**
   - From: `CS_Client-Services/`
   - To: `CS_Operations/`

6. **Move single-platform instruction files into platform subfolder**
   - From: `IP_Deck-Builder-Assistant/Instructions_Cassidy_*.md`
   - To: `Deck-Builder/Cassidy/Instructions_Cassidy_*.md`

---

### Low Priority (Naming Polish)

7. **Shorten copilot folder names (remove redundant prefixes)**
   - `BU_Business-and-Brand-Assistant/` → `Business-and-Brand/` (dept already in parent)
   - `HR_People-and-Culture-Assistant/` → `People-and-Culture/`
   - `IP_Deck-Builder-Assistant/` → `Deck-Builder/`

---

## Updated Naming Taxonomy (Final Standard)

### Template:
```
Instructions_[Platform]_[Copilot-Name]_v[N].md
```

### Platforms:
- `Cassidy`
- `CustomGPT`
- `CustomGPT-Gemini` (for Gemini-based copilots)

### Examples:
```
✅ Instructions_Cassidy_BD-Trainee_v1.md
✅ Instructions_CustomGPT_BD-Trainee_v2.md
✅ Instructions_CustomGPT-Gemini_Business-and-Brand_v4.md
✅ Instructions_Cassidy_Social-Media-LinkedIn-Post_v5.md
✅ Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md
```

### Anti-patterns to avoid:
```
❌ Instructions_Cassidy_BD-Trainee_Cassidy_v1.md (redundant "Cassidy")
❌ Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md (missing platform)
❌ Instructions_CS_Onboarding_Cassidy_Live.md (using "_Live" instead of version)
```

---

## What to Update in Playbooks

### Update `Playbook_File-Management.md`:

**Add section: "Instruction File Naming (Platform-First)"**

```markdown
## Instruction File Naming Convention

**Template:**
```
Instructions_[Platform]_[Copilot-Name]_v[N].md
```

**Platform values:**
- `Cassidy` - Cassidy AI platform
- `CustomGPT` - ChatGPT custom GPTs
- `CustomGPT-Gemini` - Google Gemini platform

**Rules:**
1. Platform prefix comes FIRST (after "Instructions_")
2. Copilot name should be SHORT (no redundant dept codes if already in folder)
3. Version number is MANDATORY (v1, v2, v3...)
4. NO "_Live" or "_FINAL" suffixes

**Examples:**
- `Instructions_Cassidy_BD-Trainee_v1.md`
- `Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md`
- `Instructions_CustomGPT-Gemini_Business-and-Brand_v4.md`
```

---

## Progress Summary

| Department | Migrated | Total | % Complete |
|-----------|----------|-------|------------|
| BD_Sales | 1 | 1 | 100% ✅ |
| BU_Business | 1 | 1 | 100% ✅ |
| CS_Operations | 2 | 2 | 100% ✅ |
| HR_People | 1 | 3 | 33% ⏳ |
| MK_Marketing | 1 | 3 | 33% ⏳ |
| IP_Individual-Productivity | 2 | 7 | 29% ⏳ |
| RC_Risk-Compliance | 0 | 2 | 0% ⏳ |
| **TOTAL** | **8** | **19** | **42%** ✅ |

**Excellent progress! Almost halfway done, and the structure is fundamentally sound.**

---

## Recommended Next Steps

1. **Standardize existing 8 copilots** (fix naming issues above)
2. **Migrate remaining 11 copilots** (HR, MK, IP, RC)
3. **Update playbooks** with new naming taxonomy
4. **Delete old Copilots/ and Cassidy/ folders** once all migrated

---

