# PRD_CS_Client-Services_Assistant_v1_2025-12-09.md

Last edited: December 15, 2025 2:57 PM
Last edited by: MC

**File-Type**: PRD

**Department**: CS

**Topic**: CS Assistant

**Assistant-Name**: CS Assistant

**Version**: v1

**Last-Updated**: 2025-12-09

**Status**: Ready for Implementation

---

# PRD: CS Assistant V1.0

**Date:** 2025-12-09

**Owner:** CS Operations (Chloe Depolla)

**Status:** Ready for Implementation

---

## Executive Summary

**What:** CS Assistant is an AI-powered junior CS assistant that automates email classification, sends acknowledgment emails, routes issues to internal teams, and drafts resolution emails for the CS Lead (Chloe).

**Why:** Reduce CS email response time from 5-10 minutes per email to 2-3 minutes per email (60-70% time savings), improve consistency in client communications, and eliminate manual classification/routing work.

**Impact:**

- **Immediate:** Automate acknowledgment emails and internal routing for all support emails
- **Short-term:** Draft high-quality resolution emails that require minimal editing
- **Medium-term:** Reduce CS workload by 1-2 hours per day (20 emails/day × 3-5 minutes saved)

---

## Objective

Build an AI-powered CS Assistant that:

1. Automatically classifies incoming support emails into 25 issue categories
2. Sends acknowledgment emails to clients immediately
3. Routes issues to appropriate internal teams (Finance, Compliance, Engineering, Operations)
4. Drafts resolution emails when CS Lead is ready to close tickets
5. Maintains XBTO's professional, reassuring, efficient communication style

---

## Problem Statement

**Current State:**

Chloe manually handles all support emails:

1. Reads email → Classifies issue type → Updates HubSpot ticket
2. Drafts acknowledgment email → Sends to client
3. Identifies escalation team → Sends internal notification (email or Slack)
4. Waits for internal team to resolve issue
5. Drafts resolution email → Sends to client
6. Closes ticket in HubSpot

**Time per email:** 5-10 minutes (depending on complexity)

**Pain points:**

- Manual classification is repetitive and time-consuming
- Acknowledgment emails are generic but still require manual sending
- Internal routing requires remembering which team handles which issue
- Resolution emails require drafting from scratch or adapting templates
- No time for proactive client outreach or process improvements

**Current volume:** ~20 emails/day = 2-3 hours/day on email management

---

## Solution

**CS Assistant V1.0** automates the repetitive work and assists with drafting:

### **Workflow 1: Auto-Acknowledge & Route (Automated)**

**Trigger:** New HubSpot ticket created (from [support@xbto.com](mailto:support@xbto.com))

**Actions:**

1. Classify email into one of 25 issue categories (GPT-4o)
2. Update HubSpot ticket properties (Issue Type, Priority, Resolution Status, etc.)
3. Send internal email notification to appropriate team (if escalation needed)
4. Send acknowledgment email to client (generic template)

**Time:** ~30-45 seconds per email (fully automated, no human involvement)

**Result:** Client receives acknowledgment within 1 minute, internal team notified immediately

---

### **Workflow 2: Draft Resolution Email (Manual)**

**Trigger:** Chloe invokes workflow when ready to send resolution (after issue resolved internally)

**Actions:**

1. Retrieve HubSpot ticket context
2. Call CS Assistant to draft resolution email
3. Present draft to Chloe for review
4. Send email (if approved)
5. Update ticket status to "Closed"

**Time:** ~15-30 seconds for draft generation + 1-2 minutes for Chloe's review = 2-3 minutes total

**Result:** High-quality resolution email drafted automatically, Chloe reviews and sends

---

## Workflow Diagrams

### **Workflow 1: Auto-Acknowledge & Route**

[Email arrives at [support@xbto.com](mailto:support@xbto.com)]
↓
[HubSpot auto-creates ticket]
↓
[Workflow 1 Triggered]
↓
[Classify email (GPT-4o)]
↓
[Update HubSpot properties]
↓
[Send internal email] (if escalation)
↓
[Send client acknowledgment]
↓
[Workflow Complete - 30-45 seconds]

javascript
Copy code

---

### **Workflow 2: Draft Resolution Email**

