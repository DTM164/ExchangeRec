## Multi-Chat Workflow Validation

### Proposed Workflow

1. **Chat 1 (Task 1)** → Generates competitive comparison → writes to Notion database. 2. **Chat 2 (Task 2)** → Generates comparator grid → writes to same Notion database. 3. **Chat 3 (Task 3)** → Reads Notion data from Tasks 1 & 2 → generates positioning delta report → updates Notion page.

### Can ChatGPT Read from Notion?

**✅ Yes — Required Endpoints**

- `GET /v1/pages/{page_id}` – page metadata.
- `GET /v1/blocks/{block_id}/children` – page content blocks.
- `POST /v1/databases/{database_id}/query` – database rows.
**Requirements**

- Notion API token configured.
- Pages/databases shared with integration.
- OpenAPI schema includes GET/query endpoints.
- IDs provided in instructions or prompt.
### Current Schema Gap

Existing schema only defined `POST /v1/pages` (write). To enable read workflows, add:

- `GET /v1/pages/{page_id}`
- `GET /v1/blocks/{block_id}/children`
- `POST /v1/databases/{database_id}/query`
### Validated Flow

| Step | Status | Notes | | --- | --- | --- | | Chat 1 writes to Notion | ✅ Works today | Uses `POST /v1/pages` | | Chat 2 writes second dataset | ✅ Works today | Same endpoint | | Chat 3 reads both datasets | ⚠️ Pending | Add read/query endpoints | | Chat 3 writes delta report | ✅ Works once read gap resolved | Use `POST /v1/pages` or `PATCH /v1/pages/{page_id}` |

### Actions Required

1. Extend OpenAPI schema with the three read endpoints. 2. Update project instructions to provide database IDs for Task 1/2 outputs and page ID for Task 3 output. 3. Test full workflow end-to-end.

### Alternative (Current) Workflow

- Chat 1 & 2 export markdown to project knowledge base.
- Chat 3 reads markdown instead of Notion.
- Drawback: manual uploads, Notion no longer single source of truth.
### Conclusion

User's three-chat workflow works as soon as the read endpoints exist. Once added, Chat 3 can pull Notion data programmatically and keep everything automated.

**Last Updated:** November 17, 2025

**Purpose:** How to build ChatGPT Actions for Notion integration

**Builds:** OpenAPI schemas for Notion API

## When to Use This

**Build ChatGPT Actions for:**

- Automating Notion page/database updates from copilot
- Reading Notion content in real-time
- Creating workflow integrations (e.g., CS Onboarding copilot creates client pages)
**Platform:** ChatGPT only (Gemini has limited Actions support)

---

## OpenAPI Schema Structure

**ChatGPT Actions require valid OpenAPI 3.0 or 3.1 schemas**

**Template:** ```yaml openapi: 3.1.0 info:   title: [Action Name]   description: [What this action does]   version: 1.0.0 servers:   - url: https://api.notion.com/v1 paths:   /pages:     post:       operationId: createPage       summary: Create a new Notion page       requestBody:         required: true         content:           application/json:             schema:               type: object               properties:                 parent:                   type: object                   properties:                     database_id:                       type: string                 properties:                   type: object       responses:         '200':           description: Page created successfully components:   securitySchemes:     NotionAuth:       type: http       scheme: bearer security:   - NotionAuth: [] ```

---

## Schema Validation Process

### Step 1: Start with Working Schema

**DON'T start from scratch. Always start from a working schema.**

**Where to find working schemas:**

- Brand Copilot (if it uses Notion Actions)
- ChatGPT best practices folder
- Notion API documentation examples
---

### Step 2: Validate Against Working Schema

**When schema fails, compare against working schema:**

1. Check `openapi` version (3.0.0 vs 3.1.0) 2. Check `servers` URL format 3. Check `requestBody` structure 4. Check `responses` format 5. Check `securitySchemes` authentication

**Common differences that break schemas:**

- Missing `required: true` on requestBody
- Wrong `type` for properties (object vs string)
- Missing security scheme reference
- Incorrect URL in servers
---

### Step 3: Test in ChatGPT Actions UI

**Don't trust validation alone. Test in ChatGPT:**

1. Paste schema into Actions editor 2. Run "Test" for each operation 3. Verify authentication works 4. Check actual API response

---

## Common Schema Errors & Fixes

### Error 1: `Invalid OpenAPI schema`

**Cause:** Syntax error or missing required field

**Fix:** 1. Validate JSON/YAML syntax 2. Check for required fields: `openapi`, `info`, `paths` 3. Compare against working schema

---

### Error 2: `Authentication failed`

