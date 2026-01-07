---
File-Type: Knowledge
Department: FO_FinOps
Topic: XCOF Funds
Description: Track record update process, report distribution workflow, and communication standards for BD team notifications
Last-Updated: 2025-12-17
---

**Track Record and Reporting**

# Quick Links

**Related Knowledge Files:**
- [Process Checklist and Master Navigation](KNW_FO_XCOF_Process-Checklist-and-Master-Navigation_2025-12-17.md) - Master checklist
- [Month-End Process Overview](KNW_FO_XCOF_Month-End-Process-Overview_2025-12-15.md) - Month-end workflow
- [Document Management and File Storage](KNW_FO_XCOF_Document-Management-and-File-Storage_2025-12-17.md) - File locations

---

# ⬥ Overview

**Purpose:**
This document standardizes the track record update process, report distribution workflow, and communication protocols for notifying BD team when numbers are finalized.

**Key Processes:**
- XCOF Track Record update (AUM and MTD% performance)
- Report distribution to BD team (investor capital roll, account statements, crypto notebook)
- Communication via Slack/Telegram when numbers finalized
- Communication channel protocols

**Timing:** BD5 (5 business days after month-end) - after NAV package approval

---

# ⬥ Track Record Update Process

## Overview

**Purpose:** Update XCOF Track Record document with final AUM and MTD% performance for each fund

**Timing:** BD5 (after NAV package approval and before BD team notification)

**Responsible Party:** Ops

**Frequency:** Monthly (every month-end cycle)

**Track Record Location:** `XCOF/XCOF Track Record/XCOF_Track-Record_[Current Date].xlsx`

**Track Record Link:** [XCOF Track Record Spreadsheet](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)

---

## Track Record Document Structure

**File Format:** Excel workbook

**Tabs:**
- **Summary Tab:** Combined view of all funds (AUM and MTD% performance)
- **Fund-Specific Tabs:** Individual tabs for each fund with historical performance
- **Charts Tab:** Performance visualization (line charts for AUM and MTD% over time)
- **Notes Tab:** Methodology notes, assumptions, and data sources

**Columns (Typical Structure):**
- Date (YYYY-MM)
- Fund Name
- AUM (Assets Under Management)
- MTD% (Month-to-Date Performance)
- Inception Date
- Cumulative Return Since Inception
- Comments/Notes

---

## Track Record Update Workflow

### Step 1: Access Track Record Document

**Process:**
1. Navigate to Google Drive: `XCOF/XCOF Track Record/`
2. Open current track record file: `XCOF_Track-Record_[Current Date].xlsx`
3. If creating new file for new year: Copy previous year's file and rename with current year

**Access:**
- Ops team: Full access (edit)
- BD team: Read access (view only)
- CFO: Read access (view only)

---

### Step 2: Extract Final AUM and MTD% from NAV Package

**Data Source:** NAV package (approved on BD5)

**Process:**
1. Open NAV package for each fund
2. Locate final AUM:
   - Found in: Account Statement (summary page)
   - Or: Investor Capital Roll (total ending balance column)
3. Locate final MTD%:
   - Found in: Account Statement (performance section)
   - Or: Financials Excel (Income Statement - return calculation)

**Example Data Extraction:**
- **Fund:** BTC-A
- **AUM:** $5,234,567 (from Account Statement summary page)
- **MTD%:** +2.34% (from Account Statement performance section)
- **Date:** 2025-12-31 (month-end date)

---

### Step 3: Update Track Record Document

**Process:**
1. Open Summary Tab in Track Record
2. Add new row for current month (YYYY-MM)
3. Enter data for each fund:
   - Date: YYYY-MM-DD (last day of month)
   - Fund Name: [Fund Name]
   - AUM: [Final AUM from NAV]
   - MTD%: [Final MTD% from NAV]
   - Comments: [Any notable events - subscriptions, redemptions, special circumstances]

**Example Row Entry:**
| Date | Fund Name | AUM | MTD% | Comments |
|------|-----------|-----|------|----------|
| 2025-12-31 | BTC-A | $5,234,567 | +2.34% | Standard month-end, 2 subscriptions processed |
| 2025-12-31 | DHBTC | $3,456,789 | +1.89% | 1 full redemption processed (Georgios) |

