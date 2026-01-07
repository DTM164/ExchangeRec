---
File-Type: System Guide
Doc-Type: Migration Checklist
Date: 2025-11-27
Status: Ready to Use
---

# Folder Structure Consolidation: DIY Migration Guide

## Overview

**Goal:** Consolidate from 2 top-level folders → 1 department-organized structure

**From:**
```
/XBTO/
├── Copilots (CustomGPTs-Gems)/
└── Cassidy (Agents-Workflows)/
```

**To:**
```
/XBTO/
└── Assistants & Agents/
    ├── BD_Sales/
    ├── HR_People/
    ├── CS_Operations/
    ├── MK_Marketing/
    ├── RC_Risk-Compliance/
    ├── BU_Business/
    └── IP_Individual-Productivity/
```

**Department folders MUST match Knowledge/ structure exactly**

---

## Migration Checklist Template (Copy for Each Copilot)

### Copilot: [NAME]

**Current locations:**
- [ ] CustomGPT: `Copilots (CustomGPTs-Gems)/[folder]/`
- [ ] Cassidy: `Cassidy (Agents-Workflows)/[folder]/`
- [ ] Gemini: (if exists)

**Department:** `[Dept-Code]_[Dept-Name]/` (must match Knowledge folder)

**New location:** `Assistants & Agents/[Dept]/[Copilot-Name]/`