**Cause:** Security scheme not configured correctly

**Fix:** ```yaml components:   securitySchemes:     NotionAuth:       type: http       scheme: bearer  # Notion uses Bearer token security:   - NotionAuth: [] ```

**In ChatGPT Actions UI:** Add Bearer token in Authentication tab

---

### Error 3: `400 Bad Request` when testing

**Cause:** Request body structure doesn't match Notion API expectations

**Fix:** 1. Check Notion API docs for required fields 2. Compare request body against working example 3. Verify property types (string, object, array)

---

### Error 4: `Parameter type mismatch`

**Cause:** Schema defines parameter as wrong type (e.g., string when Notion expects object)

**Fix:** Update schema to match Notion API docs exactly

---

## How We Fixed Brand Copilot Schema

**Problem:** Schema validation failed, couldn't identify issue

**Solution:** 1. Found working schema from another copilot 2. Compared line-by-line 3. Identified differences:    - Missing `required: true` on requestBody    - Wrong type for `parent` property    - Incorrect security scheme

**Result:** Fixed schema by aligning with working example

**Lesson:** Always start from working schema, don't build from scratch

---

## Notion API Essentials

### Authentication

**Type:** Bearer token **Header:** `Authorization: Bearer secret_...` **Get token:** Notion Integrations page

---

### Common Endpoints

**Create page:** ``` POST /v1/pages ```

**Update page:** ``` PATCH /v1/pages/{page_id} ```

**Query database:** ``` POST /v1/databases/{database_id}/query ```

**Get page:** ``` GET /v1/pages/{page_id} ```

---

### Page vs Database IDs

**Page ID:** `2ad9a0d5-9e49-8095-aa06-dc583ed5873f` **Database ID:** `1379a0d5-9e49-800b-82c7-c5a2178abc66`

**How to identify:**

- **Page URL:** `https://notion.so/xbto/Page-Name-{page_id}`
- **Database URL:** `https://notion.so/xbto/{database_id}?v={view_id}`
**Critical:** Use correct ID type for each API call

---

## ChatGPT Actions Setup

### Step 1: Create Action in ChatGPT

1. Go to ChatGPT Project 2. Click "Configure" → "Actions" 3. Click "Create new action" 4. Paste OpenAPI schema

---

### Step 2: Configure Authentication

1. Click "Authentication" tab 2. Select "API Key" or "OAuth" 3. For Notion: Select "Bearer" 4. Paste Notion integration token

---

### Step 3: Test Each Operation

1. Click "Test" next to each operation 2. Provide sample parameters 3. Verify response matches expectations 4. Check Notion to confirm changes applied

---

### Step 4: Enable in Copilot

1. In copilot Instructions, reference Actions 2. Example: "Use the createPage action to..." 3. Test with actual copilot conversation

---

## Pre-Flight Checklist

``` □ Starting from working schema (not building from scratch)? □ Notion integration token ready? □ Correct endpoint URLs (https://api.notion.com/v1)? □ Authentication configured (Bearer token)? □ Required fields included in request body? □ Property types match Notion API docs? ```

---

## Validation Checklist

``` □ Schema validates in ChatGPT Actions editor? □ All operations test successfully? □ Authentication works? □ Actual API calls create/update Notion pages correctly? □ Error responses handled gracefully? □ Copilot can successfully use Actions in conversation? ```

---

## Working Schema Template (Notion)

**Save this as starting point for all Notion Actions:**

```yaml openapi: 3.1.0 info:   title: Notion API Actions   description: Create and update Notion pages   version: 1.0.0 servers:   - url: https://api.notion.com/v1     description: Notion API paths:   /pages:     post:       operationId: createPage       summary: Create a new page in Notion       requestBody:         required: true         content:           application/json:             schema:               type: object               required:                 - parent                 - properties               properties:                 parent:                   type: object                   description: Parent page or database                   required:                     - database_id                   properties:                     database_id:                       type: string                       description: ID of parent database                 properties:                   type: object                   description: Page properties                 children:                   type: array                   description: Page content blocks                   items:                     type: object       responses:         '200':           description: Page created           content:             application/json:               schema:                 type: object         '400':           description: Bad request components:   securitySchemes:     BearerAuth:       type: http       scheme: bearer security:   - BearerAuth: [] ```

---

**When to update this playbook:**

- New Notion API endpoint added
- New schema error pattern discovered
- Better validation approach found
- ChatGPT Actions UI changes
**Related playbooks:**

- Playbook_Notion-Cursor-Sync.md (syncing files, different from Actions)
- Playbook_Platform-Selection.md (Actions only available in ChatGPT)
---

