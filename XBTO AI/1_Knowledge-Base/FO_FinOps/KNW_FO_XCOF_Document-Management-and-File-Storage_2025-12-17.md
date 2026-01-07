---
File-Type: Knowledge
Department: FO_FinOps
Topic: XCOF Funds
Description: Document management including XCOF folder structure, DocuSign workflow, file naming conventions, and file storage locations
Last-Updated: 2025-12-17
---

**Document Management and File Storage**

# Quick Links

**Related Knowledge Files:**
- [Process Checklist and Master Navigation](KNW_FO_XCOF_Process-Checklist-and-Master-Navigation_2025-12-17.md) - Master checklist
- [Subscriptions and Redemptions](KNW_FO_XCOF_Subscriptions-and-Redemptions_2025-12-15.md) - Sub/red processes
- [NAV Communication Protocols](KNW_FO_XCOF_NAV-Communication-Protocols_2025-12-17.md) - NAV communication standards

---

# ⬥ Overview

**Purpose:**
This document standardizes file management, storage locations, naming conventions, and document workflows for all XCOF operations to ensure consistency, easy retrieval, and audit compliance.

**Key Areas:**
- XCOF folder structure in Google Drive
- DocuSign workflow for subscription/redemption documents
- File naming conventions for NAV packages, statements, and working files
- File extraction methodology from NAV packages
- Document version control and archival

**Storage Platforms:**
- **Google Drive:** Primary storage for all XCOF documents (shared drive)
- **DocuSign:** Subscription and redemption document signing workflow
- **NAV Portal:** NAV package download (temporary - files then saved to Google Drive)
- **Mobo Portal:** Balance sheet extracts (temporary - downloaded for reconciliation, not saved)

---

# ⬥ XCOF Folder Structure (Google Drive)

## Primary Folder Organization

**Root Folder:** `XCOF` (Google Drive shared drive)

**Top-Level Structure:**
```
XCOF/
├── NAV Packages/
│   ├── [YYYY-MM]/
│   │   ├── [Fund Name]/
│   │   │   ├── NAV Package (zipped)
│   │   │   ├── Investor Capital Roll (Excel)
│   │   │   ├── Account Statement (PDF)
│   │   │   ├── Crypto Notebook (Excel)
│   │   │   ├── Financials (Excel - IS, BS, Schedules)
│   │   │   └── Investor Statements (PDFs)
├── Subscriptions/
│   ├── [YYYY]/
│   │   ├── [YYYY-MM]/
│   │   │   ├── [Fund Name]/
│   │   │   │   ├── [Investor Name]_Subscription_[Date].pdf
├── Redemptions/
│   ├── [YYYY]/
│   │   ├── [YYYY-MM]/
│   │   │   ├── [Fund Name]/
│   │   │   │   ├── [Investor Name]_Redemption_[Date].pdf
├── XCOF Review/
│   ├── [YYYY-MM]/
│   │   ├── [Fund Name]_Mgmt-Fees_Review_[Date].xlsx
│   │   ├── [Fund Name]_Perf-Fees_Review_[Date].xlsx
│   │   ├── Funds-Review-Workbook_[Date].xlsx
├── XCOF Fees/
│   ├── [YYYY-MM]/
│   │   ├── XCOF_Mgmt-Fees_Summary_[Date].xlsx
│   │   ├── XCOF_Perf-Fees_Summary_[Date].xlsx
├── XCOF Track Record/
│   └── XCOF_Track-Record_[Current Date].xlsx
├── Activity Tracker/
│   └── Fund-Activity-Tracker_[Current Date].xlsx
└── Historical Archive/
    ├── [YYYY]/
    │   └── [Archived files older than 3 years]
```

---

## Folder Purpose and Usage

### NAV Packages Folder

**Purpose:** Store all NAV packages downloaded from NAV portal

**Structure:**
- Organized by year-month (YYYY-MM)
- Separate subfolder for each fund
- Contains all extracted files from NAV package

**Files Stored:**
- NAV Package (original zipped file)
- Investor Capital Roll Excel file
- Account Statement PDF
- Crypto Notebook Excel file
- Financials Excel (Income Statement, Balance Sheet, Schedules)
- Investor Statements PDFs (multiple files - one per investor)