---

### Step 4: Update Fund-Specific Tabs

**Process:**
1. Navigate to fund-specific tab (e.g., "BTC-A" tab)
2. Add new row for current month
3. Enter detailed data:
   - Date
   - Beginning AUM
   - Subscriptions (if any)
   - Redemptions (if any)
   - Performance (MTD%)
   - Ending AUM
   - Cumulative Return Since Inception

**Example Fund-Specific Entry:**
| Date | Beginning AUM | Subscriptions | Redemptions | Performance | Ending AUM | Cumulative Return |
|------|---------------|---------------|-------------|-------------|------------|-------------------|
| 2025-12-31 | $5,000,000 | +$300,000 | -$100,000 | +2.34% | $5,234,567 | +15.67% |

---

### Step 5: Update Charts Tab

**Process:**
1. Navigate to Charts Tab
2. Verify charts automatically update with new data (if using dynamic charts)
3. If manual update needed:
   - Update chart data range to include new row
   - Verify chart displays correctly
   - Adjust axes if needed (for scale changes)

**Charts Included:**
- AUM over time (line chart for each fund)
- MTD% performance over time (line chart for each fund)
- Combined AUM (stacked area chart - all funds)

---

### Step 6: Save and Version Control

**Process:**
1. Save track record document
2. Export copy to local backup
3. If significant changes (new fund added, structure changed): Save as new version with version number
4. Document changes in Notes Tab

**Version Control:**
- Standard monthly updates: No version number (same filename)
- Structural changes: Save as `XCOF_Track-Record_v[N]_[Date].xlsx`
- Keep previous version in Archive subfolder

---

## Track Record Quality Assurance

**Validation Checks:**
1. **AUM matches NAV package:** Cross-check AUM with Account Statement summary
2. **MTD% matches NAV package:** Cross-check MTD% with Account Statement performance section
3. **Subscriptions/Redemptions accounted for:** Verify activity tracker totals match track record entries
4. **Cumulative Return calculation correct:** Verify formula is accurate
5. **Charts display correctly:** Visual check that charts updated properly

**Common Errors:**
- **AUM mismatch:** Using beginning AUM instead of ending AUM
- **MTD% sign error:** Showing negative return as positive (or vice versa)
- **Missing subscription/redemption:** Not accounting for capital activity in AUM calculation
- **Formula error:** Cumulative return formula broken after new row added

---

## Track Record Document Location

**Google Drive Path:**
```
XCOF/XCOF Track Record/XCOF_Track-Record_[Current Date].xlsx
```

**Link:** [XCOF Track Record Spreadsheet](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)

**Backup Location:**
- Ops team shared network drive (if available)
- Local backup exported monthly after track record update

---

# ⬥ Report Distribution to BD Team

## Overview

**Purpose:** Distribute NAV package files to BD team for investor communication and review

**Timing:** BD5 (after NAV package approval and file extraction)

**Responsible Party:** Ops

**Frequency:** Monthly (every month-end cycle)

---

## Files Distributed to BD Team

**Core Files:**
1. **Investor Capital Roll (Excel):** Historical balance and performance for each investor
2. **Account Statement (PDF):** Fund-level summary and performance
3. **Crypto Notebook (Excel):** Asset balances and exchange breakdown

**Optional Files (if requested):**
- Financials (Excel - IS, BS, Schedules)
- Investor Statements (PDFs - individual investor statements)

---

## Distribution Workflow

### Step 1: Extract Files from NAV Package (BD5)

**Process:**
1. Unzip NAV package for each fund
2. Extract core files:
   - Investor Capital Roll (Excel)
   - Account Statement (PDF)
   - Crypto Notebook (Excel)
3. Rename files following naming convention (see Document Management knowledge file)
4. Save files to: `XCOF/NAV Packages/[YYYY-MM]/[Fund Name]/`

---

### Step 2: Share Files with BD Team

**Method 1: Google Drive Share Link (Preferred)**

**Process:**
1. Navigate to NAV Packages folder for current month
2. Select files to share (Investor Capital Roll, Account Statement, Crypto Notebook)
3. Right-click → Share → Get link
4. Set permissions: "Anyone with the link can view" (or restricted to XBTO.com domain)
5. Copy share link

