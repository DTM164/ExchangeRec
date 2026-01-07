# Cassidy Workflow: Knowledge File to Notion Uploader

Last edited: December 8, 2025 6:13 PM
Last edited by: Daniela Di Noi

# Workflow Purpose

Automatically create Notion pages from markdown knowledge files and save them to the correct location in the XBTO AI Knowledge Base with all required properties set.

---

## Workflow Overview

**Input:** Markdown content (knowledge file) + optional target department
**Output:** Notion page URL + confirmation message
**Trigger:** Manual (called by assistants or users)

---

## Workflow Steps

### Step 1: Parse Input

**Action:** Extract markdown content and metadata

**Input Variables:**

- `markdown_content` (required): Full markdown content of knowledge file
- `target_department` (optional): Department code (MK, CS, HR, BD, etc.) - if not provided, extract from frontmatter

**Process:**

1. Parse frontmatter from markdown content
2. Extract key fields:
    - File-Type (should be "Knowledge")
    - Department (e.g., "MK (Marketing)")
    - Topic (e.g., "Deep Research Report Structure")
    - Description
    - Last-Updated (date)
3. Extract filename from Topic or generate from pattern: `KNW_[Dept]_[Topic]_[Date].md`
4. Validate required fields are present

**Output:**

- `file_type`: Extracted File-Type
- `department`: Extracted Department code (e.g., "MK")
- `department_full`: Full department name (e.g., "MK (Marketing)")
- `topic`: Extracted Topic
- `description`: Extracted Description
- `last_updated`: Extracted Last-Updated date
- `filename`: Generated or extracted filename
- `content_body`: Markdown content without frontmatter

**Error Handling:**

- If frontmatter missing: Return error "Frontmatter not found. Please ensure markdown file includes frontmatter with File-Type, Department, Topic, Description, Last-Updated."
- If required fields missing: Return error "Missing required field: [field_name]"

---

### Step 2: Determine Notion Location

**Action:** Map department code to correct Notion database location

**Input:** `department` (from Step 1)

**Mapping:**

- `System` → `XBTO AI/1_Knowledge Base/All_System/`
- `BU` → `XBTO AI/1_Knowledge Base/BU_Business/`
- `MK` → `XBTO AI/1_Knowledge Base/MK_Marketing/`
- `CS` → `XBTO AI/1_Knowledge Base/CS_Client-Services/`
- `HR` → `XBTO AI/1_Knowledge Base/HR_People-and-Culture/`
- `BD` → `XBTO AI/1_Knowledge Base/BD_Business-Development/`
- `RC` → `XBTO AI/1_Knowledge Base/RC_Research-and-Compliance/`
- `IP` → `XBTO AI/1_Knowledge Base/IP_Individual-Productivity/`

**Output:**

- `notion_database_path`: Full path to target Notion database

**Error Handling:**

- If department not recognized: Return error "Unknown department code: [department]. Valid codes: System, BU, MK, CS, HR, BD, RC, IP."

---

### Step 3: Create Notion Page

**Action:** Create new Notion page in target database with markdown content

**Input:**

- `notion_database_path` (from Step 2)
- `filename` (from Step 1)
- `content_body` (from Step 1)

**Notion API Call:**

- **Endpoint:** Create page in database
- **Database:** Use `notion_database_path` to locate correct database
- **Page Title:** Use `filename` (e.g., "KNW_MK_Deep-Research-Report-Structure_2025-12-05")
- **Page Content:** Convert `content_body` markdown to Notion blocks

**Notion Block Conversion:**

