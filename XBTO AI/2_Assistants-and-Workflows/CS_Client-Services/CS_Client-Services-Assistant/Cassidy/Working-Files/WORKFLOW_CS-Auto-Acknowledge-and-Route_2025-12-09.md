# WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md

Last edited: December 15, 2025 2:57 PM
Last edited by: MC

**File-Type**: Workflow-Specification

**Workflow-Name**: CS Auto-Acknowledge and Route

**Owner**: CS Operations

**Last-Updated**: 2025-12-09

**Status**: Ready for Implementation

---

# Workflow: CS Auto-Acknowledge and Route

**Purpose:** Automatically classify incoming support emails, update HubSpot ticket properties, send acknowledgment email to client, and send internal notification email to appropriate team (if escalation needed).

---

## Workflow Overview

**What this workflow does:**

When a new support ticket is created in HubSpot (from email to [support@xbto.com](mailto:support@xbto.com)), this workflow automatically:

1. Classifies the email into one of 25 issue categories
2. Updates HubSpot ticket properties with classification metadata
3. Sends internal email notification to appropriate team (if escalation needed)
4. Sends acknowledgment email to client
5. Creates complete audit trail

**Trigger:** HubSpot Ticket Created (in "Support - XBTO" pipeline)

**Total Steps:** 5

**Total Time:** ~30-45 seconds per email

**Human Involvement:** None (fully automated)

---

## Workflow Diagram (Visual Overview)

[HubSpot Ticket Created]
↓
[Extract Ticket Details]
↓
[Classify Email (GPT-4o)]
↓
[Update HubSpot Properties]
↓
[Send Internal Email] (if escalation needed)
↓
[Send Client Acknowledgment]
↓
[Workflow Complete]

javascript
Copy code

---

## Step-by-Step Workflow Instructions

### **Step 1: HubSpot Trigger - New Ticket Created**

**Trigger Type:** HubSpot Ticket Created

**Configuration:**

- **Pipeline:** "Support - XBTO"
- **Ticket Status:** "New"
- **Trigger Condition:** Any new ticket created in this pipeline

**What gets extracted automatically:**

- Ticket ID (store as variable: `ticket_id`)
- Ticket Subject (store as variable: `ticket_subject`)
- Ticket Description (email body) (store as variable: `ticket_description`)
- Contact Email (store as variable: `contact_email`)
- Contact Name (store as variable: `contact_name`)
- Ticket Created Date (store as variable: `ticket_created_date`)

**Output:** All ticket details extracted and stored as variables

**Note:** HubSpot automatically creates tickets when emails arrive at [support@xbto.com](mailto:support@xbto.com), so this trigger fires for every new support email.

---

### **Step 2: Classify Email Using GPT-4o**

**Action Type:** Generate Text (AI)

**Model:** GPT-4o

**Purpose:** Classify the support email into one of 25 issue categories and extract relevant metadata.

**Prompt:**
You are a CS email classifier for XBTO, a digital asset services company.

Read this support email and classify it into one of these 25 issue categories:

Onboarding & Compliance:

KYC / Onboarding
FATCA & CRS
Travel Rule
Account Management:
4. 2FA Reset

Login Issues
Change Email
Account Upgrade
Change Address
Account Deletion
Transactions:
10. Fiat Deposit

Missing Deposit
Crypto Deposit
Fiat Withdrawal
Crypto Withdrawal
Settlement Issues
Trading Execution Issues
Platform & Technical:
17. Platform Bug

Price/Slippage Discrepancy
Vulnerabilities Report
Funds & Products:
20. Funds Inquiry

Bonds
General:
22. Vendor / Service Offers

Opportunities
General Inquiries
Refunds
Email Subject: {ticket_subject}

Email Body: {ticket_description}

Instructions:

Classify the email into ONE of the 25 categories above (exact match)
Determine priority: Urgent / High / Medium / Low
Determine resolution status: Resolved / Escalated / Pending client Action
Determine if escalation is needed (true/false)
If escalation needed, provide the internal email address(es) to notify
Detect if transaction is Fiat or Crypto (if applicable)
Extract currency mentioned (USD, EUR, BTC, ETH, etc.)
Extract transaction details (amount, date, reference)
Provide confidence score (0.0 to 1.0)
Escalation Email Addresses:

KYC/Onboarding, FATCA/CRS, Travel Rule → [compliance@xbto.com](mailto:compliance@xbto.com)
Missing Deposit (Fiat), Fiat Withdrawal → [shane.patten@xbto.com](mailto:shane.patten@xbto.com)
Missing Deposit (Crypto), Crypto Withdrawal → [compliance@xbto.com](mailto:compliance@xbto.com) AND [engineering@xbto.com](mailto:engineering@xbto.com) (both)
Settlement Issues, Bonds → [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com)
Platform Bug, Trading Execution, Price/Slippage, Vulnerabilities → [engineering@xbto.com](mailto:engineering@xbto.com) (for Platform Bug also include [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com))
All other categories → No escalation (CS handles directly)
Return ONLY valid JSON (no markdown, no code blocks):
{
"issue_type": "exact category name from list above",
"priority": "Urgent/High/Medium/Low",
"resolution_status": "Resolved/Escalated/Pending client Action",
"escalation_needed": true or false,
"internal_email_to": "[email@xbto.com](mailto:email@xbto.com) or [email1@xbto.com](mailto:email1@xbto.com)[,email2@xbto.com](mailto:,email2@xbto.com)",
"fiat_or_crypto": "Fiat/Crypto/Unknown",
"currencies": "USD/EUR/BTC/ETH/etc or Unknown",
"transaction_details": "brief summary of transaction if applicable",
"confidence_score": 0.95,
"notes": "any edge cases or special handling needed"
}

javascript
Copy code

**Input Variables:**

- `{ticket_subject}` - from Step 1
- `{ticket_description}` - from Step 1

**Output:** Store the entire JSON response as variable: `classification`

**Parse JSON fields into individual variables:**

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

**Error Handling:**

- If GPT-4o returns invalid JSON → Default to "General Inquiries", Priority "Low", escalation_needed = false
- If confidence_score < 0.7 → Add note "Low confidence classification - manual review recommended"

---

### **Step 3: Update HubSpot Ticket Properties**

**Action Type:** Update HubSpot Record

**Record Type:** Ticket

**Record ID:** `{ticket_id}` (from Step 1)

**Properties to Update:**

| **Property Name** | **Value** | **Notes** |
| --- | --- | --- |
| Issue Type | `{issue_type}` | Custom property (must exist in HubSpot) |
| Priority | `{priority}` | Standard property (Low/Medium/High/Urgent) |
| Resolution Status | `{resolution_status}` | Custom property (Resolved/Escalated/Pending client Action) |
| Ticket Status | "Opened" | Move from "New" to "Opened" |
| Fiat or Crypto | `{fiat_or_crypto}` | Custom property (Fiat/Crypto/Unknown) |
| Currencies | `{currencies}` | Custom property (USD/EUR/BTC/etc) |

**Error Handling:**

