---
File-Type: Knowledge
Department: FO_FinOps
Topic: XCOF Funds
Description: Master process checklist and navigation document for all XCOF month-end operations - serves as table of contents linking to detailed methodology files
Last-Updated: 2025-12-17
---

**XCOF Process Checklist and Master Navigation**

# Quick Links

**Core Knowledge Files:**
- [Month-End Process Overview](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md) - Fee review, approval, portal updates, fee payment
- [Subscriptions and Redemptions](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md) - Sub/red docs, sweeps, redemption execution
- [NAV Reconciliation Methodology](KNW_FO_XCOF_NAV-Reconciliation-Methodology_2025-12-15.md) - Balance sheet reconciliation, discrepancy handling
- [NAV Portal Setup and Administration](KNW_FO_XCOF_NAV-Portal-Setup-and-Administration_2025-12-16.md) - Portal setup, API keys, crypto addresses
- [NAV Communication Protocols](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md) - Email templates, AML letters, communication standards
- [Document Management and File Storage](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md) - Folder structure, DocuSign, file naming
- [Track Record and Reporting](KNW_FO_XCOF_Track-Record-and-Reporting_2025-12-17.md) - Track record updates, report distribution

---

# ⬥ Overview

**Purpose:**
This document serves as the **master navigation** and **operational checklist** for all XCOF month-end processes.
Use this as your **first reference** when learning XCOF operations or executing month-end workflows.
Each checklist item links to detailed methodology in supporting knowledge files.

**How to Use This Document:**
1. Follow checklist sequentially by timeline (BD-3 → 10th day of month)
2. Click links to detailed methodology files for step-by-step instructions
3. Track progress by checking off completed items
4. Use responsible party column to identify accountability

**Timeline Overview:**
- **BD-3 (3 business days before month-end):** SubRed docs preparation, NAV communication
- **BD1 (1 business day before month-end):** Fund sweeps execution
- **BD2-BD4 (2-4 business days after month-end):** NAV package review, fee review
- **BD5 (5 business days after month-end):** Approval, portal updates, report distribution
- **10th day of month:** Redemption execution, fee payment, hold return

---

# ⬥ XCOF Process Checklist

## Timeline: BD-3 (3 Business Days Before Month-End)

### Category: SubRed Docs Preparation

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 1 | Check activity tracker for the subreds list | Ops | [Capital Activity Tracking](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-capital-activity-tracking) |
| 2 | Search subscription transaction hash from Fireblocks and write note description ("Fund name" subscription + "investor's name") | Ops | [Fund Sweeps Process](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-fund-sweeps-process-portal-data-entry) |
| 3 | Input the subscription confirmed amount and date received in activity tracker | Ops | [Capital Activity Tracking](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-capital-activity-tracking) |
| 4 | Download all subred signed from DocuSign inbox of BD team | BD Team - Chloe | [Document Management](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-docusign-workflow) |
| 5 | Save the subred signed docs | BD Team - Chloe | [File Storage Structure](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-xcof-folder-structure) |
| 6 | Inquire BD Team for incomplete/unsigned subred docs and/or refer to discussion/notifications in slack channel #team_xcof-investor-activity | Ops | [Pre-Month-End Preparation](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-pre-month-end-preparation) |

**Key Activities:** Subscription/redemption documentation preparation, activity tracker updates, BD team coordination

---