## Quick Reference

### ✅ Working Schema Pattern

```yaml openapi: 3.1.0 info:   title: [Name] — Notion API   version: "1.0.0" servers:   - url: https://api.notion.com paths:   /v1/databases/[ID]:     get:       operationId: getDatabaseSchema       parameters:         - name: Notion-Version           in: header           required: true           schema: { type: string }           example: "2022-06-28"       responses: { "200": { description: OK } }

  /v1/databases/[ID]/query:     post:       operationId: queryDatabase       parameters:         - name: Notion-Version           in: header           required: true           schema: { type: string }           example: "2022-06-28"       requestBody:         required: false         content:           application/json:             schema:               type: object               properties:                 filter: { type: object }                 page_size: { type: integer, example: 100 }       responses: { "200": { description: OK } } ```

### 🔑 Critical Rules

1. **Server URL**: `https://api.notion.com` (no `/v1`) 2. **Paths**: `/v1/databases/...` (yes `/v1`) 3. **Header**: Use `example: "2022-06-28"` (NOT `default`) 4. **IDs**: Hardcode in paths (NO `{database_id}` parameters) 5. **GET operations**: Always include for schema discovery 6. **Auth order**: Configure Bearer token BEFORE pasting schema

### 📋 Setup Checklist

- [ ] Create Notion integration (get API token)
- [ ] Share Notion databases/pages with integration
- [ ] Delete secondary data sources (if any)
- [ ] Extract database/page IDs from URLs
- [ ] Copy template schema
- [ ] Replace `[ID]` with actual IDs
- [ ] Configure Authentication (Bearer token) in ChatGPT
- [ ] Paste schema
- [ ] Test with "Read [database name]"
### 🐛 Common Errors

| Error | Fix | |-------|-----| | `Missing Notion-Version header` | Add header with `example` to ALL operations | | `404 database not found` | Verify ID, share database with integration | | `multiple_data_sources_for_database` | Delete secondary data sources in Notion | | `400 Invalid request URL` | Check server URL + path structure |

---

## Integration Setup

### Step 1: Create Notion Integration

1. Visit https://www.notion.so/my-integrations 2. Click **New integration** 3. Fill in name/logo/workspace 4. Submit and copy the **Internal Integration Token** (`secret_…` or `ntn_…`) 5. Store token securely

✅ Checkpoint: Token saved.

### Step 2: Get Page/Database IDs

**Database:** Copy the 32-character string from the database URL. **Page:** Copy the 32-character string at the end of the page URL. Use raw IDs (no dashes) for API calls.

### Step 3: Share Pages with Integration

For each page/database: 1. Open page → `⋮` menu → **Connections** → add integration 2. Repeat for every resource the agent must read/write

✅ Checkpoint: Integration appears under each page's connections.

### Step 4: Configure ChatGPT Project

**Method A (Recommended): Store config in Instructions**

```

## Notion Pages Configuration

**[Page/Database Name]**

- Database/Page ID: abc123...
- URL: https://www.notion.so/...
**Notion API Configuration**

- API Key: secret_abc123...
- When calling Notion:
  - Authorization: Bearer secret_abc123...   - Notion-Version: 2022-06-28   - Content-Type: application/json ```

Replace placeholders with real IDs/tokens (no quotes). Save instructions.

**Method B:** Provide IDs/Tokens inline with each prompt (less secure).

### Token Format Rules

- No quotes or brackets
- `Bearer` + single space + token
- Use token exactly as issued (`secret_…` vs `ntn_…`)
- Avoid trailing spaces
### Testing Integration

1. Prompt ChatGPT to create a test entry with database ID + token. 2. Confirm new row appears in Notion. 3. Prompt ChatGPT to update a page; verify content change.

### Troubleshooting

| Issue | Fix | |-------|-----| | 401 Unauthorized | Share page with integration; check token format | | 404 Not Found | Verify ID copy; ensure resource exists | | Entry missing | Confirm share + property names | | Token errors | Remove quotes, ensure single space after `Bearer` |

### Security Best Practices

- Never commit tokens to git
- Store secrets in password manager
- Rotate tokens if exposed
- Limit integration access to needed pages
- Use separate integrations per copilot if scopes differ
---

## Python Update Guide

### Prerequisites

- Python 3 installed
- Notion integration created (see Integration Setup above)
- Notion API token (from integration)
- Page/database ID (extracted from Notion URL)
- Page/database shared with integration
### Setup

**Step 1: Install Notion SDK** ```bash pip install notion-client ```

