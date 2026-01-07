# WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md

Last edited: December 9, 2025 3:41 PM
Last edited by: MC

**File-Type**: Workflow-Specification

**Workflow-Name**: CS Draft Resolution Email

**Owner**: CS Operations

**Last-Updated**: 2025-12-09

**Status**: Ready for Implementation

---

# Workflow: CS Draft Resolution Email

**Purpose:** When Chloe is ready to send a resolution email to a client (after issue has been resolved internally), this workflow retrieves the ticket context, calls the CS Assistant to draft a resolution email, and presents the draft for review before sending.

---

## Workflow Overview

**What this workflow does:**

When Chloe manually invokes this workflow (after an issue has been resolved internally):

1. Retrieves complete HubSpot ticket context
2. Calls CS Assistant to draft resolution email
3. Presents draft to Chloe for review
4. Sends email (if approved)
5. Updates HubSpot ticket status to "Closed"

**Trigger:** Manual (Chloe invokes when ready to send resolution)

**Total Steps:** 6

**Total Time:** ~15-30 seconds (draft generation)

**Human Involvement:** Required (Chloe reviews and approves draft before sending)

---

## Workflow Diagram (Visual Overview)

[Manual Trigger - Chloe Invokes]
↓
[Input: Ticket ID]
↓
[Look Up HubSpot Ticket]
↓
[Call CS Assistant - Draft Email]
↓
[Present Draft to Chloe]
↓
[Chloe Reviews: Approve/Edit/Reject]
↓
[If Approved: Send Email]
↓
[Update Ticket Status to "Closed"]
↓
[Workflow Complete]

javascript
Copy code

---

## Step-by-Step Workflow Instructions

### **Step 1: Manual Trigger - Chloe Invokes Workflow**

**Trigger Type:** Manual

**How Chloe Invokes:**

- **Option A:** From HubSpot ticket view (custom button: "Draft Resolution Email")
- **Option B:** From Cassidy interface (workflow selector)
- **Option C:** Via Slack command (if Slack integration available in future)

**Required Input:**

- **Ticket ID** (HubSpot ticket ID)

**Input Method:**

- If invoked from HubSpot → Ticket ID auto-populated
- If invoked from Cassidy → Chloe enters Ticket ID manually

**Output:** Workflow starts with `ticket_id` variable

---

### **Step 2: Look Up HubSpot Ticket**

**Action Type:** Look Up HubSpot Record

**Record Type:** Ticket

**Record ID:** `{ticket_id}` (from Step 1)

**Properties to Retrieve:**

| **Property Name** | **Store As Variable** | **Purpose** |
| --- | --- | --- |
| Ticket Subject | `ticket_subject` | Original email subject |
| Ticket Description | `ticket_description` | Original email body |
| Issue Type | `issue_type` | Classification from Workflow 1 |
| Priority | `priority` | High/Medium/Low |
| Resolution Status | `resolution_status` | Current status |
| Fiat or Crypto | `fiat_or_crypto` | Transaction type |
| Currencies | `currencies` | Currency mentioned |
| Ticket Status | `ticket_status` | Current pipeline stage |
| Contact Email | `contact_email` | Client's email |
| Contact Name | `contact_name` | Client's name |
| Ticket Notes | `ticket_notes` | All notes/comments on ticket |
| Ticket Created Date | `ticket_created_date` | When ticket was created |
| Last Modified Date | `last_modified_date` | Last update |

**Additional Context to Retrieve:**

- **Associated Contact:** Look up contact details (name, email, account ID)
- **Email Thread:** Retrieve all emails associated with this ticket (if available via HubSpot API)

**Error Handling:**

- If ticket not found → Display error: "Ticket ID {ticket_id} not found. Please verify the ticket ID and try again."
- If ticket retrieval fails → Display error: "Unable to retrieve ticket. Please try again or contact support."

**Output:** All ticket details stored as variables

---

### **Step 3: Call CS Assistant to Draft Resolution Email**

**Action Type:** Call Assistant

**Assistant:** CS Assistant

**Purpose:** Generate resolution email draft based on ticket context

**Input to CS Assistant:**

Provide complete context as a structured prompt:

Draft a resolution email for this support ticket.

Ticket Context:

Ticket ID: {ticket_id}
Issue Type: {issue_type}
Priority: {priority}
Client Name: {contact_name}
Client Email: {contact_email}
Original Email:
Subject: {ticket_subject}
Body: {ticket_description}

Transaction Details (if applicable):

Fiat or Crypto: {fiat_or_crypto}
Currencies: {currencies}
Ticket Notes (Resolution Details):
{ticket_notes}

Instructions:

Review the ticket context and resolution details
Select the appropriate resolution template based on {issue_type}
Draft a complete resolution email following CS communication style
Include all specific details (amounts, dates, transaction references)
Output ONLY the email draft (no commentary)
Output Format:
Return the complete email draft ready to send, including:

Greeting with client name
Resolution statement
Specific details
Next steps (if any)
Closing signature
javascript
Copy code

**CS Assistant Processing:**

- Reads ticket context
- Identifies issue type
- Selects appropriate resolution template
- Personalizes template with specific details
- Applies CS communication style
- Outputs complete email draft

**Output:** Store email draft as variable: `email_draft`

**Error Handling:**

- If CS Assistant returns "[NEED MORE INFORMATION]" → Display to Chloe with list of missing information
- If CS Assistant fails → Display error: "Unable to generate draft. Please draft manually or try again."

---

### **Step 4: Present Draft to Chloe for Review**

**Action Type:** Request Approval (Human-in-the-Loop)

**Display to Chloe:**

Resolution Email Draft

Ticket: {ticket_id} - {ticket_subject}
Client: {contact_name} ({contact_email})
Issue Type: {issue_type}

Email Draft:

{email_draft}

Actions:
[ Approve & Send ] [ Edit Draft ] [ Reject ]

javascript
Copy code

**Approval Options:**

**Option A: Approve & Send**

- Chloe approves draft as-is
- Workflow proceeds to Step 5 (send email)
- No edits needed

**Option B: Edit Draft**

- Chloe edits the draft in-line
- Edited draft stored as `email_draft_edited`
- Workflow proceeds to Step 5 with edited version

**Option C: Reject**

- Chloe rejects draft
- Workflow stops
- Chloe handles manually (drafts and sends from HubSpot or Gmail)

**Output:**

- If approved → `approval_status` = "approved", proceed to Step 5
- If edited → `approval_status` = "approved", `email_draft` = `email_draft_edited`, proceed to Step 5
- If rejected → `approval_status` = "rejected", workflow stops

---

### **Step 5: Send Resolution Email (If Approved)**

**Action Type:** Send Email (Gmail)

**Condition:** Only execute if `approval_status` = "approved"

**Email Configuration:**