**Method 2: Slack Channel Upload (Alternative)**

**Process:**
1. Navigate to Slack channel #bd_xcof-monthly
2. Upload files directly to Slack
3. Add message: "NAV package files for [Fund Name] - [Month YYYY]"
4. Tag BD team members for visibility

**Preferred Method:** Google Drive share link (avoids Slack file size limits and maintains organized file structure)

---

### Step 3: Notify BD Team

**Channel:** Slack #bd_xcof-monthly

**Message Template:**
```
📊 XCOF Numbers Finalized - [Month YYYY]

Hi team,

NAV packages have been approved and numbers are finalized for [Month YYYY].

**Files Available:**
- Investor Capital Roll
- Account Statement
- Crypto Notebook

**Google Drive Link:** [Insert link to NAV Packages folder]

**Summary:**
- BTC-A: AUM $[X], MTD% [Y]%
- DHBTC: AUM $[X], MTD% [Y]%
- [Other funds...]

Please review and let me know if you need any additional information.

[Ops Team Member Name]
```

**Example:**
```
📊 XCOF Numbers Finalized - December 2025

Hi team,

NAV packages have been approved and numbers are finalized for December 2025.

**Files Available:**
- Investor Capital Roll
- Account Statement
- Crypto Notebook

**Google Drive Link:** https://drive.google.com/drive/folders/...

**Summary:**
- BTC-A: AUM $5,234,567, MTD% +2.34%
- DHBTC: AUM $3,456,789, MTD% +1.89%

Please review and let me know if you need any additional information.

Dan
```

---

## BD Team Access to NAV Package Files

**Access Permissions:**
- BD team has read access to NAV Packages folder
- BD team can view all files but cannot edit
- BD team can download files for investor communication

**Access Request:**
- If BD team needs edit access: Contact Ops supervisor
- If BD team needs historical files: Navigate to Historical Archive folder

---

# ⬥ Communication Channels

## Slack Channels

### #bd_xcof-monthly

**Purpose:** Monthly timeline distribution and finalized numbers notification

**Usage:**
- Share Funds Timeline (BD-3)
- Notify when numbers finalized (BD5)
- Distribute NAV package files (BD5)

**Participants:**
- Ops team (Dan, [others])
- BD team (Chloe, [others])
- Supervisor (as needed)

**Message Frequency:**
- 2x per month: Timeline distribution (BD-3), Numbers finalized (BD5)

**Message Format:**
- Use 📊 emoji for finalized numbers posts
- Use 📅 emoji for timeline posts
- Tag BD team members (@Chloe, @[others]) for visibility

---

### #team_xcof-investor-activity

**Purpose:** Investor activity notifications and BD team coordination

**Usage:**
- Subscription/redemption status updates
- Inquire about incomplete/unsigned documents
- Investor-related issues or questions
- AML letter coordination

**Participants:**
- Ops team
- BD team
- Compliance (as needed)

**Message Frequency:**
- As needed throughout month (typically 5-10 messages per month-end cycle)

**Message Format:**
- Tag specific team member if action required
- Use clear subject lines (Subscription - [Investor Name], Redemption - [Investor Name])
- Include relevant details (fund name, amount, transaction hash if applicable)

---

### #xcof_ops (Internal Ops Coordination)

**Purpose:** Internal Ops coordination for month-end processing

**Usage:**
- File management issues
- Process questions
- Error escalations
- Internal notes and documentation

**Participants:**
- Ops team only
- Supervisor (as needed)

**Message Frequency:**
- Daily during month-end cycle (BD-3 through 10th day)

**Message Format:**
- Informal, internal communication
- Document key decisions and agreements
- Log issues for future reference

---

## Telegram (Alternative Communication)

**Purpose:** Quick notifications and updates (alternative to Slack)

**Usage:**
- Management fee payment notifications (10th day)
- Urgent issues or escalations
- Quick status updates

**Participants:**
- Ops team
- Supervisor
- CFO (as needed)

**When to Use:**
- If Slack is unavailable
- For urgent notifications that need immediate attention
- For notifications to team members who prefer Telegram

**Note:** Telegram is secondary to Slack - use Slack as primary communication channel

---

# ⬥ Communication Templates

## Funds Timeline Distribution (BD-3)