**Step 2: Set Environment Variables** ```bash export NOTION_API_KEY="your_secret_key_here" export NOTION_PAGE_ID="your_page_id_here" ``` Windows: ```cmd set NOTION_API_KEY=your_secret_key_here set NOTION_PAGE_ID=your_page_id_here ```

### Basic Script Template

```python import os from notion_client import Client

# Load environment variables

NOTION_API_KEY = os.getenv("NOTION_API_KEY") NOTION_PAGE_ID = os.getenv("NOTION_PAGE_ID")

if not NOTION_API_KEY or not NOTION_PAGE_ID:     print("Error: Set NOTION_API_KEY and NOTION_PAGE_ID environment variables")     exit(1)

# Initialize Notion client

notion = Client(auth=NOTION_API_KEY)

# Example: Update page title

notion.pages.update(     page_id=NOTION_PAGE_ID,     properties={         "title": [{"text": {"content": "Updated Title"}}]     } )

print("Successfully updated Notion page") ```

### Common Operations

**Update Page Title** ```python notion.pages.update(     page_id=NOTION_PAGE_ID,     properties={         "title": [{"text": {"content": "New Title"}}]     } ) ```

**Add Content to Page** ```python notion.blocks.children.append(     block_id=NOTION_PAGE_ID,     children=[{         "object": "block",         "type": "paragraph",         "paragraph": {             "rich_text": [{"type": "text", "text": {"content": "New content"}}]         }     }] ) ```

**Create Database Row** ```python notion.pages.create(     parent={"database_id": DATABASE_ID},     properties={         "Name": {"title": [{"text": {"content": "New Row"}}]},         "Status": {"select": {"name": "Active"}}     } ) ```

**Update Database Row** ```python notion.pages.update(     page_id=ROW_PAGE_ID,     properties={         "Status": {"select": {"name": "Completed"}}     } ) ```

**Clear Page Content** ```python existing_blocks = notion.blocks.children.list(block_id=NOTION_PAGE_ID) for block in existing_blocks.get("results", []):     notion.blocks.delete(block_id=block["id"]) ```

### Markdown to Notion Conversion

```python def markdown_to_blocks(content):     blocks = []     lines = content.split("\n")     for line in lines:         line = line.strip()         if line.startswith("---") or line.startswith("File-Type:"):             continue         if not line:             continue         if line.startswith("## "):             blocks.append({                 "object": "block",                 "type": "heading_2",                 "heading_2": {                     "rich_text": [{"type": "text", "text": {"content": line[3:].strip()}}]                 }             })         elif line.startswith("### "):             blocks.append({                 "object": "block",                 "type": "heading_3",                 "heading_3": {                     "rich_text": [{"type": "text", "text": {"content": line[4:].strip()}}]                 }             })         elif line.startswith("- "):             blocks.append({                 "object": "block",                 "type": "bulleted_list_item",                 "bulleted_list_item": {                     "rich_text": [{"type": "text", "text": {"content": line[2:]}}]                 }             })         else:             blocks.append({                 "object": "block",                 "type": "paragraph",                 "paragraph": {                     "rich_text": [{"type": "text", "text": {"content": line}}]                 }             })     return blocks ```

Chunk blocks into groups of 100 when appending: ```python chunk_size = 100 for i in range(0, len(blocks), chunk_size):     notion.blocks.children.append(         block_id=NOTION_PAGE_ID,         children=blocks[i:i + chunk_size]     ) ```

### API Limits & Best Practices

- **Block limit:** 100 blocks per request → batch writes
- **Rate limits:** Add delays between batches if needed
- **Error handling:** Wrap writes in try/except
---

## Multi-Chat Workflow Validation

### Proposed Workflow

1. **Chat 1 (Task 1)** → Generates competitive comparison → writes to Notion database. 2. **Chat 2 (Task 2)** → Generates comparator grid → writes to same Notion database. 3. **Chat 3 (Task 3)** → Reads Notion data from Tasks 1 & 2 → generates positioning delta report → updates Notion page.

### Can ChatGPT Read from Notion?

**✅ Yes — Required Endpoints**

- `GET /v1/pages/{page_id}` – page metadata.
- `GET /v1/blocks/{block_id}/children` – page content blocks.
- `POST /v1/databases/{database_id}/query` – database rows.
**Requirements**

- Notion API token configured.
- Pages/databases shared with integration.
- OpenAPI schema includes GET/query endpoints.
- IDs provided in instructions or prompt.
### Current Schema Gap

Existing schema only defined `POST /v1/pages` (write). To enable read workflows, add:

- `GET /v1/pages/{page_id}`
- `GET /v1/blocks/{block_id}/children`
- `POST /v1/databases/{database_id}/query`
### Validated Flow

