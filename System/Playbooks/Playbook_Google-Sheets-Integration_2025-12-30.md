---
Type: PLAYBOOK
Purpose: Complete guide for setting up workflows that integrate with Google Sheets
Date: 2025-12-30
Status: Active
---

**Google Sheets Integration Playbook**

# ❯ Google Sheets Integration: Complete Playbook

**Prepared for:** MC  
**Date:** December 30, 2025  
**Purpose:** Definitive guide for building workflows that write to Google Sheets, based on real-world debugging and proven patterns

---

## Executive Summary

**What This Playbook Covers:**
- Architecture patterns for Google Sheets integration
- Common failures and how to prevent them
- Working templates and anti-patterns
- HubSpot-specific integration patterns
- Step-by-step debugging checklist

**Key Principle:** Write to Google Sheets INSIDE loops, not outside. This single architectural decision prevents 90% of integration failures.

---

## CRITICAL ARCHITECTURE RULE #1: Action Placement

### ❌ NEVER DO THIS (Anti-Pattern)

**Structure:**
```
Loop:
  - Action A
  - Action B with structured output
Output from loop
Transform data (Run Code)
Write to Google Sheets ← OUTSIDE THE LOOP
```

**Why It Fails:**
- Actions nested in loops cannot be referenced from outside
- Loop custom outputs create complex data structures
- Variable paths with `*` notation don't work in Google Sheets actions
- Data transformation adds failure points

---

### ✅ ALWAYS DO THIS (Correct Pattern)

**Structure:**
```
Loop:
  - Action A
  - Action B with structured output
  - Write to Google Sheets ← INSIDE THE LOOP
```

**Why It Works:**
- Direct access to all action outputs within the same loop iteration
- No complex data transformations needed
- Simple variable paths like `blockId → fieldName`
- Each iteration writes one row immediately

**Key Insight:** Each loop iteration = one row in the sheet. Write happens immediately, not after the loop completes.

---

## CRITICAL RULE #2: Structured Output Field Naming

**When using structured output in actions (Research Agent, Generate Text, etc.) that will feed into Google Sheets:**

### ✅ USE CAMELCASE

```json
{
  "dealName": "...",
  "contactFirstName": "...",
  "companyName": "..."
}
```

**Why:** CamelCase works universally in JavaScript, variable paths, and Google Sheets column mapping.

---

### ❌ AVOID TITLE CASE WITH SPACES

```json
{
  "Deal Name": "...",
  "Contact First Name": "..."
}
```

**Why:** Requires bracket notation, harder to access, inconsistent with variable naming conventions.

---

## CRITICAL RULE #3: Google Sheets Action Configuration

### Writing Single Rows

**Action:** `googleSheetsAddSingleRow`

**Required Configuration:**
```json
{
  "sheetId": "1ABC...XYZ",
  "worksheetId": 0,
  "hasHeaders": false,
  "myColumnData": [
    [{ "type": "variable", "blockId": "action-id", "path": ["fieldName"] }],
    [{ "type": "variable", "blockId": "action-id", "path": ["anotherField"] }]
  ]
}
```

**Configuration Details:**

**sheetId:**
- Extract from URL: `https://docs.google.com/spreadsheets/d/SHEET_ID/edit`
- Must be a string in expression
- Example: `"1ABC123XYZ456"`

**worksheetId:**
- Integer: `0` = first tab, `1` = second tab, etc.
- Must be integer type (not string)
- Example: `0` (not `"0"`)

**hasHeaders:**
- `false` = write to first row
- `true` = skip first row (assumes headers exist)

**myColumnData:**
- Array of arrays (one array per cell)
- Each inner array contains variable reference object
- Order determines column order in sheet

**Variable Reference Format:**
```json
{
  "type": "variable",
  "blockId": "action-id-here",
  "path": ["fieldName"]
}
```

---

## CRITICAL RULE #4: HubSpot + Google Sheets Pattern

### Working Pattern

**Step-by-Step:**

1. **Fetch HubSpot records** (deals/contacts/companies)
2. **Loop through records:**
   a. Get associated records if needed
   b. Process data (AI, enrichment, etc.)
   c. **Write to Google Sheets** ← DO IT HERE
3. (Optional) Send notification email after loop completes

**Key Points:**
- ✅ Write happens INSIDE the loop, once per record
- ✅ Each loop iteration = one row in sheet
- ✅ Direct variable access from actions in same loop
- ✅ No data export/transformation needed

---

## CRITICAL RULE #5: Worksheet Management

### Creating Weekly/Monthly Tabs

**If you want new tabs per time period, do this BEFORE the loop:**

1. **Calculate date/week label** (Run Code with dayjs)
2. **Create new worksheet** with that label
3. **Add header row** to new worksheet
4. **Loop and write data rows** ← Reference worksheet ID from step 2

