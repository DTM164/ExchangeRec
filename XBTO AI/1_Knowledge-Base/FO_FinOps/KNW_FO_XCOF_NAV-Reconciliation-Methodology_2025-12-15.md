**File-Type**: Knowledge

**Department**: FinOps

**Topic**: XCOF Funds - NAV Reconciliation Methodology

**Last updated:** December 16, 2025

# ⬥ NAV Reconciliation Methodology

This document provides the detailed step-by-step methodology for reconciling NAV package balances with XBTO portal balances, including discrepancy identification and resolution processes.

---

# ⬥ Reconciliation Overview

## Purpose

**Primary Objective:**
- Verify NAV package balances match XBTO portal balances
- Identify discrepancies between NAV and portal
- Determine source of truth for balance corrections
- Ensure accuracy before finalizing NAV package

**Key Principle:**
- Reconciliation is manual checking of all balances
- Every balance must be verified
- Discrepancies require investigation and resolution

---

# ⬥ Portal Balance Export Process

## Exporting Balance Sheet from Portal

**Location:** Portal self-service section

**Process:**
1. Navigate to balance sheet export
2. Select entity: XCOF
3. Select exchange name: All exchanges
4. Select accounts: All accounts
5. Select date: End of month (e.g., June 30)
6. Select time: End of day (20 UTC / 8:00 p.m.)
7. Export balance sheet

**Timeline Selection:**
- **Required:** 20 UTC (8:00 p.m.) - NAV valuation time
- **Available:** End of day option in portal (new feature)
- **Previous Method:** Greg exported 20 UTC balances manually (when feature not available)
- **Current Method:** Self-service export available (test in July review)

## Balance Sheet Export Format

**Export Structure:**
- Date shows as 23:59:59 (end of day)
- Contains all balance sheet items
- Includes crypto notebook (exchanges)
- Includes Fireblocks balances
- Includes manual entries (cash, fees)

**Columns Included:**
- Account ID
- Fund name
- Base currency
- Balance in currency
- Balance in USD
- Balance source type (Exchange, Fireblocks, Manual)
- As of time stamp
- Balance capture time stamp

## Portal Data Normalization Process

**Data Source Location:**
- **Portal Location:** Middle office audit extracts → End of day balances
- **Required Data:** Month end balance 20 UTC from mobile portal
- **Export Format:** Raw balance sheet extract

**Normalization Steps:**
1. Download raw portal export
2. Move and rename many fields to match reconciliation format
3. Organize data into structured format for comparison
4. Add calculation columns for reconciliation

**Excel Structure:**
- **Columns A through I:** Raw extract downloaded from portal (balance sheet)
- **Columns after I:** Created or manipulated fields for reconciliation
- **Purpose:** Separate raw portal data from calculated/comparison fields

**Key Challenge:**
- Portal export format requires significant manipulation
- Moving and renaming fields is time-consuming
- Goal: Streamline normalization process

---

# ⬥ Timestamp Verification

## Time Zone Requirements

**NAV Valuation Time:** 20 UTC (8:00 p.m.)

**Portal Export Options:**
- **End of Day:** 20 UTC (8:00 p.m.) - Correct for reconciliation
- **24 UTC:** Previous default (not correct for NAV reconciliation)

**Verification Process:**
- Check "as of time stamp" column
- Verify all exchange balances show 8:00 p.m. (20 UTC)
- Filter by balance source type to verify timestamps

## Balance Source Types

**Exchange Balances:**
- Source: Automated (mobile automated)
- Update frequency: Every minute
- Timestamp: Should be 8:00 p.m. (20 UTC) for end of day export
- Most critical for reconciliation

**Fireblocks Balances:**
- Source: Automated (Fireblocks connection)
- Update frequency: Every minute
- Timestamp: Should be 8:00 p.m. (20 UTC) for end of day export
- Generally correct

**Manual Entries:**
- Source: Manual (updated by Alo, Nicholas, or other individuals)
- Update frequency: Once per day (typically 12:00 a.m.)
- Includes: Management fees, performance fees, cash balances
- Timestamp: May show 12:00 a.m. (display issue, not actual update time)
- **Key Point:** Manual entries are included in reconciliation even if timestamp shows 12:00 a.m.

**Assumption for Reconciliation:**
- All balances (including manual) represent 20 UTC snapshot
- Timestamp display may not reflect actual balance time
- Include all balances regardless of timestamp display

---

# ⬥ Reconciliation Workflow

## Step 1: Export Portal Balances

**Process:**
1. Export balance sheet from portal (20 UTC / end of day)
2. Save exported file
3. Open in Excel for analysis

**File Location:**
- Saved to shared Drive
- Named with fund and date
- Used as working file for reconciliation

## Step 2: Organize by Fund

**Process:**
1. Portal export contains all funds combined
2. Add fund name column to organize data
3. Group balances by fund (Original, Trend, DHBTC, etc.)
4. Filter or sort by fund name

