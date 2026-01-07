**File-Type**: Knowledge

**Department**: FinOps

**Topic**: XCOF Funds - Month-End Process

**Last updated:** December 16, 2025

# ⬥ XCOF Month-End Process Overview

This document provides the cornerstone overview of the XCOF funds month-end processing workflow.
This is the foundation document for understanding the complete month-end process from NAV package review through payment processing.

---

# ⬥ NAV Package Review Process

## Package Download and File Management

**NAV Portal Access:**
- Packages are published fund-specific based on completion timing
- Each fund completes independently (e.g., July 2, July 3, July 9, July 11)
- Packages appear in NAV portal when ready for review

**Download Process:**
- Download package from NAV portal
- Save downloaded zip file to "NAV packages" folder in shared Drive
- Rename file for consistency (fund name and date)
- If package is rejected, NAV must re-upload before it becomes visible again

**File Structure:**
NAV packages contain three Excel files:
1. **NAV Crypto Notebook** - Contains all portfolios, valuations, and investments
2. **Capital Roll** - Investor history from inception (subscriptions, redemptions, beginning balance, income)
3. **Financial Reports** - Combination of balance sheet, income statements, and detailed equity schedule

## Balance Sheet Review

**Purpose:** All balance sheet items must tie to mobile portal balance

**Process:**
- Open balance sheet Excel file (fund name with date)
- Review all line items
- Verify each item matches mobile portal balance
- Filter by year and month to confirm all figures are captured

**Verification:**
- Total amounts should match across reports
- Example: If Capital Roll shows 578, Financial Reports should also show 578
- This verification confirms all transactions are captured in both reports

## Capital Roll vs Financial Reports Comparison

**Capital Roll History:**
- Cumulative from fund inception
- Contains all investor activity from beginning

**Financial Reports:**
- Month-specific (e.g., June only)
- Contains same month data as Capital Roll but isolated to that period

**Verification Process:**
- Filter Capital Roll by year (e.g., 2025)
- Select specific month
- Compare totals between Capital Roll and Financial Reports
- Confirm all month transactions appear in both reports
- Usually automated and consistent between reports

---

## NAV Package Structure (Detailed)

**Fund Admin Report (NAV Package) Components:**
Each fund's package consists of:
1. **Excel Financial Reports** - Includes balance sheet and income statements
2. **Crypto Notebook** - Exchange balances, portfolio valuations
3. **Account Statements** - Account-level detail
4. **Investor Capital History Roll** - Complete investor history from inception
5. **Investor Statements** - Individual investor statements

