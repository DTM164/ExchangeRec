# Complete Prompt for Gemini: EML Field Extractor - Google Apps Script

## Task

Create a Google Apps Script that extracts structured data from EML email files (funds transfer notifications) and outputs the data to a Google Sheet. The script must process EML file content, extract 8 specific fields, validate extracted fields against the original text, and write results to a Google Sheet.

## Input Format

The EML file contains funds transfer notification emails with this structure:

```
This funds transfer was received on 2024-02-02, for $12,000.00.

Sender:

        Name                   :  [HSBC BANK USA, N.A]           

        ABA #                 :  [026043892]

        Reference #         :  [2024777608760338]    

OMAD Reference #         :  [20240206ABCFMP3300014502060803FT01]



Originator Info: [LULTOGO HOLDING **********1456]

Other Bank Info: [KSNB2KI]
```

**CRITICAL FORMATTING NOTES:**
- **Date and Amount:** These fields are NOT in brackets. They appear as plain text: "This funds transfer was received on 2024-02-02, for $12,000.00."
- **All other fields:** These fields ARE in brackets [ ]: Name, ABA #, Reference #, OMAD Reference #, Originator Info, Other Bank Info

## Output Format

The output must be a Google Sheet with:
- **Header row:** Date, Amount, Sender Bank Name, ABA #, Reference #, OMAD Reference #, Originator Info, Other Bank Info
- **Data rows:** One row per EML file processed, with all 8 field values in the corresponding columns

**Example output row:**
```
Date: 2024-02-02
Amount: $12,000.00
Sender Bank Name: HSBC BANK USA, N.A
ABA #: 026043892
Reference #: 2024777608760338
OMAD Reference #: 20240206ABCFMP3300014502060803FT01
Originator Info: LULTOGO HOLDING **********1456
Other Bank Info: KSNB2KI
```

## Fields to Extract

Extract these 8 fields in this exact order:

1. **Date** - From: "This funds transfer was received on [date]" OR "This funds transfer was received on date" (no brackets)
   - Pattern: Date format YYYY-MM-DD (e.g., 2024-02-02)
   - Try with brackets first, then without brackets if not found

2. **Amount** - From: "for [amount]" OR "for amount" (no brackets)
   - Pattern: Amount format $X,XXX.XX (e.g., $12,000.00)
   - Try with brackets first, then without brackets if not found

3. **Sender Bank Name** - From: "Name : [Sender Bank Name]"
   - Pattern: Must be in brackets [ ]
   - Example: [HSBC BANK USA, N.A]

4. **ABA #** - From: "ABA # : [ABA #]"
   - Pattern: Must be in brackets [ ]
   - Example: [026043892]

5. **Reference #** - From: "Reference # : [Reference #]"
   - Pattern: Must be in brackets [ ]
   - Example: [2024777608760338]

6. **OMAD Reference #** - From: "OMAD Reference # : [OMAD Reference #]"
   - Pattern: Must be in brackets [ ]
   - Example: [20240206ABCFMP3300014502060803FT01]

7. **Originator Info** - From: "Originator Info: [Originator Info]"
   - Pattern: Must be in brackets [ ]
   - Example: [LULTOGO HOLDING **********1456]

8. **Other Bank Info** - From: "Other Bank Info: [Other Bank Info]"
   - Pattern: Must be in brackets [ ]
   - Example: [KSNB2KI]

## Extraction Logic (CRITICAL - Must Match Python Code)

### Step 1: Extract Text from EML

The EML file may contain email headers and body. Extract only the plain text content from the email body:
- Handle multipart emails (check for text/plain content type)
- Handle encoding (UTF-8, errors='ignore')
- Extract only the body text, ignore email headers

### Step 2: Extract Fields Using Regex Patterns

**Date Extraction:**
- First try: `This funds transfer was received on\s+\[([^\]]+)\]` (with brackets)
- If not found, try: `This funds transfer was received on\s+([0-9]{4}-[0-9]{2}-[0-9]{2})` (without brackets, match YYYY-MM-DD pattern)
- Use case-insensitive matching
- Strip whitespace from extracted value

