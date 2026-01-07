---
File-Type: System Action Plan
Doc-Type: Manual Fixes Required
Date: 2025-11-27
Status: Ready to Execute
---

# Manual Fixes Required: Naming & Structure Standardization

## Quick Summary

**What:** Fix 6 categories of naming/structure issues in migrated copilots  
**Why:** Ensure ruthless consistency before continuing migration  
**How:** Run provided shell script OR follow manual steps below

---

## Option 1: Run Shell Script (RECOMMENDED)

```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/System/Tools"
chmod +x fix-naming-issues.sh
./fix-naming-issues.sh
```

**This script will:**
1. ✅ Remove redundant "Cassidy" from 3 filenames
2. ✅ Add platform prefix to 2 CustomGPT files
3. ✅ Replace 2 `_Live` suffixes with version numbers
4. ✅ Rename `CS_Client-Services/` to `CS_Operations/`
5. ✅ Restructure 2 single-platform copilots
6. ✅ Move 3 sets of knowledge files to copilot level

---

## Option 2: Manual Steps (if script fails)

### Fix 1: Remove Redundant "Cassidy" (3 files)

**File 1:**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Assistants & Agents"
mv "BD_Sales/BD-Trainee/Cassidy/Instructions_Cassidy_BD-Trainee_Cassidy_v1.md" \
   "BD_Sales/BD-Trainee/Cassidy/Instructions_Cassidy_BD-Trainee_v1.md"
```

**File 2:**
```bash
mv "BU_Business/BU_Business-and-Brand-Assistant/Cassidy/Instructions_Cassidy_Business-Brand_Cassidy_v1.md" \
   "BU_Business/BU_Business-and-Brand-Assistant/Cassidy/Instructions_Cassidy_Business-Brand_v1.md"
```

**File 3:**
```bash
mv "HR_People/HR_People-and-Culture-Assistant/Cassidy/Instructions_Cassidy_HR_People-Culture_Cassidy_v1.md" \
   "HR_People/HR_People-and-Culture-Assistant/Cassidy/Instructions_Cassidy_HR_People-Culture_v1.md"
```

---

### Fix 2: Add Platform Prefix to CustomGPT Files (2 files)

**File 1:**
```bash
mv "MK_Marketing/MK_SM_Linkedin-Posts-Assistant/CustomGPT/Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md" \
   "MK_Marketing/MK_SM_Linkedin-Posts-Assistant/CustomGPT/Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md"
```

**File 2:**
```bash
mv "CS_Client-Services/CS_Onboarding-Assistant/CustomGPT/Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md" \
   "CS_Client-Services/CS_Onboarding-Assistant/CustomGPT/Instructions_CustomGPT_CS_Onboarding_v1.md"
```

---

### Fix 3: Replace `_Live` with Version Numbers (2 files)

**File 1:**
```bash
mv "BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_Live.md" \
   "BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Instructions_CustomGPT-Gemini_Business-and-Brand_v1.md"
```

**File 2:**
```bash
mv "CS_Client-Services/CS_Onboarding-Assistant/Cassidy/Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md" \
   "CS_Client-Services/CS_Onboarding-Assistant/Cassidy/Instructions_Cassidy_CS_Onboarding_v1.md"
```

---

### Fix 4: Rename Department Folder

```bash
mv "CS_Client-Services" "CS_Operations"
```

---

### Fix 5: Restructure Single-Platform Copilots

**IP_Deck-Builder:**
```bash
mkdir -p "IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy"
mv "IP_Individual-Productivity/IP_Deck-Builder-Assistant/Instructions_Cassidy_IP_Deck-Builder_v1.md" \
   "IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy/"
mv "IP_Individual-Productivity/IP_Deck-Builder-Assistant/Working-Files" \
   "IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy/"
```

**IP_Personal-Writer:**
```bash
mkdir -p "IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy"
mv "IP_Individual-Productivity/IP_Personal-Writer-Assistant/Instructions_Cassidy_Personal-Writer_Cassidy_v1.md" \
   "IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy/Instructions_Cassidy_Personal-Writer_v1.md"
mv "IP_Individual-Productivity/IP_Personal-Writer-Assistant/Working-Files" \
   "IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy/"
```

---

### Fix 6: Move Knowledge Files to Copilot Level

**Business-and-Brand:**
```bash
mkdir -p "BU_Business/BU_Business-and-Brand-Assistant/Knowledge"
mv "BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md" \
   "BU_Business/BU_Business-and-Brand-Assistant/Knowledge/"
```

**CS_Client-Servicing:**
```bash
mkdir -p "CS_Operations/CS_Client-Servicing-Assistant/Knowledge"
mv "CS_Operations/CS_Client-Servicing-Assistant/CustomGPT/Knowledge-Manifest.md" \
   "CS_Operations/CS_Client-Servicing-Assistant/Knowledge/"
mv "CS_Operations/CS_Client-Servicing-Assistant/CustomGPT/Master-Retrieval.md" \
   "CS_Operations/CS_Client-Servicing-Assistant/Knowledge/"
```

**CS_Onboarding:**
```bash
mkdir -p "CS_Operations/CS_Onboarding-Assistant/Knowledge"
mv "CS_Operations/CS_Onboarding-Assistant/CustomGPT/Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md" \
   "CS_Operations/CS_Onboarding-Assistant/Knowledge/"
```

---

## After Running Fixes: Verification Checklist

Run these commands to verify all fixes applied correctly:

```bash
# Check for any remaining redundant Cassidy files
find "Assistants & Agents" -name "*_Cassidy_*_Cassidy_*.md"
# Should return: NOTHING

# Check for CustomGPT files missing platform prefix
find "Assistants & Agents/*/*/CustomGPT" -name "Instructions_*.md" | grep -v "Instructions_CustomGPT"
# Should return: NOTHING

# Check for any remaining _Live suffixes
find "Assistants & Agents" -name "*_Live.md"
# Should return: NOTHING

# Verify CS_Operations exists
ls -d "Assistants & Agents/CS_Operations"
# Should show: CS_Operations/

# Verify single-platform copilots have platform subfolders
ls "Assistants & Agents/IP_Individual-Productivity/IP_Deck-Builder-Assistant/"
# Should show: Cassidy/

# Verify Knowledge folders at copilot level
find "Assistants & Agents" -type d -name "Knowledge" | head -5
# Should show multiple Knowledge/ folders
```

---

**Once fixes are complete, AI will update all playbooks and .cursorrules with ruthless enforcement rules.**

---

