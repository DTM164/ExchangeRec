**File-Type**: Deployment Guide

**Purpose**: Step-by-step instructions for deploying CS Assistant and workflows in Cassidy

**Date**: 2025-12-11

**Status**: Ready for Use

# CS Assistant Deployment Guide

**Purpose:** Complete step-by-step instructions for creating the CS Assistant and both workflows in Cassidy.

**Time Required:** ~30-45 minutes

**Prerequisites:**
- ✅ Cassidy account (active)
- ✅ HubSpot integration connected
- ✅ Gmail integration connected (support@xbto.com authorized)
- ✅ GPT-4o access (for Workflow 1 classification)
- ✅ Claude 4.5 Sonnet access (for CS Assistant)
- ✅ Knowledge files uploaded to Cassidy (see Step 1)

---

## Step 1: Upload Knowledge Files to Cassidy

**Before creating the assistant, upload all knowledge files:**

### Files to Upload:

1. **System Collection:**
   - `KNW_System_Communication-and-Behavior-Standards.md` (if not already uploaded)

2. **CS Knowledge Base Collection (Create if doesn't exist):**
   - `KNW_CS_Communication-Style-Guide_2025-12-09.md`
   - `KNW_CS_Issue-Classification-Guide_2025-12-09.md`
   - `KNW_CS_Escalation-Writing-Rules_2025-12-09.md`
   - `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md` (placeholder - OK for now)
   - `KNW_CS_Email-Resolution-Templates_2025-12-09.md` (placeholder - OK for now)

**How to Upload:**
1. Go to Cassidy → Knowledge Base
2. Create collection "CS Knowledge Base" (if doesn't exist)
3. Upload all 5 CS knowledge files
4. Verify all files are indexed (check file count)

**Note:** Placeholder template files are fine for now. CS Assistant will work with Communication Style Guide and Issue Classification Guide. Templates will improve quality when added later.

---

## Step 2: Create CS Assistant

### 2.1 Basic Settings

1. **Navigate to Cassidy:**
   - Go to your Cassidy workspace
   - Click "Create Assistant" or "+ New Assistant"

2. **Select Assistant Type:**
   - Choose "Create a blank assistant (advanced)" 
   - ⚠️ **NOT** "Create a Custom Assistant" or templates

3. **Assistant Name:**
   - Enter: `CS Assistant`

4. **Assistant Description:**
   - Enter: `Junior CS assistant that drafts resolution emails for XBTO support tickets. Uses CS communication style and templates to generate personalized resolution emails.`

5. **Assistant Icon:**
   - Customize (optional - choose relevant icon)

### 2.2 Model Configuration

1. **Base Model:**
   - Select: **Claude 4.5 Sonnet**
   - **Rationale:** Procedural compliance + structured output + strict citation requirements. Sonnet excels at "structured reasoning within constraints."

2. **Temperature:**
   - Set to: **0.3**
   - **Rationale:** Low temperature ensures strict adherence to CS communication style (no creative interpretation). Ensures consistency and reduces risk of policy invention.

3. **Advanced Model Settings:**
   - Leave defaults (unless you have specific requirements)

### 2.3 Instructions

1. **Open Instructions File:**
   - File: `Instructions_Cassidy_CS_Client-Services_Assistant_v1_2025-12-09.md`
   - Location: `XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy/`

2. **Copy Instructions:**
   - Copy the ENTIRE content (from line 1 to end)
   - **Important:** Remove the frontmatter (lines 1-11) when pasting into Cassidy
   - Start with "## Your Role" section

3. **Paste into Cassidy:**
   - Paste into the Instructions field
   - Verify character count: ~13,000 characters (well under 24K limit)

### 2.4 Knowledge Base

1. **Select Collections:**
   - Enable: **System** collection
   - Enable: **CS Knowledge Base** collection (the one you created in Step 1)

2. **Search Mode:**
   - Select: **Smart Search** (Recommended)

3. **Verify Files:**
   - Check that all 5 CS knowledge files appear
   - Check that System standards file appears

### 2.5 Tools

1. **Active Tools:**
   - **None** (CS Assistant only drafts emails, doesn't send them)
   - Leave all tools disabled

2. **Available Tools (Not Enabled):**
   - Web Search: Not needed
   - Data Analysis: Not needed
   - Image Generation: Not needed
   - Workflows: Not needed initially

### 2.6 Folder & Permissions

1. **Folder:**
   - Create or select: **Client Services** folder

2. **Permissions:**
   - Add: **Chloe Depolla** (CS Lead)
   - Set appropriate access level

### 2.7 Save & Test

1. **Save Assistant:**
   - Click "Save" or "Create Assistant"

2. **Test Assistant:**
   - Test with sample prompt:
   ```
   Draft a resolution email for this ticket:
   
   Ticket ID: TEST-001
   Issue Type: Fiat Deposit Missing
   Client: John Smith
   Amount: $50,000 USD
   Resolution: Deposit credited to account, bank reference mismatch corrected
   ```

3. **Verify Output:**
   - Check that email draft follows CS communication style
   - Check that specific details are included
   - Check that structure is scannable (short paragraphs, whitespace)

**✅ Assistant Created!**

---

## Step 3: Create Workflow 1 - Auto-Acknowledge & Route

### 3.1 Create Workflow

1. **Navigate to Workflows:**
   - Go to Cassidy → Workflows
   - Click "Create Workflow"

2. **Workflow Name:**
   - Enter: `CS Auto-Acknowledge and Route`

3. **Description:**
   - Enter: `Automatically classify support emails, update HubSpot, send acknowledgment to client, and route to internal teams`

### 3.2 Step 1: HubSpot Trigger

1. **Add Step:**
   - Click "Add Step" → "HubSpot" → "Ticket Created"

2. **Configure Trigger:**
   - **Pipeline:** Select "Support - XBTO"
   - **Ticket Status:** Select "New"
   - **Trigger Condition:** Any new ticket created in this pipeline

3. **Extract Variables:**
   - Ticket ID → Store as `ticket_id`
   - Ticket Subject → Store as `ticket_subject`
   - Ticket Description → Store as `ticket_description`
   - Contact Email → Store as `contact_email`
   - Contact Name → Store as `contact_name`
   - Ticket Created Date → Store as `ticket_created_date`

### 3.3 Step 2: Classify Email (GPT-4o)

1. **Add Step:**
   - Click "Add Step" → "Generate Text" → "GPT-4o"

2. **Configure Model:**
   - Model: **GPT-4o**
   - Temperature: **0.3** (for consistent classification)

3. **Prompt:**
   - Open file: `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md`
   - Copy the prompt from "Step 2: Classify Email Using GPT-4o" section (lines 84-161)
   - Replace `{ticket_subject}` and `{ticket_description}` with actual variables from Step 1

4. **Output:**
   - Store entire JSON response as variable: `classification`

5. **Parse JSON:**
   - Extract fields into individual variables:
     - `classification.issue_type` → `issue_type`
     - `classification.priority` → `priority`
     - `classification.resolution_status` → `resolution_status`
     - `classification.escalation_needed` → `escalation_needed`
     - `classification.internal_email_to` → `internal_email_to`
     - `classification.fiat_or_crypto` → `fiat_or_crypto`
     - `classification.currencies` → `currencies`
     - `classification.transaction_details` → `transaction_details`
     - `classification.confidence_score` → `confidence_score`
     - `classification.notes` → `notes`

6. **Error Handling:**
   - If invalid JSON → Default to "General Inquiries", Priority "Low", escalation_needed = false
   - If confidence_score < 0.7 → Add note "Low confidence classification - manual review recommended"

### 3.4 Step 3: Update HubSpot Record

1. **Add Step:**
   - Click "Add Step" → "HubSpot" → "Update Record"

2. **Configure:**
   - **Record Type:** Ticket
   - **Record ID:** `{ticket_id}` (from Step 1)

3. **Properties to Update:**
   - Issue Type: `{issue_type}`
   - Priority: `{priority}`
   - Resolution Status: `{resolution_status}`
   - Ticket Status: (keep as "New" or update based on classification)
   - Fiat or Crypto: `{fiat_or_crypto}`
   - Currencies: `{currencies}`

4. **Error Handling:**
   - **Continue on failure:** Yes (workflow must continue even if HubSpot update fails)
   - Log error but don't stop workflow

### 3.5 Step 4: Send Internal Email (Conditional)

1. **Add Step:**
   - Click "Add Step" → "Send Email" → "Gmail"

2. **Add Condition:**
   - Only execute if `{escalation_needed}` = true
   - If false → Skip this step entirely

3. **Configure Email:**
   - **From:** support@xbto.com
   - **To:** `{internal_email_to}` (from Step 2)
   - **Subject:** `{priority_emoji} {issue_type} - {contact_name}`
   
   **Priority Emoji Mapping:**
   - Urgent → 🚨
   - High → 🔴
   - Medium → 🟡
   - Low → 🟢

4. **Email Body:**
   - Copy from workflow specification file (lines 228-252)
   - Replace variables: `{issue_type}`, `{contact_name}`, `{contact_email}`, `{transaction_details}`, `{priority}`, `{ticket_id}`, `{expected_update_date}`

5. **Error Handling:**
   - **Continue on failure:** Yes (client acknowledgment is more important)
   - Log error but don't stop workflow

### 3.6 Step 5: Send Client Acknowledgment

1. **Add Step:**
   - Click "Add Step" → "Send Email" → "Gmail"

2. **Configure Email:**
   - **From:** support@xbto.com
   - **To:** `{contact_email}` (from Step 1)
   - **Reply-To:** support@xbto.com
   - **Subject:** Re: `{ticket_subject}`

3. **Email Body (Generic V1.0):**
   ```
   Hello {contact_name},
   
   Thank you for contacting XBTO Support.
   
   We've received your request and our team is reviewing it. You'll receive an update within 24-48 hours.
   
   If you need immediate assistance, please reply to this email.
   
   Best regards,
   XBTO Client Services Team
   ```

4. **Variable Substitution:**
   - `{contact_name}` → Use first name only (e.g., "John" not "John Smith")
   - If `{contact_name}` is empty → Use "there" (e.g., "Hello there,")

5. **Error Handling:**
   - **Retry on failure:** Yes (retry up to 3 times)
   - **Alert on failure:** Yes (this is CRITICAL - create alert for manual follow-up)
   - If all retries fail → Stop workflow and alert

### 3.7 Save & Test Workflow

1. **Save Workflow:**
   - Click "Save" or "Create Workflow"

2. **Test Workflow:**
   - Create test ticket in HubSpot (in "Support - XBTO" pipeline)
   - Verify workflow triggers
   - Check classification accuracy
   - Verify HubSpot properties updated
   - Verify internal email sent (if escalation needed)
   - Verify client acknowledgment sent

3. **Test Scenarios:**
   - High-priority fiat deposit missing (should escalate to shane.patten@xbto.com)
   - Medium-priority 2FA reset (no escalation, CS handles)
   - High-priority crypto withdrawal (should escalate to compliance@xbto.com AND engineering@xbto.com)

**✅ Workflow 1 Created!**

---

## Step 4: Create Workflow 2 - Draft Resolution Email

### 4.1 Create Workflow

1. **Navigate to Workflows:**
   - Go to Cassidy → Workflows
   - Click "Create Workflow"

2. **Workflow Name:**
   - Enter: `CS Draft Resolution Email`

3. **Description:**
   - Enter: `Draft resolution email for support ticket after issue is resolved`

### 4.2 Step 1: Manual Trigger

1. **Add Step:**
   - Click "Add Step" → "Manual Trigger"

2. **Configure Input:**
   - **Input Field:** Ticket ID (text field)
   - **Label:** "Enter HubSpot Ticket ID"
   - **Required:** Yes

3. **Store Variable:**
   - Ticket ID → Store as `ticket_id`

### 4.3 Step 2: Look Up HubSpot Record

1. **Add Step:**
   - Click "Add Step" → "HubSpot" → "Look Up Record"

2. **Configure:**
   - **Record Type:** Ticket
   - **Record ID:** `{ticket_id}` (from Step 1)

3. **Properties to Retrieve:**
   - Ticket Subject → `ticket_subject`
   - Ticket Description → `ticket_description`
   - Issue Type → `issue_type`
   - Priority → `priority`
   - Resolution Status → `resolution_status`
   - Fiat or Crypto → `fiat_or_crypto`
   - Currencies → `currencies`
   - Ticket Status → `ticket_status`
   - Contact Email → `contact_email`
   - Contact Name → `contact_name`
   - Ticket Notes → `ticket_notes` (resolution details)
   - Ticket Created Date → `ticket_created_date`
   - Last Modified Date → `last_modified_date`

4. **Error Handling:**
   - If ticket not found → Display error: "Ticket ID {ticket_id} not found. Please verify the ticket ID and try again."
   - Stop workflow if ticket not found

### 4.4 Step 3: Call CS Assistant

1. **Add Step:**
   - Click "Add Step" → "Call Assistant"

2. **Configure:**
   - **Assistant:** Select "CS Assistant" (created in Step 2)

3. **Input Prompt:**
   - Copy from workflow specification file (lines 108-143)
   - Replace all variables with actual values from Step 2:
     - `{ticket_id}`, `{issue_type}`, `{priority}`, `{contact_name}`, `{contact_email}`, `{ticket_subject}`, `{ticket_description}`, `{fiat_or_crypto}`, `{currencies}`, `{ticket_notes}`

4. **Output:**
   - Store email draft as variable: `email_draft`

5. **Error Handling:**
   - If CS Assistant returns "[NEED MORE INFORMATION]" → Display to Chloe with list of missing information
   - If CS Assistant fails → Display error: "Unable to generate draft. Please draft manually or try again."

### 4.5 Step 4: Request Approval

1. **Add Step:**
   - Click "Add Step" → "Request Approval" or "Human Review"

2. **Configure Display:**
   - **Title:** "Resolution Email Draft"
   - **Content:** Display ticket info and email draft:
     ```
     Ticket: {ticket_id} - {ticket_subject}
     Client: {contact_name} ({contact_email})
     Issue Type: {issue_type}
     
     Email Draft:
     {email_draft}
     ```

3. **Approval Options:**
   - **Approve & Send** → `approval_status` = "approved"
   - **Edit Draft** → Allow inline editing, store as `email_draft_edited`, `approval_status` = "approved"
   - **Reject** → `approval_status` = "rejected", stop workflow

### 4.6 Step 5: Send Email (Conditional)

1. **Add Step:**
   - Click "Add Step" → "Send Email" → "Gmail"

2. **Add Condition:**
   - Only execute if `{approval_status}` = "approved"
   - If rejected → Skip this step

3. **Configure Email:**
   - **From:** support@xbto.com OR chloe.depolla@xbto.com (Chloe's preference)
   - **To:** `{contact_email}` (from Step 2)
   - **Reply-To:** support@xbto.com
   - **Subject:** Re: `{ticket_subject}`
   - **Body:** `{email_draft}` (or `{email_draft_edited}` if Chloe edited)

4. **Error Handling:**
   - **Retry on failure:** Yes (retry up to 3 times)
   - **Alert on failure:** Yes (display error to Chloe)

### 4.7 Step 6: Update HubSpot Record

1. **Add Step:**
   - Click "Add Step" → "HubSpot" → "Update Record"

2. **Configure:**
   - **Record Type:** Ticket
   - **Record ID:** `{ticket_id}` (from Step 1)

3. **Properties to Update:**
   - Ticket Status: "Closed"
   - Resolution Status: "Resolved"

4. **Error Handling:**
   - **Continue on failure:** Yes (email already sent, HubSpot update is not critical)
   - Log warning but don't stop workflow

### 4.8 Save & Test Workflow

1. **Save Workflow:**
   - Click "Save" or "Create Workflow"

2. **Test Workflow:**
   - Invoke workflow manually with test ticket ID
   - Verify HubSpot lookup works
   - Verify CS Assistant generates draft
   - Verify approval step works
   - Verify email sends (if approved)
   - Verify HubSpot ticket closes

3. **Test Scenarios:**
   - Fiat deposit resolved (should draft resolution email)
   - Platform bug fixed (should draft resolution email)
   - 2FA reset complete (should draft resolution email)
   - Request declined (should draft decline email)

**✅ Workflow 2 Created!**

---

## Step 5: Final Validation

### 5.1 Test Complete Flow

1. **Test End-to-End:**
   - Send test email to support@xbto.com
   - Verify Workflow 1 triggers automatically
   - Verify classification works
   - Verify acknowledgment sent
   - Resolve issue internally
   - Invoke Workflow 2 manually
   - Verify resolution email drafted
   - Verify email sent after approval

### 5.2 Verify Integrations

1. **HubSpot:**
   - Verify tickets are created automatically
   - Verify properties are updated correctly
   - Verify ticket status changes work

2. **Gmail:**
   - Verify emails send from support@xbto.com
   - Verify emails thread correctly
   - Verify reply-to works

3. **CS Assistant:**
   - Verify knowledge files are accessible
   - Verify instructions are followed
   - Verify email drafts match CS style

### 5.3 Performance Check

1. **Workflow 1:**
   - Target: <60 seconds (ticket creation to acknowledgment sent)
   - Monitor: Classification accuracy, email send success rate

2. **Workflow 2:**
   - Target: <30 seconds (invocation to draft presented)
   - Monitor: Draft approval rate, email send success rate

---

## Next Steps

### Immediate:
- ✅ Assistant and workflows created
- ✅ Test with 10 sample tickets
- ✅ Refine based on test results

### Week 1:
- ⏭️ Monitor Workflow 1 performance
- ⏭️ Collect feedback from Chloe on Workflow 2 drafts
- ⏭️ Adjust classification prompt if needed

### Week 2:
- ⏭️ Deploy to production (if tests pass)
- ⏭️ Monitor for 3 days
- ⏭️ Collect feedback

### Future:
- ⏭️ Add email templates when Chloe provides examples
- ⏭️ Improve Workflow 1 with issue-specific acknowledgments
- ⏭️ Optimize CS Assistant based on Chloe's edits

---

## Troubleshooting

### Workflow 1 Not Triggering:
- Check HubSpot pipeline name matches exactly ("Support - XBTO")
- Check ticket status is "New"
- Verify HubSpot integration is connected

### Classification Errors:
- Review GPT-4o prompt for clarity
- Check confidence scores (if <0.7, review classification)
- Adjust prompt if patterns emerge

### Email Send Failures:
- Verify Gmail integration is connected
- Check support@xbto.com is authorized
- Verify email addresses are valid

### CS Assistant Drafts Poor Quality:
- Review Instructions file
- Check knowledge files are uploaded
- Verify Communication Style Guide is accessible
- Test with sample prompts

---

**Deployment Complete! 🚀**

**Last Updated:** 2025-12-11