**Timing:** Files saved during BD2-BD5 (after NAV package download and review)

**Access:** Ops team, BD team (read-only), Supervisor (full access)

---

### Subscriptions Folder

**Purpose:** Store all signed subscription documents

**Structure:**
- Organized by year, then year-month
- Separate subfolder for each fund
- Individual PDF files for each investor subscription

**Files Stored:**
- Signed subscription documents (downloaded from DocuSign)
- AML letters (prepared by BD team)
- Supporting documentation (if any)

**Naming Convention:**
```
[Investor Name]_Subscription_[YYYY-MM-DD].pdf
```

**Example:**
```
John-Doe_Subscription_2025-12-28.pdf
```

**Timing:** Files saved during BD-3 (after DocuSign signature completion)

**Access:** BD team (full access), Ops team (read access)

**Google Drive Link:** [Shared Drive - XCOF Subscriptions/Redemptions](https://drive.google.com/drive/folders/1F4VmkVcQFf8uvL9bPh5VcAik9jVP5ReM)

---

### Redemptions Folder

**Purpose:** Store all signed redemption documents

**Structure:**
- Organized by year, then year-month
- Separate subfolder for each fund
- Individual PDF files for each investor redemption

**Files Stored:**
- Signed redemption documents (downloaded from DocuSign)
- Redemption request forms
- Wallet address verification documents

**Naming Convention:**
```
[Investor Name]_Redemption_[YYYY-MM-DD].pdf
```

**Example:**
```
Georgios-Vlachos_Redemption_2025-11-10.pdf
```

**Timing:** Files saved during BD-3 (after DocuSign signature completion)

**Access:** BD team (full access), Ops team (read access)

**Google Drive Link:** [Shared Drive - XCOF Redemptions](https://drive.google.com/drive/folders/16OYaWsodzmKdOQ0wxqoGQuR0EKVGfejT)

---

### XCOF Review Folder

**Purpose:** Store reviewed fee workbooks and Funds Review Workbook

**Structure:**
- Organized by year-month (YYYY-MM)
- Separate files for management fees, performance fees, and comprehensive review

**Files Stored:**
- Management fees review workbooks (per fund)
- Performance fees review workbooks (per fund)
- Funds Review Workbook (comprehensive - all tabs completed)

**Naming Convention:**
```
[Fund Name]_Mgmt-Fees_Review_[YYYY-MM-DD].xlsx
[Fund Name]_Perf-Fees_Review_[YYYY-MM-DD].xlsx
Funds-Review-Workbook_[YYYY-MM-DD].xlsx
```

**Example:**
```
BTC-A_Mgmt-Fees_Review_2025-12-05.xlsx
DHBTC_Perf-Fees_Review_2025-12-05.xlsx
Funds-Review-Workbook_2025-12-05.xlsx
```

**Timing:** Files saved during BD2-BD4 (after fee review and workbook completion)

**Access:** Ops team (full access), Supervisor (full access), CFO (read access for audit)

---

### XCOF Fees Folder

**Purpose:** Store fee summary documents (monthly management fees, quarterly performance fees)

**Structure:**
- Organized by year-month (YYYY-MM)
- Summary files for all funds combined

**Files Stored:**
- Monthly management fees summary
- Quarterly performance fees summary (if applicable)

**Naming Convention:**
```
XCOF_Mgmt-Fees_Summary_[YYYY-MM-DD].xlsx
XCOF_Perf-Fees_Summary_[YYYY-MM-DD].xlsx
```

**Example:**
```
XCOF_Mgmt-Fees_Summary_2025-12-05.xlsx
XCOF_Perf-Fees_Summary_2025-12-05.xlsx
```

**Timing:** Files saved during BD2-BD4 (after fee summary preparation)

**Access:** Ops team (full access), BD team (read access), CFO (full access)

---

### XCOF Track Record Folder

**Purpose:** Store track record document with historical AUM and MTD% performance

**Files Stored:**
- XCOF Track Record (single file, updated monthly)

**Naming Convention:**
```
XCOF_Track-Record_[Current Date].xlsx
```

**Update Frequency:** Monthly on BD5 (after NAV package approval)

**Access:** Ops team (full access), BD team (read access), CFO (read access)

**Note:** See [Track Record and Reporting](KNW_FO_XCOF_Track-Record-and-Reporting_2025-12-17.md) for update process details

---

### Activity Tracker Folder

**Purpose:** Store Fund Activity Tracker (subscription/redemption tracking, finance tab updates)

**Files Stored:**
- Fund Activity Tracker (single file, updated continuously)

**Naming Convention:**
```
Fund-Activity-Tracker_[Current Date].xlsx
```

**Update Frequency:** Continuous updates throughout month-end cycle

**Access:** Ops team (full access), BD team (read/comment access)

**Google Sheets Link:** [Fund Activity tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

**Tabs:**
- Finance (fee payment tracking, redemption tracking)
- Ongoing Activity and Movements (subscription/redemption status)

---

### Historical Archive Folder

**Purpose:** Archive files older than 3 years for long-term storage and audit compliance

**Structure:**
- Organized by year
- Mirrors primary folder structure

**Archival Policy:**
- Files older than 3 years moved to Historical Archive
- Original folder structure maintained
- Read-only access for audit purposes

**Access:** Supervisor (full access), Ops team (read-only), Auditors (read-only with approval)

---

# ⬥ DocuSign Workflow

## Overview

**Purpose:** Manage subscription and redemption document signing workflow through DocuSign

**Platform:** DocuSign (BD team has access)

**Responsible Party:** BD Team (Chloe)

**Timing:**
- **Subscriptions:** Documents sent for signature as soon as investor commits
- **Redemptions:** Documents sent for signature as soon as redemption requested
- **Download Signed Docs:** On or before BD-3 for month-end processing

---

## DocuSign Access

**Who Has Access:**
- BD Team (Chloe) - Full access (send, manage, download)
- Ops Team - No direct access (relies on BD team to provide signed docs)

**DocuSign Inbox:**
- URL: [DocuSign Account](https://account.docusign.com)
- BD team inbox contains all subscription and redemption documents
- Organized by status: Awaiting Signature, Completed, Declined, Voided

**Access Request:** Contact BD team lead if Ops needs temporary access for troubleshooting

---

## Subscription Document Workflow

### Step 1: BD Team Sends Subscription Document

**Process:**
1. Investor commits to subscription
2. BD team prepares subscription document in DocuSign
3. Document sent to investor for signature
4. **Critical:** Ensure signature line for Nico (fund director) is included

### Step 2: Investor Signs Document

**Process:**
1. Investor receives DocuSign email
2. Investor reviews and signs document
3. DocuSign sends confirmation email to BD team

### Step 3: BD Team Downloads Signed Document (On or Before BD-3)

**Process:**
1. BD team accesses DocuSign inbox
2. Filter for completed subscription documents
3. Download signed PDF files
4. Save to Google Drive: `XCOF/Subscriptions/[YYYY]/[YYYY-MM]/[Fund Name]/`

**Naming Convention:**
```
[Investor Name]_Subscription_[YYYY-MM-DD].pdf
```

### Step 4: Ops Verifies Document Receipt (BD-3)

**Process:**
1. Ops checks Activity Tracker for expected subscriptions
2. Ops verifies signed documents exist in Google Drive
3. If missing: Ops inquires BD team via Slack #team_xcof-investor-activity
4. **Critical:** Cannot proceed to sweep (BD1) without signed documents

---

## Redemption Document Workflow

### Step 1: BD Team Sends Redemption Document

**Process:**
1. Investor requests redemption
2. BD team prepares redemption document in DocuSign
3. Document sent to investor for signature
4. **Critical:** Ensure signature line for Nico (fund director) is included
5. **Current Issue:** Redemption documents missing Nico signature line (needs correction)

### Step 2: Investor Signs Document

**Process:**
1. Investor receives DocuSign email
2. Investor reviews and signs document
3. DocuSign sends confirmation email to BD team

### Step 3: BD Team Downloads Signed Document (On or Before BD-3)

**Process:**
1. BD team accesses DocuSign inbox
2. Filter for completed redemption documents
3. Download signed PDF files
4. Save to Google Drive: `XCOF/Redemptions/[YYYY]/[YYYY-MM]/[Fund Name]/`

**Naming Convention:**
```
[Investor Name]_Redemption_[YYYY-MM-DD].pdf
```

### Step 4: Ops Verifies Document Receipt (BD-3)

**Process:**
1. Ops checks Activity Tracker for expected redemptions
2. Ops verifies signed documents exist in Google Drive
3. If missing: Ops inquires BD team via Slack #team_xcof-investor-activity
4. **Critical:** Cannot proceed to redemption execution (10th day) without signed documents

---

## Unsigned/Incomplete Document Protocol

**Issue:** Subscription or redemption document unsigned or incomplete as of BD-3

**Process:**
1. **Ops identifies missing documents:**
   - Check Activity Tracker for expected sub/red
   - Verify Google Drive for signed document
   - If missing: Document is unsigned or incomplete

2. **Ops inquires BD team:**
   - Post in Slack #team_xcof-investor-activity
   - Tag BD team member (Chloe)
   - Request status update on missing document

3. **BD team responds with status:**
   - **Awaiting Signature:** Investor has not signed yet
   - **In Progress:** Document sent but awaiting signature
   - **Declined/Voided:** Investor declined or document needs revision

4. **Resolution:**
   - **If awaiting signature:** BD team follows up with investor
   - **If revision needed:** BD team revises and resends document
   - **If cannot be signed by BD1:** Subscription/redemption deferred to next month

**Impact:** Unsigned documents at BD-3 may delay sweep (BD1) or redemption execution (10th day)

---

## Common DocuSign Issues

### Issue 1: Missing Signature Line for Nico

**Problem:** Redemption documents currently missing signature line for Nico (fund director)

**Impact:** Document may not be valid without fund director signature

**Resolution:**
1. BD team to update redemption document template in DocuSign
2. Add signature line for Nico
3. Ensure consistent with subscription document format

**Temporary Workaround:** Obtain Nico signature separately (not via DocuSign)

---

### Issue 2: Investor Did Not Receive DocuSign Email

**Problem:** Investor reports not receiving DocuSign email

**Resolution:**
1. BD team checks DocuSign inbox for email status
2. Verify investor email address is correct
3. Resend DocuSign email
4. If issue persists: Send document via alternative method (email attachment for wet signature)

---

### Issue 3: DocuSign Document Expired

**Problem:** Document expired before investor signed

**Resolution:**
1. BD team extends document expiration date in DocuSign
2. Resend notification to investor
3. Follow up via phone or email to expedite signature

---

# ⬥ File Naming Conventions

## NAV Package Files

**NAV Package (Zipped):**
```
[Fund Name]_NAV-Package_[YYYY-MM].zip
```

**Example:**
```
BTC-A_NAV-Package_2025-12.zip
```

**Investor Capital Roll:**
```
[Fund Name]_Capital-Roll_[YYYY-MM-DD].xlsx
```

**Example:**
```
BTC-A_Capital-Roll_2025-12-05.xlsx
```

**Account Statement:**
```
[Fund Name]_Account-Statement_[YYYY-MM-DD].pdf
```

**Example:**
```
BTC-A_Account-Statement_2025-12-05.pdf
```

**Crypto Notebook:**
```
[Fund Name]_Crypto-Notebook_[YYYY-MM-DD].xlsx
```

**Example:**
```
BTC-A_Crypto-Notebook_2025-12-05.xlsx
```

**Financials:**
```
[Fund Name]_Financials_[YYYY-MM-DD].xlsx
```

**Example:**
```
BTC-A_Financials_2025-12-05.xlsx
```

**Investor Statements:**
```
[Fund Name]_[Investor Name]_Statement_[YYYY-MM-DD].pdf
```

**Example:**
```
BTC-A_John-Doe_Statement_2025-12-05.pdf
```

---

## Working Files

**Funds Review Workbook:**
```
Funds-Review-Workbook_[YYYY-MM-DD].xlsx
```

**Fee Review Workbooks:**
```
[Fund Name]_Mgmt-Fees_Review_[YYYY-MM-DD].xlsx
[Fund Name]_Perf-Fees_Review_[YYYY-MM-DD].xlsx
```

**Fee Summary:**
```
XCOF_Mgmt-Fees_Summary_[YYYY-MM-DD].xlsx
XCOF_Perf-Fees_Summary_[YYYY-MM-DD].xlsx
```

---

## Naming Convention Rules

**General Principles:**
- Use hyphens (-) for spaces in names
- Use underscores (_) to separate sections
- Use YYYY-MM-DD date format (ISO 8601)
- Use descriptive names (no abbreviations unless standard)
- Include fund name, file type, and date in all file names

**Examples:**
- ✅ `BTC-A_Capital-Roll_2025-12-05.xlsx`
- ❌ `capital roll.xlsx` (no fund name, no date, spaces)
- ❌ `btca_cr_20251205.xlsx` (abbreviations, unclear)

---

# ⬥ File Extraction Methodology

## Overview

**Purpose:** Extract files from NAV packages (zipped format) and save to Google Drive in organized structure

**Timing:** BD5 (5 business days after month-end)

**Process:** Unzip NAV packages and save extracted files to appropriate folders

---

## NAV Package Extraction Process

### Step 1: Download NAV Packages from NAV Portal (BD2)

**Process:**
1. Access NAV portal with Ops credentials
2. Navigate to fund packages section
3. Download NAV package for each fund (zipped file)
4. Save zipped files to: `XCOF/NAV Packages/[YYYY-MM]/[Fund Name]/`

**Example:**
```
XCOF/NAV Packages/2025-12/BTC-A/BTC-A_NAV-Package_2025-12.zip
```

---

### Step 2: Unzip NAV Packages (BD5)

**Process:**
1. Navigate to NAV Packages folder for current month
2. Right-click on zipped NAV package
3. Select "Extract" or "Unzip"
4. Files extract to same folder location

**Extracted Files (Typical):**
- Investor Capital Roll (Excel)
- Account Statement (PDF)
- Crypto Notebook (Excel)
- Financials (Excel - may include multiple tabs: IS, BS, Schedules)
- Investor Statements (Multiple PDFs - one per investor)

---

### Step 3: Rename Extracted Files

**Process:**
1. Rename each extracted file following naming convention
2. Include fund name, file type, and date
3. Example:
   - Original: `capital_roll_dec2025.xlsx`
   - Renamed: `BTC-A_Capital-Roll_2025-12-05.xlsx`

**Why Rename:**
- Consistency across all files
- Easy identification when searching
- Clear date reference for version control

---

### Step 4: Organize Files in Folder Structure

**Process:**
1. Keep extracted files in fund-specific folder: `XCOF/NAV Packages/[YYYY-MM]/[Fund Name]/`
2. Verify all expected files are present:
   - ✅ Investor Capital Roll
   - ✅ Account Statement
   - ✅ Crypto Notebook
   - ✅ Financials
   - ✅ Investor Statements (one per investor)

**If files are missing:**
1. Check NAV package contents (may be incomplete)
2. Contact NAV admin to request missing files
3. Document missing files in Slack #xcof_ops

---

## File Organization Best Practices

**Keep Original Zipped File:**
- Do not delete original zipped NAV package
- Useful for audit purposes
- Enables re-extraction if files corrupted

**Create Subfolders if Needed:**
- If many investor statements: Create `Investor-Statements/` subfolder
- If multiple financials versions: Create `Financials-Archive/` subfolder
- Maintain clear structure for easy navigation

**Version Control:**
- If NAV provides revised package: Save as separate file with version suffix
- Example: `BTC-A_NAV-Package_2025-12_v2.zip`
- Document reason for revision in Slack #xcof_ops

---

# ⬥ Document Version Control

## Version Numbering

**Files with Multiple Versions:**
- Funds Review Workbook (may have drafts and final version)
- Fee Review Workbooks (may have revisions after feedback)
- Track Record (updated monthly but maintain history)

**Version Format:**
```
[Filename]_v[N]_[YYYY-MM-DD].xlsx
```

**Example:**
```
Funds-Review-Workbook_v1_2025-12-04.xlsx (draft)
Funds-Review-Workbook_v2_2025-12-05.xlsx (revised after feedback)
Funds-Review-Workbook_2025-12-05.xlsx (final - no version number)
```

**Final Version Naming:**
- Remove version number from final file
- Keep date for reference
- Move draft versions to Archive subfolder

---

## Archival Policy

**When to Archive:**
- Files older than 3 years
- Draft versions after final is saved
- Superseded documents (replaced by updated version)

**Where to Archive:**
- Historical Archive folder for 3+ year old files
- Archive subfolder within same directory for drafts/superseded files

**Access:**
- Archived files: Read-only
- Only supervisor can delete archived files (requires CFO approval for audit compliance)

---

# ⬥ Access Control

## Google Drive Permissions

**Ops Team:**
- Full access to all XCOF folders (read, write, delete)
- Primary responsibility for file management

**BD Team:**
- Full access to Subscriptions and Redemptions folders
- Read access to NAV Packages, XCOF Review, XCOF Fees
- Comment access to Activity Tracker

**Supervisor:**
- Full access to all folders
- Can grant temporary access for auditors or external parties

**CFO:**
- Read access to XCOF Review, XCOF Fees, NAV Packages
- Full access for audit purposes (with supervisor approval)

**Auditors:**
- Read-only access to Historical Archive (with supervisor approval)
- Temporary access for audit period only
- Access revoked after audit completion

---

## File Sharing Protocols

**Internal Sharing (within XBTO):**
- Use Google Drive share links with appropriate permissions
- Default: View only (unless edit access required)
- Track who has access to sensitive files

**External Sharing (with NAV, investors, auditors):**
- Requires supervisor approval
- Use secure file transfer method (Google Drive share with expiration date)
- Log all external file shares in Slack #xcof_ops

**Prohibited:**
- Emailing files with sensitive investor information (use Google Drive share links)
- Storing files on personal devices or drives
- Sharing files via unapproved platforms (Dropbox, personal email)

---

# ⬥ Backup and Recovery

## Backup Strategy

**Google Drive Automatic Backup:**
- Google Drive automatically backs up all files
- Files recoverable for 30 days after deletion
- Version history maintained for 30 days (can restore previous versions)

**Manual Backup (Critical Files):**
- Activity Tracker: Export to Excel and save local copy weekly
- Track Record: Export to Excel and save local copy monthly
- Funds Review Workbook: Save final version to local drive after completion

**Backup Location (Local):**
- Ops team shared network drive (if available)
- Password-protected external drive (for offline backup)
- **Critical:** Do not store backups on personal devices

---

## Recovery Protocols

**Accidental Deletion:**
1. Check Google Drive Trash (files recoverable for 30 days)
2. If not in Trash: Contact Google Workspace admin to restore from backup
3. If unrecoverable: Recreate from source data (NAV portal, Activity Tracker history)

**File Corruption:**
1. Check Google Drive version history (30-day history)
2. Restore previous version before corruption
3. If all versions corrupted: Re-extract from original NAV package (zipped file)

**Lost Access:**
1. Contact Google Workspace admin to restore access
2. Verify permissions are correct
3. If permanent access loss: Escalate to supervisor and CFO

---

# ⬥ Best Practices

## File Management Discipline

**Daily:**
- Update Activity Tracker after every subscription/redemption action
- Save files immediately after creation (don't keep unsaved work)
- Use clear, descriptive filenames (no "temp" or "draft" without version numbers)

**Weekly:**
- Review XCOF folders for misplaced files
- Move draft files to Archive subfolder after final version saved
- Export Activity Tracker to local backup

**Monthly (After Month-End Close):**
- Verify all NAV packages extracted and organized
- Verify all signed sub/red documents saved
- Export Track Record to local backup
- Review folder structure for consistency

---

## Common File Management Mistakes

**Mistake 1: Saving Files in Wrong Location**

**Problem:** Files saved to wrong folder (e.g., redemption doc saved to subscriptions folder)

**Prevention:**
- Double-check folder path before saving
- Use consistent folder structure across all months
- Reference this document when unsure of correct location

---

**Mistake 2: Inconsistent File Naming**

**Problem:** Files named inconsistently (e.g., `capital roll dec.xlsx` vs. `BTC-A_Capital-Roll_2025-12-05.xlsx`)

**Prevention:**
- Always follow naming convention in this document
- Use hyphens (-) for spaces, underscores (_) to separate sections
- Include fund name, file type, and date (YYYY-MM-DD)

---

**Mistake 3: Not Saving Original Zipped NAV Package**

**Problem:** Deleting zipped NAV package after extraction (cannot re-extract if files corrupted)

**Prevention:**
- Keep original zipped file in same folder as extracted files
- Do not delete zipped file (disk space is not an issue)
- Useful for audit purposes and recovery

---

**Mistake 4: Overwriting Files Without Version Control**

**Problem:** Saving revised file with same filename (overwrites previous version, cannot recover)

**Prevention:**
- Use version numbers for drafts (`_v1`, `_v2`, `_v3`)
- Keep previous versions in Archive subfolder
- Only remove version number from final file

---

# ⬥ Key Principles

**Organization:**
- Consistent folder structure across all months
- Clear file naming conventions
- Logical grouping of related files

**Accessibility:**
- Files easy to find (descriptive names, organized folders)
- Appropriate access permissions (Ops full, BD read, CFO audit)
- Quick retrieval for month-end processing

**Compliance:**
- Audit trail maintained (version history, archival policy)
- Secure file storage (Google Drive with access control)
- Backup and recovery procedures in place

**Efficiency:**
- Minimize time searching for files
- Standardize workflows (DocuSign, file extraction, renaming)
- Automate where possible (Google Drive sync, DocuSign notifications)

---

# ⬥ Reference Materials

**Google Drive Links:**
- Subscriptions/Redemptions: [SubRed Docs Folder](https://drive.google.com/drive/folders/1F4VmkVcQFf8uvL9bPh5VcAik9jVP5ReM)
- AML Letters: [AML Folder](https://drive.google.com/drive/folders/1GU6LdR5KPL8cpzN2Ha66mm4owF1mooXY)
- NAV Packages: [NAV Packages Folder](https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w)
- Funds Review Workbook: [Review Workbook Folder](https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ)
- XCOF Review (Fees): [XCOF Review Folder](https://drive.google.com/drive/folders/1zjl44L3VxYMJIKWEVNAKvxTFXAvkEfsL)
- XCOF Fees: [XCOF Fees Folder](https://drive.google.com/drive/folders/1-Qx6s1scTorJBzZXsW7_LVDX9vp4APgp)
- Investor Capital Roll: [Capital Roll Folder](https://drive.google.com/drive/folders/1vkdYfe3LsVN2mZ6_ZhrB3Tfac_GQIDdr)
- Account Statements: [Statements Folder](https://drive.google.com/drive/folders/1rUeXEHU5U9Jw4o6JcodcfeOjpRSNijRs)
- Crypto Notebook: [Crypto Notebook Folder](https://drive.google.com/drive/folders/1qjjp759IIl6-ygD2JAOr_B_jpyXGpQzE)
- Activity Tracker: [Fund Activity Tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)
- Funds Timeline: `G:\Shared drives\Financial Ops Documents\7. Fund Admin`

**Slack Channels:**
- #team_xcof-investor-activity: [Slack Channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V)
- #bd_xcof-monthly: [Slack Channel](https://xbto-workspace.slack.com/archives/C05UGT8HE3H)
- #xcof_ops: (internal Ops coordination, file management issues)

**DocuSign Access:**
- URL: [DocuSign Account](https://account.docusign.com)
- Contact BD team (Chloe) for DocuSign inbox access
- Ops team does not have direct DocuSign access (relies on BD team)

**NAV Portal:**
- URL: [NAV Consulting Portal](https://portal.navconsulting.net/navportalcore/login)
- Ops credentials required

**Mobo Portal:**
- URL: [Mobo Portal](https://portal.mobo.trading.prod.xbaws.com)

---

# ⬥ Version History

**v1.0 (2025-12-17):**
- Initial creation based on XCOF Process Checklist analysis
- Added XCOF folder structure for Google Drive
- Added DocuSign workflow for subscription/redemption documents
- Added file naming conventions for NAV packages, statements, and working files
- Added file extraction methodology from NAV packages
- Added document version control and archival policies
- Added access control and file sharing protocols
- Added backup and recovery procedures

