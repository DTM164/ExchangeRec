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

