**File-Type**: Knowledge

**Department**: CS

**Topic**: Email Workflow User Experience

**Description**: Complete documentation of the client email workflow experience, from initial ticket creation through acknowledgment, follow-up, and closure. Captures the full user journey to ensure consistency across HubSpot workflows and Cassidy automation.

**Last-Updated**: 2025-12-15

**Status**: Active

# CS Email Workflow User Experience

**Purpose:** Documents the complete client email workflow experience from ticket creation through resolution and closure. This ensures consistency when setting up workflows in HubSpot and Cassidy, and provides a clear reference for the client journey.

**Why This Matters:** Understanding the full user experience prevents confusion when configuring automated workflows. Every client interaction must follow this documented flow to ensure regulatory compliance, consistent communication, and optimal client experience.

---

## Workflow Overview

**Complete Client Journey:**

1. **Ticket Created** → Client sends email to support@xbto.com
2. **Acknowledgment Sent** → Automated acknowledgment email with ticket number (within 24 hours, max 48 hours)
3. **Resolution Process** → CS team reviews and resolves issue
4. **Resolution Email Sent** → CS Assistant drafts resolution email (if needed)
5. **Inactive Ticket Handling** → If no client response after 3 days, reminder sent
6. **Ticket Closure** → If still no response after reminder, ticket closed after 48 hours

---

## Phase 1: Ticket Creation & Acknowledgment

### Step 1: Ticket Created

**Trigger:** Client sends email to support@xbto.com

**What Happens:**
- HubSpot automatically creates a ticket
- Ticket is assigned to "Support - XBTO" pipeline
- Ticket status is set to "New"

**HubSpot Workflow Conditions (Pipeline: "Support - XBTO", Status: "New"):**
- **Condition 1:** Ticket status is "New (Support - XBTO)"
- **Condition 2:** Source is none of Form, Chat, or Email (or is empty)
- **Condition 3:** Ticket Created by agent is not equal to "Yes"

**Result:** Workflow enrolls ticket for acknowledgment email

---

### Step 2: Acknowledgment Email Sent

**Action:** Automated email sent to client

**Email Template:** "Support - New Ticket Created"

**Email Content:**
```
Dear Client,

Thanks for reaching out to XBTO Support. A ticket has been created for you by one of our team members. To add more information to your request, please respond directly to this email. For reference purposes, your ticket number is {{ticket.hs_ticket_id}}.

If you haven't had a chance yet, we encourage you to explore our support center, where you'll find answers and solutions to many frequently asked questions.

Thank you,
XBTO Global Ltd, Century House, 16 Par-La-Ville Road, Hamilton, Bermuda HM08
```

**Key Elements:**
- **Greeting:** "Dear Client," (generic, as ticket may be created by agent)
- **Acknowledgment:** Confirms ticket creation
- **Ticket Number:** Dynamic placeholder `{{ticket.hs_ticket_id}}` (replaced with actual ticket ID)
- **Call to Action:** Client can reply directly to add more information
- **Support Center:** Reference to self-help resources
- **Timeline:** Sent within 24 hours (best practice), max 48 hours (regulatory requirement)

**Recipients:** All associated contacts (all contacts linked to the ticket)

**Sender:** support@xbto.com (or automated system)

**Timeline:**
- **Best Practice:** Within 24 hours
- **Regulatory Maximum:** 48 hours (BMA and FSRA)

---

## Phase 2: Resolution Process

### Step 3: CS Team Reviews Ticket

**What Happens:**
- CS team (Chloe) reviews the ticket
- Ticket is classified into one of 25 issue categories
- Ticket is routed to appropriate team if escalation needed (Finance, Compliance, Engineering, Operations)
- Issue is resolved internally

**Ticket Status Updates:**
- Status may change to "Pending" (if waiting for client response)
- Status may change to "In Progress" (if actively being worked on)
- Status may change to "Waiting for Client" (if information needed from client)

---

### Step 4: Resolution Email Sent (If Needed)

**Trigger:** Chloe invokes CS Assistant to draft resolution email (after issue resolved)

**Action:** CS Assistant drafts personalized resolution email using:
- CS Communication Style Guide (tone, formatting)
- Email Resolution Templates (appropriate template for issue type)
- HubSpot ticket context (client name, issue details, resolution details)

**Email Content:**
- Personalized greeting with client name
- Clear resolution statement
- Specific details (amounts, dates, transaction references)
- Next steps (if any)
- Follow-up offer

**Sender:** support@xbto.com or chloe.depolla@xbto.com