| Step | Status | Notes | | --- | --- | --- | | Chat 1 writes to Notion | ✅ Works today | Uses `POST /v1/pages` | | Chat 2 writes second dataset | ✅ Works today | Same endpoint | | Chat 3 reads both datasets | ⚠️ Pending | Add read/query endpoints | | Chat 3 writes delta report | ✅ Works once read gap resolved | Use `POST /v1/pages` or `PATCH /v1/pages/{page_id}` |

### Actions Required

1. Extend OpenAPI schema with the three read endpoints. 2. Update project instructions to provide database IDs for Task 1/2 outputs and page ID for Task 3 output. 3. Test full workflow end-to-end.

### Alternative (Current) Workflow

- Chat 1 & 2 export markdown to project knowledge base.
- Chat 3 reads markdown instead of Notion.
- Drawback: manual uploads, Notion no longer single source of truth.
### Conclusion

User's three-chat workflow works as soon as the read endpoints exist. Once added, Chat 3 can pull Notion data programmatically and keep everything automated.

**Last Updated:** November 17, 2025

**Purpose:** How to build ChatGPT Actions for Notion integration

**Builds:** OpenAPI schemas for Notion API

## When to Use This

**Build ChatGPT Actions for:**

- Automating Notion page/database updates from copilot
- Reading Notion content in real-time
- Creating workflow integrations (e.g., CS Onboarding copilot creates client pages)
**Platform:** ChatGPT only (Gemini has limited Actions support)

---

## OpenAPI Schema Structure

**ChatGPT Actions require valid OpenAPI 3.0 or 3.1 schemas**

**Template:** ```yaml openapi: 3.1.0 info:   title: [Action Name]   description: [What this action does]   version: 1.0.0 servers:   - url: https://api.notion.com/v1 paths:   /pages:     post:       operationId: createPage       summary: Create a new Notion page       requestBody:         required: true         content:           application/json:             schema:               type: object               properties:                 parent:                   type: object                   properties:                     database_id:                       type: string                 properties:                   type: object       responses:         '200':           description: Page created successfully components:   securitySchemes:     NotionAuth:       type: http       scheme: bearer security:   - NotionAuth: [] ```

---

## Schema Validation Process

### Step 1: Start with Working Schema

**DON'T start from scratch. Always start from a working schema.**

**Where to find working schemas:**

- Brand Copilot (if it uses Notion Actions)
- ChatGPT best practices folder
- Notion API documentation examples
---

### Step 2: Validate Against Working Schema

**When schema fails, compare against working schema:**

1. Check `openapi` version (3.0.0 vs 3.1.0) 2. Check `servers` URL format 3. Check `requestBody` structure 4. Check `responses` format 5. Check `securitySchemes` authentication

**Common differences that break schemas:**

- Missing `required: true` on requestBody
- Wrong `type` for properties (object vs string)
- Missing security scheme reference
- Incorrect URL in servers
---

### Step 3: Test in ChatGPT Actions UI

**Don't trust validation alone. Test in ChatGPT:**

1. Paste schema into Actions editor 2. Run "Test" for each operation 3. Verify authentication works 4. Check actual API response

---

## Common Schema Errors & Fixes

### Error 1: `Invalid OpenAPI schema`

**Cause:** Syntax error or missing required field

**Fix:** 1. Validate JSON/YAML syntax 2. Check for required fields: `openapi`, `info`, `paths` 3. Compare against working schema

---

### Error 2: `Authentication failed`

**Cause:** Security scheme not configured correctly

**Fix:** ```yaml components:   securitySchemes:     NotionAuth:       type: http       scheme: bearer  # Notion uses Bearer token security:   - NotionAuth: [] ```

**In ChatGPT Actions UI:** Add Bearer token in Authentication tab

---

### Error 3: `400 Bad Request` when testing

**Cause:** Request body structure doesn't match Notion API expectations

**Fix:** 1. Check Notion API docs for required fields 2. Compare request body against working example 3. Verify property types (string, object, array)

---

### Error 4: `Parameter type mismatch`

**Cause:** Schema defines parameter as wrong type (e.g., string when Notion expects object)

**Fix:** Update schema to match Notion API docs exactly

---

## How We Fixed Brand Copilot Schema

**Problem:** Schema validation failed, couldn't identify issue

**Solution:** 1. Found working schema from another copilot 2. Compared line-by-line 3. Identified differences:    - Missing `required: true` on requestBody    - Wrong type for `parent` property    - Incorrect security scheme

**Result:** Fixed schema by aligning with working example