**Important:** Store the worksheet ID in a variable and reference it inside the loop.

**Example:**
```javascript
// Run Code action (before loop)
const weekLabel = dayjs().format('YYYY-MM-DD');
const worksheetId = await createWorksheet(sheetId, weekLabel);
// Store worksheetId in variable for use inside loop
```

---

## CRITICAL RULE #6: Debugging Failed Google Sheets Writes

### If Google Sheets write returns all empty/N/A, check these in order:

**1. Are variables accessible?**
- Actions must be in the same scope (both inside loop, or both outside)
- Use `get_variables_accessible_to_action` tool to verify
- **Common issue:** Referencing loop-nested action from outside loop

**2. Is the sheet ID correct?**
- Extract from URL: `https://docs.google.com/spreadsheets/d/SHEET_ID/edit`
- Must be a string in expression
- **Common issue:** Using wrong spreadsheet or typo in ID

**3. Is the worksheet ID correct?**
- First tab = `0` (integer, not string)
- Must be integer type in expression
- **Common issue:** Using `"0"` (string) instead of `0` (integer)

**4. Are structured output fields named correctly?**
- Use camelCase without spaces
- Match exactly in variable path
- **Common issue:** Field name mismatch or typo

**5. Is the connection active?**
- Verify Google Sheets connection is valid
- Test with a simple static text write first
- **Common issue:** Expired or invalid OAuth token

---

## CRITICAL RULE #7: Common Anti-Patterns

### ❌ DON'T:

- Reference loop-nested actions from outside the loop
- Use Run Code to transform data unless absolutely necessary
- Use complex loop outputs with custom variables
- Try to write entire lists at once with `*` notation
- Mix Excel export + Drive upload when you want Google Sheets

### ✅ DO:

- Keep Google Sheets write inside the loop
- Use direct variable references to structured output
- Write one row per loop iteration
- Use simple default loop output
- Create worksheets before the loop, write rows inside the loop

---

## CRITICAL RULE #8: HubSpot-Specific Issues

### Pipeline & Stage Filtering

**❌ DON'T:**

- Hardcode pipeline/stage names as text strings
- Use `"Asset Management"` or `"Decision Making"` directly

**✅ DO:**

- Leave filters empty in code
- Let user configure via UI dropdowns (uses internal IDs)
- Or use `get_dynamic_options` to fetch valid values

**Why:** HubSpot uses internal numeric IDs (like `"215580022"` for stages), not display names.

**Example:**
```javascript
// ❌ WRONG
const stageFilter = "Decision Making";

// ✅ CORRECT
const stageFilter = ""; // Let UI handle it, or fetch via API
```

---

## CRITICAL RULE #9: Testing Strategy

### Always Test in This Order:

**1. Static text test**
- Write hardcoded `"Test"` values to verify Google Sheets connection
- **Validates:** Connection, sheet ID, worksheet ID

**2. Single variable test**
- Write one variable to verify variable access
- **Validates:** Variable paths, action references

**3. Full row test**
- Write all columns with real data
- **Validates:** Complete data flow, all variable paths

**4. Single iteration test**
- Limit loop to 1 record
- **Validates:** Loop structure, iteration logic

**5. Full production**
- Remove limits and run all records
- **Validates:** Scale, performance, edge cases

**Don't skip steps.** Each validates a different layer.

---

## Working Template

### Complete Workflow Structure

```json
{
  "trigger": {
    "type": "scheduled" // or "manual"
  },
  "actions": [
    {
      "id": "fetch-hubspot",
      "type": "lookUpHubspotRecord",
      "props": {
        "type": "deals",
        "conditions": []
      }
    },
    {
      "id": "loop-records",
      "type": "iterator",
      "props": {
        "listInput": {
          "type": "variable",
          "blockId": "fetch-hubspot",
          "path": ["records"]
        },
        "actionInstances": [
          {
            "id": "get-associated",
            "type": "findHubspotAssociatedRecords",
            "props": {
              "associationType": "deal_to_contact"
            }
          },
          {
            "id": "research-agent",
            "type": "agent",
            "props": {
              "structuredOutputWorkflowValueTypeDefinition": {
                "type": "object",
                "properties": {
                  "dealName": {
                    "type": "text",
                    "meta": { "name": "Deal Name" }
                  },
                  "contactEmail": {
                    "type": "text",
                    "meta": { "name": "Contact Email" }
                  },
                  "companyName": {
                    "type": "text",
                    "meta": { "name": "Company Name" }
                  }
                }
              }
            }
          },
          {
            "id": "write-sheets",
            "type": "googleSheetsAddSingleRow",
            "props": {
              "sheetId": "SPREADSHEET_ID",
              "worksheetId": 0,
              "hasHeaders": false,
              "myColumnData": [
                [{
                  "type": "variable",
                  "blockId": "research-agent",
                  "path": ["dealName"]
                }],
                [{
                  "type": "variable",
                  "blockId": "research-agent",
                  "path": ["contactEmail"]
                }],
                [{
                  "type": "variable",
                  "blockId": "research-agent",
                  "path": ["companyName"]
                }]
              ]
            }
          }
        ],
        "output": {
          "outputType": "default"
        }
      }
    }
  ]
}
```