**Timeline:** Sent after issue is resolved (typically within 24-48 hours of acknowledgment)

---

## Phase 3: Inactive Ticket Handling

### Step 5: No Client Response After 3 Days

**Trigger:** Ticket status is "Pending (Support - XBTO)" AND no client response for 3 days

**HubSpot Workflow Conditions (Pipeline: "Support - XBTO", Status: "Pending"):**
- **Condition 1:** Ticket status is "Pending (Support - XBTO)"
- **Condition 2:** Source is none of Chat (or is empty)

**Workflow Actions:**
1. **Delay:** Wait 3 days from ticket creation or last client response
2. **Send Email:** "Unresponsive Client (3days) - Reminder"
3. **Delay:** Wait 2 more days
4. **Edit Record:** Set ticket status to "Closed (Support - XBTO)"

---

### Step 6: Inactive Ticket Reminder Email Sent

**Action:** Automated reminder email sent to client

**Email Template:** "Unresponsive Client (3days) - Reminder"

**Email Content:**
```
Hi,

We have not heard back from you in a while. We have now marked this ticket as inactive and set it to close in 48 hours. If you have submitted an issue with pending resolution and you think that it has not been resolved, please feel free to reply to this email.

Otherwise, you do not need to acknowledge this automated message. For further queries, please visit our self-help website at https://help.stablehouse.io/hc/en-us or send us a new ticket.

Kind regards,
XBTO Global Ltd, Century House, 16 Par-La-Ville Road, Hamilton, Bermuda HM08
```

**Key Elements:**
- **Greeting:** "Hi," (brief, informal)
- **Status Update:** Ticket marked as inactive, will close in 48 hours
- **Call to Action:** Client can reply if issue not resolved
- **No Action Needed:** Client doesn't need to acknowledge if issue is resolved
- **Support Resources:** Link to self-help website and option to create new ticket

**Recipients:** All associated contacts

**Sender:** support@xbto.com (automated)

**Timeline:** Sent 3 days after ticket creation or last client response

---

### Step 7: Ticket Closure (If Still No Response)

**Action:** Ticket automatically closed after 48 hours from reminder email

**Workflow Actions:**
1. **Delay:** Wait 2 days after reminder email sent
2. **Edit Record:** Set ticket status to "Closed (Support - XBTO)"

**Result:** Ticket is closed, client can create new ticket if needed

---

## Complete Workflow Timeline

**Visual Timeline:**

```
Day 0: Client sends email → Ticket created
Day 0-1: Acknowledgment email sent (within 24 hours, max 48 hours)
Day 1-3: CS team reviews and resolves issue
Day 1-3: Resolution email sent (if needed)
Day 3: If no client response → Reminder email sent
Day 5: If still no response → Ticket closed
```

**Key Milestones:**
- **Acknowledgment:** Within 24 hours (best practice), max 48 hours (regulatory)
- **Resolution:** Typically within 24-48 hours of acknowledgment
- **Reminder:** 3 days after ticket creation or last client response
- **Closure:** 48 hours after reminder (5 days total if no response)

---

## Workflow Configuration Details

### Workflow 1: Auto-Acknowledge & Route

**Pipeline:** "Support - XBTO"

**Trigger Conditions:**
- Ticket status is "New (Support - XBTO)"
- Source is none of Form, Chat, or Email (or is empty)
- Ticket Created by agent is not equal to "Yes"

**Actions:**
1. Send email: "Support - New Ticket Created"
2. Update ticket properties (Issue Type, Priority, Resolution Status)
3. Send internal email notification (if escalation needed)

**Recipients:** All associated contacts

**Timeline:** Within 24 hours (best practice), max 48 hours (regulatory)

---

### Workflow 2: Inactive Ticket Reminder

**Pipeline:** "Support - XBTO"

**Trigger Conditions:**
- Ticket status is "Pending (Support - XBTO)"
- Source is none of Chat (or is empty)

**Actions:**
1. Delay: 3 days
2. Send email: "Unresponsive Client (3days) - Reminder"
3. Delay: 2 days
4. Edit record: Set ticket status to "Closed (Support - XBTO)"

**Recipients:** All associated contacts

**Timeline:** 
- Reminder sent: 3 days after ticket creation or last client response
- Ticket closed: 48 hours after reminder (5 days total)

---

## Email Templates Used

### Template 1: Support - New Ticket Created

**Purpose:** Acknowledgment email sent when ticket is created