- Markdown headers (##) → Notion heading blocks
- Markdown lists → Notion bulleted/numbered list blocks
- Markdown code blocks → Notion code blocks
- Markdown tables → Notion table blocks
- Markdown bold/italic → Notion rich text formatting

**Output:**

- `notion_page_id`: ID of created Notion page
- `notion_page_url`: URL of created Notion page

**Error Handling:**

- If Notion API fails: Return error "Failed to create Notion page: [error_message]"
- If database not found: Return error "Notion database not found at path: [notion_database_path]"

---

### Step 4: Set Notion Properties

**Action:** Set all required Notion page properties

**Input:**

- `notion_page_id` (from Step 3)
- `file_type` (from Step 1)
- `department_full` (from Step 1)
- `topic` (from Step 1)
- `description` (from Step 1)
- `last_updated` (from Step 1)

**Notion Properties to Set:**

- **File-Type:** `file_type` (e.g., "Knowledge")
- **Department:** `department_full` (e.g., "MK (Marketing)")
- **Topic:** `topic` (e.g., "Deep Research Report Structure")
- **Description:** `description`
- **Last-Updated:** `last_updated` (date format: YYYY-MM-DD)
- **Status:** "Active" (default)

**Notion API Call:**

- **Endpoint:** Update page properties
- **Page ID:** `notion_page_id`
- **Properties:** Set all properties listed above

**Output:**

- `properties_set`: Confirmation that properties were set successfully

**Error Handling:**

- If property update fails: Return error "Failed to set Notion properties: [error_message]"

---

### Step 5: Generate Confirmation

**Action:** Generate confirmation message with Notion page URL

**Input:**

- `notion_page_url` (from Step 3)
- `filename` (from Step 1)
- `notion_database_path` (from Step 2)

**Output Message:**

```
✅ Knowledge file successfully uploaded to Notion!

📄 File: [filename]
📍 Location: [notion_database_path]
🔗 Notion URL: [notion_page_url]

Properties Set:
- File-Type: Knowledge
- Department: [department_full]
- Topic: [topic]
- Last-Updated: [last_updated]
- Status: Active

Next Steps:
1. Review the Notion page to ensure formatting is correct
2. The file will be synced to Cassidy automatically via Notion → Cursor → Cassidy sync
3. Verify the file appears in Cassidy Knowledge Base (may take a few minutes)

```

**Output:**

- `confirmation_message`: Full confirmation message
- `notion_page_url`: Notion page URL (for easy access)

---

## Workflow Configuration

### Trigger Settings

**Trigger Type:** Manual (called by assistants or users)

**Input Fields:**

1. **Markdown Content** (required, text area):
    - Label: "Markdown Content"
    - Placeholder: "Paste full markdown content including frontmatter..."
    - Validation: Must include frontmatter with required fields
2. **Target Department** (optional, dropdown):
    - Label: "Target Department (optional - will extract from frontmatter if not provided)"
    - Options: System, BU, MK, CS, HR, BD, RC, IP
    - Default: Extract from frontmatter

### Output Settings

**Success Output:**

- Confirmation message (formatted text)
- Notion page URL (clickable link)

**Error Output:**

- Error message (formatted text)
- Suggested resolution steps

---

## Integration Requirements

### Notion Integration

**Required Permissions:**

- Read access to XBTO AI workspace
- Write access to Knowledge Base databases
- Update page properties

**API Token:**

- Use Cassidy's Notion integration (if available)
- Or provide Notion API token with required permissions

**Database IDs:**

- Workflow needs access to all Knowledge Base database IDs
- Map department codes to database IDs in Step 2

---

## Testing Checklist

Before deploying, test with:

1. **Valid Knowledge File (MK Department):**
    - Input: Complete markdown with frontmatter
    - Expected: Notion page created in MK_Marketing database with all properties set
2. **Valid Knowledge File (System Department):**
    - Input: Complete markdown with frontmatter
    - Expected: Notion page created in All_System database with all properties set
3. **Missing Frontmatter:**
    - Input: Markdown without frontmatter
    - Expected: Error message "Frontmatter not found..."
4. **Invalid Department Code:**
    - Input: Markdown with department "XX"
    - Expected: Error message "Unknown department code: XX..."
5. **Notion API Failure:**
    - Input: Valid markdown, but Notion API unavailable
    - Expected: Error message "Failed to create Notion page..."

---

## Usage Examples

### Example 1: Upload Knowledge File from KAB Assistant

**User (to KAB):** "Upload the Deep Research Report Structure knowledge file to Notion"

**KAB Response:**

```
I'll upload the knowledge file to Notion using the Knowledge File to Notion Uploader workflow.

[Triggers workflow with markdown_content]

✅ Knowledge file successfully uploaded to Notion!

📄 File: KNW_MK_Deep-Research-Report-Structure_2025-12-05.md
📍 Location: XBTO AI/1_Knowledge Base/MK_Marketing/
🔗 Notion URL: <https://notion.so/>...

The file will be synced to Cassidy automatically. You can now reference it in the Deep Topic Research Assistant instructions.

```

### Example 2: Manual Upload via Workflow

**User (in Cassidy Workflows):**

1. Opens "Knowledge File to Notion Uploader" workflow
2. Pastes markdown content in "Markdown Content" field
3. Clicks "Run Workflow"
4. Receives confirmation with Notion URL

---

## Maintenance Notes

### When to Update This Workflow

1. **New Department Added:**
    - Update Step 2 mapping with new department code and Notion path
2. **Notion Database Structure Changes:**
    - Update Step 4 property names if Notion properties change
3. **New Required Fields:**
    - Update Step 1 parsing logic to extract new fields
    - Update Step 4 to set new properties

### Monitoring

**Success Rate:** Track workflow success rate (target: >95%)
**Error Types:** Monitor common errors and improve error handling
**Performance:** Track average execution time (target: <30 seconds)

---

## Advanced Features (Optional)

### Feature 1: Batch Upload

**Enhancement:** Allow multiple knowledge files to be uploaded at once

**Implementation:**

- Accept array of markdown contents
- Loop through each file and execute Steps 1-5
- Return array of confirmation messages

### Feature 2: Auto-Sync Trigger

**Enhancement:** Automatically trigger Cassidy knowledge base sync after upload

**Implementation:**

- Add Step 6: Trigger Cassidy sync API
- Wait for sync confirmation
- Include sync status in confirmation message

### Feature 3: Duplicate Detection

**Enhancement:** Check if file already exists before creating

**Implementation:**

- Add Step 1.5: Search Notion database for existing page with same filename
- If found: Ask user "File already exists. Overwrite or create new version?"
- If overwrite: Update existing page instead of creating new

---

## Workflow Prompt Summary

**Purpose:** Automate knowledge file upload from markdown to Notion with correct location and properties

**Steps:**

1. Parse markdown frontmatter and content
2. Determine Notion database location based on department
3. Create Notion page with markdown content
4. Set all required Notion properties
5. Generate confirmation message with URL

**Key Benefits:**

- ✅ Eliminates manual copy-paste to Notion
- ✅ Ensures consistent property formatting
- ✅ Reduces errors (wrong location, missing properties)
- ✅ Saves time (30 seconds vs. 5 minutes manual)
- ✅ Enables automation (assistants can trigger workflow)

---

**End of Workflow Prompt**