**Purpose:**
- Separate balances by fund for individual reconciliation
- Each fund reconciled independently
- Allows fund-specific discrepancy identification

## Step 3: Add Calculation Columns

**Added Columns:**
- **Local Currency Balance:** Balance in original currency (column F)
- **Fund Name:** Fund assignment (column added)
- **BTC Conversion:** Convert all currencies to BTC for AUM calculation

**Why BTC Conversion:**
- AUM calculated in BTC base currency
- Funds may hold multiple currencies (BTC, ETH, USDT, etc.)
- Need single currency for AUM comparison
- Example: DHBTC fund holds BTC, ETH, USDT - all converted to BTC equivalent

## Step 4: Currency Handling

**Multi-Currency Funds:**
- Funds may hold multiple currencies (not just base currency)
- Example: DHBTC fund holds BTC, ETH, USDT, and other currencies
- Reason: Trading activity between different assets
- All currencies must be converted to BTC for AUM calculation

**Conversion Process:**
- Convert each currency to BTC equivalent
- Sum all converted amounts
- Use for AUM calculation and comparison

## Currency Conversion Methodology

**Balance in USD Calculation:**
- Formula: Price × Asset quantity
- Example: BTC price × BTC balance = USD value
- Straightforward conversion using current exchange rates

**Local Currency Balance Conversion:**
- **Source:** Currency rate table (columns H and I in reconciliation sheet)
- **Process:** Convert local currency to fund base currency
- **Example:** For BTC Original fund, convert all currencies to BTC equivalent
- **Complexity:** Requires identifying fund base currency and applying correct conversion rate

**Conversion Logic:**
- If currency is not USD, convert to USD first
- Then convert USD to fund base currency (e.g., BTC)
- Use rate from currency rate table (columns H and I)
- Formula: Local currency balance × Rate = Base currency equivalent

**Automation Opportunity:**
- If-then rules: If currency is not USD, convert to USD
- If currency is not fund base currency, convert to base currency
- Reduces manual calculation errors

---

# ⬥ NAV Package Comparison

## NAV Data Source Selection

**Preferred Source: NAV Reconciliation Summary**

**NAV Reconciliation Summary (Primary Source):**
- **Location:** NAV package → Position Reconciliation Summary tab
- **Content:** All asset balances organized by exchange and account
- **Format:** Clean, organized, ready for comparison
- **Reliability:** Most reliable source (directly from NAV)
- **Use:** Primary source for balance comparison

**NAV Crypto Notebook (Secondary/Reference):**
- **Location:** NAV package → Crypto Notebook tab
- **Content:** All exchange balances, portfolio valuations, investment positions
- **Format:** More detailed but may have "noise" (extra information)
- **Reliability:** Reliable but may be harder to parse
- **Use:** Reference only, use Reconciliation Summary as primary

**Key Principle:** Use NAV Reconciliation Summary as primary source of truth. Crypto Notebook can be used for reference or detailed investigation, but Reconciliation Summary is cleaner and more reliable for comparison.

**Comparison Process:**
1. Open NAV Reconciliation Summary (primary source)
2. Identify exchange and account
3. Find corresponding balance in portal export
4. Compare amounts
5. Note any discrepancies
6. If questions arise, reference Crypto Notebook for additional detail

**Naming Differences:**
- NAV and portal may use different naming conventions
- Manual matching required (VLOOKUP not always helpful)
- Example: "Deribit" in NAV vs. different name in portal
- Requires careful manual verification
- **Solution:** Update portal account descriptions to match NAV naming

## Data Source Comparison Logic

**Why Compare Balance Sheet vs Mobile vs NAV:**

**Two Portal Sources:**
- **Balance Sheet:** Portal balance sheet module (raw data)
- **Mobile:** Mobile portal export (same data, different format)
- **Relationship:** Portal balance sheet equals mobile portal (same underlying data)

**Comparison Purpose:**
- **Balance Sheet vs Mobile:** Verify portal data consistency
- **Mobile vs NAV:** Primary reconciliation (portal accuracy test)
- **Key Principle:** Always adjusting portal, never NAV (NAV is source of truth)

**Why Two Difference Columns:**
- One difference column compares balance sheet to mobile
- Second difference column compares mobile to NAV
- **Simplification Opportunity:** Could consolidate to single difference (mobile vs NAV)
- **Current Approach:** Maintains both for data verification

**Ideal Structure (Proposed):**
- All portal data (raw form) on one side
- All NAV data on other side
- Index matching to line up one-to-one
- Single difference column
- Clear visual separation of portal vs NAV data

## Balance Comparison Methodology

**Exchange Balances:**
- Compare each exchange account individually
- Verify BTC, ETH, USDT, and other currency balances
- Example: Portal shows 245 BTC, NAV shows 245 BTC → Match
- Example: Portal shows 1.18 USDT, NAV shows 1.8 USDT → Verify