**Key Features:**
- Generic greeting ("Dear Client,")
- Ticket number included (`{{ticket.hs_ticket_id}}`)
- Call to action (reply to add information)
- Support center reference

**Location:** HubSpot email templates

**Used By:** Workflow 1 (Auto-Acknowledge & Route)

---

### Template 2: Unresponsive Client (3days) - Reminder

**Purpose:** Reminder email sent if no client response after 3 days

**Key Features:**
- Brief greeting ("Hi,")
- Status update (ticket inactive, will close in 48 hours)
- Call to action (reply if issue not resolved)
- No action needed message
- Support resources (self-help website, new ticket option)

**Location:** HubSpot email templates

**Used By:** Workflow 2 (Inactive Ticket Reminder)

---

## Client Experience Summary

### Happy Path (Issue Resolved)

1. **Client sends email** → support@xbto.com
2. **Receives acknowledgment** → Within 24 hours, includes ticket number
3. **CS team resolves issue** → Typically within 24-48 hours
4. **Receives resolution email** → Personalized email from CS Assistant
5. **Issue resolved** → Client satisfied, ticket closed

**Total Time:** 1-3 days (typical)

---

### Path with No Response (Issue Resolved, Client Doesn't Reply)

1. **Client sends email** → support@xbto.com
2. **Receives acknowledgment** → Within 24 hours, includes ticket number
3. **CS team resolves issue** → Typically within 24-48 hours
4. **Receives resolution email** → Personalized email from CS Assistant
5. **No client response** → After 3 days, reminder sent
6. **Still no response** → After 48 hours, ticket closed

**Total Time:** 5 days (if no response)

---

### Path with Unresolved Issue (Client Follows Up)

1. **Client sends email** → support@xbto.com
2. **Receives acknowledgment** → Within 24 hours, includes ticket number
3. **CS team reviews** → Issue requires more time or information
4. **Client follows up** → Replies to email, adds more information
5. **CS team resolves** → Issue resolved with additional context
6. **Receives resolution email** → Personalized email from CS Assistant
7. **Issue resolved** → Client satisfied, ticket closed

**Total Time:** Varies based on issue complexity

---

## Key Principles

### 1. Always Acknowledge Within 24 Hours

**Best Practice:** All tickets receive acknowledgment within 24 hours

**Regulatory Requirement:** Maximum 48 hours for all issues (BMA and FSRA)

**Why:** Shows client their issue is being addressed, sets expectations, maintains trust

---

### 2. Ticket Number Always Included

**Requirement:** Every acknowledgment email must include ticket number

**Format:** `{{ticket.hs_ticket_id}}` (HubSpot dynamic field)

**Why:** Enables client to reference ticket in follow-up communications, tracks conversation thread

---

### 3. Client Can Always Reply

**Requirement:** All emails allow client to reply directly

**Why:** Maintains conversation thread, enables easy follow-up, preserves context

---

### 4. Inactive Tickets Don't Linger

**Requirement:** Tickets without client response are closed after 5 days (3 days reminder + 2 days closure)

**Why:** Prevents ticket backlog, ensures clean pipeline, allows client to create new ticket if needed

---

### 5. Support Resources Always Available

**Requirement:** All emails reference self-help resources

**Why:** Empowers clients to find answers independently, reduces support load, improves client experience

---

## Integration Points

### HubSpot Workflows

**Workflow 1: Auto-Acknowledge & Route**
- Trigger: Ticket created (status: "New")
- Action: Send acknowledgment email
- Update: Ticket properties (Issue Type, Priority, etc.)

**Workflow 2: Inactive Ticket Reminder**
- Trigger: Ticket pending (status: "Pending")
- Action: Send reminder email after 3 days
- Action: Close ticket after 2 more days

---

### Cassidy Workflows

**Workflow 1: Auto-Acknowledge & Route (Future)**
- Trigger: New HubSpot ticket created
- Action: Classify email (GPT-4o)
- Action: Update HubSpot properties
- Action: Send acknowledgment email (issue-specific template)
- Action: Send internal notification (if escalation needed)

**Workflow 2: Draft Resolution Email (Future)**
- Trigger: Chloe invokes workflow
- Action: Retrieve HubSpot ticket context
- Action: Call CS Assistant to draft resolution email
- Action: Present draft to Chloe for review
- Action: Send email (if approved)
- Action: Update ticket status to "Closed"

---

## Regulatory Compliance

### BMA Requirements (Bermuda)

- **Acknowledgment:** Within 48 hours (all issues)
- **Best Practice:** Within 24 hours (all issues)
- **Complaints:** Special handling required (48 hours acknowledgment, resolution timeline)