**From:** [support@xbto.com](mailto:support@xbto.com) OR [chloe.depolla@xbto.com](mailto:chloe.depolla@xbto.com) (Chloe's preference)

**To:** `{contact_email}` (from Step 2)

**Reply-To:** [support@xbto.com](mailto:support@xbto.com)

**Subject:** Re: `{ticket_subject}`

**Email Body:** `{email_draft}` (or `{email_draft_edited}` if Chloe edited)

**Email Threading:**

- If possible, thread this email as a reply to the original email (use HubSpot email threading)
- This ensures the email appears in the same conversation thread in client's inbox

**Error Handling:**

- If email send fails → Display error: "Email send failed. Please send manually from HubSpot or Gmail."
- Retry up to 3 times if send fails
- If all retries fail → Log error and alert Chloe

**Output:** Email sent successfully

---

### **Step 6: Update HubSpot Ticket Status**

**Action Type:** Update HubSpot Record

**Record Type:** Ticket

**Record ID:** `{ticket_id}` (from Step 1)

**Properties to Update:**

| **Property Name** | **New Value** | **Notes** |
| --- | --- | --- |
| Ticket Status | "Closed" | Move ticket to closed stage |
| Resolution Status | "Resolved" | Mark as resolved |
| Last Modified Date | Current timestamp | Auto-updated by HubSpot |

**Optional: Add Note to Ticket**

- If custom API available (V2.0): Add note "Resolution email sent to client on [timestamp]"
- If custom API not available (V1.0): Skip this (email will appear in HubSpot email timeline automatically)

**Error Handling:**

- If HubSpot update fails → Log warning, but don't stop workflow
- Email has already been sent (most important step), so HubSpot update failure is not critical
- Chloe can manually close ticket in HubSpot if needed

**Output:** Ticket status updated to "Closed"

---

## Workflow Variables Summary

**Input Variables (from Manual Trigger):**

- `ticket_id` - HubSpot ticket ID (Chloe provides)

**Ticket Context Variables (from HubSpot Lookup):**

- `ticket_subject` - Original email subject
- `ticket_description` - Original email body
- `issue_type` - Classification category
- `priority` - High/Medium/Low
- `resolution_status` - Current status
- `fiat_or_crypto` - Transaction type
- `currencies` - Currency mentioned
- `ticket_status` - Current pipeline stage
- `contact_email` - Client's email
- `contact_name` - Client's name
- `ticket_notes` - Resolution details
- `ticket_created_date` - When ticket was created
- `last_modified_date` - Last update

**Draft Variables (from CS Assistant):**

- `email_draft` - Generated email draft
- `email_draft_edited` - Edited version (if Chloe edits)

**Approval Variables (from Human Review):**

- `approval_status` - "approved" / "rejected"

---

## Error Handling & Edge Cases

### **Edge Case 1: Ticket Not Found**

**Scenario:** Chloe enters invalid ticket ID

**Action:**

- Display error: "Ticket ID {ticket_id} not found. Please verify the ticket ID and try again."
- Workflow stops
- Chloe can re-invoke with correct ticket ID

---

### **Edge Case 2: CS Assistant Needs More Information**

**Scenario:** CS Assistant returns "[NEED MORE INFORMATION]" because resolution details are unclear

**Action:**

- Display to Chloe: "CS Assistant needs more information to draft email. Missing: [list of missing details]"
- Chloe can:
    - Add missing details to HubSpot ticket notes
    - Re-invoke workflow
    - OR draft email manually

---

### **Edge Case 3: Multiple Issues in One Ticket**

**Scenario:** Ticket contains multiple issues (e.g., missing deposit + 2FA reset)

**Action:**

- CS Assistant drafts email addressing all issues
- Uses "Multiple Issues" template structure
- Chloe reviews and edits if needed

---

### **Edge Case 4: Issue Partially Resolved**

**Scenario:** Issue is partially resolved but requires client action

**Action:**

- CS Assistant drafts email explaining what was resolved and what client needs to do next
- Uses "Partial Resolution" template structure
- Ticket status remains "Pending client Action" (not "Closed")

---

### **Edge Case 5: Issue Cannot Be Resolved (Decline Request)**

**Scenario:** Client's request must be declined (e.g., withdrawal to third-party account)

**Action:**

- CS Assistant drafts decline email with clear explanation and alternative options
- Uses "Request Declined" template structure
- Ticket status updated to "Closed" (issue resolved by declining)

---

## Testing Plan

**Before deploying to production, test with these scenarios:**

### **Test 1: Fiat Deposit Resolved**

**Setup:**

- Create test ticket: "Missing $50,000 USD deposit"
- Add resolution note: "Deposit credited to account, bank reference mismatch corrected"

**Expected Results:**

- CS Assistant drafts email using "Fiat Deposit Resolved" template
- Email includes: amount ($50,000 USD), bank details, resolution explanation
- Chloe reviews and approves
- Email sent to client
- Ticket status updated to "Closed"

---

### **Test 2: Platform Bug Fixed**

**Setup:**

- Create test ticket: "Dashboard error 500"
- Add resolution note: "Bug fixed by Engineering team on Dec 9, 2025"

**Expected Results:**

- CS Assistant drafts email using "Platform Bug Fixed" template
- Email includes: what was fixed, when it was fixed, how to verify
- Chloe reviews and approves
- Email sent to client
- Ticket status updated to "Closed"

---

### **Test 3: 2FA Reset Complete**

**Setup:**

- Create test ticket: "Lost phone, need 2FA reset"
- Add resolution note: "2FA reset complete"

**Expected Results:**

- CS Assistant drafts email using "2FA Reset Complete" template
- Email includes: confirmation of reset, instructions to set up 2FA again
- Chloe reviews and approves
- Email sent to client
- Ticket status updated to "Closed"

---

### **Test 4: Request Declined (Withdrawal to Third-Party Account)**

**Setup:**

- Create test ticket: "Withdraw to my friend's bank account"
- Add resolution note: "Cannot process - withdrawal to third-party account violates policy"

**Expected Results:**

- CS Assistant drafts email using "Request Declined" template
- Email includes: clear explanation, policy reference, alternative options
- Chloe reviews and approves
- Email sent to client
- Ticket status updated to "Closed"

---

### **Test 5: Chloe Edits Draft**

**Setup:**

- Create test ticket: "Refund request for $50 withdrawal fee"
- Add resolution note: "Refund processed"

**Expected Results:**

- CS Assistant drafts email using "Refund Processed" template
- Chloe edits draft (e.g., adds personal note)
- Edited draft sent to client
- Ticket status updated to "Closed"

---

## Workflow Invocation Methods

**Option A: HubSpot Custom Button (Recommended)**

**Setup:**

1. Create custom workflow action in HubSpot
2. Add button to ticket view: "Draft Resolution Email"
3. Button triggers Cassidy workflow with ticket ID auto-populated

**Benefits:**

- ✅ Seamless integration with HubSpot workflow
- ✅ Ticket ID auto-populated (no manual entry)
- ✅ One-click invocation

**Setup Required:**

- HubSpot workflow action configuration
- Cassidy webhook URL

---

**Option B: Cassidy Interface (Fallback)**

**Setup:**

1. Chloe opens Cassidy
2. Selects "CS Draft Resolution Email" workflow
3. Enters ticket ID manually
4. Workflow executes

**Benefits:**

- ✅ No HubSpot configuration needed
- ✅ Works immediately

**Drawbacks:**

- ❌ Manual ticket ID entry (prone to typos)
- ❌ Extra step (leave HubSpot, open Cassidy)

---

**Option C: Slack Command (Future - V2.0)**

**Setup:**

1. Chloe types `/draft-resolution [ticket-id]` in Slack
2. Workflow executes
3. Draft presented in Slack
4. Chloe approves/edits/rejects in Slack

**Benefits:**

- ✅ Fast invocation from Slack
- ✅ No need to switch tools

**Requirements:**

- Cassidy Enterprise (Slack integration)
- Slack bot configuration

---

## Performance Metrics

**Target Performance:**

- **Draft Generation Time:** <15 seconds (from invocation to draft presented)
- **Draft Quality:** >90% approval rate (Chloe approves without major edits)
- **Time Savings:** 50-70% reduction in email drafting time (vs. manual drafting)

**Monitor:**

- Number of workflows invoked per day
- Approval rate (approved vs. rejected)
- Edit rate (how often Chloe edits drafts)
- Average draft generation time
- Email send success rate

---

## Workflow Configuration Checklist

**Before deploying, verify:**

- [ ]  HubSpot integration connected and authorized
- [ ]  Gmail integration connected and authorized ([support@xbto.com](mailto:support@xbto.com) or [chloe.depolla@xbto.com](mailto:chloe.depolla@xbto.com))
- [ ]  CS Assistant created and tested
- [ ]  CS Assistant has access to all knowledge files:
    - [ ]  Communication Style Guide
    - [ ]  Issue Classification Guide
    - [ ]  Email Resolution Templates
    - [ ]  Escalation Writing Rules
- [ ]  Manual trigger configured (HubSpot button OR Cassidy interface)
- [ ]  Approval step configured (Request Approval action)
- [ ]  Email threading configured (reply to original email)
- [ ]  Error handling configured (graceful failure for Steps 5-6)
- [ ]  Test workflow with 5 sample tickets (see Testing Plan above)

---

## User Guide for Chloe

**How to Use This Workflow:**

### **Step 1: Resolve Issue Internally**

- Work with Finance/Compliance/Engineering/Operations to resolve client issue
- Add resolution details to HubSpot ticket notes (e.g., "Deposit credited to account on Dec 9, 2025")

### **Step 2: Invoke Workflow**

- **From HubSpot:** Click "Draft Resolution Email" button on ticket
- **From Cassidy:** Open workflow, enter ticket ID

### **Step 3: Review Draft**

- Read the email draft generated by CS Assistant
- Check for accuracy (amounts, dates, transaction details)
- Verify tone and style

### **Step 4: Approve, Edit, or Reject**

- **Approve:** If draft is perfect, click "Approve & Send"
- **Edit:** If draft needs minor changes, edit in-line and approve
- **Reject:** If draft is completely wrong, reject and draft manually

### **Step 5: Email Sent**

- Email automatically sent to client
- Ticket automatically closed in HubSpot
- You're done!

**Time Saved:** ~3-5 minutes per email (vs. manual drafting)

---

## Future Enhancements (V2.0+)

**Phase 2 Enhancements:**

1. **Slack Integration:** Invoke workflow from Slack, review drafts in Slack
2. **Custom API:** Add resolution note to HubSpot ticket automatically
3. **Multi-Language Support:** Draft emails in client's preferred language
4. **Attachment Support:** Attach documents (e.g., fund performance reports) automatically
5. **Auto-Send for Simple Issues:** For low-risk issues (e.g., 2FA reset), auto-send without approval
6. **Learning from Edits:** Track Chloe's edits and improve CS Assistant over time

---

## Workflow Maintenance

**Weekly:**

- Review approval rate (are drafts being approved or rejected?)
- Review edit patterns (what does Chloe edit most often?)
- Adjust CS Assistant instructions if patterns emerge

**Monthly:**

- Review draft quality (survey Chloe on satisfaction)
- Update resolution templates based on feedback
- Optimize CS Assistant prompt for better drafts

**Quarterly:**

- Review all resolution templates (add/remove/merge as needed)
- Update CS Assistant with new patterns learned from Chloe's edits
- Measure time savings (compare to manual drafting baseline)

---

**Last Updated:** 2025-12-09