**Lesson:** Always start from working schema, don't build from scratch

---

## Notion API Essentials

### Authentication

**Type:** Bearer token **Header:** `Authorization: Bearer secret_...` **Get token:** Notion Integrations page

---

### Common Endpoints

**Create page:** ``` POST /v1/pages ```

**Update page:** ``` PATCH /v1/pages/{page_id} ```

**Query database:** ``` POST /v1/databases/{database_id}/query ```

**Get page:** ``` GET /v1/pages/{page_id} ```

---

### Page vs Database IDs

**Page ID:** `2ad9a0d5-9e49-8095-aa06-dc583ed5873f` **Database ID:** `1379a0d5-9e49-800b-82c7-c5a2178abc66`

**How to identify:**

- **Page URL:** `https://notion.so/xbto/Page-Name-{page_id}`
- **Database URL:** `https://notion.so/xbto/{database_id}?v={view_id}`
**Critical:** Use correct ID type for each API call

---

## ChatGPT Actions Setup

### Step 1: Create Action in ChatGPT

1. Go to ChatGPT Project 2. Click "Configure" → "Actions" 3. Click "Create new action" 4. Paste OpenAPI schema

---

### Step 2: Configure Authentication

1. Click "Authentication" tab 2. Select "API Key" or "OAuth" 3. For Notion: Select "Bearer" 4. Paste Notion integration token

---

### Step 3: Test Each Operation

1. Click "Test" next to each operation 2. Provide sample parameters 3. Verify response matches expectations 4. Check Notion to confirm changes applied

---

### Step 4: Enable in Copilot

1. In copilot Instructions, reference Actions 2. Example: "Use the createPage action to..." 3. Test with actual copilot conversation

---

## Pre-Flight Checklist

``` □ Starting from working schema (not building from scratch)? □ Notion integration token ready? □ Correct endpoint URLs (https://api.notion.com/v1)? □ Authentication configured (Bearer token)? □ Required fields included in request body? □ Property types match Notion API docs? ```

---

## Validation Checklist

``` □ Schema validates in ChatGPT Actions editor? □ All operations test successfully? □ Authentication works? □ Actual API calls create/update Notion pages correctly? □ Error responses handled gracefully? □ Copilot can successfully use Actions in conversation? ```

---

## Working Schema Template (Notion)

**Save this as starting point for all Notion Actions:**

```yaml openapi: 3.1.0 info:   title: Notion API Actions   description: Create and update Notion pages   version: 1.0.0 servers:   - url: https://api.notion.com/v1     description: Notion API paths:   /pages:     post:       operationId: createPage       summary: Create a new page in Notion       requestBody:         required: true         content:           application/json:             schema:               type: object               required:                 - parent                 - properties               properties:                 parent:                   type: object                   description: Parent page or database                   required:                     - database_id                   properties:                     database_id:                       type: string                       description: ID of parent database                 properties:                   type: object                   description: Page properties                 children:                   type: array                   description: Page content blocks                   items:                     type: object       responses:         '200':           description: Page created           content:             application/json:               schema:                 type: object         '400':           description: Bad request components:   securitySchemes:     BearerAuth:       type: http       scheme: bearer security:   - BearerAuth: [] ```

---

**When to update this playbook:**

- New Notion API endpoint added
- New schema error pattern discovered
- Better validation approach found
- ChatGPT Actions UI changes
**Related playbooks:**

- Playbook_Notion-Cursor-Sync.md (syncing files, different from Actions)
- Playbook_Platform-Selection.md (Actions only available in ChatGPT)
---

## Quick Reference

### ✅ Working Schema Pattern

```yaml openapi: 3.1.0 info:   title: [Name] — Notion API   version: "1.0.0" servers:   - url: https://api.notion.com paths:   /v1/databases/[ID]:     get:       operationId: getDatabaseSchema       parameters:         - name: Notion-Version           in: header           required: true           schema: { type: string }           example: "2022-06-28"       responses: { "200": { description: OK } }

  /v1/databases/[ID]/query:     post:       operationId: queryDatabase       parameters:         - name: Notion-Version           in: header           required: true           schema: { type: string }           example: "2022-06-28"       requestBody:         required: false         content:           application/json:             schema:               type: object               properties:                 filter: { type: object }                 page_size: { type: integer, example: 100 }       responses: { "200": { description: OK } } ```

### 🔑 Critical Rules

1. **Server URL**: `https://api.notion.com` (no `/v1`) 2. **Paths**: `/v1/databases/...` (yes `/v1`) 3. **Header**: Use `example: "2022-06-28"` (NOT `default`) 4. **IDs**: Hardcode in paths (NO `{database_id}` parameters) 5. **GET operations**: Always include for schema discovery 6. **Auth order**: Configure Bearer token BEFORE pasting schema