**Manual Entry Balances:**
- Management fees: Use NAV number (portal not reliable)
- Performance fees: Use NAV number (portal not reliable)
- Cash: Use NAV number (portal not reliable)
- Trade payables: Use NAV number (portal not reliable)

**Key Principle:** For manual entries (fees, cash), always use NAV number as source of truth.

**Fee Terminology:**
- **Incentive Fee:** Same as performance fee (terms used interchangeably)
- **Performance Fee:** Quarterly fee based on profit
- **Payment Timing:** Quarterly incentive/performance fee due in December (Q4 payment)
- **Monthly Fees:** Management fees paid monthly
- **Quarterly Fees:** Performance/incentive fees paid quarterly

---

# ⬥ Discrepancy Identification

## Identifying Discrepancies

**Visual Indicators:**
- Color coding in reconciliation sheet
- Blue highlight: Balance not matching NAV
- No highlight: Balance matches NAV

**Common Discrepancy Areas:**
- Exchange balances (Binance USDT common issue)
- Margin loan balances
- Multi-currency positions

## Discrepancy Investigation

**When Discrepancy Found:**
1. Identify the specific account and currency
2. Note portal balance vs. NAV balance
3. Check if account exists in both systems
4. Determine if naming difference or actual balance difference

**Example Investigation:**
- Portal: 260 USDT (Binance account 2963)
- NAV: 253 USDT (Binance)
- Difference: 7 USDT
- Possible causes:
  - Margin loan included in portal but not NAV (or vice versa)
  - Timing difference (20 UTC vs. 24 UTC)
  - Missing account in one system

## Discrepancy Resolution

**Resolution Process:**
1. Identify source of discrepancy
2. Determine which system is correct (portal vs. NAV)
3. Communicate correction needed:
   - If portal incorrect: Tell Greg to update portal
   - If NAV incorrect: Tell NAV to update their report

**Historical Example:**
- December: Portal missed capturing one account
- NAV had account (via API connection)
- Resolution: Told Alan, who communicated to Greg
- Result: Account added to portal

**Current Challenge:**
- Both systems show account but different amounts
- Cannot determine which is correct without source data
- Need 20 UTC balance directly from exchange (Binance)
- Binance only provides 24 UTC reports (not 20 UTC)

**Temporary Solution:**
- Note discrepancy in reconciliation
- Document difference (e.g., "Binance USDT difference")
- Proceed with approval (not ideal, but necessary without source data)

## Discrepancy Threshold Rule

**Materiality Threshold:**
- **$20 USD Rule:** If difference between portal and NAV is less than $20, trust NAV
- **Purpose:** Avoid investigating immaterial differences
- **Rationale:** Portal accuracy test - small differences acceptable
- **Application:** Apply threshold to individual balance differences

**Threshold Logic:**
- Calculate difference in USD
- If difference < $20: Trust NAV, no investigation needed
- If difference ≥ $20: Investigate discrepancy
- Document all differences, but only investigate material ones

**Worst-Case Scenario (Without Reconciliation):**
- Portal entries would be slightly off
- NAV would continue reporting accurate numbers
- Portal accuracy would degrade over time
- Reconciliation prevents this degradation

**Simplified Comparison:**
- Double-check numbers between portal and NAV columns
- If difference over $20: Investigate
- If difference under $20: Trust NAV and proceed

---

# ⬥ AUM Calculation and Comparison

## Portal AUM Calculation

**Process:**
1. Sum all asset balances (converted to BTC)
2. Subtract all liability balances (change signs - portal shows absolute)
3. Result: Portal AUM in BTC

**Formula:**
- Assets: Sum of all positive balances (converted to BTC)
- Liabilities: Sum of all negative balances (change sign, convert to BTC)
- AUM = Assets - Liabilities

**Currency Conversion:**
- All currencies converted to BTC equivalent
- Uses current exchange rates
- Ensures single currency for comparison

## NAV AUM Comparison

**NAV AUM Source:**
- Screenshot from NAV package
- Shows AUM per fund
- Example: 208 (BTC or USD equivalent)

**Comparison Process:**
1. Calculate portal AUM (as above)
2. Get NAV AUM from package
3. Consider any redemptions (reduce NAV AUM by redemption amount)
4. Compare portal AUM vs. adjusted NAV AUM
5. Determine if difference is material

**Materiality Assessment:**
- Calculate difference in USD
- Assess if difference is material
- Consider difference in original currencies (not just USD)
- Document material differences for investigation

---

# ⬥ Reconciliation Summary

## Summary Sheet Structure

**Components:**
1. **Portal AUM:** Calculated from portal balances
2. **NAV AUM:** From NAV package (screenshot)
3. **Adjusted NAV AUM:** NAV AUM minus redemptions
4. **Difference:** Portal AUM vs. Adjusted NAV AUM
5. **Materiality:** Is difference material?