**Steps:**
1. [ ] Create department folder (if doesn't exist): `mkdir -p "Assistants & Agents/[Dept]"`
2. [ ] Create copilot folder: `mkdir -p "Assistants & Agents/[Dept]/[Copilot-Name]"`
3. [ ] Create platform folders needed: `CustomGPT/`, `Cassidy/`, `Gemini/`
4. [ ] Move CustomGPT files (with git): `git mv "Copilots (CustomGPTs-Gems)/[old]/*" "Assistants & Agents/[Dept]/[Copilot]/CustomGPT/"`
5. [ ] Move Cassidy files (if exists): `git mv "Cassidy (Agents-Workflows)/[old]/*" "Assistants & Agents/[Dept]/[Copilot]/Cassidy/"`
6. [ ] Create copilot-level folders: `Product-Docs/`, `Knowledge/` (if needed)
7. [ ] Move platform-agnostic docs to copilot level
8. [ ] Test: Open instruction files, verify paths still work
9. [ ] Commit: `git commit -m "Migrate [Copilot] to new structure"`

---

## Quick Reference: Department Mapping

| Department | Knowledge Folder | Assistant & Agent Folder | Copilots |
|-----------|-----------------|-------------------------|----------|
| **BD** | `BD_Sales/` | `BD_Sales/` | BD-Trainee |
| **HR** | `HR_People/` | `HR_People/` | People-and-Culture, Bermuda-Employment, UAE-Employment |
| **CS** | `CS_Operations/` | `CS_Operations/` | Client-Servicing, Onboarding |
| **MK** | `MK_Marketing/` | `MK_Marketing/` | Social-Media, PR-Newsjacking, Product-Marketing |
| **RC** | `RC_Risk-Compliance/` | `RC_Risk-Compliance/` | Policies-and-SOPs, Regulatory-BMA |
| **BU** | `BU_Business/` | `BU_Business/` | Business-and-Brand |
| **IP** | (various) | `IP_Individual-Productivity/` | Next-Actions, Deck-Builder, Personal-Writer, etc. |

---

## Detailed Migration Steps (Example: Social-Media)

### Example 1: Social-Media (Exists in BOTH CustomGPT and Cassidy)

**Current state:**
```
/XBTO/Copilots (CustomGPTs-Gems)/Social-Media/
├── Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md
├── COMPLETION-REPORT_...md
├── TEAM-BRIEF_...md
├── Product-Docs/
│   └── ... (6 files)
└── Working-Files/
    └── ... (12 files)

/XBTO/Cassidy (Agents-Workflows)/MK-SM-LinkedIn-Posts/
├── Instructions_MK_Social-Media-LinkedIn_Cassidy_v5.md
└── Working-Files/
    └── ... (3 files)
```

**Step 1: Create department and copilot folders**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"
mkdir -p "Assistants & Agents/MK_Marketing/Social-Media"
cd "Assistants & Agents/MK_Marketing/Social-Media"
mkdir CustomGPT Cassidy Product-Docs
```

**Step 2: Move CustomGPT files**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"

# Move instruction file
git mv "Copilots (CustomGPTs-Gems)/Social-Media/Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md" \
       "Assistants & Agents/MK_Marketing/Social-Media/CustomGPT/"

# Move Working-Files folder
git mv "Copilots (CustomGPTs-Gems)/Social-Media/Working-Files" \
       "Assistants & Agents/MK_Marketing/Social-Media/CustomGPT/"
```

**Step 3: Move Cassidy files**
```bash
# Move instruction file
git mv "Cassidy (Agents-Workflows)/MK-SM-LinkedIn-Posts/Instructions_MK_Social-Media-LinkedIn_Cassidy_v5.md" \
       "Assistants & Agents/MK_Marketing/Social-Media/Cassidy/"

# Move Working-Files folder
git mv "Cassidy (Agents-Workflows)/MK-SM-LinkedIn-Posts/Working-Files" \
       "Assistants & Agents/MK_Marketing/Social-Media/Cassidy/"
```

**Step 4: Move platform-agnostic docs to copilot level**
```bash
# Move Product-Docs to copilot level (shared across platforms)
git mv "Copilots (CustomGPTs-Gems)/Social-Media/Product-Docs" \
       "Assistants & Agents/MK_Marketing/Social-Media/"

# Move completion report and team brief to copilot level
git mv "Copilots (CustomGPTs-Gems)/Social-Media/COMPLETION-REPORT_"*.md \
       "Assistants & Agents/MK_Marketing/Social-Media/"
git mv "Copilots (CustomGPTs-Gems)/Social-Media/TEAM-BRIEF_"*.md \
       "Assistants & Agents/MK_Marketing/Social-Media/"
```

**Step 5: Verify and commit**
```bash
# Check structure
ls -la "Assistants & Agents/MK_Marketing/Social-Media/"

# Should show:
# CustomGPT/
# Cassidy/
# Product-Docs/
# COMPLETION-REPORT_...md
# TEAM-BRIEF_...md

# Commit
git commit -m "Migrate Social-Media copilot to new department structure (MK_Marketing)"
```

**Final structure:**
```
/XBTO/Assistants & Agents/MK_Marketing/Social-Media/
├── CustomGPT/
│   ├── Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md
│   └── Working-Files/ (12 files)
├── Cassidy/
│   ├── Instructions_MK_Social-Media-LinkedIn_Cassidy_v5.md
│   └── Working-Files/ (3 files)
├── Product-Docs/ (6 files)
├── COMPLETION-REPORT_...md
└── TEAM-BRIEF_...md
```

---

### Example 2: HR-People-and-Culture (CustomGPT + Cassidy + Gemini)

**Step 1: Create folders**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"
mkdir -p "Assistants & Agents/HR_People/People-and-Culture"
cd "Assistants & Agents/HR_People/People-and-Culture"
mkdir CustomGPT Cassidy Gemini Product-Docs
```

**Step 2: Move CustomGPT files**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"
git mv "Copilots (CustomGPTs-Gems)/HR-People-and-Culture/Instructions_HR_People-and-Culture-Copilot_Live.md" \
       "Assistants & Agents/HR_People/People-and-Culture/CustomGPT/"
# Rename to v4 (following new versioning)
cd "Assistants & Agents/HR_People/People-and-Culture/CustomGPT"
git mv "Instructions_HR_People-and-Culture-Copilot_Live.md" "Instructions_HR_People-and-Culture_CustomGPT_v4.md"

# Move other folders
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"
git mv "Copilots (CustomGPTs-Gems)/HR-People-and-Culture/Product-Docs" \
       "Assistants & Agents/HR_People/People-and-Culture/"
git mv "Copilots (CustomGPTs-Gems)/HR-People-and-Culture/Working-Files" \
       "Assistants & Agents/HR_People/People-and-Culture/CustomGPT/"
```

**Step 3: Move Cassidy files**
```bash
git mv "Cassidy (Agents-Workflows)/HR-People-Culture/Instructions_HR_People-Culture_Cassidy_Live.md" \
       "Assistants & Agents/HR_People/People-and-Culture/Cassidy/"
# Rename to v3
cd "Assistants & Agents/HR_People/People-and-Culture/Cassidy"
git mv "Instructions_HR_People-Culture_Cassidy_Live.md" "Instructions_HR_People-Culture_Cassidy_v3.md"
```

**Step 4: Move Gemini files (if exists)**
```bash
# Check if Gemini version exists
ls "Copilots (CustomGPTs-Gems)/HR-People-and-Culture/"*Gemini* 2>/dev/null
# If found, move to Gemini/ folder
```

**Step 5: Commit**
```bash
git commit -m "Migrate HR-People-and-Culture copilot to new structure (HR_People dept)"
```

---

### Example 3: BD-Trainee (CustomGPT only, no Cassidy yet)

**Step 1: Create folders (only CustomGPT, don't create empty Cassidy folder)**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO"
mkdir -p "Assistants & Agents/BD_Sales/BD-Trainee/CustomGPT"
```

**Step 2: Move files**
```bash
# If already in new Assistants & Agents folder
# (looks like BD-Trainee is already migrated - skip this copilot!)
```

---

## AI-Assisted Commands

**For AI to help you migrate a specific copilot:**

```
Migrate [Copilot-Name] copilot:
- From: Copilots (CustomGPTs-Gems)/[old-folder]
- To: Assistants & Agents/[Dept]/[Copilot-Name]/CustomGPT/
- Also migrate Cassidy version if exists
- Use git mv to preserve history
- Rename _Live files to _v[N] following new convention
```

**Example prompt:**
> "Migrate CS-Client-Servicing copilot from old structure to Assistants & Agents/CS_Operations/Client-Servicing/. It exists in both CustomGPT and Cassidy. Use git mv and rename _Live files to v[N]."

---

## Migration Order (Recommended)

### Phase 1: Dual-Platform Copilots (Week 1)
**Priority: Copilots that exist in BOTH CustomGPT and Cassidy**

1. ✅ **Social-Media** → `MK_Marketing/Social-Media/`
2. ⏳ **HR-People-and-Culture** → `HR_People/People-and-Culture/`
3. ⏳ **CS-Client-Servicing** → `CS_Operations/Client-Servicing/`
4. ⏳ **CS-Onboarding** → `CS_Operations/Onboarding/`
5. ⏳ **Business-and-Brand** → `BU_Business/Business-and-Brand/`

---

### Phase 2: CustomGPT-Only Copilots (Week 2)
**These only have CustomGPT versions**

6. ⏳ **BD-Trainee** → `BD_Sales/BD-Trainee/` (ALREADY DONE!)
7. ⏳ **HR-Bermuda-Employment** → `HR_People/Bermuda-Employment/`
8. ⏳ **HR-UAE-Employment** → `HR_People/UAE-Employment/`
9. ⏳ **RC-Policies-and-SOPs** → `RC_Risk-Compliance/Policies-and-SOPs/`
10. ⏳ **RC-Regulatory-BMA** → `RC_Risk-Compliance/Regulatory-BMA/`
11. ⏳ **IP-Next-Actions** → `IP_Individual-Productivity/Next-Actions/`
12. ⏳ **IP-CustomGPT-Builder-Coach** → `IP_Individual-Productivity/CustomGPT-Builder-Coach/`
13. ⏳ **IP-Personalization-Coach** → `IP_Individual-Productivity/Personalization-Coach/`
14. ⏳ **PR-Newsjacking** → `MK_Marketing/PR-Newsjacking/`
15. ⏳ **Product-Marketing** → `MK_Marketing/Product-Marketing/`

---

### Phase 3: Cassidy-Only Copilots (Week 3)
**These only have Cassidy versions**

16. ⏳ **IP-Deck-Builder** → `IP_Individual-Productivity/Deck-Builder/`
17. ⏳ **IP-Personal-Writer** → `IP_Individual-Productivity/Personal-Writer/`

---

### Phase 4: Cleanup (Week 4)
1. ⏳ Delete empty `Copilots (CustomGPTs-Gems)/` folder
2. ⏳ Delete empty `Cassidy (Agents-Workflows)/` folder
3. ⏳ Update `Playbook_File-Management.md` with new structure
4. ⏳ Update `.cursorrules` to reference new paths
5. ⏳ Update README files

---

## Verification Checklist (After Each Migration)

For each migrated copilot:

1. [ ] **Folder exists:** `Assistants & Agents/[Dept]/[Copilot]/`
2. [ ] **Platform folders exist:** `CustomGPT/` and/or `Cassidy/` and/or `Gemini/`
3. [ ] **Instructions file present:** `Instructions_[Name]_[Platform]_v[N].md`
4. [ ] **Working-Files moved:** Old versions in `[Platform]/Working-Files/`
5. [ ] **Product-Docs at copilot level:** Shared strategic docs
6. [ ] **No empty platform folders:** Don't create Cassidy/ if no Cassidy version
7. [ ] **Old location empty:** Original folder deleted or empty
8. [ ] **Git commit done:** Changes tracked in version control

---

## Troubleshooting

### Issue: "git mv failed - file exists"
**Solution:** File already exists in destination. Check if it's a duplicate or manually reconcile.

### Issue: "Lost track of which version to use"
**Solution:** Highest version number = active. Move older versions to Working-Files/.

### Issue: "Don't know which department a copilot belongs to"
**Reference:** Check this mapping:
- BD_ = Sales copilots
- HR_ = People copilots
- CS_ = Client Services copilots
- MK_ = Marketing copilots
- RC_ = Risk & Compliance copilots
- BU_ = Business & Brand copilots
- IP_ = Individual Productivity tools

### Issue: "Copilot has both _Live and _v4 files"
**Solution:** 
1. Rename `_Live` to next version number (e.g., `_v5`)
2. Move old versions (v1-v4) to `Working-Files/`
3. Keep only highest version in main folder

---

## Quick Command Reference

**Create department + copilot structure:**
```bash
mkdir -p "Assistants & Agents/[Dept]/[Copilot]/{CustomGPT,Cassidy,Product-Docs}"
```

**Move with git (preserves history):**
```bash
git mv "source/path" "destination/path"
```

**Rename file:**
```bash
git mv "old-name.md" "new-name.md"
```

**Check what's in a folder:**
```bash
ls -la "Assistants & Agents/[Dept]/[Copilot]/"
```

**Commit changes:**
```bash
git commit -m "Migrate [Copilot] to [Dept] department structure"
```

---

**You can do this yourself for straightforward copilots! Ask AI for help with complex ones or if you get stuck.**

---