### 📋 Setup Checklist

- [ ] Create Notion integration (get API token)
- [ ] Share Notion databases/pages with integration
- [ ] Delete secondary data sources (if any)
- [ ] Extract database/page IDs from URLs
- [ ] Copy template schema
- [ ] Replace `[ID]` with actual IDs
- [ ] Configure Authentication (Bearer token) in ChatGPT
- [ ] Paste schema
- [ ] Test with "Read [database name]"
### 🐛 Common Errors

| Error | Fix | |-------|-----| | `Missing Notion-Version header` | Add header with `example` to ALL operations | | `404 database not found` | Verify ID, share database with integration | | `multiple_data_sources_for_database` | Delete secondary data sources in Notion | | `400 Invalid request URL` | Check server URL + path structure |

---

## Integration Setup

### Step 1: Create Notion Integration

1. Visit https://www.notion.so/my-integrations 2. Click **New integration** 3. Fill in name/logo/workspace 4. Submit and copy the **Internal Integration Token** (`secret_…` or `ntn_…`) 5. Store token securely

✅ Checkpoint: Token saved.

### Step 2: Get Page/Database IDs

**Database:** Copy the 32-character string from the database URL. **Page:** Copy the 32-character string at the end of the page URL. Use raw IDs (no dashes) for API calls.

### Step 3: Share Pages with Integration

For each page/database: 1. Open page → `⋮` menu → **Connections** → add integration 2. Repeat for every resource the agent must read/write

✅ Checkpoint: Integration appears under each page's connections.

### Step 4: Configure ChatGPT Project

**Method A (Recommended): Store config in Instructions**

```

## Notion Pages Configuration

**[Page/Database Name]**

- Database/Page ID: abc123...
- URL: https://www.notion.so/...
**Notion API Configuration**

- API Key: secret_abc123...
- When calling Notion:
  - Authorization: Bearer secret_abc123...   - Notion-Version: 2022-06-28   - Content-Type: application/json ```

Replace placeholders with real IDs/tokens (no quotes). Save instructions.

**Method B:** Provide IDs/Tokens inline with each prompt (less secure).

### Token Format Rules

- No quotes or brackets
- `Bearer` + single space + token
- Use token exactly as issued (`secret_…` vs `ntn_…`)
- Avoid trailing spaces
### Testing Integration

1. Prompt ChatGPT to create a test entry with database ID + token. 2. Confirm new row appears in Notion. 3. Prompt ChatGPT to update a page; verify content change.

### Troubleshooting

| Issue | Fix | |-------|-----| | 401 Unauthorized | Share page with integration; check token format | | 404 Not Found | Verify ID copy; ensure resource exists | | Entry missing | Confirm share + property names | | Token errors | Remove quotes, ensure single space after `Bearer` |

### Security Best Practices

- Never commit tokens to git
- Store secrets in password manager
- Rotate tokens if exposed
- Limit integration access to needed pages
- Use separate integrations per copilot if scopes differ
---

## Python Update Guide

### Prerequisites

- Python 3 installed
- Notion integration created (see Integration Setup above)
- Notion API token (from integration)
- Page/database ID (extracted from Notion URL)
- Page/database shared with integration
### Setup

**Step 1: Install Notion SDK** ```bash pip install notion-client ```

**Step 2: Set Environment Variables** ```bash export NOTION_API_KEY="your_secret_key_here" export NOTION_PAGE_ID="your_page_id_here" ``` Windows: ```cmd set NOTION_API_KEY=your_secret_key_here set NOTION_PAGE_ID=your_page_id_here ```

### Basic Script Template

```python import os from notion_client import Client

# Load environment variables

NOTION_API_KEY = os.getenv("NOTION_API_KEY") NOTION_PAGE_ID = os.getenv("NOTION_PAGE_ID")

if not NOTION_API_KEY or not NOTION_PAGE_ID:     print("Error: Set NOTION_API_KEY and NOTION_PAGE_ID environment variables")     exit(1)

# Initialize Notion client

notion = Client(auth=NOTION_API_KEY)

# Example: Update page title

notion.pages.update(     page_id=NOTION_PAGE_ID,     properties={         "title": [{"text": {"content": "Updated Title"}}]     } )

print("Successfully updated Notion page") ```

### Common Operations

**Update Page Title** ```python notion.pages.update(     page_id=NOTION_PAGE_ID,     properties={         "title": [{"text": {"content": "New Title"}}]     } ) ```

