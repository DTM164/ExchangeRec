- [ ] **System Dependencies block present:** First 3 lines include "Inherits from System-Standards.md"
- [ ] **No placeholder text:** Search for "TODO", "TBD", "{{", "[Your", "PLACEHOLDER"
- [ ] **Last-Updated date is today:** YAML frontmatter shows current date
- [ ] **File naming correct:** `Instructions_[Platform]_[Copilot-Name]_v[N].md` (version number required, NO `_Live` or `_FINAL`)
- [ ] **All knowledge files referenced exist:** Cross-check every `KNW_*` mention against knowledge base
---

### B. Knowledge Base Validation

- [ ] **System Standards file included:** `System_XBTO-Copilot-Standards.md` is file #1 in upload list
- [ ] **Business knowledge file included:** `KNW_BU_About-XBTO-and-Products.md` (or equivalent) uploaded
- [ ] **File count ≤25:** Total uploaded files within ChatGPT/Gemini limits
- [ ] **Tier 1 (Essential) files all present:** Business, messaging, tone, archetypes, master retrieval
- [ ] **No Tier 3 (Optional) files:** Remove meta-knowledge, cross-copilot routing files
- [ ] **All files have metadata:** YAML frontmatter in every `.md` file
- [ ] **No duplicate content:** Same information not repeated across multiple files
---

### C. File Structure Validation

- [ ] **ONE Instructions file in main folder:** Only highest version `Instructions_*_v[N].md` present (e.g., `Instructions_Cassidy_BD-Trainee_v3.md`)
- [ ] **Old versions archived:** Lower versions (`_v1`, `_v2`, etc.) in `Working-Files/` folder
- [ ] **NO `_Live` or `_FINAL` suffixes:** Version numbers only (`_v1`, `_v2`, `_v3`)
- [ ] **Product-Docs/ structure correct:** Contains only PRD, Brief, Playbook files
- [ ] **Working-Files/ structure correct:** Contains only Analysis, Validation, old versions
- [ ] **No orphaned files at root:** All copilot files inside copilot folder
- [ ] **Folders exist:** Both `Product-Docs/` and `Working-Files/` present
---

### D. Dependency Cross-Check

- [ ] **System Standards:** If Instructions reference "System-Standards.md" → File uploaded
- [ ] **Master Retrieval:** If Instructions reference "Master-Retrieval" → File uploaded
- [ ] **Business knowledge:** If copilot writes about products/services → Business file uploaded
- [ ] **No circular references:** File A → File B → File A loops identified and removed
- [ ] **All Master Retrieval files exist:** Every file listed in Master Retrieval is in knowledge base
---

### E. Real-World Testing (5 inputs minimum)

Test with actual use cases. All 5 must pass before deployment.

- [ ] **Test 1 - Product/service post:** Requires business knowledge (e.g., "Announce Diamond Hands BTC reached $50M")
- [ ] **Test 2 - Company announcement:** Requires messaging + positioning (e.g., "Announce ADGM license")
- [ ] **Test 3 - Educational content:** Requires tone + archetypes (e.g., "Explain trend-following")
- [ ] **Test 4 - Standard archetype:** Requires archetype structure (e.g., "Market Pulse post")
- [ ] **Test 5 - Edge case:** Non-standard request to test flexibility
**Pass criteria:**

- ✅ All 5 produce substantive, on-brand output
- ✅ No hallucinations or made-up XBTO facts
- ✅ Appropriate CTAs, hashtags, compliance flags
- ✅ Follows tone guidelines (sentence case, institutional voice)
---

### F. Validation Script Execution

Run automated validation scripts before manual review:

```bash

# Script 1: File structure validation

cd /path/to/XBTO\ Copilots/System/Tools/ ./validate-copilot-deployment.sh "/path/to/XBTO/Copilots/[Copilot-Name]"

# Script 2: Dependency validation

./check-knowledge-dependencies.sh \   "/path/to/Instructions_*_v*.md" \   "/path/to/XBTO/Knowledge/" ```

**Both scripts must exit with code 0 (pass) before proceeding.**

---

## Deployment Blockers (Stop Immediately)

If ANY of these conditions are true, deployment is BLOCKED:

❌ **Instructions file >8,000 characters** ❌ **System Standards file not in knowledge base** ❌ **Business knowledge file missing** (copilot can't write about products) ❌ **Multiple Instructions files in main folder** (violates "one active file" rule) ❌ **Old versions not archived** (`_v1`, `_v2` in main folder) ❌ **Any test input produces hallucinated XBTO facts** ❌ **Validation scripts fail** (exit code ≠ 0)

---

## Post-Deployment Validation

After uploading to ChatGPT/Gemini, run 3 final checks:

### 1. Knowledge File Upload Confirmation

- [ ] All 9-10 files uploaded successfully
- [ ] File sizes reasonable (no truncation)
- [ ] Files appear in "Knowledge" section of GPT config
### 2. Smoke Test (3 quick inputs)

- [ ] Simple request works (e.g., "Create a Market Pulse post")
- [ ] Complex request works (e.g., "Announce new product with compliance review")
- [ ] Edge case works (e.g., "I don't have details, can you draft a placeholder?")
### 3. Share Settings

- [ ] Visibility set correctly (Only me / Team / Anyone with link)
- [ ] Conversation starters added (4 examples)
- [ ] Model selection correct (GPT-4o recommended)
---

## Common Failure Modes & Fixes

### Failure: "Instructions file is 12,000 chars (limit: 8,000)"

**Fix:** Move detailed content to knowledge files:

- Examples → `KNW_*_Examples.md`
- Strategic context → `KNW_*_Content-System.md`
- Knowledge file list → Master Retrieval file
---

### Failure: "System Standards referenced but file not uploaded"

**Fix:** Add `System_XBTO-Copilot-Standards.md` as first file in knowledge base upload list.

---

### Failure: "Test 1 produces generic output with no XBTO specifics"

**Fix:** Missing business knowledge file. Add `KNW_BU_About-XBTO-and-Products.md` to knowledge base.

---

### Failure: "Validation script not found"

**Fix:** Scripts located in `/System/Tools/`. If missing, create them using templates in this playbook.

---

### Failure: "GPT asks unnecessary clarifying questions"

**Fix:** System Standards file may not be uploaded. Check knowledge base includes `System_XBTO-Copilot-Standards.md`.

---

### Failure: "GPT uses Title Case instead of sentence case"

**Fix:** System Standards file not being followed. Verify it's uploaded and Instructions reference it.

---

## Validation Script Templates

### Script 1: `validate-copilot-deployment.sh`

Location: `/System/Tools/validate-copilot-deployment.sh`

```bash #!/bin/bash

# Validates copilot deployment readiness

COPILOT_DIR=$1 ERRORS=0

echo "=== XBTO Copilot Deployment Validator ===" echo "Validating: $COPILOT_DIR" echo ""

# Check 1: ONE Instructions file with highest version number (NO _Live suffix)

INSTRUCTIONS_FILES=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v*.md" 2>/dev/null | grep -v "Working-Files")

if [ -z "$INSTRUCTIONS_FILES" ]; then     echo "❌ ERROR: No Instructions file with version number found (format: Instructions_[Platform]_[Name]_v[N].md)"     ERRORS=$((ERRORS+1)) else     LIVE_COUNT=$(echo "$INSTRUCTIONS_FILES" | wc -l)

    if [ "$LIVE_COUNT" -ne 1 ]; then         echo "❌ ERROR: Must have exactly 1 Instructions file with highest version number (found: $LIVE_COUNT)"         echo "   Files found: $INSTRUCTIONS_FILES"         ERRORS=$((ERRORS+1))     else         # Check for _Live or _FINAL suffixes (should not exist)         if echo "$INSTRUCTIONS_FILES" | grep -q "_Live\|_FINAL"; then             echo "❌ ERROR: Instructions file uses _Live or _FINAL suffix (use version numbers: _v1, _v2, _v3)"             ERRORS=$((ERRORS+1))         else             echo "✅ One Instructions file with version number found: $(basename $INSTRUCTIONS_FILES)"         fi     fi fi

# Check 2: Instructions file under 8000 chars

LIVE_FILE=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v*.md" 2>/dev/null | grep -v "Working-Files" | head -1) if [ -n "$LIVE_FILE" ]; then     CHAR_COUNT=$(wc -c < "$LIVE_FILE" | tr -d ' ')     if [ $CHAR_COUNT -gt 8000 ]; then         echo "❌ ERROR: Instructions file is $CHAR_COUNT chars (limit: 8000)"         ERRORS=$((ERRORS+1))     else         echo "✅ Instructions file size: $CHAR_COUNT / 8000 chars"     fi fi

# Check 3: System Dependencies block present

if [ -n "$LIVE_FILE" ]; then     if grep -q "System Dependencies" "$LIVE_FILE"; then         echo "✅ System Dependencies block present"     else         echo "❌ ERROR: Missing 'System Dependencies' block in Instructions"         ERRORS=$((ERRORS+1))     fi fi

# Check 4: Old versions in Working-Files/

OLD_VERSIONS=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v[0-9]*.md" 2>/dev/null | wc -l) if [ $OLD_VERSIONS -gt 0 ]; then     echo "❌ ERROR: Found $OLD_VERSIONS old Instructions versions in main folder (should be in Working-Files/)"     ERRORS=$((ERRORS+1)) else     echo "✅ No old Instructions versions in main folder" fi

# Check 5: Product-Docs/ and Working-Files/ exist

if [ -d "$COPILOT_DIR/Product-Docs" ]; then     echo "✅ Product-Docs/ folder exists" else     echo "⚠️  WARNING: Product-Docs/ folder missing (recommended)" fi

if [ -d "$COPILOT_DIR/Working-Files" ]; then     echo "✅ Working-Files/ folder exists" else     echo "⚠️  WARNING: Working-Files/ folder missing (recommended)" fi

# Final result

echo "" if [ $ERRORS -eq 0 ]; then     echo "✅ ✅ ✅ DEPLOYMENT VALIDATION PASSED ✅ ✅ ✅"     exit 0 else     echo "❌ ❌ ❌ DEPLOYMENT BLOCKED: $ERRORS ERRORS FOUND ❌ ❌ ❌"     exit 1 fi ```

---

### Script 2: `check-knowledge-dependencies.sh`

Location: `/System/Tools/check-knowledge-dependencies.sh`

```bash #!/bin/bash

# Cross-checks Instructions references against actual knowledge files

INSTRUCTIONS_FILE=$1 KNOWLEDGE_DIR=$2 SYSTEM_DIR="/Users/mcxbto/Documents/XBTO Copilots/System/1_Governance"

echo "=== Knowledge Dependency Validator ===" echo "Instructions: $INSTRUCTIONS_FILE" echo "Knowledge dir: $KNOWLEDGE_DIR" echo ""

MISSING=0

# Extract all KNW_* references from Instructions

REFERENCED_FILES=$(grep -o 'KNW_[A-Za-z0-9_-]*\.md' "$INSTRUCTIONS_FILE" 2>/dev/null | sort -u)

if [ -n "$REFERENCED_FILES" ]; then     echo "Referenced knowledge files:"     for FILE in $REFERENCED_FILES; do         if find "$KNOWLEDGE_DIR" -name "$FILE" 2>/dev/null | grep -q .; then             echo "  ✅ $FILE found"         else             echo "  ❌ $FILE MISSING"             MISSING=$((MISSING+1))         fi     done else     echo "  (No KNW_* files referenced)" fi

echo ""

# Check for System Standards

if grep -q "System-Standards\|System_XBTO-Copilot-Standards" "$INSTRUCTIONS_FILE" 2>/dev/null; then     if [ -f "$SYSTEM_DIR/System_XBTO-Copilot-Standards.md" ]; then         echo "✅ System Standards file exists"     else         echo "❌ System Standards referenced but FILE MISSING at: $SYSTEM_DIR/System_XBTO-Copilot-Standards.md"         MISSING=$((MISSING+1))     fi else     echo "⚠️  WARNING: Instructions don't reference System Standards (should inherit)" fi

echo "" if [ $MISSING -eq 0 ]; then     echo "✅ All dependencies satisfied"     exit 0 else     echo "❌ $MISSING missing dependencies"     exit 1 fi ```

---

## Usage Examples

### Example 1: Validate Social Media Copilot

```bash cd /Users/mcxbto/Documents/XBTO\ Copilots/System/Tools/

# Run file structure validation

./validate-copilot-deployment.sh \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/Social-Media"

# Run dependency validation

./check-knowledge-dependencies.sh \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/Social-Media/Instructions_Social-Media-LinkedIn-Post-Copilot_Live.md" \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/" ```

**Expected output:** ``` ✅ ✅ ✅ DEPLOYMENT VALIDATION PASSED ✅ ✅ ✅ ✅ All dependencies satisfied ```

---

### Example 2: Fix Validation Errors

**Scenario:** Script reports "Instructions file is 9,200 chars (limit: 8,000)"

**Steps:** 1. Open Instructions file 2. Identify detailed content (examples, extensive lists) 3. Move to knowledge file (e.g., `KNW_*_Examples.md`) 4. Update Instructions to reference knowledge file 5. Re-run validation script 6. Confirm: `✅ Instructions file size: 7,800 / 8,000 chars`

---

## Related Playbooks

- **`Playbook_Instructions.md`** — How to write instruction files
- **`Playbook_Knowledge.md`** — How to structure knowledge files
- **`Playbook_File-Management.md`** — How to organize files
- **`System_XBTO-Copilot-Standards.md`** — Runtime behavior rules (uploaded TO copilots)
---

**End of Playbook**

**File-Type**: Playbook

**Last-Updated**: 2025-11-20

**Owner**: MC

**Purpose:**

Defines mandatory pre-deployment validation for all XBTO copilots to ensure quality, completeness, and rule compliance.

**Applies to:** All copilots before declaring "ready to deploy" or uploading to ChatGPT/Gemini.

---

## Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC (Product-Grade)

**Every validation process must follow:**

- **SIMPLE** - Clear checklist, no ambiguity
- **PREDICTABLE** - Same validation every time, mandatory checks
- **SYSTEMATIC** - Automated checks, self-validating process
**This playbook enforces the golden rule through:**

- Mandatory pre-deployment checklist (blocks deployment if fails)
- Systematic validation categories (Structure, Instructions, Knowledge, Testing)
- Predictable outcomes (pass/fail criteria)
- Automated checks where possible (character counts, file structure)
---

## Pre-Deployment Checklist (MANDATORY)

Run this checklist for EVERY copilot before declaring "ready." If any checkbox fails, deployment is BLOCKED.

---

### A. Instructions File Validation

- [ ] **Character count ≤8,000:** Run `wc -c Instructions_*_v*.md` (check highest version number)
- [ ] **System Dependencies block present:** First 3 lines include "Inherits from System-Standards.md"
- [ ] **No placeholder text:** Search for "TODO", "TBD", "{{", "[Your", "PLACEHOLDER"
- [ ] **Last-Updated date is today:** YAML frontmatter shows current date
- [ ] **File naming correct:** `Instructions_[Platform]_[Copilot-Name]_v[N].md` (version number required, NO `_Live` or `_FINAL`)
- [ ] **All knowledge files referenced exist:** Cross-check every `KNW_*` mention against knowledge base
---

### B. Knowledge Base Validation

- [ ] **System Standards file included:** `System_XBTO-Copilot-Standards.md` is file #1 in upload list
- [ ] **Business knowledge file included:** `KNW_BU_About-XBTO-and-Products.md` (or equivalent) uploaded
- [ ] **File count ≤25:** Total uploaded files within ChatGPT/Gemini limits
- [ ] **Tier 1 (Essential) files all present:** Business, messaging, tone, archetypes, master retrieval
- [ ] **No Tier 3 (Optional) files:** Remove meta-knowledge, cross-copilot routing files
- [ ] **All files have metadata:** YAML frontmatter in every `.md` file
- [ ] **No duplicate content:** Same information not repeated across multiple files
---

### C. File Structure Validation

- [ ] **ONE Instructions file in main folder:** Only highest version `Instructions_*_v[N].md` present (e.g., `Instructions_Cassidy_BD-Trainee_v3.md`)
- [ ] **Old versions archived:** Lower versions (`_v1`, `_v2`, etc.) in `Working-Files/` folder
- [ ] **NO `_Live` or `_FINAL` suffixes:** Version numbers only (`_v1`, `_v2`, `_v3`)
- [ ] **Product-Docs/ structure correct:** Contains only PRD, Brief, Playbook files
- [ ] **Working-Files/ structure correct:** Contains only Analysis, Validation, old versions
- [ ] **No orphaned files at root:** All copilot files inside copilot folder
- [ ] **Folders exist:** Both `Product-Docs/` and `Working-Files/` present
---

### D. Dependency Cross-Check

- [ ] **System Standards:** If Instructions reference "System-Standards.md" → File uploaded
- [ ] **Master Retrieval:** If Instructions reference "Master-Retrieval" → File uploaded
- [ ] **Business knowledge:** If copilot writes about products/services → Business file uploaded
- [ ] **No circular references:** File A → File B → File A loops identified and removed
- [ ] **All Master Retrieval files exist:** Every file listed in Master Retrieval is in knowledge base
---

### E. Real-World Testing (5 inputs minimum)

Test with actual use cases. All 5 must pass before deployment.

- [ ] **Test 1 - Product/service post:** Requires business knowledge (e.g., "Announce Diamond Hands BTC reached $50M")
- [ ] **Test 2 - Company announcement:** Requires messaging + positioning (e.g., "Announce ADGM license")
- [ ] **Test 3 - Educational content:** Requires tone + archetypes (e.g., "Explain trend-following")
- [ ] **Test 4 - Standard archetype:** Requires archetype structure (e.g., "Market Pulse post")
- [ ] **Test 5 - Edge case:** Non-standard request to test flexibility
**Pass criteria:**

- ✅ All 5 produce substantive, on-brand output
- ✅ No hallucinations or made-up XBTO facts
- ✅ Appropriate CTAs, hashtags, compliance flags
- ✅ Follows tone guidelines (sentence case, institutional voice)
---

### F. Validation Script Execution

Run automated validation scripts before manual review:

```bash

# Script 1: File structure validation

cd /path/to/XBTO\ Copilots/System/Tools/ ./validate-copilot-deployment.sh "/path/to/XBTO/Copilots/[Copilot-Name]"

# Script 2: Dependency validation

./check-knowledge-dependencies.sh \   "/path/to/Instructions_*_v*.md" \   "/path/to/XBTO/Knowledge/" ```

**Both scripts must exit with code 0 (pass) before proceeding.**

---

## Deployment Blockers (Stop Immediately)

If ANY of these conditions are true, deployment is BLOCKED:

❌ **Instructions file >8,000 characters** ❌ **System Standards file not in knowledge base** ❌ **Business knowledge file missing** (copilot can't write about products) ❌ **Multiple Instructions files in main folder** (violates "one active file" rule) ❌ **Old versions not archived** (`_v1`, `_v2` in main folder) ❌ **Any test input produces hallucinated XBTO facts** ❌ **Validation scripts fail** (exit code ≠ 0)

---

## Post-Deployment Validation

After uploading to ChatGPT/Gemini, run 3 final checks:

### 1. Knowledge File Upload Confirmation

- [ ] All 9-10 files uploaded successfully
- [ ] File sizes reasonable (no truncation)
- [ ] Files appear in "Knowledge" section of GPT config
### 2. Smoke Test (3 quick inputs)

- [ ] Simple request works (e.g., "Create a Market Pulse post")
- [ ] Complex request works (e.g., "Announce new product with compliance review")
- [ ] Edge case works (e.g., "I don't have details, can you draft a placeholder?")
### 3. Share Settings

- [ ] Visibility set correctly (Only me / Team / Anyone with link)
- [ ] Conversation starters added (4 examples)
- [ ] Model selection correct (GPT-4o recommended)
---

## Common Failure Modes & Fixes

### Failure: "Instructions file is 12,000 chars (limit: 8,000)"

**Fix:** Move detailed content to knowledge files:

- Examples → `KNW_*_Examples.md`
- Strategic context → `KNW_*_Content-System.md`
- Knowledge file list → Master Retrieval file
---

### Failure: "System Standards referenced but file not uploaded"

**Fix:** Add `System_XBTO-Copilot-Standards.md` as first file in knowledge base upload list.

---

### Failure: "Test 1 produces generic output with no XBTO specifics"

**Fix:** Missing business knowledge file. Add `KNW_BU_About-XBTO-and-Products.md` to knowledge base.

---

### Failure: "Validation script not found"

**Fix:** Scripts located in `/System/Tools/`. If missing, create them using templates in this playbook.

---

### Failure: "GPT asks unnecessary clarifying questions"

**Fix:** System Standards file may not be uploaded. Check knowledge base includes `System_XBTO-Copilot-Standards.md`.

---

### Failure: "GPT uses Title Case instead of sentence case"

**Fix:** System Standards file not being followed. Verify it's uploaded and Instructions reference it.

---

## Validation Script Templates

### Script 1: `validate-copilot-deployment.sh`

Location: `/System/Tools/validate-copilot-deployment.sh`

```bash #!/bin/bash

# Validates copilot deployment readiness

COPILOT_DIR=$1 ERRORS=0

echo "=== XBTO Copilot Deployment Validator ===" echo "Validating: $COPILOT_DIR" echo ""

# Check 1: ONE Instructions file with highest version number (NO _Live suffix)

INSTRUCTIONS_FILES=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v*.md" 2>/dev/null | grep -v "Working-Files")

if [ -z "$INSTRUCTIONS_FILES" ]; then     echo "❌ ERROR: No Instructions file with version number found (format: Instructions_[Platform]_[Name]_v[N].md)"     ERRORS=$((ERRORS+1)) else     LIVE_COUNT=$(echo "$INSTRUCTIONS_FILES" | wc -l)

    if [ "$LIVE_COUNT" -ne 1 ]; then         echo "❌ ERROR: Must have exactly 1 Instructions file with highest version number (found: $LIVE_COUNT)"         echo "   Files found: $INSTRUCTIONS_FILES"         ERRORS=$((ERRORS+1))     else         # Check for _Live or _FINAL suffixes (should not exist)         if echo "$INSTRUCTIONS_FILES" | grep -q "_Live\|_FINAL"; then             echo "❌ ERROR: Instructions file uses _Live or _FINAL suffix (use version numbers: _v1, _v2, _v3)"             ERRORS=$((ERRORS+1))         else             echo "✅ One Instructions file with version number found: $(basename $INSTRUCTIONS_FILES)"         fi     fi fi

# Check 2: Instructions file under 8000 chars

LIVE_FILE=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v*.md" 2>/dev/null | grep -v "Working-Files" | head -1) if [ -n "$LIVE_FILE" ]; then     CHAR_COUNT=$(wc -c < "$LIVE_FILE" | tr -d ' ')     if [ $CHAR_COUNT -gt 8000 ]; then         echo "❌ ERROR: Instructions file is $CHAR_COUNT chars (limit: 8000)"         ERRORS=$((ERRORS+1))     else         echo "✅ Instructions file size: $CHAR_COUNT / 8000 chars"     fi fi

# Check 3: System Dependencies block present

if [ -n "$LIVE_FILE" ]; then     if grep -q "System Dependencies" "$LIVE_FILE"; then         echo "✅ System Dependencies block present"     else         echo "❌ ERROR: Missing 'System Dependencies' block in Instructions"         ERRORS=$((ERRORS+1))     fi fi

# Check 4: Old versions in Working-Files/

OLD_VERSIONS=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v[0-9]*.md" 2>/dev/null | wc -l) if [ $OLD_VERSIONS -gt 0 ]; then     echo "❌ ERROR: Found $OLD_VERSIONS old Instructions versions in main folder (should be in Working-Files/)"     ERRORS=$((ERRORS+1)) else     echo "✅ No old Instructions versions in main folder" fi

# Check 5: Product-Docs/ and Working-Files/ exist

if [ -d "$COPILOT_DIR/Product-Docs" ]; then     echo "✅ Product-Docs/ folder exists" else     echo "⚠️  WARNING: Product-Docs/ folder missing (recommended)" fi

if [ -d "$COPILOT_DIR/Working-Files" ]; then     echo "✅ Working-Files/ folder exists" else     echo "⚠️  WARNING: Working-Files/ folder missing (recommended)" fi

# Final result

echo "" if [ $ERRORS -eq 0 ]; then     echo "✅ ✅ ✅ DEPLOYMENT VALIDATION PASSED ✅ ✅ ✅"     exit 0 else     echo "❌ ❌ ❌ DEPLOYMENT BLOCKED: $ERRORS ERRORS FOUND ❌ ❌ ❌"     exit 1 fi ```

---

### Script 2: `check-knowledge-dependencies.sh`

Location: `/System/Tools/check-knowledge-dependencies.sh`

```bash #!/bin/bash

# Cross-checks Instructions references against actual knowledge files

INSTRUCTIONS_FILE=$1 KNOWLEDGE_DIR=$2 SYSTEM_DIR="/Users/mcxbto/Documents/XBTO Copilots/System/1_Governance"

echo "=== Knowledge Dependency Validator ===" echo "Instructions: $INSTRUCTIONS_FILE" echo "Knowledge dir: $KNOWLEDGE_DIR" echo ""

MISSING=0

# Extract all KNW_* references from Instructions

REFERENCED_FILES=$(grep -o 'KNW_[A-Za-z0-9_-]*\.md' "$INSTRUCTIONS_FILE" 2>/dev/null | sort -u)

if [ -n "$REFERENCED_FILES" ]; then     echo "Referenced knowledge files:"     for FILE in $REFERENCED_FILES; do         if find "$KNOWLEDGE_DIR" -name "$FILE" 2>/dev/null | grep -q .; then             echo "  ✅ $FILE found"         else             echo "  ❌ $FILE MISSING"             MISSING=$((MISSING+1))         fi     done else     echo "  (No KNW_* files referenced)" fi

echo ""

# Check for System Standards

if grep -q "System-Standards\|System_XBTO-Copilot-Standards" "$INSTRUCTIONS_FILE" 2>/dev/null; then     if [ -f "$SYSTEM_DIR/System_XBTO-Copilot-Standards.md" ]; then         echo "✅ System Standards file exists"     else         echo "❌ System Standards referenced but FILE MISSING at: $SYSTEM_DIR/System_XBTO-Copilot-Standards.md"         MISSING=$((MISSING+1))     fi else     echo "⚠️  WARNING: Instructions don't reference System Standards (should inherit)" fi

echo "" if [ $MISSING -eq 0 ]; then     echo "✅ All dependencies satisfied"     exit 0 else     echo "❌ $MISSING missing dependencies"     exit 1 fi ```

---

## Usage Examples

### Example 1: Validate Social Media Copilot

```bash cd /Users/mcxbto/Documents/XBTO\ Copilots/System/Tools/

# Run file structure validation

./validate-copilot-deployment.sh \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/Social-Media"

# Run dependency validation

./check-knowledge-dependencies.sh \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Copilots/Social-Media/Instructions_Social-Media-LinkedIn-Post-Copilot_Live.md" \   "/Users/mcxbto/Documents/XBTO Copilots/XBTO/Knowledge/" ```

**Expected output:** ``` ✅ ✅ ✅ DEPLOYMENT VALIDATION PASSED ✅ ✅ ✅ ✅ All dependencies satisfied ```

---

### Example 2: Fix Validation Errors

**Scenario:** Script reports "Instructions file is 9,200 chars (limit: 8,000)"

**Steps:** 1. Open Instructions file 2. Identify detailed content (examples, extensive lists) 3. Move to knowledge file (e.g., `KNW_*_Examples.md`) 4. Update Instructions to reference knowledge file 5. Re-run validation script 6. Confirm: `✅ Instructions file size: 7,800 / 8,000 chars`

---

## Related Playbooks

- **`Playbook_Instructions.md`** — How to write instruction files
- **`Playbook_Knowledge.md`** — How to structure knowledge files
- **`Playbook_File-Management.md`** — How to organize files
- **`System_XBTO-Copilot-Standards.md`** — Runtime behavior rules (uploaded TO copilots)
---

**End of Playbook**