[Issue resolved internally]
↓
[Chloe invokes Workflow 2]
↓
[Look up HubSpot ticket]
↓
[CS Assistant drafts email]
↓
[Present draft to Chloe]
↓
[Chloe reviews: Approve/Edit/Reject]
↓
[Send email (if approved)]
↓
[Update ticket to "Closed"]
↓
[Workflow Complete - 2-3 minutes]

javascript
Copy code

---

## Architecture

### **Components**

**1. CS Assistant (Cassidy)**

- **AI Model:** Claude 4.5 Sonnet
- **Purpose:** Draft resolution emails using XBTO's CS communication style
- **Knowledge Base:** 5 knowledge files (Style Guide, Classification Guide, Templates, Escalation Rules)
- **Invoked by:** Workflow 2 (manual trigger)

**2. Workflow 1: Auto-Acknowledge & Route (Cassidy)**

- **Trigger:** HubSpot Ticket Created
- **AI Model:** GPT-4o (for classification)
- **Actions:** Classify, Update HubSpot, Send internal email, Send client acknowledgment
- **Fully automated:** No human involvement

**3. Workflow 2: Draft Resolution Email (Cassidy)**

- **Trigger:** Manual (Chloe invokes)
- **AI Model:** CS Assistant (Claude 4.5 Sonnet)
- **Actions:** Retrieve ticket, Draft email, Request approval, Send email, Update HubSpot
- **Human-in-the-loop:** Chloe reviews and approves

**4. Knowledge Base (5 Files)**

- `KNW_CS_Communication-Style-Guide_2025-12-09.md`
- `KNW_CS_Issue-Classification-Guide_2025-12-09.md`
- `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md` (to be created after template review)
- `KNW_CS_Email-Resolution-Templates_2025-12-09.md` (to be created after template review)
- `KNW_CS_Escalation-Writing-Rules_2025-12-09.md`

**5. Integrations**

- **HubSpot:** Ticket trigger, property updates, ticket lookup
- **Gmail:** Send emails (internal notifications, client acknowledgments, resolution emails)

---

## Key Features

### **Feature 1: Intelligent Email Classification**

**What:** Automatically classify support emails into 25 issue categories

**Categories:**

- Onboarding & Compliance (3): KYC/Onboarding, FATCA/CRS, Travel Rule
- Account Management (6): 2FA Reset, Login Issues, Change Email, Account Upgrade, Change Address, Account Deletion
- Transactions (8): Fiat Deposit, Missing Deposit, Crypto Deposit, Fiat Withdrawal, Crypto Withdrawal, Settlement Issues, Trading Execution Issues
- Platform & Technical (4): Platform Bug, Price/Slippage Discrepancy, Vulnerabilities Report
- Funds & Products (2): Funds Inquiry, Bonds
- General (2): Vendor/Service Offers, Opportunities, General Inquiries, Refunds

**How:** GPT-4o analyzes email content and classifies based on keywords, context, and patterns

**Output:** Structured JSON with issue type, priority, escalation team, transaction details

**Accuracy Target:** >90% correct classification

---

### **Feature 2: Automatic Acknowledgment Emails**

**What:** Send acknowledgment email to client within 1 minute of email arrival

**Template (V1.0 - Generic):**
Hello [Client Name],

Thank you for contacting XBTO Support.

We've received your request and our team is reviewing it. You'll receive an update within 24-48 hours.

If you need immediate assistance, please reply to this email.

Best regards,
XBTO Client Services Team

javascript
Copy code

**Future (V2.0):** Category-specific acknowledgments with helpful guidance

---

### **Feature 3: Intelligent Internal Routing**

**What:** Automatically send email notifications to appropriate internal teams

**Routing Map:**