### Category: Email NAV

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 7 | For subscription: BD team to provide transaction hash to NAV team and prepare AML letter | BD Team - Chloe | [NAV Communication - Subscription](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md#-subscription-communication-protocol) |
| 8 | Respond to fund admin on the nature of unrecognized transactions | Ops | [Unrecognized Transactions Protocol](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md#-unrecognized-transactions-protocol) |
| 9 | Reach out to fund admin confirm no surprises with upcoming month end | Ops | [No Surprises Confirmation](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md#-no-surprises-confirmation-protocol) |

**Key Activities:** NAV team communication, AML letter preparation, month-end confirmation

---

### Category: Funds Timeline

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 10 | Prepare Funds Timeline | Ops | [Process Timeline](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-process-timeline) |
| 11 | Share Funds Timeline to slack channel - #bd_xcof-monthly | Ops | [Communication Channels](KNW_FO_XCOF_Track-Record-and-Reporting_2025-12-17.md#-communication-channels) |

**Key Activities:** Timeline preparation and distribution to BD team

---

## Timeline: BD1 (1 Business Day Before Month-End)

### Category: Sweep

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 12 | Sweep subred to respective vaults | Ops | [Fund Sweeps Process](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-fund-sweeps-process-portal-data-entry) |
| 13 | Input subred info in the mobo portal | Ops | [Portal Data Entry](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-fund-sweeps-process-portal-data-entry) |
| 14 | Update "Activity Tracker" Tab: "Finance" for the completed monthly sweep and subscriptions. Important details: Actual amount and transaction hash. | Ops | [Capital Activity Tracking](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-capital-activity-tracking) |

**Key Activities:** Fund sweeps execution, portal data entry, activity tracker updates

---

## Timeline: BD2-BD4 (2-4 Business Days After Month-End)

### Category: Fund Report Review

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 15 | Download all nav packages from NAV portal (1/2) | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 16 | Save the nav packages in XCOF folder (2/2) | Ops | [File Storage Structure](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-xcof-folder-structure) |
| 17 | Download the month-end balance 20:00UTC from mobo portal (Portal: middle office->audit extracts-> end of day balances sheet line items) - no save - see row 20 | Ops | [Detailed Reconciliation Workflow](KNW_FO_XCOF_NAV-Reconciliation-Methodology_2025-12-15.md#-detailed-reconciliation-operational-workflow) |
| 18 | Prepare and complete all tabs in the "Funds Review Workbook" | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 19 | Review the accounting package in Financials excel (IS, BS, schedules) - Completed with row 20 | Ops | [Balance Sheet Reconciliation](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 20 | Review the account statements - Completed with row 20 | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 21 | Review the crypto notebook - Completed with row 20 | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 22 | Review the investor statement reports pdf file | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |
| 23 | Review the subscription, redemptions and transfers/swaps. Check completeness and accuracy. | Ops | [Fund Report Review Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |

**Key Activities:** NAV package download, Funds Review Workbook preparation, comprehensive review of accounting package, statements, and crypto notebook

---

### Category: Management and Performance Fees Review

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 24 | Review the management and performance fees and save the reviewed workbooks in "XCOF Review" folder | Ops | [Fee Review](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-expense-reconciliation) |
| 25 | Prepare the summary of monthly management fees and quarterly performance fees in "XCOF Fees" folder | Ops | [Management Fees](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-management-fees) |

**Key Activities:** Fee reconciliation, workbook review, fee summary preparation

---

## Timeline: BD5 (5 Business Days After Month-End)

### Category: Funds Approval

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 26 | To approve all xcof funds accounting package in NAV portal. Write notes as to when to be released before submission of approval. Sample note: "Please release the investors statements on December 10, 2025." | Ops | [Approval Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |

**Key Activities:** NAV package approval with release date notation

---

### Category: Distribute Reports to BD

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 27 | Unzip nav packages and save the investor capital roll excel file in XCOF folder | Ops | [File Extraction](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-file-extraction-methodology) |
| 28 | Unzip nav packages and save the account statement pdf in XCOF folder | Ops | [File Extraction](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-file-extraction-methodology) |
| 29 | Unzip nav packages and save the crypto notebook in XCOF folder | Ops | [File Extraction](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md#-file-extraction-methodology) |
| 30 | Post the final AUM, MTD% in XCOF Track Record | Ops | [Track Record Update](KNW_FO_XCOF_Track-Record-and-Reporting_2025-12-17.md#-track-record-update-process) |
| 31 | Notify in slack channel once the numbers are finalized | Ops | [Communication Channels](KNW_FO_XCOF_Track-Record-and-Reporting_2025-12-17.md#-communication-channels) |

**Key Activities:** File extraction, track record updates, BD team notification

---

### Category: Mobo Portal Update

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 32 | To update in mobo portal the following: a. AUM, MTD%, MF expense, PF expense b. Balance sheet items (Cash, Due to/from XBTOI, Management Fee Payable and Performance Fee Payable) c. As of timestamp date of subscriptions/redemptions (to follow accounting date) | Ops | [Mobo Portal Update Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-mobo-portal-update-process) |
| 33 | To update actual amount of swaps/full redemption (to adjust for any true-ups) | Ops | [True-Up Process](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-true-up-process-after-nav-finalization) |

**Key Activities:** Portal updates with finalized NAV data, true-up adjustments

---

## Timeline: 10th Day of Month

### Category: Redemption Pay-out

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 34 | Transfer the redemption amount to Investor's wallet address/bank account | Ops | [Redemption Operational Workflow](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-operational-workflow) |
| 35 | Request BD to confirm receipt of redemption | Ops | [10th Day Hold Return Process](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-10th-day-of-month-full-redemption-hold-return-process) |
| 36 | Update "Activity Tracker" Tab: "Finance" for the completed redemption. Important details: Actual amount and transaction hash. | Ops | [Capital Activity Tracking](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-capital-activity-tracking) |
| 37 | For redemption: a. Finance to provide transaction hash to NAV team (cc BD team). See example from Annie in Oct 2025 b. BD to provide NAV team the AML letter with transaction hash details | Ops | [NAV Communication - Redemption](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md#-redemption-communication-protocol) |

**Key Activities:** Redemption execution, BD verification, activity tracker updates, NAV communication

**⚠️ Note:** Hold return process (5% buffer from full redemptions) also occurs on 10th day - see [10th Day Hold Return Process](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md#-10th-day-of-month-full-redemption-hold-return-process)

---

### Category: Management and Performance Fees Payment

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 38 | To pay management fees | Ops | [Fee Payment Execution](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fee-payment-execution) |
| 39 | To update the amount of management fees payable and performance fees in the mobo portal to zero once paid. (Portal: Management -> Balance entry) | Ops | [Fee Payment Execution](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fee-payment-execution) |
| 40 | Extract MP Fees Fireblocks transactions list from XCOF workspace and post it in "Fund Review Workbook" Tab: XCOF FB | Ops | [Fee Payment Execution](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fee-payment-execution) |
| 41 | Update xbtoi fireblocks note description for each transaction received from xcof (to copy xcof fb workspace management fees/performance fees notes to xbtoi fb workspace) | Ops | [Fee Payment Execution](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fee-payment-execution) |
| 42 | Extract MP Fees Fireblocks transactions list from XCOF workspace and post it in "Fund Review Workbook" Tab: XBTOI FB | Ops | [Fee Payment Execution](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fee-payment-execution) |
| 43 | To monetize the collected MP fees in xbtoi fb workspace - From XCOF>XBTOI FB Main Vault>XBTOI Circle>BCB | Ops | [Monetization Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-monetization-process) |

**Key Activities:** Management and performance fee payment, Fireblocks transaction tracking, portal updates, fee monetization

**⚠️ Note on Monetization Frequency:** Checklist states "10th day of the month" but SOP indicates "every 3-6 months" - clarification needed (see timing discrepancies below)

---

### Category: Funds Release

| # | To-Do | Responsible | Link to Detailed Methodology |
|---|-------|-------------|------------------------------|
| 44 | Check for Email NAV to release the investors statements. An email notification for each fund is expected to receive on the release date. | NAV | [Release Process](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md#-fund-report-review-process) |

**Key Activities:** Verify investor statement release confirmation from NAV

---

# ⬥ Timeline Visualization

```
Month-End Workflow (Linear Timeline):

BD-3 (3 days before month-end)
│
├─ SubRed Docs Preparation (Rows 1-6)
├─ Email NAV (Rows 7-9)
└─ Funds Timeline Distribution (Rows 10-11)
│
▼
BD1 (1 day before month-end)
│
└─ Sweep Execution (Rows 12-14)
│
▼
BD2-BD4 (2-4 days after month-end)
│
├─ Fund Report Review (Rows 15-23)
└─ Mgmt/Perf Fees Review (Rows 24-25)
│
▼
BD5 (5 days after month-end)
│
├─ Funds Approval (Row 26)
├─ Distribute Reports to BD (Rows 27-31)
└─ Mobo Portal Update (Rows 32-33)
│
▼
10th Day of Month
│
├─ Redemption Pay-out (Rows 34-37)
├─ Mgmt/Perf Fees Payment (Rows 38-43)
└─ Funds Release Verification (Row 44)
```

---

# ⬥ Responsible Party Matrix

| Responsible Party | Primary Tasks | Checklist Items |
|------------------|---------------|-----------------|
| **Ops (Finance)** | All operational execution, data entry, reconciliation, payment processing | 1-3, 6, 8-18, 20-40, 42-43 |
| **BD Team (Chloe)** | Document collection, AML letter preparation, investor communication | 4-5, 7 |
| **NAV (Fund Admin)** | Investor statement release | 44 |

**Cross-Functional Coordination:**
- **Ops ↔ BD Team:** Rows 6, 7, 35, 37 (document status, AML letters, redemption confirmations)
- **Ops ↔ NAV:** Rows 7-9, 15, 26, 37, 44 (communication, package download, approval, release verification)
- **Ops Internal:** Majority of tasks (operational execution and data integrity)

---

# ⬥ Critical Dependencies

**Prerequisites (Must Complete Before Moving Forward):**
1. **Row 6 (BD-3):** Cannot proceed to sweep (BD1) without complete SubRed documentation
2. **Row 14 (BD1):** Cannot proceed to NAV review (BD2) without sweep completion and portal updates
3. **Row 23 (BD4):** Cannot approve NAV package (Row 26) without complete review
4. **Row 26 (BD5):** Cannot distribute reports (Rows 27-31) or update portal (Rows 32-33) without approval
5. **Row 33 (BD5):** Cannot execute redemptions (Row 34) without portal true-up adjustments

**Critical Path:** SubRed Docs → Sweep → NAV Review → Approval → Portal Updates → Redemption/Fee Execution

---

# ⬥ System and Tool References

**Activity Tracker:**
- Google Sheets: [Fund Activity tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)
- Finance Tab: [Activity Tracker - Finance](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=850269692#gid=850269692)
- Tabs: Finance, Ongoing Activity and Movements
- Used in: Rows 1, 3, 6, 14, 36

**Mobo Portal (Middle Office):**
- Access: [Mobo Portal Login](https://portal.mobo.trading.prod.xbaws.com)
- XCOF Trend Input: [Sweep Input](https://portal.mobo.trading.prod.xbaws.com/#/middle-office/xcof-trend-input)
- Audit Extracts: [EOD Balance Sheet](https://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items)
- Balance Entry: [Management Fees](https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances)
- Used in: Rows 13, 17, 32-33, 39

**Fireblocks:**
- Workspace: XCOF Fireblocks, XBTOI Fireblocks
- Used in: Rows 2, 12, 40-43

**DocuSign:**
- Access: [DocuSign Login](https://account.docusign.com) (BD team inbox - Chloe)
- Used in: Row 4

**NAV Portal:**
- Access: [NAV Consulting Portal](https://portal.navconsulting.net/navportalcore/login) (Ops credentials)
- Used in: Rows 15, 26

**Google Drive Folders:**
- Subscriptions/Redemptions: [SubRed Docs](https://drive.google.com/drive/folders/1F4VmkVcQFf8uvL9bPh5VcAik9jVP5ReM)
- AML Letters: [AML Folder](https://drive.google.com/drive/folders/1GU6LdR5KPL8cpzN2Ha66mm4owF1mooXY)
- NAV Packages: [NAV Packages](https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w)
- Funds Review Workbook: [Review Workbook](https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ)
- XCOF Review (Fees): [XCOF Review](https://drive.google.com/drive/folders/1zjl44L3VxYMJIKWEVNAKvxTFXAvkEfsL)
- XCOF Fees: [XCOF Fees](https://drive.google.com/drive/folders/1-Qx6s1scTorJBzZXsW7_LVDX9vp4APgp)
- Investor Capital Roll: [Capital Roll](https://drive.google.com/drive/folders/1vkdYfe3LsVN2mZ6_ZhrB3Tfac_GQIDdr)
- Account Statements: [Statements](https://drive.google.com/drive/folders/1rUeXEHU5U9Jw4o6JcodcfeOjpRSNijRs)
- Crypto Notebook: [Crypto Notebook](https://drive.google.com/drive/folders/1qjjp759IIl6-ygD2JAOr_B_jpyXGpQzE)
- Funds Timeline: `G:\Shared drives\Financial Ops Documents\7. Fund Admin`

**XCOF Track Record:**
- [Track Record Spreadsheet](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)
- Used in: Row 30

**Slack Channels:**
- #team_xcof-investor-activity: [Slack Channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V)
- #bd_xcof-monthly: [Slack Channel](https://xbto-workspace.slack.com/archives/C05UGT8HE3H)
- Used in: Rows 6, 11, 31

---

# ⬥ Timing Discrepancies Requiring Clarification

**⚠️ NOTE: The following timing discrepancies were identified between the checklist and SOPs/recordings. Clarification required:**

### 1. AML Letter Timing ⚠️ CLARIFICATION NEEDED

**Context:**
- **Row 7 (Subscription):** "on or before BD-3" - BD team to provide transaction hash to NAV team and prepare AML letter
- **Row 37 (Redemption):** "10th day of the month" - BD to provide NAV team the AML letter with transaction hash details

**⚠️ KEY NOTE:** AML letters are **100% BD team responsibility** - FinOps does not chase or handle AML letters (all handled by BD)

**Timing Difference:**
- Subscription AML: Prepared/sent at BD-3 (before month-end)
- Redemption AML: Provided at 10th day (after month-end close)

**Question for Confirmation:**
- Is this timing difference intentional? (Subscription happens before month-end, redemption executes on 10th day, so different AML timing may make sense?)
- Or should both be at same time (either both at BD-3 or both at 10th day)?

**Impact:** Affects BD team workflow timing (FinOps not impacted - this is BD responsibility)

---

### 2. Monetization Frequency ✅ CLARIFIED

**Resolution:**
- **TWO types of fees require monetization** with different frequencies:
  - **Management Fees:** Monthly (every 10th day of month)
  - **Performance Fees:** Quarterly (every 3-6 months)
  
**Process:**
- Both management and performance fees are paid on 10th day of month (when due)
- Monetization (conversion to fiat) occurs after payment:
  - Management fees: Monetized monthly (every 10th day)
  - Performance fees: Monetized quarterly (when performance fees are due)

**Checklist Row 43:** Refers to monetization process (applies to both types, but frequency differs by fee type)

**Impact:** Clarified - no discrepancy, just different fee types with different payment schedules

---

# ⬥ Quick Reference Guide

**For Onboarding New Team Members:**
1. Read this checklist first (understand chronological workflow)
2. Read [Month-End Process Overview](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md) (understand high-level process)
3. Read [Subscriptions and Redemptions](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md) (understand investor activity)
4. Read [NAV Reconciliation Methodology](KNW_FO_XCOF_NAV-Reconciliation-Methodology_2025-12-15.md) (understand reconciliation process)
5. Practice with supervised execution (follow checklist step-by-step with mentor)

**For Executing Month-End:**
1. Start at BD-3 (top of checklist)
2. Complete each item sequentially
3. Check off items as completed
4. Click links for detailed methodology when needed
5. Verify critical dependencies before moving to next phase

**For Troubleshooting:**
1. Identify which phase you're in (BD-3, BD1, BD2-BD4, BD5, 10th day)
2. Check corresponding detailed methodology file
3. Review anti-patterns and common issues in methodology
4. Escalate to supervisor if issue not documented

---

# ⬥ Version History

**v1.0 (2025-12-17):**
- Initial creation from XCOF Process Checklist CSV
- Added master navigation structure with links to detailed methodology files
- Added timeline visualization and responsible party matrix
- Added critical dependencies and system references
- Documented timing discrepancies requiring clarification
- Established as primary navigation document for XCOF knowledge base