**Purpose:**
- High-level comparison of total AUM
- Identifies if detailed reconciliation needed
- Flags material differences for investigation

## Finalization Decision

**Before Finalization:**
- Complete reconciliation for all funds
- Identify all discrepancies
- Document any unresolved differences
- Determine if package can be finalized

**Finalization Criteria:**
- All material discrepancies resolved or documented
- Portal and NAV balances reconciled (or differences explained)
- AUM comparison shows acceptable variance
- Ready for investor statement release (10th of month)

**Key Principle:** Package should not be finalized with unresolved material discrepancies.

---

# ⬥ Tools and Resources

## Reconciliation Sheet

**Location:** Google Drive (shared folder)

**File Name:** XCOF Funds Review 20 UTC (template)

**Structure:**
- Portal balances (exported from portal)
- NAV balances (from crypto notebook)
- Comparison columns
- Discrepancy flags
- AUM calculation
- Summary section

**Access:**
- Darlaine's working file
- Shared with team for visibility
- Updated monthly for each period

## Portal Self-Service Features

**Balance Sheet Export:**
- Location: Self-service section
- Option: End of day balances (20 UTC)
- Entity: XCOF
- Exchange: All exchanges
- Accounts: All accounts
- Date: End of month

**Account Balances Report:**
- Same as hourly balance sheet
- Shows balances at specific time
- Can filter by fund, exchange, currency

---

# ⬥ Key Contacts

**Portal Issues:**
- **Greg:** Portal updates and exports
- **Alan:** Portal configuration and account management

**NAV Issues:**
- **NAV General Email:** XBTO@NAV
- **Primary Contact:** Bona (uses general email)
- **Senior Manager:** Deepak (individual email)
- **Senior Manager:** Amit (individual email)

**Discrepancy Resolution:**
- Loop in NAV and Greg on same email
- Provide account details, token, date, and balances
- Request source data or explanation
- Coordinate correction if needed

---

# ⬥ Detailed Reconciliation Workbook Process

## Overview

**Purpose:**
- Comprehensive reconciliation of NAV package with portal balance sheet data
- Identify all discrepancies requiring portal updates
- Verify AUM calculations and detailed equity schedules
- Prepare summary of required portal updates

**Timing:**
- Begins when NAV packages are received (fund-specific, typically days 1-4 of month)
- Completed before month-end package finalization
- One fund at a time (not all funds simultaneously)

**Key Principle:** Portal is usually incorrect (we forgot to update or missed API connection). NAV is source of truth.

---

## Step 1: Download NAV Packages

**Process:**
1. Download all NAV packages from NAV portal
2. Save to XCOF folder (e.g., "XCOV 25")
3. Rename each package file clearly (e.g., "Trend USD", "Trend BTC")
4. Wait for all funds to be received (typically 4-6 funds)

**Package Contents:**
- NAV Crypto Notebook (Excel)
- Capital Roll (Excel)
- Financial Reports (Excel)

---

## Step 2: Extract Portal Balance Sheet (20:00 UTC)

**Process:**
1. Navigate to XBTO portal → Audit extracts
2. Select legal entity: XCOF (includes all funds)
3. Select month end date (e.g., July 31)
4. Change time to 20:00 UTC (end of day option)
5. Export balance sheet

**Export Format:**
- Contains all funds combined (not separated by fund)
- Includes all accounts, exchanges, Fireblocks, manual entries
- Columns: Account ID, Fund name, Base currency, Balance in currency, Balance in USD, Balance source type, As of timestamp, Balance capture timestamp