- **If HubSpot update fails:** Log error, but CONTINUE workflow (don't stop)
- **If custom property doesn't exist:** Log warning, but CONTINUE workflow
- **Graceful failure:** Workflow must complete even if HubSpot update fails

**Why graceful failure matters:** Client acknowledgment email is more important than HubSpot metadata. If HubSpot is down, client should still receive acknowledgment.

---

### **Step 4: Send Internal Email Notification (Conditional)**

**Action Type:** Send Email (Gmail)

**Condition:** Only execute if `{escalation_needed}` = true

**If escalation_needed = false:** Skip this step entirely (CS-handled issues don't need internal notification)

**Email Configuration:**

**From:** [support@xbto.com](mailto:support@xbto.com)

**To:** `{internal_email_to}` (from Step 2 classification)

**Subject:**
{priority_emoji} {issue_type} - {contact_name}

**Priority Emoji Mapping:**

- Urgent → 🚨
- High → 🔴
- Medium → 🟡
- Low → 🟢

**Email Body:**
Hi Team,

Client reports {issue_type}.

Client Details:

Name: {contact_name}
Email: {contact_email}
Account: [Account ID if available]
Issue Details:
{transaction_details}

Action Required:

Review and resolve issue
Update client within [timeline based on priority]
HubSpot Ticket: [https://app.hubspot.com/contacts/[your-hubspot-id]/ticket/{ticket_id}](https://app.hubspot.com/contacts/%5Byour-hubspot-id%5D/ticket/%7Bticket_id%7D)

Priority: {priority}

Client has been sent auto-acknowledgment and is expecting update by [date based on priority].

Thanks,
XBTO Client Services (Automated)

javascript
Copy code

**Timeline by Priority:**

- Urgent → "within 4 hours"
- High → "within 24 hours"
- Medium → "within 24-48 hours"
- Low → "within 48-72 hours"

**Date Calculation:**

- Urgent → Today + 4 hours
- High → Today + 1 business day
- Medium → Today + 2 business days
- Low → Today + 3 business days

**Special Handling for Crypto Deposits/Withdrawals:**

If `{issue_type}` = "Missing Deposit" OR "Crypto Withdrawal" AND `{fiat_or_crypto}` = "Crypto":

**Send to BOTH:** [compliance@xbto.com](mailto:compliance@xbto.com) AND [engineering@xbto.com](mailto:engineering@xbto.com)

**Add this note to email body:**
Note: This is a crypto transaction. Please check Admin platform to determine if this is a Travel Rule issue (route to Compliance) or technical issue (route to Engineering).

javascript
Copy code

**Error Handling:**

- If email send fails → Log error, but CONTINUE workflow (don't stop)
- Client acknowledgment is more important than internal notification

---

### **Step 5: Send Client Acknowledgment Email**

**Action Type:** Send Email (Gmail)

**Condition:** Always execute (for all tickets)

**Email Configuration:**

**From:** [support@xbto.com](mailto:support@xbto.com)

**To:** `{contact_email}` (from Step 1)

**Reply-To:** [support@xbto.com](mailto:support@xbto.com)

**Subject:** Re: `{ticket_subject}`

**Email Body (Generic Acknowledgment - V1.0):**
Hello {contact_name},

Thank you for contacting XBTO Support.

We've received your request and our team is reviewing it. You'll receive an update within 24-48 hours.

If you need immediate assistance, please reply to this email.

Best regards,
XBTO Client Services Team

javascript
Copy code

**Variable Substitution:**

- `{contact_name}` → Use first name only (e.g., "John" not "John Smith")
- If `{contact_name}` is empty → Use "there" (e.g., "Hello there,")

**Error Handling:**

- If email send fails → Log error as CRITICAL (this is the most important step)
- Retry email send up to 3 times if it fails
- If all retries fail → Create alert for manual follow-up

**Why this is critical:** Client acknowledgment is the primary purpose of this workflow. If this fails, the entire workflow has failed.

---

## Workflow Variables Summary

**Input Variables (from HubSpot Trigger):**

- `ticket_id` - HubSpot ticket ID
- `ticket_subject` - Email subject line
- `ticket_description` - Email body content
- `contact_email` - Client's email address
- `contact_name` - Client's name
- `ticket_created_date` - When ticket was created

**Classification Variables (from GPT-4o):**

- `issue_type` - One of 25 categories
- `priority` - Urgent/High/Medium/Low
- `resolution_status` - Resolved/Escalated/Pending client Action
- `escalation_needed` - true/false
- `internal_email_to` - Email address(es) for escalation
- `fiat_or_crypto` - Fiat/Crypto/Unknown
- `currencies` - USD/EUR/BTC/etc
- `transaction_details` - Brief summary
- `confidence_score` - 0.0 to 1.0
- `notes` - Edge cases or special handling

**Computed Variables:**

- `priority_emoji` - 🚨/🔴/🟡/🟢 based on priority
- `expected_update_date` - Calculated based on priority
- `timeline_text` - "within 24 hours" / "within 24-48 hours" / etc.

---

## Error Handling & Graceful Failure

**Critical Principle:** Workflow must complete even if individual steps fail.

**Failure Scenarios:**

**Scenario 1: GPT-4o Classification Fails**

- **Action:** Default to "General Inquiries", Priority "Low", escalation_needed = false
- **Continue:** Yes (workflow continues with default values)
- **Alert:** Log error for manual review

**Scenario 2: HubSpot Update Fails**

- **Action:** Log error, skip HubSpot update
- **Continue:** Yes (workflow continues without HubSpot metadata)
- **Alert:** Log warning (not critical - can be updated manually later)

**Scenario 3: Internal Email Send Fails**

- **Action:** Log error, skip internal notification
- **Continue:** Yes (workflow continues to client acknowledgment)
- **Alert:** Log warning (internal team can be notified manually)

**Scenario 4: Client Acknowledgment Email Fails**

- **Action:** Retry up to 3 times
- **Continue:** No (this is critical failure)
- **Alert:** Create CRITICAL alert for immediate manual follow-up

**Priority of Steps:**

1. **Most Critical:** Client acknowledgment email (Step 5)
2. **Important:** Classification (Step 2)
3. **Nice to Have:** HubSpot update (Step 3), Internal email (Step 4)

---

## Testing Plan

**Before deploying to production, test with these scenarios:**

### **Test 1: High-Priority Fiat Deposit Missing**

**Input Email:**
Subject: Missing USD Deposit
Body: Hi, I sent a $50,000 USD wire transfer 5 days ago but it's not showing in my account. Reference: WR-2025-12-04-001.

javascript
Copy code

**Expected Results:**

- Classification: "Missing Deposit", Priority "High", escalation_needed = true
- HubSpot updated: Issue Type = "Missing Deposit", Priority = "High"
- Internal email sent to: [shane.patten@xbto.com](mailto:shane.patten@xbto.com)
- Client acknowledgment sent

---

### **Test 2: Medium-Priority 2FA Reset**

**Input Email:**
Subject: 2FA Reset Request
Body: Hi, I lost my phone and can't access my authenticator app. Can you reset my 2FA?

javascript
Copy code

**Expected Results:**

- Classification: "2FA Reset", Priority "Medium", escalation_needed = false
- HubSpot updated: Issue Type = "2FA Reset", Priority = "Medium"
- Internal email: NOT sent (CS handles directly)
- Client acknowledgment sent

---

### **Test 3: High-Priority Crypto Withdrawal (Travel Rule Check)**

**Input Email:**
Subject: BTC Withdrawal Pending
Body: My 5 BTC withdrawal has been pending for 3 days. Can you check the status?

javascript
Copy code

**Expected Results:**

- Classification: "Crypto Withdrawal", Priority "High", escalation_needed = true
- HubSpot updated: Issue Type = "Crypto Withdrawal", Priority = "High", Fiat or Crypto = "Crypto"
- Internal email sent to: [compliance@xbto.com](mailto:compliance@xbto.com) AND [engineering@xbto.com](mailto:engineering@xbto.com) (both)
- Email includes note: "Check Admin platform for Travel Rule status"
- Client acknowledgment sent

---

### **Test 4: Low-Priority General Inquiry**

**Input Email:**
Subject: Question about XBTO
Body: Hi, what's the difference between your custody service and trading platform?

javascript
Copy code

**Expected Results:**

- Classification: "General Inquiries", Priority "Low", escalation_needed = false
- HubSpot updated: Issue Type = "General Inquiries", Priority = "Low"
- Internal email: NOT sent (CS handles directly)
- Client acknowledgment sent

---

### **Test 5: Urgent Platform Bug**

**Input Email:**
Subject: Can't Access Dashboard
Body: I'm getting "Error 500" when I try to access my dashboard. This is urgent!

javascript
Copy code

**Expected Results:**

- Classification: "Platform Bug", Priority "Urgent", escalation_needed = true
- HubSpot updated: Issue Type = "Platform Bug", Priority = "Urgent"
- Internal email sent to: [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) AND [engineering@xbto.com](mailto:engineering@xbto.com)
- Client acknowledgment sent

---

## Performance Metrics

**Target Performance:**

- **Classification Accuracy:** >90% (correct issue type)
- **Response Time:** <60 seconds (from ticket creation to acknowledgment sent)
- **Uptime:** >99% (workflow completes successfully)
- **Error Rate:** <5% (steps fail and require manual intervention)

**Monitor:**

- Number of workflows triggered per day
- Number of classification errors (confidence_score < 0.7)
- Number of HubSpot update failures
- Number of email send failures
- Average workflow completion time

---

## Workflow Configuration Checklist

**Before deploying, verify:**

- [ ]  HubSpot integration connected and authorized
- [ ]  Gmail integration connected and authorized ([support@xbto.com](mailto:support@xbto.com))
- [ ]  HubSpot custom properties exist:
    - [ ]  Issue Type (dropdown with 25 categories)
    - [ ]  Resolution Status (dropdown: Resolved/Escalated/Pending client Action)
    - [ ]  Fiat or Crypto (dropdown: Fiat/Crypto/Unknown)
    - [ ]  Currencies (text field)
- [ ]  GPT-4o model selected for classification step
- [ ]  All email addresses verified:
    - [ ]  [shane.patten@xbto.com](mailto:shane.patten@xbto.com) (Finance)
    - [ ]  [compliance@xbto.com](mailto:compliance@xbto.com) (Compliance)
    - [ ]  [engineering@xbto.com](mailto:engineering@xbto.com) (Engineering)
    - [ ]  [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) (Engineering Lead)
    - [ ]  [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com) (Operations)
- [ ]  Error handling configured (graceful failure for Steps 3-4)
- [ ]  Retry logic configured for Step 5 (client acknowledgment)
- [ ]  Test workflow with 5 sample emails (see Testing Plan above)

---

## Future Enhancements (V2.0+)

**Phase 2 Enhancements:**

1. **Custom API Integration:** Add notes to HubSpot tickets (requires HubSpot API key)
2. **Slack Notifications:** Replace internal emails with Slack messages (requires Cassidy Enterprise)
3. **Category-Specific Acknowledgments:** Send tailored acknowledgment emails based on issue type
4. **Sentiment Analysis:** Detect client frustration and escalate to CS Lead immediately
5. **Auto-Resolution:** For simple issues (e.g., "What's my BTC deposit address?"), auto-generate resolution email

---

## Workflow Maintenance

**Weekly:**

- Review classification accuracy (check tickets with confidence_score < 0.7)
- Review error logs (HubSpot failures, email send failures)
- Adjust classification prompt if patterns emerge

**Monthly:**

- Review escalation routing (are emails going to correct teams?)
- Update internal email addresses if team changes
- Review performance metrics (response time, error rate)

**Quarterly:**

- Review all 25 issue categories (add/remove/merge as needed)
- Update acknowledgment email template based on client feedback
- Optimize GPT-4o prompt for better classification accuracy

---

**Last Updated:** 2025-12-09