**Channel:** Slack #bd_xcof-monthly

**Template:**
```
📅 XCOF Funds Timeline - [Month YYYY]

Hi team,

Attached is the Funds Timeline for [Month YYYY] month-end close.

**Key Dates:**
- BD-3 ([Date]): SubRed docs preparation, NAV communication
- BD1 ([Date]): Fund sweeps execution
- BD2-BD4 ([Date]-[Date]): NAV package review, fee review
- BD5 ([Date]): Approval, portal updates, report distribution
- 10th Day ([Date]): Redemption execution, fee payment

**Expected Subscriptions:** [Number] ([List investor names])
**Expected Redemptions:** [Number] ([List investor names])

Please confirm all subscription/redemption documents are signed and ready for processing.

[Ops Team Member Name]
```

---

## Numbers Finalized Notification (BD5)

**Channel:** Slack #bd_xcof-monthly

**Template:**
```
📊 XCOF Numbers Finalized - [Month YYYY]

Hi team,

NAV packages have been approved and numbers are finalized for [Month YYYY].

**Files Available:**
- Investor Capital Roll
- Account Statement
- Crypto Notebook

**Google Drive Link:** [Insert link]

**Summary:**
- [Fund Name 1]: AUM $[X], MTD% [Y]%
- [Fund Name 2]: AUM $[X], MTD% [Y]%
- [Fund Name 3]: AUM $[X], MTD% [Y]%

**Next Steps:**
- Redemption execution: [10th day date]
- Fee payment: [10th day date]
- Investor statement release: [10th day date]

Please review and let me know if you need any additional information.

[Ops Team Member Name]
```

---

## Subscription/Redemption Inquiry (As Needed)

**Channel:** Slack #team_xcof-investor-activity

**Template:**
```
**Subscription - [Investor Name]** (or **Redemption - [Investor Name]**)

Hi @[BD Team Member],

I'm checking on the status of the [subscription/redemption] document for [Investor Name] in [Fund Name].

**Details:**
- Investor: [Full Legal Name]
- Fund: [Fund Name]
- Amount: [Amount] [Currency]
- Expected Date: [Date]

**Status:** [Awaiting signature / In DocuSign / Missing from Google Drive]

Can you confirm the status and expected completion date? We need this signed by BD-3 ([Date]) to process in current month-end cycle.

Thank you,
[Ops Team Member Name]
```

---

## Management Fee Payment Notification (10th Day)