**Amount Extraction:**
- First try: `for\s+\[([^\]]+)\]` (with brackets)
- If not found, try: `for\s+(\$[0-9,]+\.?[0-9]*)` (without brackets, match $X,XXX.XX pattern)
- Use case-insensitive matching
- Strip whitespace from extracted value

**Sender Bank Name Extraction:**
- Pattern: `Name\s*:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

**ABA # Extraction:**
- Pattern: `ABA\s*#\s*:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

**Reference # Extraction:**
- Pattern: `Reference\s*#\s*:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

**OMAD Reference # Extraction:**
- Pattern: `OMAD\s+Reference\s*#\s*:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

**Originator Info Extraction:**
- Pattern: `Originator\s+Info:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

**Other Bank Info Extraction:**
- Pattern: `Other\s+Bank\s+Info:\s*\[([^\]]+)\]`
- Use case-insensitive matching
- Strip whitespace from extracted value

### Step 3: Validate Extracted Fields

For each extracted field, validate against the original text:

**Validation Logic:**
1. If field value is None/null: Status = 'missing', Message = 'Field not found in input'
2. If field value exists:
   - Check if extracted value appears in original text (case-insensitive)
   - Check if value appears within brackets [ ] (for fields that should have brackets)
   - **Special handling for Date and Amount:** These don't use brackets in actual format, so accept as valid if found in text
   - **For other fields:** Must be found in brackets to be valid

**Validation Status:**
- **'valid'**: Value found and matches expected format (in brackets for bracketed fields, in text for Date/Amount)
- **'warning'**: Value found in text but not in brackets (for bracketed fields only)
- **'error'**: Value not found in original text
- **'missing'**: Field not extracted (value is None/null)

### Step 4: Write to Google Sheet

**Sheet Structure:**
- Column A: Date
- Column B: Amount
- Column C: Sender Bank Name
- Column D: ABA #
- Column E: Reference #
- Column F: OMAD Reference #
- Column G: Originator Info
- Column H: Other Bank Info

**Writing Logic:**
1. If sheet doesn't exist, create it
2. If header row doesn't exist, write header row with all 8 column names
3. Append new row with all 8 field values (use empty string '' for missing fields)
4. Handle special characters (commas, quotes) properly in cell values

## Google Apps Script Requirements

**Function Structure:**
- Main function that processes EML file content
- Function to extract text from EML (handle headers, multipart, encoding)
- Function to extract fields using regex patterns
- Function to validate extracted fields
- Function to write results to Google Sheet

**Input Method:**
- Accept EML file content as string parameter
- Or read from a cell in Google Sheet
- Or process from uploaded file

**Output Method:**
- Write to specified Google Sheet
- Append new row for each EML file processed
- Handle multiple EML files (batch processing)

**Error Handling:**
- Handle missing fields gracefully (output empty string)
- Handle malformed EML files
- Handle encoding issues
- Log validation results

## Complete Code Requirements

Provide complete Google Apps Script code that:

1. **Extracts text from EML file content** (handles email headers, multipart, encoding)
2. **Extracts all 8 fields** using the exact regex patterns specified above
3. **Validates extracted fields** against original text (with special handling for Date/Amount)
4. **Writes results to Google Sheet** (header row + data rows)
5. **Handles edge cases** (missing fields, malformed input, encoding issues)

## Testing

Test with the provided sample EML file and verify:
- All 8 fields extracted correctly
- Date and Amount extracted without brackets
- Other fields extracted from brackets
- Validation confirms all fields as 'valid'
- Output matches the expected CSV format

## Deliverables

1. **Complete Google Apps Script code** ready to paste into Apps Script editor
2. **Function documentation** explaining how to use the script
3. **Test instructions** for verifying the script works correctly

---

**IMPORTANT:** The code must exactly match the Python logic provided. All regex patterns, validation rules, and field extraction logic must be identical to ensure consistent results.