**Download and Storage:**
- **NAV Portal:** [portal.navconsulting.net/navportalcore/login](https://portal.navconsulting.net/navportalcore/login)
- **Storage Location:** [NAV Packages Drive Folder](https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w)
- Finance team downloads packages from NAV portal and stores in shared Drive

**Package File Structure (3 Excel Files):**
1. **NAV Crypto Notebooks** - Exchange balances, portfolio positions
2. **Date - Name of Fund** - Just for the month (e.g., June). Everything in here is in the capital
3. **Capital Roll - Investors History** - From the beginning: Subscriptions, redemptions, beginning balance, income

**First Check:**
- Check between files 2 and 3 to make sure everything is reflected
- File 2 contains Operating Expense Schedule - what is charged to fund or XBTOI if above/below $10M threshold

---

## XCOF Fund Fee Structure (Reference)

**Purpose:** Quick reference for management and performance fees across all XCOF funds.

**Fee Schedule:**

| Fund | Management Fees | Performance Fees | Share Class | Base Asset |
|------|----------------|------------------|-------------|------------|
| XCOF Trend USD | 2% | 20% | B | USD |
| XCOF Trend SOL | 2% | 20% | B | SOL |
| XCOF Trend BTC | 2% | 20% | B | BTC |
| XCOF Trend ETH | 2% | 20% | B | ETH |
| XCOF DH BTC | 1% | 10% | B | BTC |
| XCOF Original | 2% | 20% | B | USD |

**Fee Calculation Notes:**
- **Management Fees:** Calculated monthly (annual rate / 12)
  - Formula: (Investor EOM balance × management fee %) / 12 = monthly management fee
  - Example: $100,000 × 2% / 12 = $166.67 monthly management fee
- **Performance Fees:** Calculated quarterly (subject to high watermark provision)
  - Formula: (Investor gains from inception × performance fee %) = cumulative performance fee
  - High watermark provision: Only charged on cumulative profit above prior high watermark
- **Share Class:** All current funds are Share Class B

**Use Cases:**
- Fund switch estimate calculations (redemption fee adjustments)
- Month-end fee validation (verify correct percentages applied)
- Investor communication (fee disclosure)
- Portal entry verification (confirm fee amounts)

---

## Fund Month-End Cut-Off

**Current Cut-Off:**
- **20:00:00 UTC** on the last day of the month
- **Previously:** 24:00:00 UTC (changed to 20:00:00 UTC)

**Limitation:**
- Exchange statements only allow 24:00:00 UTC to be extracted from the system
- This creates a timing discrepancy that must be accounted for in reconciliation

**Impact:**
- Portal balance sheet extraction must account for cut-off time difference
- Reconciliation must verify balances match at correct cut-off time

---

## Fund Review Workbook

**Purpose:**
- Finance team creates fund review workbook monthly
- Used for recalculation, reconciliation, and checking of financial data
- **Location:** [Fund Review Workbook Drive Folder](https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ?q=parent:18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ%20sharedwith:dan.peterson%40xbto.com)

**Workbook Tabs:**

### Tab 1: "XBTO Portal"

**Purpose:** Plot Mobo balance sheet and reconcile with NAV

**Process:**
1. Plot the Mobo balance sheet
2. Identify the Fund name of each account
3. Make a summary of BTC, ETH, and SOL conversion rate to USD
4. Insert another column for Local Currency Balance (converted amount):
   - BTC for DH BTC/Trend BTC
   - ETH for Trend ETH
   - SOL for Trend SOL
   - USD for Original/Trend USD

**Reconciliation of Each Account Amount:**

**1. Exchanges - Compare with Crypto Notebook:**
- If amounts are tied (Mobo same with NAV): Highlight cell in green
- If amounts are different: Highlight cell in blue → Take note of NAV crypto notebook exchange balance → Calculate the variance

**Exchange Balance Reconciliation:**
- Portfolios balance from NAV crypto notebook are manually compared with portfolio balance reflected in Mobo portal
- If there's any difference, Finance team assesses whether it's material or not
- If immaterial: Waived
- If material: Investigated further
- Finance Operations Team extracts exchange statements from exchange site to support correct balance to be recorded

**2. Cash - Update Balance:**
- Update balance in "Balance in currency" column based on NAV records and actual bank balance
- If amounts are tied (Mobo same with NAV): Highlight cell in green
- If amounts are different: Highlight cell in pink → Update with correct amount

**Cash Reconciliation:**
- Finance Team checks cash balance from BCB account of each fund
- Note any difference in records of either NAV or Mobo portal
- Update portal with correct cash balance

**3. Management / Performance Fees Payable & Other Receivables/Liabilities:**
- Update balance in "Balance in currency" column based on NAV records
- If amounts are tied (Mobo same with NAV): Highlight cell in green
- If amounts are different: Highlight cell in pink → Update with correct amount

**Management & Performance Fees Payable Reconciliation:**
- Finance Team recalculates management & performance fees payable
- Note any difference in records of either NAV or Mobo portal
- Other receivables/liabilities are also reassessed if reasonable

### Tab 2: "Check"

**Purpose:** Summary of differences in Fund's AUM between NAV records vs Recalculation (Mobo adjusted AUM)

**Content:**
- "AUM XBTO Portal" per fund - Formula derived from Tab "XBTO Portal" column "LCY Currency"
- "XBTO Portal Adjusted AUM" - After deduction of any redemption for the month
- Comparison: NAV AUM vs Portal Adjusted AUM
- Difference calculation

### Tab 3: "AUM MTD"

**Purpose:** Summary of AUM and MTD% of each fund as of month-end

**Content:**
- **AUM:** Formula driven from NAV AUM in "Tab Check"
- **MTD%:** Net rate of return of the Fund
  - **Source:** NAV package financial report tab "Detailed Equity Schedule"
- **Rate:** Conversion rate in USD from Mobo portal as of month-end cut-off timestamp

### Tab 4: "SubRed"

**Purpose:** Check if all subscriptions and redemptions for the month were captured by Fund Admin

**Process:**
- Finance team checks NAV package financial report Excel Tab "Detailed Equity Schedule"
- Verify subscriptions and redemptions are recorded:
  - Amount
  - Investor name
  - Recorded in respective Fund at right month period

**Example:**
- DH BTC Subscription of Andres Rodriguez 1 BTC was recorded by Fund Admin
- Finance team checks: Amount, investor name, if recorded in respective Fund at right month period

### Tab 5: "Portal Update"

**Purpose:** Summary of all accounts need to update in Mobo portal

**Content:**
- Usually includes:
  - Management fees payable
  - Performance fees payable
  - Cash
  - Other receivables/liabilities

**Use:** This tab provides the list of accounts that need portal updates after reconciliation

### Tab 6: "MIF exp"

**Purpose:** Summary of Management fees and Performance fees of each fund with comparison of NAV records vs Recalculation

**Process:**
- Recalculation is performed per investor level per fund
- Total amounts are brought forward to fund review workbook
- Comparison: NAV records vs Recalculation

**NAV Package Sources:**
- **Management Fee Tab:** From NAV package financial report Excel tab "Management Fee"
- **Incentive Fee Tab:** From NAV package financial report Excel tab "Incentive Fee"

**Fee Calculation Methodology:**
- **Management Fee per Month:** MF rate based on PPM multiplied by ending balance of each investor divided by 12 months
  - **MF Rate Range:** 1%-2%
- **Performance Fee per Month:** PF rate based on PPM multiplied by cumulative profit of each investor less prior month's incentive
  - **PF Rate Range:** 10%-20%

**PPM/OM Reference:**
- Private Placement Memorandum (PPM) / Offering Memorandum (OM)
- **Location:** [PPM/OM Drive Folder](https://drive.google.com/drive/folders/1fXjvwuIHf_wI87UCTNRD-LMXxFEPU9oQ)

### Tab 7: "MIF payment"

**Purpose:** Summary of Management fees and Performance fees payable (amount paid) for each fund

**Content:**
- Management fees paid per fund
- Performance fees paid per fund
- Payment tracking

### Tab 8: "XCOF FB"

**Purpose:** Summary list of Management fees and Performance fees transaction payments processed in XCOF Fireblocks workspace

**Content:**
- Transfer of amount from XCOF fund to XBTOI
- Fireblocks transaction tracking
- Payment verification

---

## Balance Sheet Reconciliation Process

**Main Comparison Items:**
1. **Portfolio (Exchange Balance)** - Compare with Crypto Notebook
2. **Cash Balance** - Compare with BCB account and NAV records
3. **Management Fees Payable** - Recalculate and compare
4. **Performance Fees Payable** - Recalculate and compare
5. **Other Receivables (Due from Affiliates)** - Reassess if reasonable
6. **Other Liabilities (Trade Payables, Due to Affiliates)** - Reassess if reasonable

**Reconciliation Process:**
1. Open Financial Reports Excel (balance sheet)
2. Extract balance sheet from Mobo portal (see extraction methods below)
3. Compare each line item between NAV and Mobo portal
4. Identify discrepancies
5. Determine source of truth (NAV or Portal)
6. Update portal if NAV is correct, or reject NAV package if NAV is incorrect

---

## Mobo Portal Balance Sheet Extraction

### Method 1: Balance Sheet as of 24:00:00 UTC

**Process:**
1. Log in Mobo Portal
2. Drop down Management → Click Hourly Balance Sheet
3. Filter the Legal Entity and select "XBTO Crypto Opportunities Fund SAC Ltd"
4. Select a date (month-end; sample: 06/30/2025)
5. Click Expand All in the upper right corner
6. Click Export

**Portal URL:** [portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report](https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report)

### Method 2: Balance Sheet with Custom Timestamp (Other than 24:00:00 UTC)

**Process:**
1. Log in Mobo Portal
2. Drop down Middle Office → Click Audit Extracts
3. Click End of Day Balance Sheet Line Items
4. Select Entity XCOF
5. Select a date (month-end; sample: 06/30/2025)
6. Select End of Day Hour (month-end time cut-off; sample: 20:00:00 UTC)

**Portal URL:** [portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items](https://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items)

**Use Case:** When fund cut-off is 20:00:00 UTC (not 24:00:00 UTC)

---

## NAV Portal Approval Process

**Purpose:**
- Approve or reject NAV packages after review
- Any incorrect balance should be corrected and noted
- If NAV package is incorrect: Finance team rejects report and leaves comments in portal
- If incorrect record is Mobo portal: Adjust internally
- If everything is inline and adjusted accordingly: Finance team approves reports in NAV portal

**Approval Process:**
1. Log in NAV Portal
2. Select NAV Status
3. Click approve for specific Fund
4. Add approval instructions (sample: "Please release the investors statements on July 10, 2025.")

**NAV Portal URL:** [portal.navfundservices.com/navportalcore/email-preview?routeName=/client/status-page&clientID=2535](https://portal.navfundservices.com/navportalcore/email-preview?routeName=/client/status-page&clientID=2535)

**Key Principle:** Only approve after all discrepancies are resolved and portal updates are complete.

---

## Release of Financial Reports

**Process:**
1. Once all funds reports are finalized
2. Finance team posts AUM, MTD%, and rate conversion in Fund Tracker
3. Notify BD team in Slack channel for summary of final performance for the month

**Fund Tracker:**
- **Location:** [Fund Tracker Spreadsheet](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)
- **Content:** AUM, MTD%, rate conversion posted monthly

---

## Mobo Portal Update Process

**Purpose:** Update portal balance sheet after NAV package review and approval

**Process:**
1. Log in Mobo Portal
2. Drop down Management → Select Balance Entry
3. Open Select Accounts page
4. Filter in the right side the Legal Entity (sample: XCOF)
5. Tickmark the account numbers need to be updated
6. Input start date and end date in the upper right corner
7. Click Show Balances

**Update Process:**
- Update balance of each account from date of month-end to date of update (sample: June 30 to July 7, 2025)
- **Timing:** This process should be done once review of NAV package has been completed and approved in NAV portal

**Key Principle:** Portal updates happen after NAV approval, not before.

---

## NAV Contact Information

**General Email:**
- **XBTO@nav.com** (group email)

**Team Members:**
- **Amit** - Senior Manager
- **Bhawana** - Uses general email
- **Bona** - Primary contact (uses general email)
- **Deepak** - Senior Manager (has individual email)

**Account Categories:**
- Audit Fees
- Legal Fees
- Fund Admin Fees

---

# ⬥ Operating Expenses

## Expense Categories

**Three Primary Categories:**
1. **Admin Fees** - Fund administration fees (includes financial statements preparation)
2. **Legal Fees** - CML (Continental) and Walkers
3. **Audit Fees** - RSM (auditor)

**Additional Expenses:**
- Bank charges (small amounts)

## AUM-Based Expense Allocation

**Threshold:** $10 million AUM at month-end

**Allocation Rules:**
- **Above $10M AUM:** Expenses charged directly to the fund
- **Below $10M AUM:** Expenses charged to XBTOI on behalf of the fund

**AUM Determination:**
- AUM snapshot captured at end of reporting month (e.g., June 30)
- Determined on 5th business day of following month
- Used for expense allocation decision for that month's expenses

**Timing:**
- Expenses are liabilities until NAV package is finalized
- Payment occurs in third week of following month (e.g., July third week for June expenses)
- Package must be finalized (10th of month) before payment is made
- Never paid in advance - always based on finalized package

**Example:**
- DHBTC (Diamond Hands BTC) exceeds $10M → Expenses charged to fund
- Original fund below $10M → Expenses paid by XBTOI

---

## Self-Sustaining vs. Reimbursed Funds

**Self-Sustaining Funds (DHBTC):**
- AUM exceeds $10 million threshold
- Fund covers its own administrative fees and expenses
- Process: Accrue expenses → Instruct payments to vendors
- **Frequency:** Expense reconciliation done once per year (annual process)
- **Payment Method:** Direct payment from fund BCB account

**Reimbursed Funds (Original, Trend, etc.):**
- AUM below $10 million threshold
- XBTOI pays expenses on behalf of fund
- Process: Book expenses → Offset with reimbursement from investment manager
- **Result:** No net payment from fund (expenses shown but netted off)
- **Audit Requirement:** All funds must display expenses (even if offset) to meet audit standards

**Key Principle:** Process differs based on AUM threshold. Self-sustaining funds (DHBTC) require annual expense reconciliation and payment instructions. Other funds show expenses but they're offset by XBTOI reimbursement.

---

## Expense Reconciliation Process (DHBTC)

**Purpose:**
- Reconcile fund expenses and accruals for self-sustaining funds
- Verify actual expenses against accruals
- Calculate additional payments needed
- Provide payment instructions to NAV

**Timing:**
- Annual process (typically done once per year)
- Review previous year actuals vs. accruals
- Forecast current year expenses
- Make payment adjustments as needed

**Process Overview:**
1. Review previous year's expense accruals vs. actuals
2. Identify shortfalls or over-accruals
3. Calculate current year expense estimates
4. Determine payment amounts and timing
5. Provide payment instructions to NAV

---

## Expense Types and Accrual Methodology

### Audit Fees

**2024 Audit Fee Process:**
- **Actual Amount:** $20,600 (DHBTC share of total audit fees)
- **Previous Accrual:** $7,000 (under-accrued)
- **Previous Payment:** $7,000 (allocated from May 2025 payment of $13,763.99)
- **Remaining Balance:** $13,600 owed to XBTOI (for 2024 audit fees)

**2025 Audit Fee Accrual:**
- **Accrual Amount:** $21,000 (YTD for 2025)
- **Rationale:** Slight increase from 2024 actual ($20,600)
- **Payment Timing:** Mid-2026 (after audit completion)
- **Note:** Do not pay until after audit is complete

**Key Points:**
- Audit fees are typically invoiced in October (after June audit report finalized)
- This timing can cause shortfalls in November/December accruals
- Accruals should anticipate actual amounts to avoid shortfalls

### Annual License Fee (BMA)

**2024 Annual License Fee:**
- **Amount:** $312.50 (DHBTC share)
- **Status:** Accrued and paid (no adjustment needed)

**2025 Annual License Fee:**
- **Total Fee:** $1,250 (Professional Class B fund license)
- **Fund Share:** $416.67 (divided by 3 active funds - DHE no longer active)
- **Accrual:** $416.67 (December 2025 YTD)
- **Payment Timing:** Can be paid before end of December (amount is known)

**Calculation:** Total BMA license fee divided by number of active funds.

### Annual Government Fee (ROC)

**2024 Annual Government Fee:**
- **Amount:** $722.50 (DHBTC share of $2,890.50 total)
- **Payment:** Paid in December 2023 (for 2024)
- **Status:** Zero additional payment needed for 2024

**2025 Annual Government Fee:**
- **Components:**
  - Annual government fee: $2,095
  - Segregated accounts fee: Included
  - ROC regulatory fee: Included
- **Total:** $1,258.33 (divided by 3 active funds)
- **Accrual:** $1,258.33 (December 2025 YTD)
- **Payment Timing:** Can be paid before end of December (amount is known)

**Note:** Annual government fee is paid to Registrar of Companies (ROC) for company registration. Distinct from BMA license fee.

### Legal Fees

**Legal Fee Providers:**
- **CML (Continental Management):** Corporate secretarial, registered office, legal services
- **Walkers:** Legal services

**2024 Legal Fees:**
- **Total:** $5,728.99 (combined Walkers and CML)
- **DHBTC Share:** Calculated by dividing total by 4 funds
- **Status:** Paid in full

**2025 Legal Fees - CML:**
- **Forecast Method:** Average June and September invoices (first two quarters with charges)
- **Q4 Estimate:** Use average (no Q1 charge occurred)
- **Total Estimated:** $20,625 (divided by 3 funds = $6,875 per fund)
- **Accrual:** $6,875 (December 2025 YTD)
- **Payment Timing:** Mid-2026 (Q4 actual charge not yet known)

**2025 Legal Fees - Walkers:**
- **Common Expense Invoice:** $3,253.80 (August 8, 2025)
- **DHBTC Share:** $1,084.60 (divided by 3 funds)
- **Accrual:** $1,084.60 (December 2025 YTD)

**Corporate Secretarial Fee:**
- **Amount:** $4,000 (paid to Continental, not government)
- **Classification:** Legal expense (not separate line item)
- **Included in:** CML legal fees calculation
- **Note:** This fee was initially missing from calculations - must be included

**Total 2025 Legal Fees Accrual:** $7,959.60 ($6,875 + $1,084.60)

### Financial Statement Preparation Fees

**NAV Accrual:** $2,000 (standard amount)
- **Verification:** Check against engagement letter/SLA
- **Instruction to NAV:** Recognize fees based on SLA (no specific amount needed)
- **Note:** NAV should populate this amount themselves

### Bank Charges

**Treatment:**
- **Accrual:** Not required (visible on bank statements)
- **Instruction to NAV:** "Please refer to bank statements"
- **Rationale:** Bank charges are small and visible, no need to accrue separately

---

## Expense Reconciliation Workflow

### Step 1: Review Previous Year Actuals vs. Accruals

**Process:**
1. Review Darlene's working file (OPEX file)
2. Compare 2024 accruals to actual invoices
3. Identify shortfalls or over-accruals
4. Calculate additional payments needed

**Example - 2024 Audit Fees:**
- Accrued: $7,000
- Actual: $20,600
- Paid: $7,000 (from May 2025 payment)
- Additional Payment Needed: $13,600

### Step 2: Calculate Current Year Accruals

**Process:**
1. Review invoices for current year (if available)
2. Forecast expenses for remaining months
3. Calculate fund share (divide by number of active funds)
4. Set accrual amounts for NAV

**Forecasting Methods:**
- **Audit Fees:** Use previous year actual + slight increase
- **License/Government Fees:** Known amounts (can be paid immediately)
- **Legal Fees:** Average previous quarters (if available) or use actual invoices

### Step 3: Prepare Payment Instructions

**Known Payments (Can Pay Before Year-End):**
- Annual License Fee (BMA): $416.67
- Annual Government Fee (ROC): $1,258.33
- 2024 Audit Fee Reimbursement: $13,600
- **Total Known Payments:** $15,275.00

**Future Payments (Mid-2026):**
- 2025 Audit Fees: $21,000 (after audit completion)
- CML Legal Fees: $6,875 (after Q4 invoice received)

**Payment Instructions to NAV:**
1. Set up transfer for $15,275.00
2. Breakdown: $416.67 + $1,258.33 + $13,600.00
3. Copy John (BCB account approver)
4. Include supporting invoices

### Step 4: BCB Account Management

**Account Balance Check:**
- Verify sufficient funds in BCB account for payments
- Account: XCOF DHBTC BCB account
- **Note:** Must account for NAV's monthly fee (not yet taken)

**Shortfall Handling:**
- If insufficient funds: Instruct traders to sell assets
- Example: Sell ~0.5 BTC, convert to USDC, off-ramp to BCB
- **Message to Traders:** "Sell half a bitcoin to top up account for fund operating expenses (OPEX)"
- **Exchange:** Binance Diamond Hands main account

**BCB Account Nicknames:**
- Update account nicknames in BCB system for readability
- Use entity name from bank statements (XCOF drive)
- Apply to all BCB accounts (not just DHBTC)

### Step 5: Prepare Summary for NAV

**Summary Sheet Structure:**
1. Copy relevant data from working file (B4 to H20)
2. Format numbers: Two decimal places, comma separator
3. Remove 2024 payments from 2025 columns
4. Add comments for NAV:
   - Accrue $21,000 for 2025 audit fees (paid mid-2026)
   - Accrue $416.67 for BMA annual license fee (pay before year-end)
   - Accrue $1,258.33 for annual government fee (pay before year-end)
   - Accrue $6,875 for CML legal fees (paid mid-2026)
   - Accrue $1,084.60 for Walkers legal fees
   - Financial statement prep fees: Refer to SLA
   - Bank charges: Refer to bank statements

**Supporting Documentation:**
- Include all invoices as proof
- Provide breakdown of calculations
- Explain any discrepancies or adjustments

---

## Key Principles

**Accrual Accuracy:**
- Accrue based on actual invoices when available
- Forecast conservatively when actuals not yet known
- Adjust accruals closer to year-end (more actuals available)

**Payment Timing:**
- Known amounts: Pay before year-end if possible
- Unknown amounts: Pay after invoices received (typically mid-next year)

**Documentation:**
- Maintain clear audit trail
- Provide supporting invoices
- Explain calculation methodology
- Note any special circumstances

**Process Differentiation:**
- **DHBTC (Self-Sustaining):** Annual expense reconciliation, direct payments
- **Other Funds (Reimbursed):** Expenses shown but offset by XBTOI reimbursement

---

# ⬥ Fee Calculations

## Management Fees

**Basis:** Equity balance (beginning balance + gross income)

**Rate:** 1% monthly

**Share Class Rules:**
- **Class A Shares:** Exempt from management fees (employees, affiliates)
- **Class B Shares:** Subject to 1% management fee

**Calculation Process:**
- Management fee base = Beginning balance + Gross income
- Management fee = Management fee base × 1%
- NAV provides hard-posted numbers without calculation breakdown
- Recalculation required to verify accuracy

**Verification:**
- Check management fee base against detailed equity schedule
- Verify percentage used (1% for Class B)
- Confirm beginning balance matches previous month ending balance
- Gross income comes from NAV calculation (not independently calculated)

## Performance Fees (Incentive Fees)

**Basis:** Profit (positive performance only)

**Calculation:**
- Based on profit for the period
- Only charged if performance is positive
- Subject to high-water mark (must recover losses before new fees charged)

**Verification:**
- Recalculate to verify NAV's calculation
- Check against detailed equity schedule
- Confirm profit calculation is correct

---

## Performance Fee Calculation Methodology

### High Watermark and Loss Carry Forward

**Key Concept:**
- Performance fees are calculated based on **cumulative profit from inception** (not just quarterly period)
- **Loss carry forward provision:** If investor has cumulative loss, no performance fee charged
- **High watermark:** Once performance fee paid, watermark resets to that level
- **Purpose:** Prevents charging performance fees twice on same gains (due to volatility)

**Calculation Basis:**
- **Cumulative Profit:** Total income from fund inception (not just current quarter)
- **Formula:** Cumulative Profit × 20% = Cumulative Incentive Fee
- **Monthly Fee:** Current month cumulative fee - Prior months cumulative fee

**Key Principle:** Cumulative profit tracked from inception, not reset each quarter.

---

### Step-by-Step Calculation Process

**Step 1: Calculate Cumulative Profit**
1. Get investor's total income from inception (from NAV Capital Roll History)
2. Include all income: Realized P&L, unrealized P&L, other income
3. Include incentive fees in cumulative profit (fees not yet paid are part of profit)
4. Result: Cumulative profit from inception

**Step 2: Determine Cumulative Incentive Fee**
1. If cumulative profit is negative (loss) → Cumulative incentive fee = 0
2. If cumulative profit is positive → Cumulative incentive fee = Cumulative profit × 20%
3. Formula: `IF(Cumulative Profit < 0, 0, Cumulative Profit × 20%)`

**Step 3: Calculate Current Month Fee**
1. Get cumulative incentive fee for current month (from Step 2)
2. Get cumulative incentive fee from prior month
3. Current month fee = Current cumulative - Prior cumulative
4. If prior cumulative > current cumulative → Negative fee (reversal needed)

**Example:**
- August cumulative incentive fee: 786
- September cumulative incentive fee: 141
- September monthly fee: 141 - 786 = -645 (reversal)
- Net result: Charge 141 (after reversal of 645)

---

### Loss Carry Forward Provision

**Concept:**
- If investor has cumulative loss (negative cumulative profit), no performance fee charged
- Performance fee only charged when cumulative profit is positive
- Losses must be recovered before new fees charged

**Example:**
- Investor starts with $100
- Month 1: Gains $5 → Cumulative profit: $5 → Fee: $1 (20% of $5)
- Month 2: Loses $10 → Cumulative profit: -$5 → Fee: $0 (loss carry forward)
- Month 3: Gains $3 → Cumulative profit: -$2 → Fee: $0 (still in loss)
- Month 4: Gains $10 → Cumulative profit: $8 → Fee: $1.60 (20% of $8, but already paid $1)
- Current month fee: $1.60 - $1.00 = $0.60

**Key Point:** Loss carry forward prevents charging fees until losses are recovered.

---

### High Watermark Concept

**Definition:**
- High watermark = Highest value on which performance fee was previously paid
- Once fee paid on certain profit level, watermark resets to that level
- Only charge fees on profits above previous watermark

**Example:**
- Q1: Investor makes 7% return → Pays performance fee on 7%
- Q2: Investor loses 10% → No fee (loss carry forward)
- Q3: Investor makes 7% again → Should NOT pay fee again (already paid on 7%)
- Watermark: 7% (highest level fee was paid on)
- Only charge fee if profit exceeds 7%

**Current Implementation:**
- Calculation factors in prior fees paid to prevent double-charging
- Formula: Current cumulative fee - Prior cumulative fee = Monthly fee
- This effectively implements watermark (prevents charging on same gains twice)

**Key Distinction:**
- **Loic's Concept:** Watermark resets to highest level fee was paid on
- **Current Calculation:** Tracks cumulative fees paid, prevents double-charging
- **Result:** Same outcome (prevents double-charging), different methodology

---

### Fee Reversals

**When Reversals Occur:**
- If cumulative profit becomes negative after previously being positive
- If cumulative incentive fee decreases from prior month
- Reversal = Prior cumulative fee - Current cumulative fee (negative amount)

**Example:**
- February: Cumulative profit positive → Cumulative fee: 126
- March: Cumulative profit negative → Cumulative fee: 0
- March monthly fee: 0 - 126 = -126 (reversal of $126)

**Purpose:**
- Brings cumulative incentive fee back to zero when investor has cumulative loss
- Prevents charging fees on losses
- Ensures fees only charged on actual profits

---

### Quarterly Payment vs Monthly Calculation

**Calculation Frequency:**
- **Monthly:** Calculate performance fee each month
- **Payment:** Pay out quarterly (accumulated monthly fees)

**Process:**
1. Calculate monthly performance fee each month
2. Accumulate fees within quarter
3. Pay out total at quarter end (if cumulative profit positive)
4. If loss occurs during quarter, reverse fees (no payout)

**Key Point:** Fees calculated monthly but paid quarterly. Reversals can occur monthly if cumulative profit becomes negative.

---

### Verification Process

**Monthly Verification:**
1. Get cumulative profit from NAV Capital Roll History
2. Calculate cumulative incentive fee (cumulative profit × 20%)
3. Compare to NAV's calculation
4. Verify monthly fee calculation (current - prior)
5. Check for reversals if cumulative profit became negative

**Investor-Specific:**
- Each investor has own cumulative profit calculation
- Each subscription has separate tracking (rate of return differs by subscription date)
- Must verify each investor individually

**Data Source:**
- NAV Capital Roll History (from inception)
- NAV Detailed Equity Schedule (current month)
- Cannot use MTD rate of return (only shows month, not cumulative)

**Key Principle:** Verification requires cumulative data from inception, not just current month.

---

## Gross Income Calculation

## Gross Income Calculation

**Components:**
- Realized P&L (from trading activity)
- Unrealized P&L (from portfolio valuation)
- Other income sources

**Data Source:**
- NAV calculates gross income from API connections to exchanges
- NAV has direct API connections to exchanges (not through portal)
- Portal does not currently calculate realized P&L independently

**Limitation:**
- NAV provides gross income number but limited breakdown
- Detailed breakdown only available in financial statements
- Realized P&L support documentation may be limited
- Auditor may request exchange-level support for realized gains/losses

---

# ⬥ Fee Payment Execution

## Overview

**Purpose:**
- Execute payment of management fees and performance fees (if applicable) from funds to XBTOI
- Convert fee amounts from various currencies to USDC
- Transfer final USDC amount through Circle to BCB (bank)

**Frequency:**
- **Management Fees:** Monthly
- **Performance Fees:** Quarterly (if applicable)

**Key Principle:** Fees are paid from the fund itself (not external sources), as part of the fund's operational expenses.

---

## Fee Payment Timing

**Standard Timing:**
- **Business Days 6-7 (BD6-7):** After NAV package approved (SOP standard)
- **Business Days 6-8 (BD6-8):** After NAV package approved (recordings indicate flexibility)
- **Preferred Days:** Monday or Tuesday (early in week)
- **Avoid:** Friday payments (difficult to fix issues over weekend)

**⚠️ NOTE:** SOP specifies BD6-7, recordings indicate BD6-8. **RECORDINGS ARE MORE CURRENT** - use BD6-8 as standard with BD6-7 as preferred target.

**Rationale:**
- NAV package typically approved by BD5 (Friday)
- Payment early in week allows time to fix portal issues if needed
- Weekend payments create risk (team not available to fix problems)
- Portal updates must happen same day as payment (affects MTD performance)

**Key Principle:** Pay fees early in week after NAV approval to allow time for troubleshooting if portal issues arise.

---

## NAV Package Location and Structure

**File Location:**
- NAV packages saved monthly in G Drive folder
- Organized by month (e.g., 202504 = April 2025)
- Separate folders for different teams (BD team, crypto notebook, etc.)
- Access: G Drive → NAV packages folder
- **NAV Portal:** [portal.navfundservices.com/navportalcore/login](https://portal.navfundservices.com/navportalcore/login)
- **Shared Drive:** [NAV Packages XLS Spreadsheet](https://drive.google.com/drive/u/0/folders/1tlLSw97ZUsPlqOpQg63XwE-Fi73Jcrn4)

**Package Structure:**
- **Balance Sheet:** Shows management fee payable amount
- **Account Summary:** Expense portion shows management fee amount
- **Reporting Currency:** May be in BTC, USD, or other currencies
- **Decimal Places:** Expand to 6 decimal places for accuracy
- **⚠️ CRITICAL:** NAV's raw file is hardcoded with no formulas - double check 10% is calculated correctly (if applicable)

**Management Fee Location:**
- Found in expense portion of account summary
- Same amount reflected in balance sheet (liability section)
- Example: 0.49 BTC in account summary = 0.49 BTC in balance sheet

**Darlaine's Collated Spreadsheet:**
- **Location:** [Shared Drive - Supporting Screenshots](https://drive.google.com/drive/folders/1-Qx6s1scTorJBzZXsW7_LVDX9vp4APgp)
- **Purpose:** Collates all supporting screenshots of Account Statements and management fees per fund
- **Benefit:** Avoids accessing info individually from NAV packages
- **Use:** Reference this spreadsheet instead of searching individual NAV packages

**Screenshot Process:**
- Take screenshot of management fee amount from balance sheet
- Expand to 6 decimal places for accuracy
- Highlight the specific amount
- Save screenshot for approval process
- Send to XCOF Ops channel (Fireblocks approval notification removed)

---

## Fee Payment Workflow

### Step 1: Verify Fee Amounts

**Process:**
- Review fee amounts from NAV package or Darlaine's calculations
- Compare new vs old screenshots to verify updated amounts
- Confirm amounts for each fund and currency type
- Mark completed items to track progress

**NAV Package Review:**
- Open NAV package from G Drive (monthly folder)
- Locate balance sheet and account summary
- Find management fee in expense portion (account summary)
- Verify same amount in balance sheet (liability section)
- Check reporting currency (BTC, USD, etc.)

**Verification:**
- Check that purple highlights indicate updated amounts
- Delete old screenshots (not relevant anymore)
- Ensure all funds are accounted for
- Expand to 6 decimal places for accuracy

**Example Funds:**
- Trend USD: 655 USDT
- XCOF Original: 385 USDT
- Diamond Hands BTC: 4.48936 BTC
- Trend BTC: 0.29 BTC
- Trend ETH: 0.606 ETH
- Trend SOL: 5 SOL

### Step 2: Balance Management Check

**Process:**
1. Verify XCOF Fireblocks workspace has sufficient balance to cover all management fees
2. Check balance in reporting currency across all existing accounts
3. **If insufficient balance:** Contact Nico G to source the shortfall
4. **Rationale:** Must have sufficient funds before initiating transfers

**Balance Verification:**
- Check all fund vaults in XCOF Fireblocks workspace
- Sum total fees needed across all funds
- Verify sufficient balance in each fund's vault
- Account for currency differences (BTC, ETH, SOL, USDC, USDT)

### Step 3: Telegram Snapshot (Before Payment)

**Process:**
1. Navigate to Telegram channel: "XCOF Mobo Metrics"
2. Click hyperlink "/equity" to generate snapshot
3. Capture AUM/Daily/MTD metrics before Fireblocks payment
4. Include message: "Processing the management/performance fees will commence"
5. **Purpose:** Baseline snapshot before fee payment affects metrics

**Snapshot Content:**
- AUM (Assets Under Management)
- Daily performance
- MTD (Month-to-Date) performance
- YTD (Year-to-Date) performance

**Sample Communication:**
- Message: "Processing the management/performance fees will commence"
- Include snapshot with message
- Document baseline metrics for comparison

### Step 4: Transfer Funds from Fund Vaults to XBTOI Main

**Process:**
1. For each fund, transfer fee amount from fund vault to XBTOI main vault
2. Use Fireblocks to execute transfers
3. Copy-paste addresses (never type manually)
4. Include transaction description: "Payment of <fund name> as at <month you are paying for, not current month><year>"
   - Example: "Payment of XCOF DH BTC as at November 2025"

**Currency Handling:**
- **Stablecoins (USDT/USDC):** Transfer directly (no conversion needed yet)
- **Crypto (BTC, ETH, SOL):** Transfer to XBTOI main (will convert later)

**Currency Priority:**
- **USDC is priority:** Preferred for smooth transfers (1:1 with USD)
- **USDT as exception:** Only if insufficient USDC available
- **USDT Note Required:** Must notify NAV if using USDT (not 1:1, requires note in their system)
- **USDT Conversion:** Typically 0.999 something (less than 1:1)
- **Exception Handling:** NAV may accept 1:1 for USDT in exceptional cases only

**Insufficient Funds Handling:**
- **Check Balance First:** Verify sufficient USDC in fund vault before payment
- **If Insufficient:** Contact Nico to convert other assets (USD to USDC, etc.)
- **Conversion Process:** Nico handles conversions (not trading, so US-based team can't do it)
- **Timing:** Calculate needed amounts, send list to Nico (preferably night before)
- **One-Shot Approach:** Send all conversion needs at once (not piecemeal)
- **True-Up Amount Only:** Nico only needs difference (what's needed, not total balance)

**Important Notes:**
- All funds must go to XBTOI main first (consolidation point)
- Do not send directly to Binance from fund vaults
- Whitelist XBTOI main address in Fireblocks

**Transaction Tracking:**
- Record transaction IDs for each transfer
- Include transaction IDs in documentation (courtesy for accounting)
- Mark each fund as complete after transfer

### Step 5: Update XBTOI Workspace Transaction Notes

**Process:**
1. After XCOF Fireblocks transactions are completed, switch to XBTOI Workspace
2. Update notes field in XBTOI Workspace: "Payment of XCOF <fund name> Management Fees as of <month><year>"
3. **Rationale:** Notes from transactions initiated in XCOF Workspace do not carry over to receiving end (XBTOI)
4. **Purpose:** Maintain clear transaction documentation in both workspaces

**Example Note:**
- "Payment of XCOF DH BTC Management Fees as of November 2025"
- "Payment of XCOF Trend ETH Management Fees as of November 2025"

### Step 6: Telegram Snapshot (After Transfer)

**Process:**
1. Take second snapshot from Telegram (XCOF Mobo Metrics)
2. Click "/equity" hyperlink again
3. Capture AUM/Daily/MTD metrics after Fireblocks transfer
4. **Purpose:** Compare metrics before and after fee transfer

### Step 7: Consolidate in XBTOI Main

**Process:**
1. Wait for all transfers to arrive in XBTOI main vault
2. Verify amounts received match amounts sent
3. Sum totals by currency type (e.g., combine multiple BTC entries)
4. Account for any dust or small amounts already in vault

**Verification:**
- Check Fireblocks transaction history for exact amounts received
- Use received amounts (not sent amounts) to account for any fees
- Double-check sums before proceeding

**Dust Handling:**
- Small amounts (e.g., 44 cents BTC, 95 cents USDT) can be included
- Note "plus dust" in transaction description if including small amounts
- All XBTOI funds, so acceptable to consolidate

### Step 8: Transfer to Binance Link Rewards Sub-Account

**Process:**
1. Transfer all currencies from XBTOI main to Binance Link Rewards sub-account
2. Send all at once (BTC, ETH, SOL, USDT together)
3. Include transaction description: "Payment fees"
4. Wait for all deposits to complete (can take time, especially Bitcoin)

**Important:**
- Must send to Link Rewards sub-account (not main account)
- Sub-account prevents co-mingling with other funds
- Wait for exchange confirmations before proceeding

**Timing:**
- Bitcoin: Slowest (can take longest)
- ETH: Faster than Bitcoin
- SOL: Fastest
- USDT: Can be slow (surprisingly)

### Step 9: Request Conversion to USDC

**Process:**
1. Create consolidated table showing all currencies to convert
2. List each currency with exact amount received
3. For multiple entries of same currency (e.g., two BTC entries), sum total
4. Send request to George (trading team) via XCOF Ops channel

**Request Format:**
- List all currencies: BTC, ETH, SOL, USDT
- Show exact amounts received for each
- Request: "Sell [currency] to USDC" (not "liquidate")
- Specify: Funds are in Link Rewards sub-account
- Request: Final USDC amount received and trading fees paid

**Important Details:**
- If Link Rewards sub-account already has USDC, need to know starting balance
- Take screenshot of sub-account balance before sending funds
- Request exact amounts received (not sent amounts)

**Consolidation Logic:**
- George will net everything together
- He wants consolidated view (not individual fund breakdown)
- Final USDC amount will be net of all conversions and fees

### Step 10: Receive Conversion Results

**Process:**
1. George converts all currencies to USDC
2. George provides:
   - Final USDC amount received
   - Trading fees paid
   - Individual currency conversion details (if needed)

**Documentation:**
- Record final USDC amount
- Note trading fees paid
- Calculate cost per token if needed for detailed breakdown
- Update consolidated table with final amounts

### Step 11: Transfer USDC to XBTOI Vault

**Process:**
1. Transfer all USDC from Binance Link Rewards sub-account back to XBTOI main vault
2. Wait for transfer to complete
3. Verify final USDC amount in XBTOI main vault

**Purpose:**
- Consolidate all USDC in one location
- Prepare for final transfer to bank

### Step 12: Transfer to Bank via Circle

**Process:**
1. Transfer USDC from XBTOI main vault through Circle to BCB (bank)
2. Circle account must be set up for XCOF (separate from XBTOI Circle)
3. Final step: USDC → Bank account

**Why USDC:**
- Circle requires USDC (cannot send USDT to Circle)
- Cleaner to consolidate everything to USDC
- Single currency for final transfer

**Future Consideration:**
- May keep funds in XBTOI main (not transfer to bank immediately)
- Decision depends on cash flow needs
- Can send through Circle when needed

---

## Monetization Phase (Conversion Workflow)

**Purpose:**
- Convert fee payments from various currencies to USDC
- Transfer through trading infrastructure to final USDC destination
- Process occurs after XBTOI collects funding of monthly management fees from XCOF

**Definition:** "Monetization Phase" = Process of converting and transferring fees from XCOF to XBTOI, then to bank

### Monetization Workflow Steps

**Step 1: XCOF Fireblocks → XBTOI Fireblocks (Collection Phase)**
- Move funds (e.g., BTC) from XCOF Fireblocks workspace to XBTOI Fireblocks workspace
- **Total:** This is total of fees across ALL funds (consolidated)
- **Purpose:** Collection phase - gather all fees in XBTOI workspace

**Step 2: XBTOI Fireblocks → Binance Main**
- Transfer from XBTOI Fireblocks to Binance main (or wherever trading team wants to sell)
- **Purpose:** Prepare for conversion to USDC

**Step 3: Binance Main → Binance Sub-Account**
- Move from Binance main to whichever sub-account Trading team points to
- **Purpose:** Trading team does the trade from BTC (or other currency) to USDC
- **Note:** Trading team specifies which sub-account to use

**Step 4: Binance Sub-Account → Binance Main**
- Move converted USDC from Binance sub-account back to Binance Main
- **Purpose:** Consolidate USDC after conversion

**Step 5: Binance Main → XBTOI Circle**
- Transfer USDC from Binance Main to XBTOI Circle
- **Requirement:** XBTOI Circle must be whitelisted in Fireblocks
- **Purpose:** Prepare for conversion to USD

**Step 6: Circle → XBTOI BCB**
- Transfer from XBTOI Circle to XBTOI BCB (bank) to withdraw
- **Purpose:** Final step - convert USDC to USD and withdraw to bank

---

## CFO Approval and Liquidation Process

### Step 1: Send Fee Summary to CFO

**Process:**
1. Compile what XBTOI has earned in fees for last month
2. Send to CFO for approval to be liquidated
3. **⚠️ CRITICAL:** Omit anything that is in USDC/USDT (already in stablecoin, no liquidation needed)
4. **Purpose:** CFO approval required before liquidating crypto assets

**What to Include:**
- Fees earned in BTC, ETH, SOL (crypto currencies)
- Exclude USDC/USDT (already in stablecoin)
- Total amounts per currency
- Fund breakdown (if needed)

**What to Exclude:**
- USDC amounts (already in stablecoin)
- USDT amounts (already in stablecoin)
- Any amounts already converted

### Step 2: Forward to Trading Team

**Process:**
1. Once CFO approval received, forward email to traders (George)
2. Request: Sell for USDC in Binance Link Rewards sub-account
3. **Purpose:** Trading team executes conversion to USDC

### Step 3: Receive USDC in Binance Sub-Account

**Process:**
1. Wait for trading team to complete conversion
2. Verify USDC received in Binance Link Rewards sub-account
3. Confirm amounts match expected conversion

### Step 4: Transfer USDC to XBTOI Main

**Process:**
1. Move USDC from Binance sub-account to XBTOI Main vault
2. Consolidate all USDC in XBTOI Main
3. Verify final USDC amount

### Step 5: Transfer to Circle for USD Conversion

**Process:**
1. Move USDC from XBTOI Main to Circle
2. Convert USDC to USD
3. Complete conversion process

### Step 6: Update Cash in Mobo Portal

**Process:**
1. Update/adjust cash in Mobo portal
2. **Reference:** See Off-Ramping for XBTOS notes for detailed process
3. **Purpose:** Reflect cash position after conversion

**Off-Ramping Reference:**
- Detailed process documented in separate SOP
- Follow standard off-ramping procedures
- Update portal to reflect final cash position

---

## Portal AUM Adjustment

### AUM Entry Requirement

**Process:**
- Fee payments reduce AUM (funds leaving the fund)
- Must enter fee payment as redemption in portal
- Indicate it's for fee payment (not investor redemption)

**Entry Location:**
- Portal: Subscriptions and Redemptions section
- Entry Type: Redemption
- Description: Indicate "fee payment" or "management fee payment"

**Who Handles:**
- Darlaine handles AUM adjustment in portal
- Also updates balance sheet section (payable reduction)
- Two separate entries needed:
  1. AUM section (reduces AUM)
  2. Balance sheet section (reduces payable)

**Balance Sheet Entry:**
- When fee is calculated but not yet paid: Enter as payable
- When fee is paid: Reduce payable to zero
- Darlaine handles both entries

**Key Principle:** Fee payments must be reflected in portal to maintain accurate AUM calculations.

---

### Portal Update Process (Detailed)

**Location:**
- Portal: Chart of Accounts → Management → Balance Entry
- Access Required: Edit access (request from Greg if needed)
- Section: Balance Entry (not just read-only access)
- **Portal URL:** [portal.mobo.trading.prod.xbaws.com](https://portal.mobo.trading.prod.xbaws.com/?blkwoasg45ybdm3epe4i3dod5u=rubz6pmvalhmuolcyrzpqh2vtm#/management/chart-of-account/balances-report)

**Clearing Management Fee Payable:**
- After payment confirmed in Fireblocks, update balance sheet
- Navigate to Management → Balance Entry
- Select today's date for start and end (which is payment date)
- Filter by liabilities and tick the relevant Account IDs from the left boxes
- Locate management fee payable in liability section
- Change amount to zero (clear the payable)
- Must be done same day as payment (affects MTD performance)

**Management Fee Account IDs (Portal):**
| Account ID | Name |
| --- | --- |
| 2279 | XCOF DH BTC Management Fee Payable |
| 2485 | XCOF DH ETH Management Fee Payable |
| 1996 | XCOF Original Management Fee Payable |
| 3054 | XCOF Trend BTC Management Fee Payable |
| 3157 | XCOF Trend ETH Management Payable |
| 3055 | XCOF Trend SOL Management Fee Payable |
| 2658 | XCOF Trend Management Fee Payable |

**Performance Fee Account IDs (Portal):**
| Account ID | Name |
| --- | --- |
| 2280 | XCOF DH BTC Performance Fee Payable |
| 2485 | XCOF DH ETH Performance Fee Payable |
| 2912 | XCOF Original Performance Fee Payable |
| 3116 | XCOF Trend BTC Performance Fee Payable |
| 3158 | XCOF Trend ETH Performance Payable |
| 3117 | XCOF Trend SOL Performance Fee Payable |
| 2659 | XCOF Trend Performance Fee Payable |

**⚠️ NOTE:** Account ID 2485 appears in both Management and Performance fee tables in SOP. **LOW CONFIDENCE** - may be error in SOP or may be shared account. Verify with recordings or current portal.

**Verification After Portal Update:**
- Navigate to Management → Hourly Balance Sheet
- Filter for:
  - "XBTO Crypto Opportunities Fund SAC Ltd" under Legal Entity column
  - "Liabilities" for the Type
  - For Accounts column type "management" and select all relevant XCOF accounts
- Expand Current Liabilities section
- Verify amounts have been zeroed out (due to payment)
- Check day prior to make sure no changes were reflected (confirms update worked)

**Portal Sensitivity - CRITICAL:**
- **NEVER use commas in numbers** - Portal reads commas as decimals
- Example: "4,040" reads as "4.040" (not 4,040)
- Always enter numbers without commas (e.g., "4040" not "4,040")
- If comma error occurs, only Greg can fix it (code-level issue)
- This is a known portal sensitivity issue

**MTD Performance Impact:**
- If payable not cleared to zero, portal considers it as a loss
- MTD (Month-to-Date Performance) will be incorrectly affected
- Must clear payable immediately after payment to maintain accuracy
- Very sensitive metric - errors cause immediate questions from team

**Timing Considerations:**
- **Avoid late-day payments:** Not advisable to pay late in day (e.g., 4:47 PM)
- **Reason:** If portal issues arise, team may not be available to fix
- **Best Practice:** Pay early in week (Monday/Tuesday) during business hours
- **If issues occur:** May need to wait for Greg to fix (not always available)

**Greg Panzer Notification (CRITICAL):**
- **⚠️ MANDATORY:** After paying fees and making updates in Mobo balance sheet, notify Greg Panzer (Portal)
- **Rationale:** If not notified, management fees will incorrectly be displayed as losses instead
- **Timing:** Notify immediately after portal updates are complete
- **Method:** Contact Greg via appropriate channel (Slack, email, etc.)

**Access Requirements:**
- Need edit access to Balance Entry section
- Request from Greg if access is read-only
- Hourly balance sheet by fund: May need to filter by legal entity
- Select all funds (including XCOF) to see complete view

**Verification:**
- Check hourly balance sheet after update
- Verify payable amount is zero
- Confirm MTD performance is correct
- If discrepancy, contact Greg immediately

---

# ⬥ AUM Updates and MTD Performance Corrections

## Fund Cutoff Time

**Current Cutoff:**
- **20:00 UTC (8:00 PM UTC)** - End of month cutoff
- **Equivalent Times:**
  - 4:00 PM Eastern Time (ET)
  - 5:00 PM Bermuda Time
- **Previous Cutoff:** 23:59:59 UTC (midnight UTC) - Changed to allow immediate subscription processing

**Purpose of Change:**
- Allow subscriptions to be processed immediately after cutoff
- Earlier cutoff time (4 hours earlier) gives more time for processing
- Enables same-day subscription sweeps after cutoff

**Key Principle:** Fund cutoff time determines when month-end is locked. All subscriptions must be timestamped after cutoff (20:01 UTC) to be counted in new cycle, not current cycle.

---

## MTD Performance Calculation Issues

### Problem: Subscription Timing Errors

**Issue:**
- Subscriptions added on first day of month (e.g., April 1 at 12:01 UTC)
- Bot calculates MTD up until midnight UTC (not 20:00 UTC cutoff)
- Subscription captured as profit instead of AUM increase
- **Result:** Distorted MTD performance (e.g., 96% MTD increase when should be ~0.6% loss)

**Root Cause:**
- Portal cutoff changed to 20:00 UTC
- Bot still calculates MTD until midnight UTC
- Subscriptions timestamped at 12:01 UTC (April 1) are captured in current cycle
- Should be timestamped at 20:01 UTC (March 31) to be in next cycle

**Example:**
- Subscription: 300 ETH on Trend ETH
- Timestamp: April 1, 12:01 UTC (incorrect)
- Bot sees: AUM increased from 300 to 600 ETH
- Bot calculates: 96% MTD (thinks it's profit)
- **Correct:** Should be timestamped March 31, 20:01 UTC (after cutoff)

---

## Subscription Timestamp Correction Process

### Step 1: Identify Subscriptions

**Process:**
1. Check Investor Activity Tracker for subscriptions
2. Filter by date (first day of month)
3. Note all subscriptions that need timestamp correction
4. **Note:** Redemptions don't affect this (processed later, not at month-end)

**Investor Activity Tracker:**
- Location: Portal → Fund → Investor Activity Tracker
- Shows all inflows (subscriptions) and outflows (redemptions)
- Organized by fund and date
- **Note:** Verify quarter/year labels are correct (may show wrong year)

### Step 2: Adjust Subscription Timestamps

**Process:**
1. Navigate to Portal → Subscriptions and Redemptions
2. Find subscription entry (added by Darlene or operator)
3. Current timestamp: April 1, 12:01 UTC (incorrect)
4. Change to: March 31, 20:01 UTC (correct - after cutoff)
5. Save changes
6. Wait a few minutes for system to update

**Timestamp Rules:**
- **"As of" time:** Time subscription gets captured by system (must be after cutoff)
- **Investor timestamp:** Time investor sent money (may be days earlier)
- **Sweep timestamp:** Time funds moved from subscription vault to main vault

**Key Principle:** "As of" time must be after cutoff (20:01 UTC on last day of month) OR actual sweep time (whichever is later).

### Step 3: Verify MTD Correction

**Process:**
1. Query equity bot (Telegram): `/equity` or `/Trend ETH` (for specific fund)
2. Check MTD performance percentage
3. Verify AUM is correct
4. Do simple math check:
   - Previous AUM + Subscription = Expected AUM
   - Current AUM - Expected AUM = Loss/Gain
   - Loss/Gain ÷ Expected AUM × 100 = MTD %

**Example Verification:**
- Previous AUM: 303 ETH
- Subscription: 300 ETH
- Expected AUM: 603 ETH
- Current AUM: 599.22 ETH
- Loss: 3.78 ETH
- MTD: -0.63% (matches expected)

**Denominator Check:**
- Denominator = Beginning AUM for MTD calculation
- Should equal previous month ending AUM + subscriptions
- Verify denominator is correct (affects MTD calculation)

---

## Subscription Sweep Process

### Sweeping Stuck Subscriptions

**Issue:**
- Some subscriptions may remain in subscription vault (not swept to main vault)
- Must be moved before MTD can be corrected
- Example: 413.33 SOL stuck in Trend SOL subscription vault

**Process:**
1. Check Fireblocks for subscriptions still in subscription vaults
2. Verify funds are in subscription vault (not main vault)
3. Transfer from subscription vault to main fund vault
4. **Description:** "XCOF [Fund] sweep" (e.g., "XCOF Trend SOL sweep")
5. Requires 2 approvers in Fireblocks
6. Wait for transfer to complete

**Timestamp Adjustment After Sweep:**
- If sweep happens after cutoff (e.g., next day at 11:01 AM)
- Update subscription timestamp to actual sweep time (not cutoff time)
- **Rule:** Use later of cutoff time (20:01 UTC) or actual sweep time

**Key Principle:** Subscription vaults should be at zero at start of each month (all swept to main vaults). If subscriptions remain, sweep them and adjust timestamp accordingly.

---

## Portal Timestamp Standard

**Standard Timestamp for Subscriptions:**
- **Date:** Last day of month (e.g., March 31)
- **Time:** 20:01 UTC (8:01 PM UTC)
- **Rationale:** First minute after cutoff, ensures subscription counted in new cycle

**Going Forward:**
- All subscriptions should be entered with timestamp: Last day of month, 20:01 UTC
- **Exception:** If subscription received late (e.g., day 3 of month), use actual sweep time
- **Restriction Option:** Can request Greg to restrict subscription dates to end of month, 20:01 PM UTC (with override capability for exceptions)

**Manual Entry:**
- All subscriptions are manually added in portal
- Operator (Darlene) enters subscription details
- Must use correct timestamp (20:01 UTC on last day of month)
- **Common Error:** Muscle memory uses 12:01 UTC (old standard) instead of 20:01 UTC

---

## MTD Calculation Verification

### Simple Math Check

**Formula:**
1. Previous AUM (before subscription)
2. Add subscription amount
3. Expected AUM = Previous AUM + Subscription
4. Current AUM (from portal/bot)
5. Loss/Gain = Current AUM - Expected AUM
6. MTD % = (Loss/Gain ÷ Expected AUM) × 100

**Example:**
- Previous AUM: 3.917 million USD
- Subscription: 100,000 USD
- Expected AUM: 4.017 million USD
- Current AUM: 4.000 million USD
- Loss: 17,000 USD
- MTD: -0.42% (close to expected -0.64%)

**Denominator Verification:**
- Denominator = Beginning AUM for MTD period
- Should equal: Previous month ending AUM + Subscriptions
- If denominator incorrect, MTD calculation will be wrong

### Equity Bot Query

**Process:**
1. Query Telegram bot: `/equity` (all funds) or `/Trend USD` (specific fund)
2. Check MTD performance percentage
3. Verify AUM matches expected
4. Check denominator (if visible)
5. Compare to simple math check

**Bot Limitations:**
- Bot calculates MTD until midnight UTC (not 20:00 UTC cutoff)
- May show incorrect MTD if subscriptions not timestamped correctly
- After timestamp correction, bot should show correct MTD

---

## Complex Timing Issues

### Binance Account Structure

**Issue:**
- Binance has main account and sub-accounts
- Moving funds between sub-account and main account near cutoff can affect AUM
- Main account may be captured under wrong fund (e.g., XCOF Original instead of Trend SOL)

**Prevention:**
- Avoid moving funds between Binance accounts near cutoff time
- If move necessary, coordinate with Nico
- Verify AUM after any Binance moves

### Delayed Sweeps

**Issue:**
- Subscription sweep may not execute on time (e.g., network busy, rejected transfer)
- Funds remain in subscription vault past cutoff
- Must sweep manually and adjust timestamp to actual sweep time

**Process:**
1. Identify stuck subscription in subscription vault
2. Execute sweep transfer (requires 2 approvers)
3. Note actual sweep time (e.g., 11:01 AM next day)
4. Update subscription timestamp to actual sweep time (not cutoff time)
5. Verify MTD correction

**Key Principle:** "As of" time should be later of cutoff time (20:01 UTC) or actual sweep time. If sweep happens after cutoff, use actual sweep time.

---

## Key Principles

**Cutoff Time:**
- Fund cutoff is 20:00 UTC (8:00 PM UTC, 4:00 PM ET)
- All subscriptions must be timestamped after cutoff (20:01 UTC on last day of month)
- Bot calculates MTD until midnight UTC (system limitation)

**Timestamp Standard:**
- **Standard:** Last day of month, 20:01 UTC (8:01 PM UTC)
- **Exception:** If subscription received late, use actual sweep time
- **Never use:** 12:01 UTC (old standard, causes MTD errors)

**Verification:**
- Always do simple math check after timestamp correction
- Verify MTD matches expected (should be close)
- Check denominator is correct
- Query equity bot to confirm portal MTD is correct

**Process Improvement:**
- This exception processing should be automated
- Greg can restrict subscription timestamps to standard (with override for exceptions)
- Reduces manual correction workload

---

## Process Considerations

### Future Process Changes

**Potential Redemption Route:**
- Loic may want to pay fees via redemption route (like subscriptions/redemptions)
- Would apply same logic as fund switches/transfers
- For now: Continue current process (direct transfer method)

**Automation Opportunities:**
- Current process is manual and time-consuming
- Multiple transfers and waiting periods
- Could be streamlined with automation

### Operational Challenges

**Scalability:**
- Process works for current fund count
- With more funds, wait times would increase
- Netting approach helps (all at once vs individual)

**Resource Constraints:**
- No dedicated resource for fund operations
- Team handles multiple requests (Bonds, XCOF, Stablehouse)
- Operational items can be time-consuming

**Documentation:**
- Transaction IDs should be included (courtesy for accounting)
- Screenshots help verify amounts
- Consolidated tables needed for George

---

## Key Contacts

**Trading Team:**
- **George:** Handles currency conversions in Binance
- **Channel:** XCOF Ops (Slack)

**Accounting:**
- **Darlaine:** Handles AUM and balance sheet entries
- **Aloo:** May review transactions

**Approvals:**
- Fireblocks transactions require approver
- May cycle back to initiator if already approved

---

**Sources:**
- Darlaine and Dan Process Familiarization + Automation - July 25, 2025
- Payment of XCOF Fees - November 10, 2025

---

# ⬥ Payment Processing

## Bank Accounts

**Structure:**
- One bank account per fund
- All XCOF funds use same bank (lag details same for all)
- Accounts separated by fund name
- Account numbers visible in bank statements

**Account Management:**
- Monitor balance levels
- Set minimum thresholds (e.g., $30,000 for DHBTC)
- Replenish when balance gets low

## Invoice Processing

**Workflow:**
1. Invoices sent to invoicing inbox (not XCOF box)
2. Invoice contains:
   - Total amount
   - Fund name
   - Line item amounts
3. Review invoice against NAV package operating expenses
4. Approve payment (requires John's approval)
5. Payment processed in third week of month

## Monetization Process (Fund Admin Fees)

**Purpose:**
- Top up BCB bank accounts to cover fund admin fees
- Fund admin charges monthly fee for tracking/maintenance of each fund
- Fee amount is variable per fund (based on invoice)

**Frequency:**
- Approximately every 3-6 months (semi-frequent cadence)
- Depends on remaining balance in bank account
- Triggered when bank account balance getting low

**Fund Admin Fee Invoicing:**
- **Invoice Delivery:** Sent to Accounting Email (invoicing@xbto.com)
- **Format:** Payable via email
- **Determination:** Based on handful of factors (per pre-existing agreement)
- **Responsibility:** FinOps ensures relevant bank accounts are sufficiently topped up

**AUM-Based Payment Responsibility:**
- **AUM > $10M:** Fund bears responsibility of paying fund admin fee
- **AUM < $10M:** Investment manager (XBTOI) pays fund admin fee
- **XBTOI Cash Check:** If XBTOI has sufficient cash in XBTOI Bank account, no need to monetize

**Current Monetization Flow (Stablehouse):**
1. Send USDC from fund Main account to Stablehouse
2. USDC converted to USD at Stablehouse
3. **Handled by:**
   - Paul Choufani (Stablehouse Treasury team)
   - George Mandres (OTC trader)
4. Funds ultimately transferred to bank account

**Alternative Flow (Binance Conversion):**
1. After all proceeds from fees converted to USDC from exchanges (usually Binance Main)
2. George will trade/convert to USDC
3. Transfer sequence:
   - Send back to XBTOI Main vault
   - Out to XBTOI Circle
   - Then to XBTOI BCB

**When Needed:**
- Bank account balance getting low
- Insufficient funds for upcoming payments
- Fund admin fee invoices require payment

**Process:**
1. Review fund admin fee invoices (sent to invoicing@xbto.com)
2. Check BCB bank account balance
3. Determine if monetization needed (or if XBTOI has sufficient cash)
4. Request monetization from Fireblocks (if needed)
5. Message to trading team (e.g., Slack): "Need $X for XCOF [Fund Name]"
6. Funds transferred from fund vault (Fireblocks)
7. Funds sent to Stablehouse (if using current flow)
8. Funds ultimately transferred to bank account

**Source of Funds:**
- Funds come from the fund itself (not external sources)
- Pulled directly from XCOF funds
- Trading team may pull from exchanges if needed
- Vault-to-bank transfer through Stablehouse or Circle

**Future Improvement:**
- Circle account setup for XCOF (faster than Stablehouse)
- Circle allows faster transfers (vs 3-day wait with Stablehouse)
- Credentials needed for XCOF Circle account setup

---

# ⬥ Data Sources and Reconciliation

## NAV Data Sources

**API Connections:**
- NAV has direct API connections to exchanges
- NAV does not connect to mobile portal
- NAV connects to Fireblocks and exchanges directly

**Data Provided:**
- Realized P&L calculations
- Gross income calculations
- Portfolio valuations
- Trade activity data

**Limitations:**
- NAV provides calculated numbers but limited supporting detail
- Realized P&L breakdown may not be readily available
- Exchange-level support may need to be requested from NAV

## Portal vs NAV Reconciliation

**Current State:**
- Portal does not calculate realized P&L independently
- Portal relies on NAV for gross income calculations
- Reconciliation focuses on balance sheet items (not income statement)

**Reconciliation Process:**
- Compare NAV balance sheet to portal balance
- Verify exchange balances match
- Check crypto notebook against portal positions
- Identify and resolve discrepancies

**Key Contacts:**
- **NAV General Email:** XBTO@NAV (group email)
- **Primary Contact:** Bona (uses general email)
- **Senior Manager:** Deepak (has individual email)
- **Senior Manager:** Amit (may have individual email)

---

# ⬥ Process Timeline

## Comprehensive Month-End Timeline

**Reference Documents:**
- **Fund Timeline:** [Fund Timeline Spreadsheet](https://docs.google.com/spreadsheets/d/1l8k7iZop2MmyQLXmbekFYJULjI5BXBhF/edit?gid=117803490#gid=117803490)
- **XCOF Process Improvements:** [Process Improvements Spreadsheet](https://docs.google.com/spreadsheets/d/1QoBdsf2As_k6AAF15WRlJw71tSLhUcZc/edit?gid=1456304722#gid=1456304722)
- **Activity Tracker:** [Activity Tracker Spreadsheet](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

---

### BD-21 to BD-7: Onboarding and API Set Up

**Purpose:** Prepare for new funds and ensure proper setup

**Process:**
1. **If there are new funds:** Create New Fund Dashboards in Portal
   - **Reference:** See "Create Subaccounts" SOP for detailed process
   - **Timing:** After XTS team has activated gateway
2. **Verification:** Ensure that test deposit is reflected in Hourly Balance Snapshot in portal
3. **New Fund Setup:** Complete all onboarding requirements for new funds

---

### BD-3: Pre-Month-End Verification

**Purpose:** Confirm no surprises and verify all activity is recognized

**Process:**
1. **Check with BD Team:**
   - Ensure NAV has received subscriptions and redemptions
   - Include last minute sub/reds
   - Verify all activity is communicated to NAV

2. **FinOps Outreach to Fund Admin:**
   - Reach out to Fund Admin to confirm no "surprises"
   - **Surprises Defined:** New fund launches with upcoming month end
   - Any unrecognized activity from NAV's standpoint
   - **Purpose:** Prevent last-minute issues during month-end processing

3. **NAV Team Communication:**
   - NAV team to let FinOps know if there will be any delays in delivering NAV package
   - **Timing:** Early notification allows for planning

4. **Activity Review:**
   - Review activity for the month
   - Confirm no new funds have been set up
   - Confirm no new exchange accounts have been set up
   - **Purpose:** Ensure all activity is accounted for

---

### BD-3 to BD-2: Subscription and Redemption Document Preparation

**⚠️ CRITICAL:** Must be done prior to last day of the month at 4PM EST

**Process:**
1. **Business Development Team:**
   - Gather and download Subscription & Redemption documents from BD Dropbox
   - **Access:** Reach out to NAV team to gain access
   - **Dependency:** BD must obtain all subscription/redemption signatures
   - **Requirement:** All documents must be signed by Investor + Director (Nico)
   - **POC:** Daniel D/R

2. **FinOps Verification:**
   - Verify subscriptions vaults are properly funded in XCOF Fireblocks
   - **Purpose:** Ensure funds are available for subscriptions

3. **Activity Tracker Update:**
   - BD team updates [Activity Tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)
   - **Note:** BD team is responsible for ensuring their amounts in activity tracker are aligned with agreements

4. **Document Verification:**
   - Ensure [all signed agreements](https://drive.google.com/drive/folders/16OYaWsodzmKdOQ0wxqoGQuR0EKVGfejT?usp=drive_link) in shared drive have sub/red that sum up to total in activity tracker for the month
   - **Purpose:** Verify all documents match activity tracker totals

5. **FinOps Finalization:**
   - FinOps will need to finalize some numbers in events where clients are withdrawing 100%
   - **Example:** Need to look at MTD + BOP balance for full redemptions
   - **Purpose:** Calculate accurate redemption amounts

6. **Redemption Waiver Check:**
   - Are there any investors asking for exception to 45 days notice requirement?
   - **Waiver Process:** Dependent on Director's approval
   - **Slack Channel:** [team_xcof-investor-activity](https://xbto-workspace.slack.com/archives/C07UC6WKD6V)
   - **If Yes:**
     - Go to waivers section of NAV portal
     - **Current Issue:** Communications sent via email may be lost/delayed
     - **Solution:** Director needs to approve waiver of advance notice in NAV portal
     - **Portal URL:** [portal.navfundservices.com/navrtacore/fundwaivers](https://portal.navfundservices.com/navrtacore/fundwaivers)
   - **If No:** Proceed to next step

7. **Minimum Threshold Check:**
   - Are there any investors asking for redemption lower than minimum threshold of 50K USDC worth/amount equivalent (BTC or ETH)?
   - **If Yes:**
     - BD team will need to obtain waiver from director
     - Waiver must be shared with NAV
     - NAV team will check redemption figures
     - If lower than threshold, NAV will reach out to Nico G/director
     - **Note:** BD is accountable for this, not FinOps (but FinOps can provide gentle reminder)
   - **If No:** Proceed to next step

8. **Fireblocks Subscription Verification:**
   - Review subscriptions were actually received/confirmed in Fireblocks XCOF
   - **Scope:** All items in column H for dates end of last month - current month
   - **Process:** Search transaction hash in Fireblocks
   - **Comparison:** Compare customer incoming subscriptions activity tracker to Fireblocks XCOF
   - **Update:** Update Fireblocks incoming for subscription memos
   - **Memo Format:** "Fund+subscription+Investor name"
     - Example: "XCOF DH BTC+subscription+Vadrina"

---

### BD-1: Last Day of Month (After 20:00 UTC / 4PM EST / 5PM Bermuda Time)

**Purpose:** Final day processing and sweep execution

**Process:**
1. **Fund Transfer Check:**
   - Are there any investors transferring from one fund to another fund with different base asset?
   - **If Yes:** Follow [Transfer SOP](Scenario%20XCOF%20Transferring%20Funds%20to%20a%20different%20de%2020d9a0d59e49808fa225d4795cf0eb8c.md)
   - **If No:** Proceed to next step

2. **Subscription and Redemption Sweep:**
   - Execute subscription and redemption sweep
   - **Reference:** See [Subscription Processing SOP](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing%201c79a0d59e4980769518f03b6c0e6b6c.md)

---

### BD to BD+4: NAV Package Download and Reconciliation Preparation

**Purpose:** Download NAV packages and prepare for reconciliation

**Process:**
1. **NAV Package Delivery:**
   - NAV team will start sending NAV packages for each fund during this time period
   - **Note:** Not all at once (fund-specific timing)
   - **Overview:** Compare information received from NAV with information extracted from Mobo portal and perform reconciliation

2. **Download NAV Packages:**
   - Navigate to [NAV Portal](https://portal.navfundservices.com/navportalcore/login) to download all NAV packages
   - **Package Contents:** All supporting documents that NAV uses to come up with finalized amounts
   - **Storage:** Save in [Shared Drive](https://drive.google.com/drive/u/0/folders/1w6qY2QF2-4nIaV5HH4IcqSyK_7ke1M6L)
   - **Path:** XBTO Crypto Opportunities Fund SAC LTD > XCOF NAV Packages > YYYY
   - **Rename:** New folders to "YYYYMM XCOF <fund name>"
   - **⚠️ IMPORTANT:** Month being last month because there is always a month lag (August you will process July NAV amounts)

3. **Extract Mobo Portal Balance Sheet:**
   - From [Mobo Portal](http://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items)
   - **Navigation:** Middle Office > Select Audit Extracts > End of Day Balance Sheet Line Items
   - **Filters:**
     - Entity = XCOF (unable to filter by fund, will show everything)
     - Date = Last day of the Month (If you are in August, it would be July 31)
     - End of Day Hour = 20:00 UTC
   - **Action:** Export

4. **Create Fund Review Workbook:**
   - Create new workbook to load information from Mobo extract
   - **⚠️ CRITICAL:** You will need to clean the Mobo Extract before pasting data into workbook
   - **Options:**
     - Go to Templates folder to get blank template
     - OR copy last month's workbook and clear out across all different tabs but leave existing formulas

5. **Workbook Tab Preparation:**
   - **XBTO Portal:** Clear out and check all headers are still aligned with Mobo CSV extract. If not aligned, rearrange.
   - **Check:** Leave the formulas (e.g., Column E) as it links to other tabs
   - **AUM MTD:** Change the date of the workbook and clear out the MTD
   - **SubRed:** Delete everything and update date for period to last day of past month (If you are in August, it would be July 31)
   - **Portal Update:** Just keep the headers
   - **MIF exp:** Clear out previous month's data
   - **Mapping:** If there are new funds, you would see this in Mobo and see a balance, then need to add this to the tab

6. **Cleaning the Mobo Extract:**
   - **Copy Menu Bar:** Copy menu bar of template over to new line item above extract's menu bar to give sense of what needs to be deleted
   - **Data Columns Needed:** Columns B-K and N and O from extract
   - **Add Column F (Fund):** Blank column for Fund, will be utilized as Vlookup for Mapping tab when pasted in workbook
   - **Check Column N "AsofTimestamp":** Must be 8PM UTC (20 UTC) by selecting Home and Time on Excel file
   - **Manual Entry Detection:** Anything manually updated will be denoted as 12:00:01AM instead of reflecting 8PM UTC on extract. Column Q will show "Manual"
   - **Remove Zero Balances:** Remove any zero balances in Column H "Balance in Currency"
   - **Add Column L (LCY Balance):** Blank column for Local Currency Balance, will be utilized to convert balances into base currency of fund

7. **Paste Cleaned Extract into Workbook:**
   - Paste cleaned extract into workbook
   - **Column F (Fund):** Do Vlookup "=vlookup(D10, Mapping!D:F,3,false)" to utilize Mapping tab data set to apply funds in extract
   - **Reconcile #N/A:** Reconcile anything that comes up as #N/A without zero balance

8. **Currency Conversion Process:**
   - **Is the fund base currency USD?**
     - **If Yes:** Copy data in Balance in USD over to LCY Balance
       - **Applies to:** XCOF Original and Trend USD
     - **If No:** Populate the rate and manually do conversion to base currency in LCY Balance
       - **Applies to:** XCOF DH BTC and Trend BTC
       - **Note:** Leverage all amounts that have been converted to USD in Balance in USD column
       - **Process:**
         - Take conversion rate for a **non manual entry** and populate this in table referenced in column I
         - LCY Balance for Base BTC = Balance in USD / Conversion Rate
   - **Repeat for Other Funds:**
     - Filter fund Trend SOL and repeat process for Trend only
     - Filter fund Trend ETH and repeat process
     - Repeat if there are other funds with different base currency

---

### BD+5: Redemption Finalization and True-Up

**Purpose:** Finalize redemption numbers and send true-up to NAV

**Process:**
1. **Finalize Numbers:**
   - Finalize numbers on 5th Business Day when Darlaine completes review of XCOF fund admin reports
   - **Timing:** After NAV package review is complete

2. **True-Up Conversion:**
   - True up the conversion
   - **Timing:** Any day T+6 onward (6th business day or later)

3. **Send True-Up Email to NAV:**
   - Send true-up email to NAV agency
   - **Reference:** See [Reconciliation SOP](Reconciliation%20of%20XCOF%20Client%20requests%20(sub%20red%20es%202189a0d59e4980a6adc4cc39345baf8c.md)

---

## Key Timeline Milestones

**BD-21 to BD-7:** Onboarding and API set up (new funds)

**BD-3:** Pre-month-end verification (no surprises check)

**BD-3 to BD-2:** Subscription and redemption document preparation (must complete by 4PM EST day before month-end)

**BD-1:** Last day of month (after 20:00 UTC) - Subscription and redemption sweep

**BD to BD+4:** NAV package download and reconciliation preparation

**BD+5:** Redemption finalization and true-up (after NAV package review complete)

**Day 1-4 (Following Month):** NAV completes fund packages (fund-specific timing)

**5th Business Day (Following Month):** Final AUM determination for expense allocation

**10th of Month (Following Month):** Investor statements released (package must be finalized)

**Third Week of Month (Following Month):** Operating expense payments processed

**Key Principle:** Never pay expenses in advance - always based on finalized package

---

# ⬥ Key Process Principles

**Accuracy and Timeliness:**
- XCOF funds are actively managed with definitive timelines
- Period closures have specific reporting requirements
- Regulatory compliance (BMA Professional Class B) requires precision
- Operational execution must be accurate and on-time

**Verification and Reconciliation:**
- Recalculate all fees to verify NAV calculations
- Reconcile balance sheet items to portal
- Verify all transactions are captured across reports
- Confirm AUM thresholds for expense allocation

**Documentation and Support:**
- Maintain clear audit trail
- Request supporting documentation from NAV when needed
- Document any discrepancies or exceptions
- Keep records of all payments and approvals

---

**Sources:**
- Darlaine and Dan Process Familiarization + Automation - July 25, 2025
- Payment of XCOF Fees - November 10, 2025