**Add Content to Page** ```python notion.blocks.children.append(     block_id=NOTION_PAGE_ID,     children=[{         "object": "block",         "type": "paragraph",         "paragraph": {             "rich_text": [{"type": "text", "text": {"content": "New content"}}]         }     }] ) ```

**Create Database Row** ```python notion.pages.create(     parent={"database_id": DATABASE_ID},     properties={         "Name": {"title": [{"text": {"content": "New Row"}}]},         "Status": {"select": {"name": "Active"}}     } ) ```

**Update Database Row** ```python notion.pages.update(     page_id=ROW_PAGE_ID,     properties={         "Status": {"select": {"name": "Completed"}}     } ) ```

**Clear Page Content** ```python existing_blocks = notion.blocks.children.list(block_id=NOTION_PAGE_ID) for block in existing_blocks.get("results", []):     notion.blocks.delete(block_id=block["id"]) ```

### Markdown to Notion Conversion

```python def markdown_to_blocks(content):     blocks = []     lines = content.split("\n")     for line in lines:         line = line.strip()         if line.startswith("---") or line.startswith("File-Type:"):             continue         if not line:             continue         if line.startswith("## "):             blocks.append({                 "object": "block",                 "type": "heading_2",                 "heading_2": {                     "rich_text": [{"type": "text", "text": {"content": line[3:].strip()}}]                 }             })         elif line.startswith("### "):             blocks.append({                 "object": "block",                 "type": "heading_3",                 "heading_3": {                     "rich_text": [{"type": "text", "text": {"content": line[4:].strip()}}]                 }             })         elif line.startswith("- "):             blocks.append({                 "object": "block",                 "type": "bulleted_list_item",                 "bulleted_list_item": {                     "rich_text": [{"type": "text", "text": {"content": line[2:]}}]                 }             })         else:             blocks.append({                 "object": "block",                 "type": "paragraph",                 "paragraph": {                     "rich_text": [{"type": "text", "text": {"content": line}}]                 }             })     return blocks ```

Chunk blocks into groups of 100 when appending: ```python chunk_size = 100 for i in range(0, len(blocks), chunk_size):     notion.blocks.children.append(         block_id=NOTION_PAGE_ID,         children=blocks[i:i + chunk_size]     ) ```

### API Limits & Best Practices

- **Block limit:** 100 blocks per request → batch writes
- **Rate limits:** Add delays between batches if needed
- **Error handling:** Wrap writes in try/except
---

## Multi-Chat Workflow Validation

### Proposed Workflow

1. **Chat 1 (Task 1)** → Generates competitive comparison → writes to Notion database. 2. **Chat 2 (Task 2)** → Generates comparator grid → writes to same Notion database. 3. **Chat 3 (Task 3)** → Reads Notion data from Tasks 1 & 2 → generates positioning delta report → updates Notion page.

### Can ChatGPT Read from Notion?

**✅ Yes — Required Endpoints**

- `GET /v1/pages/{page_id}` – page metadata.
- `GET /v1/blocks/{block_id}/children` – page content blocks.
- `POST /v1/databases/{database_id}/query` – database rows.
**Requirements**

- Notion API token configured.
- Pages/databases shared with integration.
- OpenAPI schema includes GET/query endpoints.
- IDs provided in instructions or prompt.
### Current Schema Gap

Existing schema only defined `POST /v1/pages` (write). To enable read workflows, add:

- `GET /v1/pages/{page_id}`
- `GET /v1/blocks/{block_id}/children`
- `POST /v1/databases/{database_id}/query`
### Validated Flow

| Step | Status | Notes | | --- | --- | --- | | Chat 1 writes to Notion | ✅ Works today | Uses `POST /v1/pages` | | Chat 2 writes second dataset | ✅ Works today | Same endpoint | | Chat 3 reads both datasets | ⚠️ Pending | Add read/query endpoints | | Chat 3 writes delta report | ✅ Works once read gap resolved | Use `POST /v1/pages` or `PATCH /v1/pages/{page_id}` |

### Actions Required

1. Extend OpenAPI schema with the three read endpoints. 2. Update project instructions to provide database IDs for Task 1/2 outputs and page ID for Task 3 output. 3. Test full workflow end-to-end.

### Alternative (Current) Workflow

- Chat 1 & 2 export markdown to project knowledge base.
- Chat 3 reads markdown instead of Notion.
- Drawback: manual uploads, Notion no longer single source of truth.
### Conclusion

User's three-chat workflow works as soon as the read endpoints exist. Once added, Chat 3 can pull Notion data programmatically and keep everything automated.

