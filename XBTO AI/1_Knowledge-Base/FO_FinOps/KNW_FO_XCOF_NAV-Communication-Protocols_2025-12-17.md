---
File-Type: Knowledge
Department: FO_FinOps
Topic: XCOF Funds
Description: NAV communication protocols including email templates, AML letter process, unrecognized transactions, and no surprises confirmation
Last-Updated: 2025-12-17
---

**NAV Communication Protocols**

# Quick Links

**Related Knowledge Files:**
- [Process Checklist and Master Navigation](KNW_FO_XCOF_Process-Checklist-and-Master-Navigation_2025-12-17.md) - Master checklist
- [Subscriptions and Redemptions](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md) - Sub/red processes
- [Month-End Process Overview](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md) - Month-end workflow

---

# ⬥ Overview

**Purpose:**
This document standardizes all communication protocols with NAV (fund administrator) to ensure consistency, accuracy, and timeliness in XCOF month-end operations.

**Key Communication Points:**
- Subscription transaction hash and AML letter (BD-3)
- Redemption transaction hash and AML letter (10th day)
- Unrecognized transactions inquiry and response
- Month-end "no surprises" confirmation (BD-3)
- Release date notation for investor statements (BD5)

**Communication Channels:**
- **Email:** Primary channel for formal communication with NAV
  - **NAV Package Delivery:** `cof@xbto.bm` (where NAV sends monthly packages)
  - **NAV Team:** Direct emails to NAV team members for transaction hashes, confirmations
