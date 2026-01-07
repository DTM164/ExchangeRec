#!/bin/bash
# fix-naming-issues.sh
# Fixes all naming and structure issues from migration

set -e  # Exit on error

BASE_DIR="/Users/mcxbto/Documents/XBTO Copilots/XBTO/Assistants & Agents"

echo "=== XBTO Copilot Structure Fixes ==="
echo ""

# ============================================================================
# FIX 1: Remove redundant "Cassidy" from Cassidy instruction filenames
# ============================================================================
echo "Fix 1: Removing redundant 'Cassidy' from filenames..."

mv "${BASE_DIR}/BD_Sales/BD-Trainee/Cassidy/Instructions_Cassidy_BD-Trainee_Cassidy_v1.md" \
   "${BASE_DIR}/BD_Sales/BD-Trainee/Cassidy/Instructions_Cassidy_BD-Trainee_v1.md"
echo "✅ Fixed: BD-Trainee"

mv "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/Cassidy/Instructions_Cassidy_Business-Brand_Cassidy_v1.md" \
   "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/Cassidy/Instructions_Cassidy_Business-Brand_v1.md"
echo "✅ Fixed: Business-and-Brand"

mv "${BASE_DIR}/HR_People/HR_People-and-Culture-Assistant/Cassidy/Instructions_Cassidy_HR_People-Culture_Cassidy_v1.md" \
   "${BASE_DIR}/HR_People/HR_People-and-Culture-Assistant/Cassidy/Instructions_Cassidy_HR_People-Culture_v1.md"
echo "✅ Fixed: People-and-Culture"

echo ""

# ============================================================================
# FIX 2: Add platform prefix to CustomGPT files missing it
# ============================================================================
echo "Fix 2: Adding platform prefix to CustomGPT files..."

mv "${BASE_DIR}/MK_Marketing/MK_SM_Linkedin-Posts-Assistant/CustomGPT/Instructions_Social-Media-LinkedIn-Post-Copilot_v5.md" \
   "${BASE_DIR}/MK_Marketing/MK_SM_Linkedin-Posts-Assistant/CustomGPT/Instructions_CustomGPT_Social-Media-LinkedIn-Post_v5.md"
echo "✅ Fixed: Social-Media-LinkedIn-Post"

mv "${BASE_DIR}/CS_Client-Services/CS_Onboarding-Assistant/CustomGPT/Instructions_CS_Onboarding-and-Subscription-Copilot_v1.md" \
   "${BASE_DIR}/CS_Client-Services/CS_Onboarding-Assistant/CustomGPT/Instructions_CustomGPT_CS_Onboarding_v1.md"
echo "✅ Fixed: CS_Onboarding"

echo ""

# ============================================================================
# FIX 3: Replace _Live suffixes with version numbers
# ============================================================================
echo "Fix 3: Replacing _Live suffixes with version numbers..."

mv "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Instructions_CustomGPT-Gemini_BU_Business-and-Brand-Copilot_Live.md" \
   "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Instructions_CustomGPT-Gemini_Business-and-Brand_v1.md"
echo "✅ Fixed: Business-and-Brand Gemini"

mv "${BASE_DIR}/CS_Client-Services/CS_Onboarding-Assistant/Cassidy/Instructions_CS_Onboarding-Fund-Subscription_Cassidy_Live.md" \
   "${BASE_DIR}/CS_Client-Services/CS_Onboarding-Assistant/Cassidy/Instructions_Cassidy_CS_Onboarding_v1.md"
echo "✅ Fixed: CS_Onboarding Cassidy"

echo ""

# ============================================================================
# FIX 4: Rename CS_Client-Services to CS_Operations (match Knowledge)
# ============================================================================
echo "Fix 4: Renaming CS_Client-Services to CS_Operations..."

mv "${BASE_DIR}/CS_Client-Services" "${BASE_DIR}/CS_Operations"
echo "✅ Renamed: CS_Client-Services → CS_Operations"

echo ""

# ============================================================================
# FIX 5: Move single-platform instructions into platform subfolders
# ============================================================================
echo "Fix 5: Restructuring single-platform copilots..."

# IP_Deck-Builder
mkdir -p "${BASE_DIR}/IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy"
mv "${BASE_DIR}/IP_Individual-Productivity/IP_Deck-Builder-Assistant/Instructions_Cassidy_IP_Deck-Builder_v1.md" \
   "${BASE_DIR}/IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy/"
mv "${BASE_DIR}/IP_Individual-Productivity/IP_Deck-Builder-Assistant/Working-Files" \
   "${BASE_DIR}/IP_Individual-Productivity/IP_Deck-Builder-Assistant/Cassidy/"
echo "✅ Restructured: IP_Deck-Builder"

# IP_Personal-Writer
mkdir -p "${BASE_DIR}/IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy"
mv "${BASE_DIR}/IP_Individual-Productivity/IP_Personal-Writer-Assistant/Instructions_Cassidy_Personal-Writer_Cassidy_v1.md" \
   "${BASE_DIR}/IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy/Instructions_Cassidy_Personal-Writer_v1.md"
mv "${BASE_DIR}/IP_Individual-Productivity/IP_Personal-Writer-Assistant/Working-Files" \
   "${BASE_DIR}/IP_Individual-Productivity/IP_Personal-Writer-Assistant/Cassidy/"
echo "✅ Restructured: IP_Personal-Writer"

echo ""

# ============================================================================
# FIX 6: Move Knowledge files to copilot level
# ============================================================================
echo "Fix 6: Moving Knowledge files to copilot level..."

# Business-and-Brand
mkdir -p "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/Knowledge"
mv "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/CustomGPT-Gemini/Knowledge_BU_Master-Retrieval-Business-and-Brand-Copilot.md" \
   "${BASE_DIR}/BU_Business/BU_Business-and-Brand-Assistant/Knowledge/"
echo "✅ Moved: Business-and-Brand Knowledge"

# CS Client-Servicing (now CS_Operations)
mkdir -p "${BASE_DIR}/CS_Operations/CS_Client-Servicing-Assistant/Knowledge"
mv "${BASE_DIR}/CS_Operations/CS_Client-Servicing-Assistant/CustomGPT/Knowledge-Manifest.md" \
   "${BASE_DIR}/CS_Operations/CS_Client-Servicing-Assistant/Knowledge/"
mv "${BASE_DIR}/CS_Operations/CS_Client-Servicing-Assistant/CustomGPT/Master-Retrieval.md" \
   "${BASE_DIR}/CS_Operations/CS_Client-Servicing-Assistant/Knowledge/"
echo "✅ Moved: CS_Client-Servicing Knowledge"

# CS Onboarding
mkdir -p "${BASE_DIR}/CS_Operations/CS_Onboarding-Assistant/Knowledge"
mv "${BASE_DIR}/CS_Operations/CS_Onboarding-Assistant/CustomGPT/Knowledge_CS_Master-Retrieval-Onboarding-Subscription-Copilot.md" \
   "${BASE_DIR}/CS_Operations/CS_Onboarding-Assistant/Knowledge/"
echo "✅ Moved: CS_Onboarding Knowledge"

echo ""
echo "=== ALL FIXES COMPLETE ✅ ==="
echo ""
echo "Summary:"
echo "- Fixed 3 redundant 'Cassidy' filenames"
echo "- Added platform prefix to 2 CustomGPT files"
echo "- Replaced 2 _Live suffixes with version numbers"
echo "- Renamed CS_Client-Services to CS_Operations"
echo "- Restructured 2 single-platform copilots"
echo "- Moved 3 sets of knowledge files to copilot level"
echo ""