**Key Check:**
- Verify "as of timestamp" shows 8:00 p.m. (20:00 UTC) for exchanges and Fireblocks
- Manual entries may show 12:00 a.m. (this is expected - they don't change hourly)

---

## Step 3: Prepare Reconciliation Workbook

**Process:**
1. Open previous month's workbook (template)
2. Clean up all data:
   - Delete portal data (set to zero)
   - Delete AUM month-to-date
   - Delete subscriptions/redemptions data
   - Update date (linked formulas will auto-update)
   - Clear summary section (keep header)
3. Copy new portal export into workbook
4. Verify mapping is current (check for new accounts)

**Template Management:**
- Use template from previous month
- Update mapping if new accounts added
- Mapping comes from previous month's reconciliation
- New accounts identified from portal export (if balance exists)

**Key Principle:** Always start from clean template to avoid carrying forward errors.

---

## Step 4: Clean and Organize Portal Data

**Process:**
1. Copy portal export into workbook
2. Check headers match expected format
3. Remove rows with zero balances (for efficiency)
4. Assign fund names (portal fund names may be inconsistent)
5. Remove blank rows and unnecessary columns
6. Organize by fund (filter/sort)

**Fund Name Assignment:**
- Portal fund names may be inconsistent or blank
- Use own naming convention (not portal's)
- Map portal data to standard fund names
- Remove duplicates and blanks

**Zero Balance Handling:**
- Remove zero balances for efficiency
- If NAV has balance but portal shows zero → Flag to Greg
- If portal has balance but NAV shows zero → Verify and update portal

---

## Step 4.5: Mapping Tab Methodology

**Purpose:**
- Map portal account names to fund names
- Portal account names may be generic ("main" accounts) or inconsistently named
- Requires manual mapping to assign correct fund names

**Mapping Tab Structure:**
- **Column D:** Account Number (from portal export)
- **Column E:** Account Name (from portal export - may be generic like "main")
- **Column F:** Fund Name (manually assigned based on mapping)

**Mapping Process:**
1. Create mapping tab in reconciliation workbook
2. List all account numbers and account names from portal
3. Manually assign fund name to each account
4. Use VLOOKUP/XLOOKUP to populate fund names in main sheet

**VLOOKUP/XLOOKUP Formula:**
- Search key: Account Number (Column D in main sheet)
- Lookup range: Mapping tab (Columns D to F)
- Result range: Fund Name (Column F in mapping tab)
- Example: `=XLOOKUP(D2, Mapping!D:D, Mapping!F:F)`

**Account Naming Issues:**
- Portal accounts may be named generically (e.g., "main", "XCOF Derabit USDC")
- Account names don't always indicate which fund they belong to
- Requires historical knowledge or discussion with team to map correctly
- **Solution:** Update portal account descriptions to match NAV naming conventions

**Portal Account Description Updates:**
- Can update "Reporting Sub Account" or "Description" field in portal
- Example: Change "main" to "XCOF Trend" in description field
- **Note:** Cannot rename account (creates new line item), but can update description
- Description updates appear in future exports (helps with mapping)

**Key Principle:** Mapping is manual and requires historical knowledge. Portal account descriptions should be updated to match NAV naming for future efficiency.

---

## Step 4.6: Data Cleanup and Organization

**Filtering Zero Balances:**
1. Filter by "Balance Currency" column
2. Show only rows with zero balance
3. Delete all zero balance rows (for efficiency)
4. **Exception:** Keep zero balances if NAV shows balance (discrepancy to investigate)

**Sorting for Comparison:**
1. Sort by Type (exchange type)
2. Sort by Account Name (A to Z)
3. Sort by Subtype (if applicable)
4. Sort by Fund (to group by fund)
5. **Purpose:** Group similar accounts together for easier comparison with NAV

**Multi-Column Sorting Order:**
- Type → Account Name → Subtype → Fund
- This groups accounts by exchange, then by account, then by fund
- Matches NAV's grouping structure (easier to compare)

**Removing Unnecessary Columns:**
- Delete Legal Entity column (all XCOF, not needed)
- Keep: Account Number, Account Name, Balance, Currency, Fund, Exchange
- Remove: Any columns not used in comparison

**Raw Data Preservation:**
- Keep copy of raw portal export in separate tab
- Make changes in working sheet (not raw data)
- Raw data used for reference if questions arise
- Column H (Balance) in working sheet may differ from raw data (after adjustments)

---

## Step 5: Add Local Currency (LCY) Balance Column

**Purpose:**
- Convert all balances to fund's base currency for AUM calculation
- USD funds: LCY = USD (no conversion needed)
- BTC funds: Convert all currencies to BTC
- ETH funds: Convert all currencies to ETH

**Process:**
1. Add new column: "Local Currency (LCY) Balance"
2. For USD funds: Copy balance in USD (already in base currency)
3. For BTC/ETH funds: Convert using conversion rates

**Conversion Methodology:**
- **Single Currency:** If account is already in base currency, use balance directly
- **Multi-Currency:** Convert via USD:
  - Currency → USD (using currency rate)
  - USD → Base Currency (using base currency rate)
  - Example: ETH in BTC fund → ETH price × ETH balance = USD → USD ÷ BTC price = BTC

**Rate Selection:**
- Use rates from 8:00 p.m. timestamp (not 12:00 a.m. manual rates)
- Portal provides conversion rates in export
- For BTC/ETH funds, need BTC/USD or ETH/USD rate at 8:00 p.m.

**Formula:**
- LCY Balance = (Balance in Currency × Currency Rate) ÷ Base Currency Rate
- Or: LCY Balance = Balance in USD ÷ Base Currency Rate

**Detailed Formula by Currency:**
- **For BTC funds:** Filter all BTC currency rows → LCY = Balance in USD ÷ BTC rate (lock cell reference, e.g., $I$2)
- **For ETH funds:** Filter all ETH currency rows → LCY = Balance in USD ÷ ETH rate (lock cell reference)
- **For SOL funds:** Filter all SOL currency rows → LCY = Balance in USD ÷ SOL rate (lock cell reference)
- **For USD funds:** LCY = Balance in USD (no conversion needed)

**Formula Implementation:**
1. Filter by fund (e.g., Trend BTC, DHBTC)
2. Filter by currency (e.g., BTC, ETH, SOL)
3. Apply formula: `=Balance_USD/$I$2` (where I2 is the conversion rate, locked)
4. Drag formula down for all rows in that currency group
5. Repeat for each currency type

**Key Point:** Formula is consistent across all currencies - always Balance in USD divided by the fund's base currency rate. The rate cell reference must be locked ($I$2) so it doesn't change when dragging down.

---

## Step 6: Handle Liabilities (Change to Negative)

**Process:**
1. Identify liability accounts (fees, payables, due to/from affiliates)
2. Portal shows liabilities as absolute values (positive)
3. Change sign to negative for reconciliation
4. Examples: Management fees, performance fees, trade payables

**Liability Types:**
- **Management Fees:** From previous month (paid this month, so zero now)
- **Performance Fees:** From previous month (if applicable)
- **Trade Payables:** Unpaid expenses (admin fees, legal fees)
- **Due To/From Affiliates:** Inter-company balances (gas borrowings, initial cash)

**Key Point:** Liabilities must be negative for AUM calculation (Assets - Liabilities).

**Liability Source: Balance Sheet File (Not Crypto Notebook)**

**Process:**
1. Open separate NAV file: Financials file (e.g., "XCOF Trend" financials)
2. Navigate to Balance Sheet tab (not crypto notebook)
3. Locate management fee payable in liability section
4. Copy amount to reconciliation workbook
5. If performance fees exist, add those as well

**File Location:**
- Separate Excel file from crypto notebook
- File name format: "XCOF [Fund Name]" (e.g., "XCOF Trend")
- Tab: "Balance Sheet" (not "Crypto Notebook")

**Liability Verification:**
- Management fee payable: Check balance sheet liability section
- Performance fee payable: Check balance sheet liability section (if applicable)
- **Note:** Only add liabilities that exist (if only management fee, only add that)

**Portal vs NAV Liability Comparison:**
- Portal may show different liability amount than NAV
- **Source of Truth:** NAV balance sheet (NAV calculates fees)
- **Action:** Update portal to match NAV (portal doesn't calculate fees internally)
- **Investigation:** If discrepancy, assume NAV is correct (we don't calculate fees in portal)

**Key Principle:** Liabilities come from NAV balance sheet file (separate from crypto notebook). NAV is source of truth for fee calculations - portal doesn't have internal fee calculation capability.

---

## Step 7: Calculate Portal AUM per Fund

**Process:**
1. Sum all LCY balances by fund
2. Use SUMIF formula: Sum column L (LCY) where column F (Fund) matches
3. Result: Portal AUM in base currency per fund
4. Compare to NAV AUM from financial reports

**Formula:**
- Portal AUM = SUMIF(Fund Column, Fund Name, LCY Balance Column)
- Example: DHBTC AUM = Sum of all BTC balances for DHBTC fund

**Verification:**
- Compare portal AUM to NAV AUM (from account statements)
- Check detailed equity schedule for MTD net (month-to-date net)
- Account for subscriptions/redemptions if applicable

---

## Step 8: Compare Portal AUM to NAV AUM

**Process:**
1. Get NAV AUM from financial reports → Account statements
2. Get portal AUM from Step 7 calculation
3. Calculate difference
4. If material difference → Investigate account by account
5. If immaterial (< $100) → Note and proceed

**Materiality Threshold:**
- No strict threshold, but typically:
  - < $100: Immaterial (rounding, small discrepancies)
  - $100-$10,000: May need investigation
  - > $10,000: Material, must investigate

**Example:**
- Portal AUM: 16,888.98 SOL
- NAV AUM: 16,000 SOL
- Difference: 888.98 SOL (~$59)
- Investigation: Missing fund fees in portal

---

## Step 9: Account-by-Account Reconciliation

**Process:**
1. Compare each account in portal to NAV crypto notebook
2. For each account:
   - Check if account exists in both systems
   - Compare balances
   - Note any differences
3. Highlight discrepancies (color coding)

**Account Types:**
- **Exchange Balances:** Binance, Deribit, OKX, etc.
- **Fireblocks Balances:** Self-custodied assets
- **Manual Entries:** Cash, fees, payables
- **Cash (BCB):** Bank account balances

**Reconciliation Logic:**
- If account missing in portal → Add to portal update list
- If account missing in NAV → Verify with NAV
- If balances differ → Determine which is correct
- If small difference (< $100) → May be immaterial

**Color Coding:**
- Blue highlight: Balance not matching NAV
- No highlight: Balance matches NAV
- Green: Verified and correct

---

## Step 10: Identify Missing Portal Entries

**Common Missing Items:**
- **Management Fees:** Not yet entered for current month
- **Performance Fees:** Not yet entered (if applicable)
- **Cash Balances:** Not connected to BCB (NAV has access, portal doesn't)
- **New Accounts:** Recently added accounts not yet in portal

**Process:**
1. Compare NAV balance sheet to portal export
2. Identify accounts in NAV but not in portal
3. Note account ID and amount from NAV
4. Add to portal update summary

**Example:**
- NAV shows management fee: $175
- Portal shows: $0 (not entered yet)
- Action: Add management fee entry to portal

---

## Step 11: Verify Cash Balances

**Process:**
1. Check NAV balance sheet for cash balances
2. Check portal export for cash balances
3. If NAV has cash but portal doesn't:
   - Verify in BCB (bank) directly
   - NAV has BCB access (portal doesn't have API connection)
   - Update portal with correct cash balance

**BCB Access:**
- NAV has login credentials to BCB
- Portal does not have direct API connection to BCB
- Future improvement: Give portal BCB credentials or API access

**If Cash Exists:**
- Check BCB directly for actual balance
- Update portal with correct amount
- Add to portal update summary

---

## Step 12: Exchange Balance Verification

**Process:**
1. Compare exchange balances (Binance, Deribit, etc.) account by account
2. Verify BTC, ETH, SOL, USDT balances match
3. Note any small differences (may be timing-related)

**Common Discrepancies:**
- **Binance USDT:** Often has small differences (~$10)
- **Reason:** Binance only provides 24:00 UTC reports (not 20:00 UTC)
- **Impact:** Usually immaterial, but can't verify without 20:00 UTC data

**Timing Issues:**
- Portal uses 20:00 UTC (NAV valuation time)
- Some exchanges only provide 24:00 UTC reports
- Creates 4-hour timing difference
- Usually immaterial, but can't definitively verify

**Future Solution:**
- Request hourly balance reports from exchanges
- Portal API should provide 20:00 UTC balances
- Auditor may need to accept API data (not just PDF reports)

---

## Step 13: Verify Detailed Equity Schedule

**Process:**
1. Open NAV financial reports → Detailed equity schedule
2. Check ending balances for each investor
3. Verify calculation: Beginning + Additions + Net Income - Deductions = Ending
4. Compare to portal activity tracker (if applicable)

**Investor Balance Verification:**
- Check each investor's ending balance individually
- Formula check: Beginning + Additions + Income - Deductions = Ending
- If zero difference → Calculation correct
- If non-zero → Investigate discrepancy

**Class A vs Class B:**
- Class A: Exempt from fees (employees, affiliates)
- Class B: Subject to management and performance fees
- Verify correct classification in NAV

**Late Subscriptions:**
- Investors who subscribed late in year may not be included in MTD calculations
- Check capital history for first subscription date
- Use first subscription date to determine if included

**Example:**
- LGO: First subscription 2024 → Included in MTD
- Sookime: First subscription February 2025 → Not included in MTD (late subscription)

---

## Step 14: Verify Subscriptions and Redemptions

**Process:**
1. Check activity tracker for month's subscriptions/redemptions
2. Compare to NAV detailed equity schedule → Additions and redemptions section
3. Verify amounts match
4. Check dates (some transfers may be dated previous month but executed current month)

**Date Logic:**
- Activity tracker shows transfer date
- Some July 1 transfers are actually June redemptions
- Only count transfers that occurred in current month
- Filter by fund to verify correct fund assignments

**Verification:**
- If subscription in activity tracker → Should appear in NAV additions
- If redemption in activity tracker → Should appear in NAV redemptions
- Amounts should match exactly
- If discrepancy → Investigate with NAV

---

## Step 15: Verify Fee Calculations

### Management Fees

**Process:**
1. Get management fee from NAV detailed equity schedule
2. Recalculate: (Beginning Balance + Additions) × 1% = Management Fee
3. Compare to NAV's calculation
4. If difference → Verify basis and percentage used

**Verification:**
- Check management fee base (beginning + additions)
- Verify percentage (1% for Class B, 0% for Class A)
- Compare calculated fee to NAV fee
- Small differences (< $10) may be rounding

**Example:**
- Calculated: $8.87
- NAV: Different amount
- Difference: $6
- Assessment: Immaterial (rounding)

### Performance Fees (Incentive Fees)

**Process:**
1. Get performance fee from NAV detailed equity schedule
2. Recalculate: Profit × 20% (for Class B only)
3. Verify Class A investors have zero performance fees
4. Compare to NAV's calculation

**Verification:**
- Only Class B investors subject to performance fees
- Class A investors: Zero performance fees
- Check if new investors added (need to verify Class A vs Class B)
- If new investor → NAV should already know (from subscription process)

---

## Step 16: Prepare Portal Update Summary

**Process:**
1. Compile all accounts requiring portal updates
2. List account ID, current amount, correct amount, fund name
3. Color code for easy identification
4. Copy summary to separate section for tracking

**Update Categories:**
- **Missing Entries:** Accounts in NAV but not in portal (fees, cash, etc.)
- **Incorrect Amounts:** Balances that need correction
- **New Accounts:** Recently added accounts not yet in portal

**Format:**
- Account ID
- Fund Name
- Current Portal Amount
- Correct NAV Amount
- Action Required (Add/Update)

---

## Step 17: Update Portal with Corrections

**Process:**
1. For each item in update summary:
   - Navigate to portal
   - Find account ID
   - Update amount to match NAV
   - Or add new entry if account missing
2. Verify updates completed
3. Mark as complete in summary

**Timing:**
- Updates done after reconciliation complete
- All updates done before next month-end
- Ensures next month's reconciliation starts with correct data

**Key Principle:** Portal updates must be completed monthly to prevent discrepancies from compounding.

---

## Step 18: Prepare NAV Support Documentation

**Process:**
1. Take screenshot of XCOF balance sheet from Fireblocks
2. Prepare transaction hash list for unrecognized transactions
3. Include notes from Fireblocks transactions
4. Have ready in case NAV asks about unrecognized accounts

**When NAV Asks:**
- NAV may send list of unrecognized accounts
- They cannot identify certain transactions
- Provide:
  - Transaction hash
  - Notes from Fireblocks
  - Account details
  - Purpose of transaction

**Purpose:**
- Helps NAV identify transactions they cannot recognize
- Provides audit trail
- Speeds up NAV's reconciliation process

---

## Step 19: Final Verification and Sign-Off

**Process:**
1. Review all reconciliations completed
2. Verify all material discrepancies resolved
3. Confirm portal updates completed
4. Check AUM differences are immaterial
5. Verify detailed equity schedule correct
6. Confirm fee calculations verified

**Completion Criteria:**
- All funds reconciled
- All material discrepancies resolved or documented
- Portal updates completed
- Ready for package finalization

**Documentation:**
- Summary of reconciliation results
- List of portal updates made
- Notes on any immaterial differences
- Ready for audit if needed

---

## Process Improvements Needed

### Portal Enhancements

**1. Omit Zero Balances Button**
- Current: Must manually remove zero balances from export
- Improvement: Add button to omit zero balances automatically
- Benefit: Reduces manual cleanup time

**2. Fix Manual Entry Timestamps**
- Current: Manual entries show 12:00 a.m. (inconsistent with 8:00 p.m. requirement)
- Improvement: Manual entries should show 8:00 p.m. timestamp
- Benefit: Consistent timestamp display, easier verification

**3. Automated Base Currency Conversion**
- Current: Must manually convert all currencies to fund base currency
- Improvement: Portal should convert to fund's base currency automatically
- Benefit: Eliminates manual conversion calculations
- Implementation: Set base currency per fund in portal settings

**4. Fix Liability Display**
- Current: Liabilities shown as absolute values (must change to negative)
- Improvement: Liabilities should display as negative values
- Benefit: Eliminates manual sign changes

**5. BCB Integration**
- Current: Portal doesn't have BCB access (NAV does)
- Improvement: Give portal BCB credentials or API access
- Benefit: Portal can show accurate cash balances

**6. Exchange 20:00 UTC Balances**
- Current: Some exchanges only provide 24:00 UTC reports
- Improvement: Portal API should provide 20:00 UTC balances
- Benefit: Accurate reconciliation at NAV valuation time

---

## Key Principles

**Portal vs NAV:**
- Portal is usually incorrect (we forgot to update or missed API connection)
- NAV is source of truth
- Portal used for reconciliation purposes only

**Materiality:**
- Small differences (< $100) usually immaterial
- Larger differences require investigation
- No strict threshold, use judgment

**Timing:**
- Start reconciliation as soon as NAV packages received
- Complete before package finalization
- One fund at a time (not all simultaneously)

**Documentation:**
- Keep detailed notes of all discrepancies
- Prepare support documentation for NAV
- Maintain audit trail

---

**Sources:**
- Darlaine and Dan XCOF Activities Wrap-Up - July 28, 2025
- Fund Focus Discussion - December 4, 2025
- Review of NAV Portal Discrepancies - August 4, 2025

---

# ⬥ Future Improvements

## Automation Opportunities

**API Direct Query:**
- Query exchange API directly for 20 UTC balances
- Provides definitive source of truth
- Bypasses portal and NAV timing issues
- Requires scripting but provides accuracy

**Automated Reconciliation:**
- System-to-system comparison
- Automatic discrepancy flagging
- Reduced manual effort
- Faster reconciliation process

## Process Enhancements

**Portal Improvements:**
- Complete historical activity tracker
- Independent monitoring (not just NAV)
- Real-time balance tracking
- Automated discrepancy alerts

**NAV Improvements:**
- Provide exchange-level support for realized P&L
- Share detailed breakdown of calculations
- Improve documentation of data sources
- Faster response to reconciliation questions

---

**Sources:**
- Darlaine and Dan XCOF Activities Wrap-Up - July 28, 2025
- Fund Focus Discussion - December 4, 2025