- **Slack (#xcof_ops):** Internal coordination ([link](https://xbto-workspace.slack.com/archives/C07LX4XN0MK))
- **NAV Portal:** Package approval and release notes ([link](https://client.navconsulting.net))

---

# ⬥ Subscription Communication Protocol

## Overview

**Timing:** On or before BD-3 (3 business days before month-end)

**Responsible Party:** BD Team (Chloe) prepares and sends to NAV, cc Ops

**⚠️ KEY NOTE:** AML letters are **100% BD team responsibility** - FinOps does not prepare, chase, or handle AML letters

**Purpose:** Inform NAV of subscription transaction details and provide AML documentation

---

## Subscription Email Template

**Subject Line:**
```
XCOF [Fund Name] - Subscription Transaction Hash for [Investor Name] - [Month YYYY]
```

**Email Body:**
```
Hi [NAV Team Contact Name],

Please find the subscription transaction details for [Fund Name]:

**Investor:** [Investor Full Legal Name]
**Subscription Amount:** [Amount] [Currency]
**Transaction Hash:** [Fireblocks Transaction Hash]
**Transaction Date:** [Date - YYYY-MM-DD]
**Wallet Address (Source):** [Investor Wallet Address]

AML letter attached.

Please confirm receipt and let us know if you need any additional information.

Best regards,
[BD Team Member Name]

CC: [Ops Team Member]
```

**Attachments:**
- AML letter (prepared by BD team)

**Example:**
```
Subject: XCOF BTC-A - Subscription Transaction Hash for John Doe - December 2025

Hi Annie,

Please find the subscription transaction details for BTC-A:

**Investor:** John Doe
**Subscription Amount:** 100,000 USDC
**Transaction Hash:** 0x1234567890abcdef1234567890abcdef12345678
**Transaction Date:** 2025-12-28
**Wallet Address (Source):** 0xABCDEF1234567890ABCDEF1234567890ABCDEF12

AML letter attached.

Please confirm receipt and let us know if you need any additional information.

Best regards,
Chloe

CC: Dan
```

---

## AML Letter Preparation (Subscription)

**⚠️ KEY NOTE:** AML letters are **100% BD team responsibility** - FinOps does not prepare, chase, or handle AML letters

**Timing:** On or before BD-3

**Responsible Party:** BD Team (Chloe) - FinOps is not involved in AML letter preparation

**Process (BD Team Only):**
1. Prepare AML letter using standard template
2. Include transaction hash details
3. Include investor name and subscription amount
4. Attach to subscription email to NAV

**AML Letter Contents (Standard Template):**
- Investor name and account details
- Subscription amount and currency
- Transaction hash
- Source of funds verification
- KYC/AML compliance confirmation
- Authorized signatory

**⚠️ NOTE:** AML letter is prepared by Danielle Ruiz (BD team) only after transaction is completed and all signed documents are received. FinOps does not chase or follow up on AML letters.

---

# ⬥ Redemption Communication Protocol

## Overview

**Timing:** 10th day of the month (after redemption executed)

**Responsible Party:** 
- **Finance (Ops):** Provides transaction hash to NAV (cc BD team)
- **BD Team:** Provides AML letter to NAV with transaction hash details (FinOps does not chase or handle AML letters)

**⚠️ KEY NOTE:** AML letters are **100% BD team responsibility** - FinOps only provides transaction hash, BD team handles AML letter

**Purpose:** Inform NAV of redemption execution and provide AML documentation

**⚠️ TIMING NOTE:** Subscription AML is prepared at BD-3 (before month-end), redemption AML is provided on 10th day (after redemption execution). This timing difference aligns with when transactions occur - subscriptions before month-end, redemptions on 10th day.

---

## Redemption Email Template (Finance to NAV)

**Subject Line:**
```
XCOF [Fund Name] - Redemption Transaction Hash for [Investor Name] - [Month YYYY]
```

**Email Body:**
```
Hi [NAV Team Contact Name],

Please find the redemption transaction details for [Fund Name]:

**Investor:** [Investor Full Legal Name]
**Redemption Amount:** [Amount] [Currency]
**Transaction Hash:** [Fireblocks Transaction Hash]
**Transaction Date:** [Date - YYYY-MM-DD]
**Wallet Address (Destination):** [Investor Wallet Address or Bank Account]

BD team will provide AML letter separately.

Please confirm receipt and let us know if you need any additional information.

Best regards,
[Finance Team Member Name]

CC: [BD Team Member]
```

**Reference Example:** See example from Annie in Oct 2025 (checklist reference)

---

## AML Letter with Transaction Hash (BD to NAV)

**⚠️ KEY NOTE:** AML letters are **100% BD team responsibility** - FinOps does not prepare, chase, or handle AML letters

**Timing:** 10th day of the month

**Responsible Party:** BD Team (FinOps is not involved in AML letter preparation)

**Process (BD Team Only):**
1. Prepare AML letter with redemption details
2. Include transaction hash from Finance team
3. Send to NAV with cc to Finance

**AML Letter Contents (Standard Template):**
- Investor name and account details
- Redemption amount and currency
- Transaction hash (from Finance)
- Destination verification (wallet or bank account)
- KYC/AML compliance confirmation
- Authorized signatory

**FinOps Role:** Provide transaction hash only (via email to NAV with cc to BD team). AML letter preparation and submission is entirely BD team responsibility.

---

## Full Redemption - Hold Return Communication

**Timing:** 10th day of the month (after audit completion)

**Additional Communication:** When returning 5% hold amount to customer

**Process:**
1. Finance executes hold return transfer
2. Sends transaction hash to NAV (same format as redemption email above)
3. BD provides AML letter if needed
4. Update Activity Tracker with hold return transaction hash

**Email Subject Line:**
```
XCOF [Fund Name] - Hold Return for [Investor Name] - [Month YYYY]
```

---

# ⬥ Unrecognized Transactions Protocol

## Overview

**Timing:** On or before BD-3

**Responsible Party:** Ops

**Purpose:** Respond to fund admin inquiries about unrecognized transactions in NAV package or portal

**Common Scenarios:**
- Transaction appears in portal but not documented in Activity Tracker
- Transaction appears in NAV package but not in XCOF records
- Amount discrepancy between transaction and documented subscription/redemption
- Unknown wallet address or counterparty

---

## Unrecognized Transaction Response Process

### Step 1: Identify Transaction

**Process:**
1. NAV admin emails about unrecognized transaction
2. Extract transaction details from email:
   - Transaction hash
   - Amount and currency
   - Date and time
   - Wallet address (source or destination)

### Step 2: Investigate Transaction

**Check Activity Tracker:**
1. Search for transaction hash in Activity Tracker
2. Search for amount and date in Activity Tracker
3. Check if investor name matches

**Check Fireblocks:**
1. Search transaction hash in Fireblocks XCOF workspace
2. Review transaction notes and description
3. Verify counterparty wallet address

**Check Slack #team_xcof-investor-activity:**
1. Search for investor name or transaction amount
2. Check for recent discussion about this investor
3. Verify if transaction was communicated to team

### Step 3: Categorize Transaction Type

**Possible Categories:**
- **Subscription (documented but not updated in tracker):** Update Activity Tracker, respond to NAV
- **Redemption (documented but not updated in tracker):** Update Activity Tracker, respond to NAV
- **Test Transaction:** Verify with BD team, respond to NAV with context
- **Inter-fund Transfer:** Verify purpose, respond to NAV with explanation
- **Management/Performance Fee:** Verify fee payment schedule, respond to NAV
- **Unknown Transaction:** Escalate to BD team and supervisor

### Step 4: Respond to NAV

**Email Template:**
```
Hi [NAV Team Contact Name],

Thank you for flagging the unrecognized transaction.

**Transaction Details:**
- **Transaction Hash:** [Hash]
- **Amount:** [Amount] [Currency]
- **Date:** [Date]
- **Nature:** [Subscription / Redemption / Test Transaction / Inter-fund Transfer / Fee Payment]

**Explanation:**
[Detailed explanation of transaction purpose and source]

**Action Taken:**
[Updated Activity Tracker / Verified with BD team / Confirmed fee payment schedule]

Please let us know if you need any additional information.

Best regards,
[Ops Team Member Name]
```

---

## Common Unrecognized Transaction Scenarios

### Scenario 1: Subscription Not Updated in Activity Tracker

**Issue:** Transaction hash exists in Fireblocks but not documented in Activity Tracker

**Solution:**
1. Verify subscription details in Fireblocks
2. Update Activity Tracker with transaction hash and amount
3. Respond to NAV: "This is a subscription for [Investor Name]. Activity Tracker has been updated."

### Scenario 2: Test Transaction

**Issue:** Small amount transaction (e.g., $50 or 0.00002 BTC) appears in NAV package

**Solution:**
1. Verify with BD team if test transaction was approved
2. Confirm purpose (redemption address verification)
3. Respond to NAV: "This is a test transaction for redemption address verification for [Investor Name]. Director approval was obtained for the below-threshold transfer."

### Scenario 3: Inter-fund Transfer

**Issue:** Transaction between XCOF funds appears as unrecognized

**Solution:**
1. Verify purpose of transfer (rebalancing, fee allocation, etc.)
2. Confirm with supervisor
3. Respond to NAV: "This is an inter-fund transfer for [Purpose]. Details: [Explanation]."

### Scenario 4: Unknown Transaction (Escalation Required)

**Issue:** Cannot identify transaction in any system or tracker

**Escalation Process:**
1. Document all investigation steps taken
2. Escalate to BD team via Slack #team_xcof-investor-activity
3. Escalate to supervisor
4. Respond to NAV: "We are investigating this transaction and will respond within 24 hours with details."

---

# ⬥ No Surprises Confirmation Protocol

## Overview

**Timing:** BD-3 (3 business days before month-end)

**Responsible Party:** Ops

**Purpose:** Proactive confirmation with NAV that there are no unexpected issues or discrepancies before month-end close

**Rationale:** Catching issues at BD-3 allows time to resolve before NAV package is finalized

---

## No Surprises Confirmation Process

### Step 1: Prepare Confirmation Checklist

**Items to Confirm with NAV:**
1. **All Subscriptions Documented:**
   - All subscription transaction hashes provided
   - All AML letters received
   - No pending subscriptions missing documentation

2. **All Redemptions Documented:**
   - All redemption requests received and acknowledged
   - Redemption timing confirmed (standard month-end or mid-month exception)
   - No pending redemption approvals

3. **No Unrecognized Transactions:**
   - All transactions in NAV package are documented
   - No unknown wallet addresses
   - No amount discrepancies

4. **Operating Expenses:**
   - All fund expenses documented and approved
   - No unexpected accruals or charges
   - Management fee calculations verified

5. **Investor Statement Timing:**
   - Release date confirmed (typically 10th day of month)
   - No special requests or delays expected

### Step 2: Send Confirmation Email

**Email Template:**
```
Hi [NAV Team Contact Name],

As we approach month-end close for [Fund Name] - [Month YYYY], I wanted to reach out to confirm there are no surprises or unexpected issues on your end.

**Confirmation Checklist:**
- ✅ All subscription transaction hashes provided (see emails from [Dates])
- ✅ All redemption requests documented (see Activity Tracker)
- ✅ All fund expenses documented and approved
- ✅ No unrecognized transactions or amount discrepancies

**Release Date:** Please release investor statements on [Date - typically 10th day of month].

Please confirm the above and let us know if there are any issues or concerns we should address before month-end close.

Thank you,
[Ops Team Member Name]
```

### Step 3: Review NAV Response

**Possible Responses:**

**Response 1: "All confirmed, no surprises"**
- Action: Proceed with month-end close as planned
- Document: Note confirmation in Activity Tracker or internal log

**Response 2: "Unrecognized transaction - [Details]"**
- Action: Follow Unrecognized Transaction Protocol (see above)
- Timeline: Resolve before BD1 (sweep execution)

**Response 3: "Missing subscription documentation"**
- Action: Follow up with BD team to provide missing docs
- Timeline: Must resolve before BD1

**Response 4: "Expense discrepancy - [Details]"**
- Action: Review fund expenses, verify accruals, respond with explanation
- Timeline: Must resolve before BD2 (NAV package review)

---

## What Constitutes a "Surprise"

**Surprises to Watch For:**
- Unrecognized transactions (wallet addresses, amounts, timing)
- Missing documentation (sub/red docs, AML letters, signed agreements)
- Expense discrepancies (unexpected accruals, fee calculation differences)
- Timing issues (early or late month-end close, delayed investor statements)
- Investor concerns (complaints, withdrawal requests, account issues)
- Regulatory issues (compliance flags, audit requirements, reporting deadlines)

**Why BD-3 Timing is Critical:**
- Allows 3 business days to resolve issues before month-end
- Prevents last-minute scrambles that delay NAV package finalization
- Ensures all parties aligned before BD1 sweep execution
- Reduces risk of errors in month-end close

---

# ⬥ NAV Package Approval and Release Communication

## Overview

**Timing:** BD5 (5 business days after month-end)

**Responsible Party:** Ops

**Purpose:** Approve NAV package and communicate release date for investor statements

---

## Approval Process with Release Date Notation

**Process:**
1. Complete Fund Report Review (BD2-BD4)
2. Verify all tabs in Funds Review Workbook are complete
3. Approve NAV package in NAV portal
4. **Critical:** Write release date note before submitting approval

**Release Date Note Format:**
```
Please release the investors statements on [Date - typically 10th day of month].
```

**Example:**
```
Please release the investors statements on December 10, 2025.
```

**Why This Matters:**
- Ensures investor statements are not released prematurely
- Aligns with redemption execution timing (10th day)
- Allows time for final portal updates and true-up adjustments
- Prevents investor confusion from receiving statements before redemptions processed

---

## Release Date Standard

**Standard Release Date:** 10th day of the month

**Rationale:**
- Aligns with redemption pay-out execution
- Allows time for portal true-up adjustments (BD5)
- Ensures investors receive statements after redemptions processed
- Consistent with fee payment timing

**Exceptions:**
- If 10th day falls on weekend/holiday: Next business day
- If early release requested: Requires supervisor approval and NAV coordination
- If delayed release needed: Document reason and communicate to BD team

---

## Release Verification

**Timing:** 10th day of the month

**Responsible Party:** NAV (sends email notification), Ops (verifies receipt)

**Process:**
1. NAV sends email notification for each fund on release date
2. Ops verifies receipt of release notification emails
3. **Expected:** One email per fund
4. If email not received: Follow up with NAV to confirm release

**Email Notification Contents:**
- Fund name
- Release date confirmation
- Investor statement distribution confirmation
- Any issues or delays

---

# ⬥ Communication Channel Standards

## Email Communication

**Primary Use:** Formal communication with NAV (transaction hashes, AML letters, approvals)

**Format Standards:**
- Use clear subject lines with fund name, purpose, and month/year
- CC relevant team members (Ops, BD team)
- Attach supporting documents (AML letters, signed agreements)
- Use professional tone and standard templates

**Response Time Expectations:**
- **NAV to Ops:** 1-2 business days for standard inquiries
- **Ops to NAV:** Same day for urgent inquiries (unrecognized transactions)
- **Escalations:** 4-6 hours for critical issues

---

## Slack Communication (Internal Only)

**Channels:**
- **#team_xcof-investor-activity:** [Slack Channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V) - Investor activity notifications, BD team coordination
- **#bd_xcof-monthly:** [Slack Channel](https://xbto-workspace.slack.com/archives/C05UGT8HE3H) - Monthly timeline and finalized numbers
- **#xcof_ops:** Internal Ops coordination (not in checklist, but used for internal communication)

**Usage:**
- Tag relevant team members for visibility
- Document key decisions or agreements
- Quick coordination for time-sensitive issues
- NOT for formal NAV communication (use email)

---

## NAV Portal Communication

**Primary Use:** Package approval, release notes, document download

**Standards:**
- Write clear release notes in approval comments
- Document any issues or concerns in package comments
- Verify all funds approved before moving to next phase

---

# ⬥ Best Practices

## Communication Timing

**BD-3:**
- Send all subscription transaction hashes and AML letters
- Send "no surprises" confirmation email
- Respond to any NAV inquiries about unrecognized transactions

**BD1:**
- No expected NAV communication (internal sweep execution)

**BD2-BD4:**
- Download NAV packages (no email needed unless issues)
- Respond to any NAV inquiries about review findings

**BD5:**
- Approve NAV packages with release date notation
- No additional email needed unless special circumstances

**10th Day:**
- Send redemption transaction hashes
- BD team sends redemption AML letters
- Verify release notification emails received

---

## Communication Quality Standards

**Accuracy:**
- Verify all transaction hashes before sending
- Double-check amounts and dates
- Confirm investor names match legal documentation

**Clarity:**
- Use standard templates for consistency
- Include all required details in single email (avoid back-and-forth)
- Format emails for easy reading (bullet points, clear sections)

**Timeliness:**
- Send subscription communication on or before BD-3 (not day-of)
- Respond to NAV inquiries same day when possible
- Send redemption communication on 10th day (not before, not after)

**Professionalism:**
- Use formal business tone
- Proofread before sending
- CC relevant team members for visibility
- Maintain consistent email signatures

---

# ⬥ Escalation Protocols

## When to Escalate

**Immediate Escalation (Within 1 hour):**
- Unknown transaction cannot be identified
- Large amount discrepancy (>$100,000)
- Regulatory or compliance concern
- Investor complaint or urgent request

**Same Day Escalation:**
- Missing documentation that blocks month-end close
- NAV package approval delays
- Unresolved unrecognized transaction
- Timing issue that affects release date

**Standard Escalation (Within 24 hours):**
- Routine questions about process
- Non-urgent clarifications
- Documentation improvements

---

## Escalation Contacts

**First Level:** Supervisor (Ops Manager)

**Second Level:** CFO (for regulatory, compliance, or high-value issues)

**BD Team:** For investor-related issues (redemption requests, documentation, AML letters)

**NAV Team Lead:** For NAV portal issues, package delays, or systemic problems

---

# ⬥ Key Principles

**Proactive Communication:**
- Don't wait for NAV to ask questions - send "no surprises" confirmation at BD-3
- Provide transaction hashes proactively (BD-3 for subscriptions, 10th day for redemptions)
- Communicate issues early to allow time for resolution

**Documentation:**
- Keep email trail for all NAV communication
- Document verbal agreements in follow-up emails
- Save communication history in shared drive or system

**Consistency:**
- Use standard templates for all communication types
- Follow same timing for every month-end cycle
- Maintain consistent format and tone

**Clarity:**
- Include all required details in single communication
- Use clear subject lines and structured email bodies
- Avoid ambiguity - be specific about dates, amounts, and actions

---

# ⬥ Reference Materials

**Email Templates:** See sections above for subscription, redemption, unrecognized transactions, no surprises confirmation

**AML Letter Template:** Prepared by BD team (Danielle Ruiz) - contact BD team for standard template

**Activity Tracker:** [Fund Activity tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

**Slack Channels:**
- #team_xcof-investor-activity: [Slack Channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V) (investor activity notifications)
- #bd_xcof-monthly: [Slack Channel](https://xbto-workspace.slack.com/archives/C05UGT8HE3H) (monthly timeline and finalized numbers)
- #xcof_ops: (internal Ops coordination)

**NAV Portal Access:** 
- URL: [NAV Consulting Portal](https://portal.navconsulting.net/navportalcore/login)
- Contact supervisor for credentials if needed

**DocuSign Access:**
- URL: [DocuSign Account](https://account.docusign.com)
- BD team has primary access

---

# ⬥ Version History

**v1.0 (2025-12-17):**
- Initial creation based on XCOF Process Checklist analysis
- Added email templates for subscription, redemption, unrecognized transactions, no surprises confirmation
- Added AML letter process for both subscription and redemption
- Added release date notation standards
- Added escalation protocols and communication channel standards
- Documented timing discrepancy (subscription AML at BD-3 vs redemption AML at 10th day)

