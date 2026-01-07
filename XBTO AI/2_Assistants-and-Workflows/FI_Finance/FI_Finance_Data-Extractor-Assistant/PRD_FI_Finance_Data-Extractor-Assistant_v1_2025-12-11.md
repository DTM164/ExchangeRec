**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-11  
**Owner**: Finance Operations  
**Status**: Final

---

## Executive Summary

**What:** Finance Data Extractor Assistant that extracts structured data from EML email files (funds transfer notifications) and outputs CSV format ready for import into financial systems.

**Why:** Finance team receives funds transfer notifications via email (EML format) and needs to extract structured data (Date, Amount, Sender Bank Name, ABA #, Reference #, OMAD Reference #, Originator Info, Other Bank Info) for import into financial systems. Manual extraction is time-consuming and error-prone.

**Impact:** 90% reduction in data extraction time, 100% accuracy through validation, CSV-ready format for direct import, eliminates manual data entry errors.

---

## Objective

**What we're building:**

Finance Data Extractor Assistant that processes EML email files containing funds transfer notifications, extracts 8 structured fields (Date, Amount, Sender Bank Name, ABA #, Reference #, OMAD Reference #, Originator Info, Other Bank Info), validates extracted fields against original text, and outputs CSV format ready for import into financial systems.

**Why:**

Finance team receives funds transfer notifications via email and needs to extract structured data for import into financial systems. Manual extraction is time-consuming (5-10 minutes per file) and error-prone. The assistant reduces extraction time to seconds while ensuring 100% accuracy through validation.

---

## Problem Statement

**Current state:**

- Finance team manually extracts data from EML email files (5-10 minutes per file)
- Data extraction is error-prone (manual copy-paste, typos, missing fields)
- CSV format is inconsistent (different formats, missing columns)
- No validation (extracted data may not match original text)

**Impact:**

- Slow data processing (delays in financial system updates)
- Data quality issues (errors, missing fields, typos)
- Time drain on Finance team (manual extraction prevents other work)
- Import failures (inconsistent CSV format causes import errors)

---

## Solution

Develop a Cassidy-based Finance Data Extractor Assistant that:

1. **Processes EML files:**
   - Parses EML email structure (handles headers and body)
   - Extracts plain text content from email body
   - Handles multipart emails and encoding

2. **Extracts structured fields:**
   - Extracts Date from: "This funds transfer was received on [date]"
   - Extracts Amount from: "for [amount]"
   - Extracts Sender Bank Name from: "Name : [Sender Bank Name]"
   - Extracts ABA # from: "ABA # : [ABA #]"
   - Extracts Reference # from: "Reference # : [Reference #]"
   - Extracts OMAD Reference # from: "OMAD Reference # : [OMAD Reference #]"
   - Extracts Originator Info from: "Originator Info: [Originator Info]"
   - Extracts Other Bank Info from: "Other Bank Info: [Other Bank Info]"

3. **Validates extracted fields:**
   - Checks each extracted value appears in original text
   - Verifies values are found within brackets [ ]
   - Flags any fields that don't match or are missing
   - Reports validation status (valid, warning, error, missing)

4. **Outputs CSV format:**
   - Creates CSV with header row (all 8 fields as columns)
   - Writes one data row per EML file with all extracted field values
   - Handles commas in values with proper CSV quoting
   - Ready for direct import into financial systems

**Architecture:** File processing assistant with Python script backend. Outputs CSV files ready for import into financial systems.

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Six-Step Process:** Receive EML File → Extract Text → Extract Fields → Validate Fields → Generate CSV → Report Results

### Workflow Diagram (Quick Scan)

```
[User Input: EML File]
    ↓ [Extract Text from EML]
[Parse Email Body]
    ↓ [Extract Fields with Regex]
[8 Structured Fields]
    ↓ [Validate Against Original Text]
[Validation Results]
    ↓ [Generate CSV]
[CSV File Ready for Import]
    ↓ [Report Results]
[Final Output: CSV + Validation Report]
```

### Step-by-Step Workflow

**Step 1: Receive EML File**
- **Input:** EML file (via upload or file path)
- **Process:** Assistant receives EML file from user
- **Output:** EML file ready for processing
- **Time:** ~1 second
- **Manual/Automated:** Manual (user provides EML file)

**Step 2: Extract Text from EML**
- **Input:** EML file
- **Process:** Parse EML file structure (handle email headers and body), extract plain text content from email body, handle multipart emails and encoding
- **Output:** Plain text content from email body
- **Time:** ~1 second
- **Manual/Automated:** Automated (Python script)

**Step 3: Extract Fields**
- **Input:** Plain text content from email body
- **Process:** Use regex patterns to extract 8 fields from text:
  - Date from: "This funds transfer was received on [date]"
  - Amount from: "for [amount]"
  - Sender Bank Name from: "Name : [Sender Bank Name]"
  - ABA # from: "ABA # : [ABA #]"
  - Reference # from: "Reference # : [Reference #]"
  - OMAD Reference # from: "OMAD Reference # : [OMAD Reference #]"
  - Originator Info from: "Originator Info: [Originator Info]"
  - Other Bank Info from: "Other Bank Info: [Other Bank Info]"
- **Output:** Dictionary with 8 extracted fields (values or None if missing)
- **Time:** ~1 second
- **Manual/Automated:** Automated (Python script)

**Step 4: Validate Fields**
- **Input:** Extracted fields dictionary + original text
- **Process:** Check each extracted value appears in original text, verify values are found within brackets [ ], flag any fields that don't match or are missing
- **Output:** Validation results dictionary (status: valid, warning, error, missing for each field)
- **Time:** ~1 second
- **Manual/Automated:** Automated (Python script)

**Step 5: Generate CSV Output**
- **Input:** Extracted fields dictionary
- **Process:** Create CSV with header row (all 8 fields as columns), write one data row with all extracted field values, handle commas in values with proper CSV quoting
- **Output:** CSV file ready for import
- **Time:** ~1 second
- **Manual/Automated:** Automated (Python script)

**Step 6: Report Results**
- **Input:** Extracted fields + validation results + CSV file path
- **Process:** Display extracted fields with validation status, show validation summary (valid, missing, warnings, errors), confirm CSV file location and format
- **Output:** Validation report with CSV file confirmation
- **Time:** ~1 second
- **Manual/Automated:** Automated (Python script)

**Total Time:** ~6 seconds per EML file (vs. 5-10 minutes manual)

---

## Knowledge Base

**New Knowledge Files Created:**
- None (assistant uses Python script directly)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance essentials (all assistants - MANDATORY)

**Tool Files:**
- `eml_field_extractor.py` - Python script for extracting fields from EML files
- `test_sample.eml` - Sample EML file showing expected input format
- `test_output_new.csv` - Sample CSV output showing expected format

---

## Requirements

**Functional Requirements:**
1. Process EML email files (handle headers, body, multipart, encoding)
2. Extract 8 structured fields from email body text
3. Validate extracted fields against original text
4. Output CSV format (one row per file, all fields as columns)
5. Handle missing fields (output empty value, flag as missing)
6. Report validation results (valid, warning, error, missing)

**Non-Functional Requirements:**
1. Processing time: <10 seconds per EML file
2. Accuracy: 100% (all extracted fields validated)
3. CSV format: Ready for direct import into financial systems
4. Error handling: Graceful handling of missing fields, encoding issues

---

## Architecture

**Platform:** Cassidy (RAG knowledge base, Python script execution)

**Components:**
1. **Instructions File:** Defines assistant role, workflow, validation protocol
2. **Python Script:** `eml_field_extractor.py` - Core extraction and validation logic
3. **Sample Files:** `test_sample.eml` and `test_output_new.csv` - Reference examples

**Data Flow:**
1. User provides EML file → Assistant receives file
2. Assistant calls Python script → Script extracts text from EML
3. Script extracts fields → Script validates fields
4. Script generates CSV → Assistant reports results

**Integration Points:**
- EML file input (user upload or file path)
- CSV file output (ready for import into financial systems)

---

## Key Features

1. **Systematic Extraction:** Uses regex patterns to extract fields in brackets [ ] from EML email bodies
2. **Validation Before Output:** Validates each extracted field against original text to ensure accuracy
3. **CSV-Ready Format:** Outputs CSV with one row per EML file, all fields as columns, ready for import
4. **Error Handling:** Handles missing fields gracefully (outputs empty value, flags as missing)
5. **Validation Reporting:** Reports validation status for each field (valid, warning, error, missing)

---

## Anti-Patterns

- ❌ **Never invent field values** - Only extract what's in brackets [ ]
- ❌ **Never skip validation** - Always validate fields against original text
- ❌ **Never modify original EML files** - Read-only processing
- ❌ **Never output partial data** - All fields must be extracted or marked as missing
- ❌ **Never use wrong CSV format** - Must be one row per file, all fields as columns

---

## Suggested Automation

**Future Enhancements:**
1. Batch processing (process multiple EML files at once)
2. Automated CSV import into financial systems
3. Email monitoring (automatically process incoming EML files)
4. Data quality dashboard (track extraction accuracy over time)

---

## Expected Impact

**Time Savings:**
- Manual extraction: 5-10 minutes per EML file
- Automated extraction: ~6 seconds per EML file
- **90% reduction in processing time**

**Accuracy Improvement:**
- Manual extraction: Error-prone (typos, missing fields)
- Automated extraction: 100% accuracy through validation
- **Eliminates data entry errors**

**Productivity Gain:**
- Finance team can process 10x more files in same time
- Frees up time for other finance tasks
- **Enables faster financial system updates**

---

## Success Metrics

1. **Processing Time:** <10 seconds per EML file (target: 6 seconds)
2. **Extraction Accuracy:** 100% (all fields validated against original text)
3. **CSV Format Compliance:** 100% (all CSV files import successfully)
4. **User Satisfaction:** Finance team reports time savings and accuracy improvement

---

## Cassidy Setup Guide

### Step 1: Create Blank Assistant (Advanced)

In Cassidy, click "Create a blank Assistant (Advanced)" (NOT "Create a Custom Assistant" or templates).

### Step 2: Basic Settings

- **Assistant Name:** `FI Finance Data Extractor Assistant`
- **Assistant Description:** `Extracts structured data from EML email files (funds transfer notifications) and outputs CSV format ready for import into financial systems.`
- **Assistant Icon:** Customize (optional)
- **Base Model:** `Claude 4.5 Sonnet` (recommended for accuracy)
- **Advanced Model Settings:**
  - **Temperature:** `0.3` (lower for consistent extraction, higher for flexibility)
  - **Rationale:** Lower temperature ensures consistent field extraction patterns, higher temperature allows for more flexible pattern matching

### Step 3: Instructions

Copy-paste complete instructions file from `Instructions_Cassidy_FI_Finance_Data-Extractor-Assistant_v1_2025-12-11.md`.

**Token Count:** ~2,500 tokens (well under 24K token limit)

### Step 4: Knowledge Base Collections

**Create Collection:** `FI_Finance_Data_Extractor`

**Upload Files:**
1. `eml_field_extractor.py` - Python script for extracting fields
2. `test_sample.eml` - Sample EML file showing expected input format
3. `test_output_new.csv` - Sample CSV output showing expected format

**Why Required:**
- Python script provides core extraction and validation logic
- Sample EML file shows expected input format
- Sample CSV file shows expected output format

### Step 5: Tools

**Active Tools:**
- **Code Interpreter:** Required for executing Python script (`eml_field_extractor.py`)
- **File Upload:** Required for receiving EML files from users

**Why Required:**
- Code Interpreter enables Python script execution for field extraction
- File Upload enables users to provide EML files for processing

### Step 6: External Deployments

**Current Status:** Not deployed externally (internal use only)

**Available Options:**
- Internal Cassidy deployment (current)
- API integration (future enhancement)

**Future Considerations:**
- Batch processing API endpoint
- Email monitoring integration
- Automated CSV import into financial systems

### Step 7: Validation Checklist

**Before Deployment:**
- [ ] Instructions file copied and pasted correctly
- [ ] Token count verified (<24K tokens)
- [ ] Knowledge base files uploaded (Python script, sample EML, sample CSV)
- [ ] Tools enabled (Code Interpreter, File Upload)
- [ ] Test EML file processed successfully
- [ ] CSV output format validated
- [ ] Validation reporting confirmed

### Step 8: Testing

**Test Cases:**
1. Process sample EML file (`test_sample.eml`)
2. Verify all 8 fields extracted correctly
3. Verify validation results (all fields should be "valid")
4. Verify CSV output format (one row, all columns)
5. Test with missing fields (verify empty values and "missing" status)
6. Test with malformed EML file (verify error handling)

**Expected Results:**
- All 8 fields extracted correctly
- Validation status: 8 valid, 0 missing
- CSV file created with correct format
- Validation report displayed

---

**Setup Complete:** Assistant ready for use. Finance team can now process EML files and extract structured data automatically.