**Key Elements:**
- ✅ Google Sheets action is INSIDE the loop
- ✅ Variable references use actions from same loop iteration
- ✅ Structured output uses camelCase field names
- ✅ Simple default loop output (no custom variables)

---

## Pre-Deployment Checklist

**Before saying "this will work," verify:**

- [ ] Google Sheets action is inside the loop? (not outside)
- [ ] Variable references use actions from same loop iteration?
- [ ] Structured output uses camelCase field names?
- [ ] Sheet ID is correct string from URL?
- [ ] Worksheet ID is integer (0 for first tab)?
- [ ] Connection is valid?
- [ ] Tested with static text first?
- [ ] No linter errors?

**If all checkboxes = YES, then 100% confidence.**

---

## Common Failure Scenarios

### Scenario 1: All Cells Show N/A

**Symptoms:** Google Sheets write succeeds but all cells show `#N/A`

**Root Cause:** Variable path incorrect or action not accessible

**Fix:**
1. Verify action is in same scope (both inside loop)
2. Check variable path matches structured output field name exactly
3. Test with static text first to isolate variable issue

---

### Scenario 2: Only First Row Written

**Symptoms:** Only first record appears in sheet, rest are missing

**Root Cause:** Google Sheets write is outside the loop

**Fix:**
1. Move Google Sheets action inside the loop
2. Ensure it's in the `actionInstances` array
3. Verify loop is iterating correctly

---

### Scenario 3: Wrong Worksheet

**Symptoms:** Data appears in wrong tab or creates new tab

**Root Cause:** Incorrect worksheet ID or sheet ID

**Fix:**
1. Verify worksheet ID is integer (0, 1, 2, etc.)
2. Check sheet ID matches correct spreadsheet
3. Test with `worksheetId: 0` first (first tab)

---

### Scenario 4: HubSpot Filter Not Working

**Symptoms:** Wrong records fetched or filter ignored

**Root Cause:** Using display names instead of internal IDs

**Fix:**
1. Leave filters empty in code, configure via UI
2. Or use HubSpot API to fetch valid stage/pipeline IDs
3. Use `get_dynamic_options` to get valid values

---

## Integration Patterns

### Pattern 1: Simple List Export

**Use Case:** Export list of records to Google Sheets

**Structure:**
```
Fetch Records → Loop → Write to Sheets
```

**When to Use:** Simple data export, no enrichment needed

---

### Pattern 2: Enriched Export

**Use Case:** Fetch records, enrich with AI/research, then export

**Structure:**
```
Fetch Records → Loop → Research/Enrich → Write to Sheets
```

**When to Use:** Need to add computed or AI-generated data

---

### Pattern 3: Time-Based Tabs

**Use Case:** Create new tab per week/month

**Structure:**
```
Calculate Date → Create Worksheet → Loop → Write to Sheets
```

**When to Use:** Historical tracking, time-series data

---

## Best Practices Summary

**Architecture:**
- ✅ Write inside loops, not outside
- ✅ One row per loop iteration
- ✅ Direct variable access (no transformations)

**Naming:**
- ✅ Use camelCase for structured output fields
- ✅ Match field names exactly in variable paths

**Configuration:**
- ✅ Sheet ID as string from URL
- ✅ Worksheet ID as integer (0-based)
- ✅ Test with static values first

**Testing:**
- ✅ Static → Single variable → Full row → Single iteration → Production
- ✅ Don't skip steps

**HubSpot:**
- ✅ Use UI dropdowns for filters (not hardcoded names)
- ✅ Fetch associated records inside loop if needed

---

## Quick Reference

**Google Sheets Action:**
- Type: `googleSheetsAddSingleRow`
- Location: Inside loop
- Variable format: `{ "type": "variable", "blockId": "action-id", "path": ["fieldName"] }`

**Structured Output:**
- Field naming: camelCase
- Example: `dealName`, `contactEmail`, `companyName`

**Worksheet IDs:**
- First tab: `0`
- Second tab: `1`
- Must be integer, not string

**Testing Order:**
1. Static text
2. Single variable
3. Full row
4. Single iteration
5. Full production

---

**Last Updated:** 2025-12-30  
**Status:** Active - Based on real-world debugging and proven patterns