**Channel:** Telegram (or Slack #xcof_ops)

**Template:**
```
✅ XCOF Management Fees Paid - [Month YYYY]

Management fees have been paid to XBTOI for [Month YYYY].

**Summary:**
- [Fund 1]: $[Amount] USDC
- [Fund 2]: $[Amount] USDC
- [Fund 3]: $[Amount] USDC
- **Total:** $[Total Amount] USDC

**Transaction Hashes:**
- [Fund 1]: [Hash]
- [Fund 2]: [Hash]
- [Fund 3]: [Hash]

Portal updated and Activity Tracker updated.

[Ops Team Member Name]
```

---

# ⬥ Report Distribution Best Practices

## Timing

**BD5 (After NAV Approval):**
- Extract files from NAV packages
- Update track record
- Distribute files to BD team
- Notify via Slack #bd_xcof-monthly

**Do Not Distribute Before BD5:**
- Files may change during review (BD2-BD4)
- Numbers are not final until NAV package approved
- Premature distribution causes confusion

---

## File Format

**Preferred Formats:**
- Investor Capital Roll: Excel (.xlsx) - allows BD team to sort/filter
- Account Statement: PDF (.pdf) - preserves formatting
- Crypto Notebook: Excel (.xlsx) - allows BD team to analyze

**Do Not Distribute:**
- Draft files (marked as "draft" or "v1")
- Unapproved NAV packages (before BD5)
- Working files from XCOF Review folder (internal only)

---

## Communication Clarity

**Subject Line Standards:**
- Use clear, descriptive subject lines
- Include fund name and month/year
- Use emojis for visual clarity (📊 for numbers, 📅 for timeline)

**Message Content:**
- Include summary of key numbers (AUM, MTD%)
- Provide direct link to files (Google Drive)
- List next steps and key dates
- Tag relevant team members for visibility

---

# ⬥ Communication Response Protocols

## BD Team Requests Additional Files

**Request:** BD team needs additional files (Financials, Investor Statements)

**Response:**
1. Verify files exist in NAV Packages folder
2. Share Google Drive link to specific files
3. If files don't exist: Check NAV package (may not have been included)
4. If files missing from NAV package: Contact NAV admin to request

**Response Time:** Same day (within 4 hours)

---

## BD Team Reports Discrepancy

**Request:** BD team identifies discrepancy in numbers (AUM, MTD%, investor balance)

**Response:**
1. Verify discrepancy in NAV package
2. Compare with Mobo portal data (for cross-check)
3. If discrepancy confirmed: Escalate to NAV admin
4. If BD team error: Clarify correct interpretation of data
5. Document resolution in Slack #team_xcof-investor-activity

**Response Time:** Same day (urgent - affects investor communication)

---

## BD Team Requests Historical Data

**Request:** BD team needs historical NAV packages or track record data

**Response:**
1. Navigate to Historical Archive folder (for 3+ year old files)
2. Navigate to NAV Packages folder (for recent months)
3. Share Google Drive link to specific folder or files
4. If data not available: Escalate to supervisor

**Response Time:** Within 24 hours

---

# ⬥ Key Principles

**Timeliness:**
- Distribute files on BD5 (immediately after NAV approval)
- Notify BD team same day numbers finalized
- Respond to BD team requests within 4 hours (same day)

**Accuracy:**
- Verify track record numbers match NAV package
- Double-check AUM and MTD% before distribution
- Cross-check with Mobo portal for consistency

**Clarity:**
- Use clear, structured messages (not ambiguous)
- Include all relevant details (fund name, date, amounts)
- Provide direct links to files (not vague references)

**Accessibility:**
- BD team can access NAV Packages folder anytime (read access)
- Files organized in clear folder structure (easy to find)
- Historical data available in Historical Archive folder

---

# ⬥ Common Issues and Resolutions

## Issue 1: BD Team Cannot Access Google Drive Folder

**Problem:** BD team reports "Access Denied" when clicking Google Drive link

**Resolution:**
1. Verify BD team has read access to NAV Packages folder
2. If access missing: Contact Google Workspace admin to grant access
3. Send updated share link with appropriate permissions
4. Test link before sending to BD team

---

## Issue 2: Track Record Numbers Don't Match NAV Package

**Problem:** AUM or MTD% in track record doesn't match NAV package

**Resolution:**
1. Re-extract data from NAV package (verify source)
2. Check if using correct column (ending balance vs. beginning balance)
3. Verify date matches (month-end date)
4. If discrepancy persists: Contact NAV admin for clarification
5. Update track record with corrected numbers
6. Notify BD team of correction via Slack

---

## Issue 3: Slack Notification Not Received by BD Team

**Problem:** BD team reports not seeing Slack notification about finalized numbers

**Resolution:**
1. Verify message posted to correct channel (#bd_xcof-monthly)
2. Re-post message and tag BD team members directly (@Chloe, @[others])
3. If Slack issue persists: Send email as backup notification
4. Consider adding Slack reminders for critical notifications

---

# ⬥ Reference Materials

**Google Drive Links:**
- XCOF Track Record: [Track Record Spreadsheet](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)
- NAV Packages Folder: [NAV Packages](https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w)
- Funds Review Workbook: [Review Workbook](https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ)
- Activity Tracker: [Fund Activity Tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)
- Funds Timeline: `G:\Shared drives\Financial Ops Documents\7. Fund Admin`

**Slack Channels:**
- #bd_xcof-monthly: [Slack Channel](https://xbto-workspace.slack.com/archives/C05UGT8HE3H)
- #team_xcof-investor-activity: [Slack Channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V)
- #xcof_ops: (internal Ops coordination)

**Communication Templates:** See sections above for timeline distribution, numbers finalized, subscription/redemption inquiry, fee payment notification

---

# ⬥ Version History

**v1.0 (2025-12-17):**
- Initial creation based on XCOF Process Checklist analysis
- Added track record update process and workflow
- Added report distribution workflow to BD team
- Added communication channel standards and templates
- Added best practices for timing, format, clarity, and accessibility
- Added common issues and resolutions