| **Issue Category** | **Route To** | **Email Address** |
| --- | --- | --- |
| Fiat Deposit/Withdrawal | Finance | [shane.patten@xbto.com](mailto:shane.patten@xbto.com) |
| Fees/Invoicing | Finance | [shane.patten@xbto.com](mailto:shane.patten@xbto.com) |
| Crypto Deposit/Withdrawal | Compliance + Engineering | [compliance@xbto.com](mailto:compliance@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Travel Rule | Compliance | [compliance@xbto.com](mailto:compliance@xbto.com) |
| KYC/Onboarding, FATCA/CRS | Compliance | [compliance@xbto.com](mailto:compliance@xbto.com) |
| Platform Bug | Engineering | [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Trading Execution, Price/Slippage | Engineering | [engineering@xbto.com](mailto:engineering@xbto.com) |
| Settlement Issues, Bonds | Operations | [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com) |
| CS-Handled Issues | None | N/A (Chloe handles directly) |

**Email Format:**

- Subject: [Priority Emoji] [Issue Type] - [Client Name]
- Body: Client details, issue summary, transaction details, action required, HubSpot ticket link

---

### **Feature 4: AI-Powered Resolution Email Drafting**

**What:** CS Assistant drafts resolution emails using appropriate templates and XBTO's communication style

**How:**

1. Chloe invokes workflow when issue is resolved
2. CS Assistant retrieves ticket context (original email, classification, resolution notes)
3. CS Assistant selects appropriate template based on issue type
4. CS Assistant personalizes template with specific details (amounts, dates, references)
5. CS Assistant outputs complete email draft
6. Chloe reviews and approves (or edits)

**Templates:** One template per issue category (25 total)

**Quality Target:** >90% approval rate (Chloe approves without major edits)

---

### **Feature 5: HubSpot Integration**

**What:** Seamless integration with HubSpot for ticket management

**Capabilities:**

- **Trigger:** Workflow 1 triggered when new ticket created
- **Update Properties:** Issue Type, Priority, Resolution Status, Ticket Status, Fiat or Crypto, Currencies
- **Lookup Tickets:** Workflow 2 retrieves complete ticket context
- **Close Tickets:** Workflow 2 updates ticket status to "Closed" after resolution email sent

**Graceful Failure:** Workflows continue even if HubSpot updates fail (client communication is priority)

---

## Requirements

### **Functional Requirements**

**FR1: Email Classification**

- System must classify emails into one of 25 issue categories
- System must determine priority (Urgent/High/Medium/Low)
- System must identify escalation team (if applicable)
- System must extract transaction details (amount, currency, date, reference)
- System must provide confidence score (0.0 to 1.0)

**FR2: Acknowledgment Emails**

- System must send acknowledgment email within 1 minute of ticket creation
- System must personalize with client's name
- System must use generic template (V1.0)
- System must send from [support@xbto.com](mailto:support@xbto.com)

**FR3: Internal Routing**

- System must send email notification to appropriate team (if escalation needed)
- System must include all relevant details (client info, issue summary, transaction details, HubSpot link)
- System must use priority emoji in subject line
- System must send from [support@xbto.com](mailto:support@xbto.com)

**FR4: Resolution Email Drafting**

- System must retrieve complete ticket context from HubSpot
- System must draft resolution email using appropriate template
- System must personalize with specific details (amounts, dates, references)
- System must apply XBTO's CS communication style
- System must present draft to Chloe for review
- System must send email only after Chloe's approval

**FR5: HubSpot Integration**

- System must update HubSpot ticket properties after classification
- System must retrieve ticket details when drafting resolution
- System must update ticket status to "Closed" after resolution email sent
- System must handle HubSpot failures gracefully (continue workflow)

---

### **Non-Functional Requirements**

**NFR1: Performance**

- Workflow 1 must complete within 60 seconds (from ticket creation to acknowledgment sent)
- Workflow 2 must generate draft within 30 seconds (from invocation to draft presented)
- Classification accuracy must be >90%
- Draft approval rate must be >90%

**NFR2: Reliability**

- Workflows must have >99% uptime
- Workflows must handle errors gracefully (no crashes)
- Critical failures (acknowledgment email send failure) must create alerts

**NFR3: Scalability**

- System must handle 20-50 emails per day (current volume)
- System must scale to 100+ emails per day (future growth)

**NFR4: Maintainability**

- Classification prompt must be easy to update (add/remove categories)
- Templates must be easy to update (edit knowledge files)
- Routing rules must be easy to update (change email addresses)

**NFR5: Security**

- All emails must be sent from authorized XBTO email addresses
- HubSpot API access must be secured with proper authentication
- Client data must not be exposed in logs or error messages

---

## Anti-Patterns (What We DON'T Do)

**❌ Don't auto-send resolution emails without human review**

- Resolution emails require accuracy and context that only Chloe can verify
- Always require human approval before sending resolution emails

**❌ Don't stop workflows if HubSpot fails**

- Client communication is more important than HubSpot metadata
- Workflows must continue even if HubSpot updates fail

**❌ Don't use corporate fluff in emails**

- No "We sincerely apologize for any inconvenience this may have caused"
- Keep emails clear, specific, and human

**❌ Don't invent information**

- Only use information from ticket context
- If information is missing, flag for Chloe's review

**❌ Don't send Slack notifications (V1.0)**

- V1.0 uses email notifications only
- Slack integration is future enhancement (V2.0)

**❌ Don't add notes to HubSpot tickets via custom API (V1.0)**

- V1.0 uses native HubSpot actions only
- Custom API integration is future enhancement (V2.0)

---

## V1.0 Scope (What's Included)

### **In Scope:**

- ✅ Workflow 1: Auto-Acknowledge & Route (fully automated)
- ✅ Workflow 2: Draft Resolution Email (manual trigger, human approval)
- ✅ CS Assistant (Claude 4.5 Sonnet)
- ✅ 5 Knowledge Files (Style Guide, Classification Guide, Templates, Escalation Rules)
- ✅ Email classification (25 categories, GPT-4o)
- ✅ HubSpot integration (native actions only)
- ✅ Gmail integration (send emails)
- ✅ Internal email notifications (Finance, Compliance, Engineering, Operations)
- ✅ Client acknowledgment emails (generic template)
- ✅ Resolution email drafting (all 25 categories)
- ✅ Graceful failure handling (workflows continue even if HubSpot fails)

### **Out of Scope (Future Enhancements):**

- ❌ Slack notifications (requires Cassidy Enterprise or custom integration)
- ❌ Custom API for adding notes to HubSpot tickets (requires HubSpot API key)
- ❌ Category-specific acknowledgment emails (V2.0 enhancement)
- ❌ Auto-send resolution emails without approval (V2.0 enhancement for low-risk issues)
- ❌ Multi-language support (V2.0 enhancement)
- ❌ Attachment support (V2.0 enhancement)
- ❌ Gmail tagging (not needed - work in HubSpot)

---

## Future Enhancements (V2.0+)

### **Phase 2: Slack Integration**

- Replace internal email notifications with Slack messages
- Tag specific people in Slack channels
- Invoke Workflow 2 from Slack (`/draft-resolution [ticket-id]`)
- Review and approve drafts in Slack

**Requirements:** Cassidy Enterprise or Zapier/Make.com integration

---

### **Phase 3: Custom API Integration**

- Add notes to HubSpot tickets automatically (audit trail)
- Create custom HubSpot properties programmatically
- Advanced HubSpot automation

**Requirements:** HubSpot Private App with API key

---

### **Phase 4: Category-Specific Acknowledgments**

- Send tailored acknowledgment emails based on issue type
- Include helpful guidance in acknowledgment (e.g., "Withdrawals take 1-3 business days")
- Reduce follow-up questions from clients

**Requirements:** 25 acknowledgment templates (one per category)

---

### **Phase 5: Auto-Send for Low-Risk Issues**

- Auto-send resolution emails for simple issues (e.g., 2FA reset, general inquiries)
- No human approval needed for low-risk categories
- Further reduce Chloe's workload

**Requirements:** Confidence scoring, risk assessment logic

---

### **Phase 6: Learning from Edits**

- Track Chloe's edits to drafts
- Identify patterns in edits
- Improve CS Assistant over time based on learned patterns

**Requirements:** Edit tracking, machine learning pipeline

---

## Expected Impact

### **Immediate Impact (Week 1)**

- ✅ 100% of support emails receive acknowledgment within 1 minute
- ✅ 100% of escalations routed to correct team automatically
- ✅ HubSpot tickets auto-classified and updated
- ✅ Chloe saves 30-60 minutes per day (acknowledgment + routing automation)

### **Short-Term Impact (Month 1)**

- ✅ 90%+ of resolution emails drafted by CS Assistant require minimal editing
- ✅ Chloe saves 1-2 hours per day (total time savings)
- ✅ Client response time reduced from 5-10 minutes to 2-3 minutes per email
- ✅ Consistent communication style across all emails

### **Medium-Term Impact (Quarter 1)**

- ✅ Chloe has 1-2 hours per day for proactive client outreach
- ✅ CS processes documented and standardized (knowledge files)
- ✅ Onboarding new CS team members faster (knowledge files + workflows)
- ✅ Client satisfaction improved (faster responses, consistent quality)

---

## Success Metrics

### **Workflow 1 Metrics:**

- **Classification Accuracy:** >90% (correct issue type)
- **Response Time:** <60 seconds (ticket creation to acknowledgment sent)
- **Uptime:** >99% (workflow completes successfully)
- **Error Rate:** <5% (steps fail and require manual intervention)

### **Workflow 2 Metrics:**

- **Draft Quality:** >90% approval rate (Chloe approves without major edits)
- **Draft Generation Time:** <30 seconds (invocation to draft presented)
- **Time Savings:** 50-70% reduction in email drafting time (vs. manual)

### **Overall Metrics:**

- **Time Savings:** 1-2 hours per day (20 emails × 3-5 minutes saved)
- **Client Response Time:** <3 minutes per email (vs. 5-10 minutes manual)
- **Consistency:** 100% of emails follow XBTO's communication style

---

## Implementation Plan

### **Phase 1: Create Knowledge Files (Week 1)**

1. ✅ Create CS Communication Style Guide (DONE)
2. ✅ Create Issue Classification Guide (DONE)
3. ✅ Create Escalation Writing Rules (DONE)
4. ⏭️ Review Chloe's existing email templates
5. ⏭️ Create Email Acknowledgment Templates (based on Chloe's templates)
6. ⏭️ Create Email Resolution Templates (based on Chloe's templates)

### **Phase 2: Create CS Assistant (Week 1)**

1. ⏭️ Create CS Assistant instructions file
2. ⏭️ Upload knowledge files to Cassidy
3. ⏭️ Test CS Assistant with sample tickets
4. ⏭️ Refine instructions based on test results

### **Phase 3: Create Workflows (Week 2)**

1. ⏭️ Build Workflow 1: Auto-Acknowledge & Route
2. ⏭️ Configure HubSpot trigger
3. ⏭️ Configure GPT-4o classification step
4. ⏭️ Configure HubSpot property updates
5. ⏭️ Configure internal email notifications
6. ⏭️ Configure client acknowledgment emails
7. ⏭️ Test Workflow 1 with 10 sample emails
8. ⏭️ Build Workflow 2: Draft Resolution Email
9. ⏭️ Configure manual trigger
10. ⏭️ Configure HubSpot ticket lookup
11. ⏭️ Configure CS Assistant call
12. ⏭️ Configure approval step
13. ⏭️ Configure email send
14. ⏭️ Configure HubSpot ticket close
15. ⏭️ Test Workflow 2 with 10 sample tickets

### **Phase 4: Deploy & Monitor (Week 3)**

1. ⏭️ Deploy Workflow 1 to production
2. ⏭️ Monitor for 3 days (classification accuracy, error rate)
3. ⏭️ Deploy Workflow 2 to production
4. ⏭️ Monitor for 3 days (draft quality, approval rate)
5. ⏭️ Collect feedback from Chloe
6. ⏭️ Refine workflows based on feedback

### **Phase 5: Optimize & Scale (Week 4+)**

1. ⏭️ Review classification accuracy (adjust prompt if needed)
2. ⏭️ Review draft quality (adjust templates if needed)
3. ⏭️ Review routing accuracy (adjust routing rules if needed)
4. ⏭️ Document lessons learned
5. ⏭️ Plan V2.0 enhancements

---

## Risks & Mitigations

### **Risk 1: Classification Accuracy <90%**

**Impact:** Emails routed to wrong team, incorrect priority assigned

**Mitigation:**

- Monitor confidence scores (flag low-confidence classifications for manual review)
- Refine classification prompt based on errors
- Add more examples to classification guide

---

### **Risk 2: Draft Quality <90% Approval Rate**

**Impact:** Chloe spends too much time editing drafts, time savings reduced

**Mitigation:**

- Collect feedback from Chloe on what needs improvement
- Refine templates based on feedback
- Update CS Assistant instructions based on edit patterns

---

### **Risk 3: HubSpot Integration Failures**

**Impact:** Tickets not updated, workflows fail

**Mitigation:**

- Implement graceful failure (workflows continue even if HubSpot fails)
- Monitor HubSpot API status
- Create alerts for repeated failures

---

### **Risk 4: Email Send Failures**

**Impact:** Clients don't receive acknowledgment or resolution emails

**Mitigation:**

- Implement retry logic (up to 3 retries)
- Create CRITICAL alerts for email send failures
- Monitor email send success rate

---

### **Risk 5: Workflow Complexity**

**Impact:** Difficult to maintain, hard to troubleshoot

**Mitigation:**

- Document workflows thoroughly (this PRD + workflow specifications)
- Use clear variable names
- Implement comprehensive error logging

---

## Dependencies

### **Technical Dependencies:**

- ✅ Cassidy account (active)
- ✅ HubSpot integration (connected)
- ✅ Gmail integration (connected, [support@xbto.com](mailto:support@xbto.com) authorized)
- ✅ GPT-4o access (for classification)
- ✅ Claude 4.5 Sonnet access (for CS Assistant)

### **Data Dependencies:**

- ✅ HubSpot custom properties exist:
    - Issue Type (dropdown with 25 categories)
    - Resolution Status (dropdown: Resolved/Escalated/Pending client Action)
    - Fiat or Crypto (dropdown: Fiat/Crypto/Unknown)
    - Currencies (text field)
- ✅ HubSpot pipeline "Support - XBTO" exists
- ✅ Internal team email addresses confirmed:
    - [shane.patten@xbto.com](mailto:shane.patten@xbto.com) (Finance)
    - [compliance@xbto.com](mailto:compliance@xbto.com) (Compliance)
    - [engineering@xbto.com](mailto:engineering@xbto.com) (Engineering)
    - [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) (Engineering Lead)
    - [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com) (Operations)

### **Knowledge Dependencies:**

- ⏭️ Chloe's existing email templates (needed for template knowledge files)
- ⏭️ Sample resolved tickets (for testing Workflow 2)

---

## Deployment Checklist

**Before deploying to production:**

- [ ]  All 5 knowledge files created and uploaded to Cassidy
- [ ]  CS Assistant created and tested with 10 sample tickets
- [ ]  Workflow 1 built and tested with 10 sample emails
- [ ]  Workflow 2 built and tested with 10 sample tickets
- [ ]  HubSpot custom properties verified
- [ ]  Internal team email addresses verified
- [ ]  Error handling tested (HubSpot failures, email send failures)
- [ ]  Graceful failure tested (workflows continue even if steps fail)
- [ ]  Chloe trained on how to use Workflow 2
- [ ]  Monitoring dashboard set up (classification accuracy, draft quality, error rate)
- [ ]  Alerts configured (email send failures, repeated HubSpot failures)

---

## Cassidy Setup Guide

### **Step 1: Create CS Assistant**

**In Cassidy:**

1. Click "Create a blank Assistant (Advanced)"
2. **Assistant Name:** CS Assistant
3. **Assistant Description:** Junior CS assistant that drafts resolution emails for XBTO support tickets
4. **Base Model:** Claude 4.5 Sonnet
5. **Temperature:** 0.3 (for consistent, predictable outputs)

**Instructions:**

- Copy-paste complete instructions file: `Instructions_Cassidy_CS_Assistant_v1_2025-12-09.md`

**Knowledge Base:**

- Select knowledge collection: "CS Knowledge Base"
- Add files:
    - x `KNW_CS_Communication-Style-Guide_2025-12-09.md`
    - x `KNW_CS_Issue-Classification-Guide_2025-12-09.md`
    - `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md`
    - `KNW_CS_Email-Resolution-Templates_2025-12-09.md`
    - x `KNW_CS_Escalation-Writing-Rules_2025-12-09.md`
- Mode: Smart Search

**Tools:**

- No tools needed (CS Assistant only drafts emails, doesn't send them)

**Folder & Permissions:**

- Folder: "Client Services"
- Permissions: Chloe Depolla (CS Lead)

---

### **Step 2: Create Workflow 1 - Auto-Acknowledge & Route**

**In Cassidy:**

1. Go to Workflows
2. Click "Create Workflow"
3. **Workflow Name:** CS Auto-Acknowledge and Route
4. **Description:** Automatically classify support emails, update HubSpot, send acknowledgment to client, and route to internal teams

**Configure Steps:**

**Step 1: HubSpot Trigger**

- Trigger: HubSpot Ticket Created
- Pipeline: "Support - XBTO"
- Ticket Status: "New"

**Step 2: Generate Text (GPT-4o)**

- Model: GPT-4o
- Prompt: (Copy from workflow specification file)
- Output: Store as `classification` (JSON)

**Step 3: Update HubSpot Record**

- Record Type: Ticket
- Record ID: `{ticket_id}`
- Properties: Issue Type, Priority, Resolution Status, Ticket Status, Fiat or Crypto, Currencies
- Error Handling: Continue on failure

**Step 4: Send Email (Conditional)**

- Condition: `{escalation_needed}` = true
- From: [support@xbto.com](mailto:support@xbto.com)
- To: `{internal_email_to}`
- Subject: `{priority_emoji} {issue_type} - {contact_name}`
- Body: (Copy from workflow specification file)
- Error Handling: Continue on failure

**Step 5: Send Email**

- From: [support@xbto.com](mailto:support@xbto.com)
- To: `{contact_email}`
- Subject: Re: `{ticket_subject}`
- Body: (Copy from workflow specification file)
- Error Handling: Retry 3 times, alert on failure

---

### **Step 3: Create Workflow 2 - Draft Resolution Email**

**In Cassidy:**

1. Go to Workflows
2. Click "Create Workflow"
3. **Workflow Name:** CS Draft Resolution Email
4. **Description:** Draft resolution email for support ticket after issue is resolved

**Configure Steps:**

**Step 1: Manual Trigger**

- Input: Ticket ID (text field)

**Step 2: Look Up HubSpot Record**

- Record Type: Ticket
- Record ID: `{ticket_id}`
- Retrieve: All properties + ticket notes

**Step 3: Call Assistant**

- Assistant: CS Assistant
- Input: (Copy from workflow specification file)
- Output: Store as `email_draft`

**Step 4: Request Approval**

- Display: Email draft
- Options: Approve / Edit / Reject

**Step 5: Send Email (Conditional)**

- Condition: `{approval_status}` = "approved"
- From: [support@xbto.com](mailto:support@xbto.com) OR [chloe.depolla@xbto.com](mailto:chloe.depolla@xbto.com)
- To: `{contact_email}`
- Subject: Re: `{ticket_subject}`
- Body: `{email_draft}`
- Error Handling: Retry 3 times, alert on failure

**Step 6: Update HubSpot Record**

- Record Type: Ticket
- Record ID: `{ticket_id}`
- Properties: Ticket Status = "Closed", Resolution Status = "Resolved"
- Error Handling: Continue on failure

---

## Knowledge Base Files

### **Files Created (Ready for Upload):**

1. ✅ `KNW_CS_Communication-Style-Guide_2025-12-09.md`
2. ✅ `KNW_CS_Issue-Classification-Guide_2025-12-09.md`
3. ✅ `KNW_CS_Escalation-Writing-Rules_2025-12-09.md`

### **Files Pending (Need Chloe's Templates):**

1. ⏭️ `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md`
2. ⏭️ `KNW_CS_Email-Resolution-Templates_2025-12-09.md`

### **Instructions File:**

1. ✅ `Instructions_Cassidy_CS_Assistant_v1_2025-12-09.md`

### **Workflow Specifications:**

1. ✅ `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md`
2. ✅ `WORKFLOW_CS-Draft-Resolution-Email_2025-12-09.md`

### **PRD:**

1. ✅ `PRD_CS_Assistant_v1_2025-12-09.md` (this document)

---

## Next Steps

### **Immediate (This Week):**

1. ✅ Upload 6 completed files to Cassidy Files Imports (Notion)
2. ⏭️ Chloe provides existing email templates (acknowledgment + resolution)
3. ⏭️ Create final 2 knowledge files (Email Acknowledgment Templates, Email Resolution Templates)
4. ⏭️ Upload final 2 knowledge files to Cassidy Files Imports (Notion)

### **Week 1:**

1. ⏭️ Create CS Assistant in Cassidy
2. ⏭️ Upload all knowledge files to Cassidy
3. ⏭️ Test CS Assistant with 10 sample tickets
4. ⏭️ Refine instructions based on test results

### **Week 2:**

1. ⏭️ Build Workflow 1 in Cassidy
2. ⏭️ Test Workflow 1 with 10 sample emails
3. ⏭️ Build Workflow 2 in Cassidy
4. ⏭️ Test Workflow 2 with 10 sample tickets

### **Week 3:**

1. ⏭️ Deploy Workflow 1 to production
2. ⏭️ Monitor for 3 days
3. ⏭️ Deploy Workflow 2 to production
4. ⏭️ Monitor for 3 days

### **Week 4+:**

1. ⏭️ Collect feedback from Chloe
2. ⏭️ Refine workflows based on feedback
3. ⏭️ Document lessons learned
4. ⏭️ Plan V2.0 enhancements

---

**Last Updated:** 2025-12-09