### FSRA Requirements (UAE/ADGM)

- **Acknowledgment:** Within 48 hours (all issues)
- **Best Practice:** Within 24 hours (all issues)
- **Complaints:** Special handling required (48 hours acknowledgment, resolution timeline)

### XBTO Standard Practice

- **All issues:** We always attempt to answer within 24 hours (best practice)
- **Regulatory maximum:** 48 hours for all issues (BMA and FSRA)

---

## Email Address Standards

### Sender Email Addresses

**Primary:** support@xbto.com
- Used for: Automated acknowledgments, generic responses, team responses

**Personal:** chloe.depolla@xbto.com
- Used for: Resolution emails, complex issues, personal follow-ups

**Reply-To:** support@xbto.com (always)
- Ensures replies go to support inbox, not personal email

---

## Ticket Status Flow

**Status Progression:**

1. **New** → Ticket just created, awaiting acknowledgment
2. **Pending** → Acknowledgment sent, awaiting resolution or client response
3. **In Progress** → CS team actively working on issue
4. **Waiting for Client** → Information needed from client
5. **Closed** → Issue resolved or ticket inactive

**Status Transitions:**
- New → Pending (after acknowledgment sent)
- Pending → In Progress (when CS team starts work)
- In Progress → Waiting for Client (if information needed)
- Waiting for Client → In Progress (when information received)
- In Progress → Closed (when issue resolved)
- Pending → Closed (if no response after 5 days)

---

## Support Resources

### Self-Help Website

**URL:** https://help.stablehouse.io/hc/en-us

**Purpose:** Clients can find answers to frequently asked questions

**Referenced In:**
- Acknowledgment emails
- Inactive ticket reminder emails
- Resolution emails (if applicable)

---

### New Ticket Creation

**Method:** Email support@xbto.com or use contact form

**Purpose:** Clients can create new tickets if previous ticket was closed

**Referenced In:**
- Inactive ticket reminder emails

---

## Common Scenarios

### Scenario 1: Client Replies to Acknowledgment

**What Happens:**
- Client receives acknowledgment email
- Client replies with additional information
- Reply creates new activity in HubSpot ticket
- CS team reviews updated information
- Resolution email sent with complete context

**Timeline:** Normal resolution timeline (24-48 hours)

---

### Scenario 2: Client Doesn't Reply, Issue Resolved

**What Happens:**
- Client receives acknowledgment email
- CS team resolves issue
- Resolution email sent
- Client doesn't reply (issue resolved, no need)
- After 3 days, reminder sent
- After 2 more days, ticket closed

**Timeline:** 5 days total

---

### Scenario 3: Client Replies After Reminder

**What Happens:**
- Client receives reminder email
- Client replies indicating issue not resolved
- Reply creates new activity in HubSpot ticket
- Ticket status changes from "Pending" to "In Progress"
- CS team reviews and resolves issue
- Resolution email sent

**Timeline:** Extended timeline (depends on when client replies)

---

## Workflow Configuration Checklist

**Before deploying workflows, verify:**

- [ ] Acknowledgment email template includes ticket number placeholder
- [ ] Acknowledgment email sent within 24 hours (best practice)
- [ ] Acknowledgment email sent within 48 hours (regulatory maximum)
- [ ] Reminder email sent after 3 days of no response
- [ ] Ticket closed after 48 hours from reminder (5 days total)
- [ ] All emails allow client to reply directly
- [ ] All emails reference support resources
- [ ] Sender email is support@xbto.com (or chloe.depolla@xbto.com for personal)
- [ ] Reply-To is always support@xbto.com
- [ ] Workflow conditions match documented triggers
- [ ] Recipients are "All associated contacts"

---

## Final Notes

**This document captures the complete client email workflow experience to ensure:**

1. **Consistency:** All workflows (HubSpot and Cassidy) follow the same user journey
2. **Clarity:** No confusion about when emails are sent, what they contain, or what happens next
3. **Compliance:** Regulatory requirements (48 hours acknowledgment) are met
4. **Quality:** Client experience is optimal (24-hour acknowledgment, clear communication, easy follow-up)

**When setting up workflows:**
- Reference this document for complete user journey
- Ensure all email templates match documented content
- Verify timeline requirements are met
- Test workflow with sample tickets before going live

**Remember:** The client experience is the foundation. Every workflow decision should prioritize clear communication, timely response, and easy follow-up.

---

**Last Updated:** 2025-12-15

