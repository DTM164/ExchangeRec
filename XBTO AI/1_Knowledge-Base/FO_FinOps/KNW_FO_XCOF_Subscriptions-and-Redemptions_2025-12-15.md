**File-Type**: Knowledge

**Department**: FinOps

**Topic**: XCOF Funds - Subscriptions and Redemptions

**Last updated:** December 16, 2025

# ⬥ XCOF Subscriptions and Redemptions

This document covers the complete process for investor subscriptions and redemptions, including documentation requirements, tracking, and exception handling.

---

# ⬥ Subscription Process

## Subscription vs Addition

**Terminology:**
- **Subscription:** Initial investment in a fund
- **Addition:** Subsequent investment after initial subscription
- **Technical Note:** Both are the same process, but team tags as "addition" if not the initial investment

**Purpose of Distinction:**
- Allows tracking of initial vs. subsequent investments
- Helps identify first-time vs. returning investors
- Supports rate of return calculations (separate tracking for different subscription timings)

## Documentation Requirements

**Subscription Documents:**
- Subscription document must have signature line for Nico
- AML documentation required for both subscriptions and redemptions
- All signed documents must be received before transaction processing

**AML Documentation:**
- Prepared by Danielle Ruiz
- Created only after transaction is completed
- Timing: After all signed documents received and transfers completed
- Required for both subscriptions and redemptions

**Key Principle:** If AML was previously received for a subscription, no additional documentation needed for redemption (same investor, same AML applies).

---

# ⬥ Redemption Process

## Redemption Types

**Full Redemption (100%):**
- Investor withdraws entire balance
- **Process:** 
  - Calculate 100% of customer's estimated redemption amount (no shave applied)
  - **Hold Back:** Keep 5% of estimated amount in reserve vault as buffer for audit adjustments
  - **Send to Customer:** 95% of estimated amount
- **True-Up:** After NAV finalizes numbers, conduct true-up from previously estimated amount
- **Hold Return:** After audit/final reconciliation, return the 5% hold (or adjust if needed)
- **Purpose:** Ensures correct amount is sent based on final NAV calculations while maintaining audit buffer

**Partial Redemption:**
- Investor withdraws portion of balance
- **Process:** Calculate estimated redemption amount based on percentage requested (no shave applied)
- **Hold:** Typically no hold required for partial redemptions (unless very large percentage)
- **True-Up:** After NAV finalizes numbers, conduct true-up if needed
- Small amounts: May require director approval (below $50K threshold)

**Redemption Amount Logic:**
- **Full Redemption:** 
  - Calculate 100% of estimated redemption amount (no shave)
  - Hold back 5% as buffer for audit adjustments
  - Send 95% to customer initially
- **Partial Redemption:** Calculate based on percentage of estimated balance (no shave, typically no hold)
- **True-Up Process:** After NAV finalizes, adjust from estimated to actual amount
- **Hold Return:** After audit/final reconciliation, return hold amount (or adjust if needed)

**Key Distinction:**
- **"Shave"** = REMOVED - We no longer apply a percentage reduction to the estimated redemption calculation
- **"Hold"** = KEPT - For full redemptions, we hold back 5% as a buffer for audit adjustments

## Redemption Thresholds

**Standard Threshold:**
- $50,000 USDC or equivalent in BTC
- Applies to redemption amounts
- Below threshold may require director approval (Nico) to proceed

**Exception Handling:**
- Test transfers below threshold may be waived by director
- Example: 0.00002 BTC test transfer (waived for testing purposes)
- Director approval required for exceptions

## Redemption Notice Period (45-Day Requirement)

**⚠️ CRITICAL REQUIREMENT:** All redemptions require **45-day advance notice** to Fund Admin.

**45-Day Notice Period:**
- **Requirement:** BD team must notify Fund Admin at least 45 days prior to redemption
- **Purpose:** Allows Fund Admin to prepare books and process redemption
- **Consequence:** If notice not provided, redemption will NOT be recorded in fund books

**Example:**
- Redemption requested for March 31st → Notice must be provided by February 14th (45 days prior)

**Waiver Process (If 45-Day Notice Not Met):**
1. **Director Approval Required:** Nico (Fund Director) must provide waiver approval
2. **Waiver Document:** Director provides formal waiver of 45-day notice period to Fund Admin
3. **Communication:** BD team submits waiver to Fund Admin before processing redemption
4. **Exception Only:** Waivers are exceptions, not standard practice

**Slack Channel for Waiver Requests:**
- **Channel:** #team_xcof-investor-activity ([link](https://xbto-workspace.slack.com/archives/C07UC6WKD6V))
- **Purpose:** BD team posts redemption requests and waiver needs
- **Process:** Director reviews and approves/denies waiver

**Monthly Check (Before Month-End Close):**
- Are there any investors asking for exception to 45-day notice requirement?
- If yes, has Director provided waiver approval?
- If no waiver, redemption cannot be processed this month

## Full Redemption Hold Return Timing

**⚠️ 5% Hold Return Schedule:**

**Initial Payment (10th Business Day):**
- 95% of estimated redemption amount sent to investor
- 5% held in Red Hold vault (XCOF Fireblocks workspace)

**Hold Return (After Audit Completion):**
- **Timing:** After annual audit completion (variable date - depends on when audit finishes)
- **Process:** 
  1. Annual audit completed (timing varies by year)
  2. Final reconciliation confirms no adjustments needed
  3. 5% hold returned to investor
  4. If adjustments needed, hold amount adjusted before return
- **Purpose:** Buffer for any audit findings or final adjustments

**Example:**
- Redemption in February 2025:
  - 95% sent: March 10, 2025 (10th business day)
  - 5% hold returned: After 2025 audit completion (date varies based on audit schedule)

**Historical Reference:**
- 2024 audit completed: June 30, 2025 (example - actual date varies year to year)
- Hold return timing depends on specific audit completion date

**Key Principle:**
- Hold is NOT returned on a fixed date (e.g., June 30)
- Hold return timing is **contingent on audit completion**
- Audit completion dates vary year to year
- Final reconciliation must occur before hold can be returned

## Documentation Requirements

**Redemption Documents:**
- Redemption document should have signature line for Nico (currently missing, needs to be added)
- AML documentation (if not previously provided for subscription)
- Wallet addresses for withdrawal destination

**Signature Requirements:**
- Nico signature required on redemption documents
- Currently redemption documents missing signature line (needs correction)
- Subscription documents have signature line (correct)

---

# ⬥ Capital Activity Tracking

## Tracking Systems

**NAV Capital Roll History:**
- Complete investor history from fund inception
- Tracks all subscriptions, redemptions, beginning balances, income
- Shows total deposited amount per investor
- Cumulative from fund start date
- Most reliable source for historical tracking

**Portal Activity Tracker:**
- Started January or December (incomplete historical data)
- Not comprehensive for tracking total deposited amounts
- Relies on NAV Capital Roll History for complete picture

**Current State:**
- Portal activity tracker is not complete
- NAV Capital Roll History is primary source for total deposited tracking
- Goal: Portal should have own monitoring (future improvement)

## Capital History Structure

**NAV Capital Roll Format:**
- Separate rows for different subscription timings
- Each subscription gets own row (even in same month)
- Purpose: Track rate of return separately for different subscription dates

**Example:**
- Row 35: Original subscription (beginning balance)
- Row 36: Additional subscription in same month (separate row)
- Ending balance: Must add both rows (1.57 + 0.08 = total)

**Why Separate Rows:**
- Rate of return calculation differs by subscription timing
- Original amount has different return period than new subscription
- Allows accurate return calculation per subscription date

**Key Point:** Ending balance requires adding all relevant rows for that investor.

---

# ⬥ Pre-Month-End Preparation

## Capital Activity Status Monitoring

**Process:**
- Monitor status of all subscription and redemption requests
- Track completion status in activity tracker
- Ensure all items are "complete" before month-end processing

**Status Indicators:**
- **Complete:** Ready for month-end processing
- **Waiting Signature:** Not finalized, needs signature before processing
- **In Progress:** Still being processed

**Timeline:**
- Goal: All items complete and ready by month-end call
- If not complete: Must wait until next period
- Business Development team provides status updates

**Follow-Up Process:**
- Chase BD team for status if items not complete
- Confirm whether items are actually ready
- Ensure no items are left in "waiting signature" status

## Verification Before Month-End

**Capital History Verification:**
- Check NAV Capital Roll History for investor total deposited
- Confirm redemption amount is partial (not full redemption)
- Verify ending balance matches expectations
- Use Capital Roll History link (number 8 in improvements file)

**Example Verification:**
- Investor has 1.66 BTC total deposited
- Redemption request: 0.00002 BTC (test transfer)
- Confirmation: Partial redemption (not full)
- Decision: Proceed without redemption hold (small amount)

---

# ⬥ Process Workflow

## Subscription Workflow

1. **Receive Subscription Request**
   - Initial subscription or addition
   - Amount and fund specified

2. **Documentation Collection**
   - Collect subscription document (with Nico signature line)
   - Prepare AML documentation (if first-time investor)
   - Verify wallet addresses

3. **Pre-Month-End Verification**
   - Check status in activity tracker
   - Confirm all documents received
   - Verify signatures complete

4. **Month-End Processing**
   - Process subscription at period end
   - Update Capital Roll History
   - Record in portal activity tracker

## Redemption Workflow

1. **Receive Redemption Request**
   - Amount and fund specified
   - Wallet address for withdrawal

2. **Verification Steps**
   - Check Capital Roll History for total deposited
   - Confirm redemption is partial or full
   - Verify amount doesn't exceed balance
   - Check if below threshold (requires director approval)

3. **Documentation Collection**
   - Collect redemption document (needs Nico signature line added)
   - Verify AML documentation (if not previously provided)
   - Confirm wallet address whitelisted

4. **Redemption Amount Calculation**
   - Full redemption: Call 100% of estimated redemption amount
   - Partial redemption: Calculate based on percentage of estimated balance
   - True-up: After NAV finalizes, adjust from estimated to actual amount

5. **Month-End Processing**
   - Process redemption at period end
   - Update Capital Roll History
   - Record in portal activity tracker
   - Complete transfer to investor wallet

---

# ⬥ Fund Sweeps Process (Portal Data Entry)

## Overview

**Purpose:**
- Enter subscriptions and redemptions into portal after they've been processed
- Reconcile portal entries against expected AUM figures
- Ensure accurate performance calculations

**Timing:**
- After month-end sweep (subscriptions and redemptions processed)
- Before NAV reconciliation (August 3rd/4th)
- Part of post-sweep processing workflow

**Key Principle:** Portal data entry is for reconciliation purposes. NAV is the final say and source of truth.

---

## Portal Data Entry Workflow

### Step 1: Gather Transaction Details

**Required Information:**
- Investor name
- Fund name (e.g., Trend USD, Trend BTC)
- Transaction type (subscription or redemption)
- Amount in original currency
- Amount in USD
- Transaction timestamp (UTC time)
- Currency conversion rate at time of transfer

**Sources:**
- Fireblocks transaction history
- Notion documentation (screenshots and instructions)
- Activity tracker list

### Step 2: Enter Subscription or Redemption

**Critical Order of Entry (MANDATORY):**
1. **Currency** (e.g., BTC, USDC, USD)
2. **USD Rate** (conversion rate at time of transfer)
3. **Amount** (in original currency)

**Why Order Matters:**
- Portal auto-calculates USD amount based on currency, rate, and amount
- If amount is entered first, system rounds incorrectly
- Must populate currency and rate BEFORE amount

**Example:**
- Currency: BTC
- USD Rate: 116,611.89 (Bitcoin price at time of transfer)
- Amount: 0.2516 BTC
- Result: Auto-calculates USD amount correctly

### Step 3: Complete Entry Fields

**Required Fields:**
- Flow type: "Subscription investor entity" or "Redemption investor entity"
- Investor name
- Fund name
- Investor timestamp: 8:00 p.m. UTC (standard for month-end)
- Currency
- USD rate
- Amount (in original currency)
- Amount in USD (auto-calculated)

**Optional Fields (Leave Open):**
- Custom timestamp (not required)
- Other non-critical fields

### Step 4: Verify and Save

**Verification:**
- Check that USD amount calculated correctly
- Verify currency matches fund type
- Confirm timestamp is 8:00 p.m. UTC
- Review investor name and fund name

**Save Entry:**
- Once verified, save entry
- Entry appears in portal system
- Can be viewed in Asset Management Gateway

---

## AUM and Performance Impact

### How Subscriptions Affect AUM

**Immediate Impact:**
- Subscription increases AUM by subscription amount
- Visible in month-to-date AUM calculations
- Affects performance percentage calculations

**Temporary Performance Skew:**
- Large subscriptions can temporarily skew performance calculations
- Example: $1 million subscription → Performance jumps to 31% → Returns to 4% after adjustment
- Reason: Performance calculated on larger AUM base before adjustment

**Verification:**
- Check Asset Management Gateway (slash P) for month-to-date AUM
- Verify performance percentage returns to expected level
- Confirm subscription amount reflected in AUM

### Date Shifting Process

**Problem:**
- End-of-month AUM includes subscription
- Fund admin AUM numbers (from NAV) won't include subscription
- Creates discrepancy in performance calculations

**Solution:**
- Manually shift subscription date to following month (e.g., 8/1 instead of 7/31)
- Prevents subscription from being used in current month's performance calculations
- Ensures alignment with fund admin AUM numbers

**Example:**
- Subscription received: July 31
- Date entered in portal: August 1
- Result: Subscription not included in July performance calculations

**Future Improvement:**
- Goal: Ingest fund admin report directly
- Tag Fireblocks transfers automatically
- Eliminate manual date shifting
- Currently: Manual process required monthly

---

## Data Entry Issues and Best Practices

### Portal Quirks and Workarounds

**Issue 1: Order of Entry**
- **Problem:** Must enter currency and rate BEFORE amount
- **Workaround:** Always follow order: Currency → USD Rate → Amount
- **Consequence:** If amount entered first, system rounds incorrectly

**Issue 2: Rounding Errors**
- **Problem:** System rounds if fields entered in wrong order
- **Solution:** Clear all fields, enter in correct order
- **Prevention:** Follow documented order from Notion

**Issue 3: Rate Auto-Population**
- **Problem:** Rate may be pre-populated with incorrect value
- **Solution:** Always verify rate matches actual transfer time
- **Example:** BTC rate showing 170 (incorrect) → Should be 116,611.89

**Issue 4: System Bugs**
- **Problem:** Portal can be buggy, fields may clear unexpectedly
- **Workaround:** Type values directly if auto-population fails
- **Fallback:** Logic through entry until values look correct

### Conversion Rate Accuracy

**Critical Importance:**
- Wrong conversion rate creates significant discrepancies
- Example: BTC rate 170 instead of 116,611.89 → $131,000 difference
- Impact: Affects reported profit for the month

**Best Practice:**
- Use exact price at time of transfer initiation
- Check Fireblocks transaction history for exact timestamp
- Use price from that specific time (not current price)
- Round to reasonable decimals (e.g., 116,611.89)

**Rate Sources:**
- Fireblocks transaction timestamp
- Transfer initiation time
- Price at that specific moment
- Not today's price or approximate price

### Multiple Subscriptions Same Day

**Handling:**
- Enter each subscription separately (even if same day, same investor)
- Don't combine subscriptions into single entry
- Each subscription gets own entry
- Reason: Treated as separate subscriptions by system

**Example:**
- Investor: Sutarios
- Two subscriptions on same day for Trend BTC
- Enter as two separate entries (not combined)

---

## Fund Switches (Redemption + Subscription)

### Process for Fund Switches

**Definition:**
- Investor redeems from one fund and subscribes to another
- Example: Redeem from Trend USD, subscribe to Trend BTC
- Requires two entries: Redemption + Subscription

### Entry Workflow

**Step 1: Enter Redemption**
- Fund: Source fund (e.g., Trend USD)
- Flow type: Redemption investor entity
- Currency: USD (for Trend USD)
- Rate: 1.0 (USD to USD, though stablecoins can deviate from peg)
- Amount: Redemption amount in USD

**Step 2: Enter Subscription**
- Fund: Destination fund (e.g., Trend BTC)
- Flow type: Subscription investor entity
- Currency: BTC
- Rate: BTC price at time of transfer (from main to sub-account)
- Amount: BTC amount received

**Rate Calculation for Subscription:**
- Use BTC price when transferred from main to sub-account
- Check Fireblocks transaction history for exact timestamp
- Calculate: USD amount ÷ BTC amount = Rate
- Example: $25,113.55 ÷ 0.2154 BTC = Rate

**Note on Stablecoin Rates:**
- Technically not always 1:1 (USDC/Tether can deviate 6%+ in extreme environments)
- For practical purposes, use 1.0 for USD/USDC conversions
- Historical deviations are rare but possible

---

## Reconciliation with NAV

### NAV as Source of Truth

**Key Principle:**
- NAV is the final say
- Portal data is for reconciliation purposes only
- NAV doesn't depend on portal data
- NAV calculates independently

**When NAV Depends on Portal:**
- Fund switches (redemption + subscription between funds)
- In these cases, NAV may need rate information from portal
- Portal sends email to NAV with rates used for switches

### Discrepancy Handling

**Portal Errors:**
- If portal entry has wrong rate or amount, NAV is still correct
- Portal errors don't affect NAV calculations
- Darlaine should catch discrepancies during reconciliation

**Reconciliation Process:**
- Darlaine compares portal to NAV during month-end reconciliation
- Identifies discrepancies (e.g., wrong BTC rate)
- Corrects portal if needed
- NAV package remains source of truth

**Example Discrepancy:**
- Portal entry: BTC rate 170 (incorrect)
- Actual rate: 116,611.89
- Difference: $131,000
- Impact: Portal shows wrong profit, but NAV is correct
- Resolution: Darlaine catches in reconciliation, corrects portal

**Concern:**
- If Darlaine thought wrong rate was correct and updated NAV with wrong figure
- Most likely: Discrepancy identified but not actioned
- Verification: Check if NAV was updated with wrong figure
- Follow-up: Clear with finance team (Balloon) for significant discrepancies

---

## Verification and Quality Control

### Post-Entry Verification

**Check AUM:**
- View Asset Management Gateway (slash P)
- Verify month-to-date AUM reflects subscription
- Confirm performance percentage is reasonable

**Check Fireblocks:**
- Verify subscription appears in Fireblocks vault
- If not visible, may need to force Fireblocks pull
- Prevents "lost million" appearance in portal

**Check Notion:**
- Review fund timeline for next steps
- Confirm all entries completed
- Verify no additional steps required

### Common Errors to Avoid

**Error 1: Wrong Conversion Rate**
- Using approximate rate instead of exact transfer time rate
- Impact: Significant dollar discrepancies
- Prevention: Always use exact price from Fireblocks timestamp

**Error 2: Wrong Entry Order**
- Entering amount before currency and rate
- Impact: System rounds incorrectly
- Prevention: Always follow order: Currency → Rate → Amount

**Error 3: Combining Subscriptions**
- Combining multiple same-day subscriptions into one entry
- Impact: System treats as single subscription
- Prevention: Enter each subscription separately

**Error 4: Wrong Date**
- Not shifting subscription date to next month for AUM calculations
- Impact: Performance calculations include subscription incorrectly
- Prevention: Shift date to following month (8/1 instead of 7/31)

---

## Process Timeline

### Month-End Sweep Workflow

**BD1 (Business Day 1):**
- Sweep subscriptions and redemptions
- Complete all transfers
- Process all documentation

**Post-Sweep:**
- Enter subscriptions and redemptions into portal
- Complete portal data entry
- Verify AUM and performance calculations

**August 3rd/4th:**
- Reconcile exchange balances
- NAV crypto notebook vs mobile portal
- Review NAV package (when received from NAV)

**Key Principle:** Portal data entry happens after sweep, before NAV reconciliation.

---

## Future Improvements

### Automation Opportunities

**Goal:**
- Ingest fund admin report directly
- Tag Fireblocks transfers automatically
- Eliminate manual data entry
- Remove need for date shifting

**Current State:**
- Manual entry required monthly
- Date shifting needed for AUM alignment
- Portal quirks require careful entry order

**Benefit:**
- Reduces human error
- Eliminates conversion rate mistakes
- Faster processing
- More accurate data

**Note:** This process happens once per month, so not highest priority, but clearly avoidable with automation.

---

# ⬥ Mid-Month (Off-Cycle) Redemptions

## Overview

**⚠️ CRITICAL NOTE: Mid-month reconciliation is an EXCEPTION to standard process. We DO NOT conduct mid-month reconciliation by default. This process is only used for exceptional circumstances requiring special approval.**

**Definition:**
- Redemptions processed outside normal month-end cycle
- Very rare (only happened once historically)
- Special request from investor
- Requires different calculation methodology
- **Exception only:** Not part of standard month-end process

**Key Principle:** Mid-month redemptions are exceptions and should be avoided when possible. The operational complexity often outweighs the benefit. **Standard process is month-end reconciliation only.**

---

## Calculation Methodology

### Month-to-Date Performance Adjustment

**Process:**
1. Get investor's last month ending balance (from NAV Capital Roll History)
2. Calculate month-to-date performance percentage
3. Apply performance to ending balance to get estimated current balance
4. Calculate redemption amount based on percentage requested
   - **Full Redemption (100%):** Use 100% of estimated current balance
   - **Partial Redemption:** Use percentage of estimated current balance

**Example Calculation (Partial Redemption):**
- Last month ending balance: 1,863 (total between preferred and non-preferred)
- Month-to-date performance: 0.51% (64% mentioned but clarified to 0.51%)
- Estimated current balance: 1,863 × 1.0051 = 1,873
- 50% redemption: 1,873 × 0.50 = 936.50

**Example Calculation (Full Redemption):**
- Last month ending balance: 1,863
- Month-to-date performance: 0.51%
- Estimated current balance: 1,863 × 1.0051 = 1,873
- Full redemption calculation: 1,873 (100% of estimated balance, no shave)
- Hold amount: 1,873 × 0.05 = 93.65 (5% hold in reserve vault)
- Amount sent to customer: 1,873 - 93.65 = 1,779.35 (95% of estimated balance)

**Key Points:**
- Use actual month-to-date performance (not annualized)
- Full redemptions: Calculate 100% of estimated balance (no shave), then hold back 5% as buffer
- Partial redemptions: Calculate based on percentage of estimated balance (no shave, typically no hold)
- Calculate based on total balance (preferred + non-preferred)

**⚠️ CRITICAL DISTINCTION - Shave vs. Hold:**

**"Shave" (REMOVED):**
- Previously: Applied percentage reduction (e.g., 5% or 6%) to estimated redemption calculation
- **Status:** REMOVED - We no longer apply any shave to redemption calculations
- **Impact:** We calculate 100% of estimated redemption amount (no reduction)

**"Hold" (KEPT):**
- **Purpose:** Buffer for audit adjustments and final reconciliation
- **Amount:** 5% of estimated redemption amount (for full redemptions only)
- **Location:** Held in Red Hold vault in XCOF Fireblocks workspace
- **Duration:** Held until audit completion and final reconciliation
- **Return:** Returned to customer on 10th day of month after audit completion
- **Status:** KEPT - This process remains in place for full redemptions

**Summary:**
- **Shave = Calculation reduction (REMOVED)** - We calculate 100% of estimated amount
- **Hold = Post-calculation buffer (KEPT)** - We hold back 5% after calculating 100% of estimated amount

### True-Up Process (After NAV Finalization)

**Purpose:**
- Adjust redemption amount from estimated to actual NAV-calculated amount
- Replaces previous "conservative shave" approach (shave is removed, but hold remains)
- Ensures accuracy based on finalized NAV numbers

**Process:**
1. After NAV finalizes numbers (typically 6th business day)
2. Compare estimated redemption amount with actual NAV-calculated amount
3. Calculate difference (true-up amount)
4. Process true-up adjustment:
   - If actual > estimated: Send additional amount to investor
   - If actual < estimated: Request return of overpayment (rare, but possible)
5. Update portal records with final amounts

**Timing:**
- True-up occurs after NAV package is finalized
- Typically 6th business day of following month
- Must be completed before month-end package approval

**Key Principle:** 
- **Shave is removed:** We no longer apply a percentage reduction to estimated redemption calculations
- **Hold remains:** For full redemptions, we hold back 5% as a buffer for audit adjustments
- **True-up process:** After NAV finalizes, we adjust from estimated to actual NAV amount

---

## Operational Workflow

### Step 1: Calculate Estimated Redemption Amount

**Process:**
1. Review investor's last month ending balance
2. Check month-to-date performance
3. Calculate estimated current balance
4. Calculate redemption amount:
   - **Full Redemption (100%):** Use 100% of estimated current balance
   - **Partial Redemption:** Use percentage of estimated current balance

**Verification:**
- Double-check calculations
- Confirm percentage requested (e.g., 50% or 100%)
- Verify fund name and investor name
- Note: This is estimated amount - true-up will occur after NAV finalization

### Step 2: Transfer to Redemption Vault

**Process:**
1. Transfer calculated amount from fund main vault to fund redemption vault
2. Example: Trend USD → Trend USD Redemption vault
3. Use Fireblocks to execute transfer
4. Verify transfer completed

**Purpose:**
- Segregates redemption funds
- Prevents mixing with investor funds
- Clear separation for accounting

### Step 3: Book Redemption in Portal

**Process:**
1. Navigate to portal: Subscriptions and Redemptions section
2. Create new redemption entry
3. **Fields to populate:**
   - As of timestamp: End of day (not 12:00 AM)
   - Date: Actual redemption date (e.g., November 10th)
   - Flow type: Redemption investor entity
   - Entity: Investor name (e.g., Georgios)
   - Fund: Fund name (e.g., Trend USD)
   - Amount: Redemption amount in USD
   - Currency: USD
   - USD rate: 1.0 (for USD)
4. Save entry

**Important:**
- Use end of day timestamp (not midnight)
- Use actual redemption date (not month-end)
- Amount should match calculated redemption amount

### Step 4: Communicate to NAV

**Process:**
1. Send message to NAV via Slack (XCOF Ops channel)
2. Include:
   - Investor name
   - Fund name
   - Redemption amount
   - Redemption date
   - Reason: Mid-month redemption (special request)
3. Tag relevant people (Nico, Chloe, NAV team)

**Purpose:**
- NAV needs to know about off-cycle redemption
- Ensures NAV can account for it in next month-end package
- Maintains transparency

### Step 5: Whitelist Client Address

**Process:**
1. Get client's specified address from "ongoing tab" (column L)
2. Check if address already whitelisted in Fireblocks
3. If not whitelisted:
   - Request whitelist approval
   - Provide proof of address (screenshot from Stablehouse)
   - Wait for approval
4. If already whitelisted: Proceed to test transfer

**Address Verification:**
- Must verify address belongs to client
- Request screenshot from Chloe showing address in Stablehouse client account
- Do not whitelist without proof
- Part of whitelist approval process

### Step 6: Test Transfer

**Process:**
1. Send test transfer from redemption vault to client address
2. Amount: $50 USDC (or appropriate test amount)
3. Wait for test transfer to complete
4. Verify client received test transfer
5. Confirm address is correct

**Purpose:**
- Verify address is correct before sending full amount
- Safety measure to prevent sending to wrong address
- Client confirms receipt

**Important:**
- Do NOT send full amount until test transfer confirmed
- Wait for Chloe to confirm address is correct
- Verify client received test transfer

### Step 7: Send Full Redemption Amount

**Process:**
1. Wait for:
   - Test transfer confirmation
   - Chloe's confirmation of client address
   - Address whitelist approval (if needed)
2. Send full redemption amount from redemption vault to client address
3. Verify transfer completed
4. Confirm client received funds

**Final Verification:**
- Address is whitelisted and approved
- Test transfer was successful
- Client confirmed address is correct
- Full amount matches calculated redemption

---

## Key Considerations

### Why Mid-Month Redemptions Are Avoided

**Operational Complexity:**
- Requires month-to-date performance calculation
- Manual calculation and verification
- Additional communication with NAV
- More steps than standard month-end process

**Valuation Challenges:**
- Month-to-date performance may not be final
- Initial redemption based on estimated amount
- True-up required after NAV finalizes to adjust to actual amount
- NAV may need to adjust in next month-end package

**Resource Impact:**
- Takes significant time and attention
- Disrupts normal month-end workflow
- Requires coordination with multiple parties

**Key Principle:** "The juice isn't worth the squeeze" - operational complexity often outweighs benefit.

### When Mid-Month Redemptions Are Approved

**Criteria:**
- Special request from investor
- Director approval (Nico)
- Justified business reason
- Investor relationship consideration

**Process:**
- Should be rare exception
- Requires clear justification
- Director approval required

---

## Key Contacts

**Client Communication:**
- **Chloe:** Provides client address verification
- **Channel:** XCOF Ops (Slack)

**Approvals:**
- **Nico:** Director approval for mid-month redemption
- **Loic:** May approve Fireblocks whitelist requests

**NAV Communication:**
- **Channel:** XCOF Ops (Slack)
- **Team:** NAV team members tagged in channel

---

# ⬥ True-Up Process (After NAV Finalization)

## Overview

**Purpose:**
- Adjust redemption amount from estimated to actual NAV-calculated amount
- Process occurs after NAV finalizes numbers (typically 6th business day)
- Replaces previous "conservative shave" approach (shave is removed, but 5% hold remains for full redemptions)

**Key Principle:**
- **Full Redemptions:** 
  - Calculate 100% of estimated redemption amount (no shave)
  - Hold back 5% as buffer for audit adjustments
  - Send 95% to customer initially
- **After NAV Finalization:** True-up to actual NAV-calculated amount
- **True-Up Amount:** Difference between estimated and actual amounts
- **Hold Return:** After audit/final reconciliation, return the 5% hold (or adjust if needed)

**Process:**
1. Initial redemption: Calculate 100% of estimated amount, hold back 5%, send 95% to customer (for full redemptions)
2. NAV finalizes numbers (typically 6th business day)
3. Compare estimated vs. actual NAV-calculated amount
4. Calculate true-up difference
5. Process true-up adjustment
6. After audit/final reconciliation: Return 5% hold (or adjust if needed)

---

## True-Up Workflow

### Step 1: NAV Finalization

**Process:**
1. Wait for NAV to finalize numbers (typically 6th business day)
2. NAV package contains actual redemption amounts
3. Compare estimated redemption with actual NAV-calculated amount
4. Identify any differences

**NAV Package Review:**
- Review NAV package for actual redemption amounts
- Check Capital Roll History for final investor balance
- Verify actual redemption amount matches NAV calculations

### Step 2: Calculate True-Up Amount

**Process:**
1. Compare estimated redemption amount (sent initially) with actual NAV amount
2. Calculate difference:
   - **If actual > estimated:** Additional amount owed to investor
   - **If actual < estimated:** Overpayment (rare, but possible - may need return)
3. Document true-up amount and rationale

**Example:**
- Estimated redemption sent: 1,873 (100% of estimated balance)
- Actual NAV-calculated amount: 1,875
- True-up amount: +2 (send additional 2 to investor)

### Step 3: Process True-Up Adjustment

**Process:**
1. **If Additional Amount Owed:**
   - Transfer additional amount from fund vault to investor
   - Update portal records with final amount
   - Document true-up transaction

2. **If Overpayment (Rare):**
   - Contact investor to request return of overpayment
   - Update portal records with final amount
   - Document adjustment

3. **If Amounts Match:**
   - No true-up needed
   - Document that estimated matched actual

### Step 4: Update Portal Records

**Process:**
1. Update portal redemption entry with final NAV-calculated amount
2. Ensure portal reflects actual redemption amount (not estimated)
3. Update AUM calculations if needed
4. Document true-up in portal notes

**Portal Updates:**
- Update redemption amount to actual NAV amount
- Update timestamp if needed
- Ensure all records reflect final amounts

---

## Key Principles

**Timing:**
- True-up occurs after NAV finalizes (typically 6th business day)
- Must be completed before month-end package approval
- Hold return occurs after audit/final reconciliation (typically 10th day of month after audit completion)
- **Note:** Shave is removed, but 5% hold remains for full redemptions

**Full Redemption Process:**
- Initial: Calculate 100% of estimated redemption amount (no shave)
- Hold: Keep 5% in reserve vault as buffer for audit adjustments
- Send: 95% of estimated amount to customer
- After NAV: True-up to actual NAV-calculated amount
- After Audit: Return 5% hold (or adjust if needed)

**Partial Redemption Process:**
- Initial: Calculate based on percentage of estimated balance (no shave)
- Hold: Typically no hold required (unless very large percentage)
- After NAV: True-up if needed (typically minimal difference)

**Key Distinction:**
- **"Shave"** = REMOVED - We no longer apply a percentage reduction to estimated redemption calculations
- **"Hold"** = KEPT - For full redemptions, we hold back 5% as a buffer for audit adjustments
- **True-Up:** After NAV finalizes, we adjust from estimated to actual NAV amount

---

# ⬥ Mid-Month Redemption True-Up Process

## Overview

**⚠️ CRITICAL NOTE: This true-up process is an EXCEPTION to standard process. We DO NOT conduct mid-month reconciliation by default. This process is only used when a mid-month redemption exception has been approved.**

**Purpose:**
- Finalize mid-month redemption after NAV provides final numbers (exception case only)
- Calculate and execute true-up payment (difference between estimated and final NAV)
- Adjust portal entries to reflect accurate redemption amounts
- Clear redemption payable entries to maintain accurate AUM

**Timing:**
- After NAV provides consolidated financials with final redemption amount
- Typically 1-2 weeks after initial mid-month redemption payment
- Must be completed before month-end to avoid AUM discrepancies
- **Only occurs when mid-month redemption exception has been approved**

**Key Principle:** True-up process ensures investor receives correct final amount based on NAV calculations, not initial conservative estimate. **This is an exception process - standard reconciliation occurs at month-end only.**

---

# ⬥ 10th Day of Month: Full Redemption Hold Return Process

## Overview

**Purpose:**
- Return 5% hold amount to client after audit completion and final reconciliation
- Process occurs on 10th day of month (after audit finalized)
- Returns funds held in Red Hold vault as buffer for audit adjustments

**Hold Amount:**
- **Standard:** 5% of estimated redemption amount kept in reserve
- **Location:** Fund's Red Hold vault in XCOF Fireblocks workspace
- **Duration:** Held until audit completion and final reconciliation
- **Purpose:** Buffer for any adjustments that need to be made following audit and final reconciliation

**Key Distinction:**
- **"Shave"** = REMOVED - We no longer apply a percentage reduction to estimated redemption calculations
- **"Hold"** = KEPT - For full redemptions, we hold back 5% as a buffer for audit adjustments

**Tracking:**
- Hold amounts tracked in Fund Activity Tracker
- Location: Ongoing Activity and Movements tabs
- Link: [Fund Activity tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

---

## Return Process Workflow

### Step 1: Retrieve Client Deposit Address

**Process:**
1. Locate original "request for redemption of shares" PDF file
2. File location: [Shared Drive - XCOF Redemptions](https://drive.google.com/drive/folders/16OYaWsodzmKdOQ0wxqoGQuR0EKVGfejT)
3. Extract client deposit address from PDF
4. Verify address is complete and correct

**File Location:**
- Google Drive shared folder
- Organized by client/investor name
- Contains original redemption request documents

### Step 2: Verify Address with BD Team

**Process:**
1. Contact BD team to verify address is still relevant
2. **Source:** Client's Stablehouse account on XBTO hub (formerly Stablehouse platform)
3. Confirm address matches current client account
4. **Rationale:** Client may have changed addresses or accounts

**BD Team Verification:**
- BD team has access to Stablehouse client accounts
- Can verify current address in client's account
- Ensures we're sending to correct, active address

### Step 3: Send Test Transaction

**Process:**
1. Send test transaction from Red Hold vault to client address
2. Amount: Small test amount (e.g., $50 USDC or equivalent)
3. Wait for transaction to complete
4. Confirm receipt with BD team
5. Verify client received test transfer

**Purpose:**
- Verify address is correct before sending full hold amount
- Safety measure to prevent sending to wrong address
- Client confirms receipt through BD team

### Step 4: Send Remainder (Full Hold Amount)

**Process:**
1. After test transaction confirmed, send full hold amount
2. Source: Red Hold vault (fund-specific)
3. Destination: Client deposit address (verified)
4. Amount: Full hold amount (5% of original estimated redemption)
5. Verify transfer completed successfully

**Final Verification:**
- Test transaction was successful
- Client confirmed address is correct
- Full hold amount matches expected (5% of original estimated redemption)
- Transfer completed and confirmed

---

## Key Principles

**Timing:**
- Process occurs on 10th day of month
- After audit has been completed and final reconciliation done
- Standard month-end process (not exception)

**Hold Duration:**
- Funds held until audit completion and final reconciliation
- Released after audit adjustments are finalized
- Protects against audit adjustments

**Address Verification:**
- Always verify address with BD team
- Always send test transaction first
- Never send full amount without verification

**Key Distinction:**
- **"Shave"** = REMOVED - No longer applying percentage reduction to calculations
- **"Hold"** = KEPT - 5% hold remains as buffer for audit adjustments

---

## Financial Review Process

### Step 1: Review Consolidated Financials

**Process:**
1. NAV provides consolidated financials via email (Excel file)
2. File includes:
   - Balance sheet
   - Income statement
   - Detailed equity schedule (roll forward balances)
   - Crypto notebook (may be delayed)
   - Investor statements (may be delayed)
3. Verify balance sheet balances: Total assets = Total liabilities + Capital
4. Check "due from affiliates" amount (should match prior month if no changes)
5. Verify net income matches detailed equity schedule

**Balance Sheet Verification:**
- Formula: Total assets = Total liabilities + Capital
- Must always balance (if not, investigate discrepancy)
- Check line items for accuracy

**Due from Affiliates Check:**
- Compare to prior month ending balance
- Should be same if no inter-fund transactions
- If different, investigate cause

**Net Income Verification:**
- Net income from income statement must equal net income in detailed equity schedule
- Example: If income statement shows 27,000, detailed equity must show same 27,000
- Ensures consistency across financial statements

### Step 2: Review Detailed Equity Schedule

**Process:**
1. Locate investor's detailed equity schedule in consolidated financials
2. Verify redemption amount split (if multiple subscriptions)
3. Check beginning balance, additions, net income, redemptions
4. Verify ending balance calculation

**Redemption Split Verification:**
- If investor has multiple subscriptions, verify split matches special instructions
- Example: 50/50 split between two subscriptions (not FIFO)
- Compare to special instructions sent to NAV
- Confirm NAV followed instructions correctly

**Roll Forward Verification:**
- Formula: Beginning balance + Additions + Net income - Redemptions = Ending balance
- Verify all calculations roll forward correctly
- Check that additions in NAV USD match units (if applicable)
- Ensure ending balance matches calculation

---

## True-Up Calculation

### Step 3: Calculate True-Up Amount

**Process:**
1. Get final NAV redemption amount from detailed equity schedule
2. Compare to amount originally paid out (from Fireblocks transaction history)
3. Calculate difference: NAV amount - Amount paid = True-up amount
4. Verify true-up amount is positive (we owe investor more)

**Example Calculation:**
- NAV final redemption amount: 936,096
- Amount originally paid: 889,680
- True-up amount: 936,096 - 889,680 = 46,416

**Key Points:**
- True-up is typically positive (we owe more)
- Negative true-up would mean we overpaid (rare)
- Verify amounts in Fireblocks transaction history
- Confirm exact amounts (including test transfers)

### Step 4: Verify Original Payment Amount

**Process:**
1. Check Fireblocks transaction history for original redemption payment
2. Verify exact amount sent (may include test transfer)
3. Example: 889,630.41 + 50 (test) = 889,680.41 total
4. Confirm amount matches activity tracker records

**Transaction History Verification:**
- Filter by destination (redemption vault or client address)
- Check for test transfers that may have been sent
- Verify all transactions are accounted for
- Confirm exact amounts before calculating true-up

---

## Pro-Rated Management Fee Calculation

### Step 5: Verify Pro-Rated Management Fee

**Process:**
1. NAV calculates pro-rated management fee for mid-month period
2. Formula: (Management fee basis × Management fee rate ÷ 12) × (Days in period ÷ Days in month)
3. Example: 10 days in November = (Basis × Rate ÷ 12) × (10 ÷ 30)
4. Verify NAV's calculation matches expected amount

**Calculation Verification:**
- Management fee basis: From NAV detailed equity schedule
- Management fee rate: Standard rate for fund
- Days in period: Actual days from period start to redemption date
- Days in month: Total days in month (e.g., 30 for November)
- Expected amount: 2,226 (example from transcript)

**Performance Fee Check:**
- Verify no performance fees charged (if cumulative loss)
- Check high watermark status (loss carry forward provision)
- Confirm incentive fees are zero if below watermark

---

## Portal Adjustments

### Step 6: Adjust Redemption Payable

**Process:**
1. Locate redemption payable entry in portal balance sheet
2. Verify current amount (should match original estimated redemption)
3. After true-up payment confirmed in Fireblocks, reduce payable to zero
4. Update balance sheet entry to clear payable

**AUM Impact:**
- Redemption payable reduces AUM when booked
- Clearing payable increases AUM back to correct level
- Must adjust both redemption entry and payable entry simultaneously
- Prevents temporary AUM inflation

**Timing:**
- Adjust payable only after Fireblocks transfer confirmed
- Do not adjust before payment (maintains accuracy)
- Can adjust anytime after payment (doesn't need to wait for end of day)
- After 20:00 UTC is fine (reporting already completed)

### Step 7: Add True-Up Redemption Entry

**Process:**
1. Add separate redemption entry for true-up amount
2. Date: Date of true-up payment (not original redemption date)
3. Amount: True-up amount (e.g., 46,416)
4. Currency: Same as original redemption (USD/USDC)
5. Add note in rate source field: "True-up" or "Off-cycle" for tracking

**Separate vs. Combined Entry:**
- **Separate entry (recommended):** Shows individual events, more accurate timestamp
- **Combined entry:** Amends original redemption to total amount
- For USD/USDC: Either approach works (rates don't change)
- For BTC/other: Must be separate (rates change daily)

**Portal Entry Details:**
- Date: Actual payment date (e.g., November 18)
- Amount: True-up amount only
- Investor: Same investor as original redemption
- Fund: Same fund as original redemption
- Note: Use rate source field or note field to mark as "True-up"

---

## Fireblocks Transfer Execution

### Step 8: Execute True-Up Transfer

**Process:**
1. Navigate to Fireblocks
2. Source: Redemption vault (or main vault if funds already moved)
3. Destination: Client wallet address (same as original redemption)
4. Amount: True-up amount (e.g., 46,416)
5. Currency: USDC (or same as original redemption)
6. Description: "True-up for [Investor Name] - Mid-month redemption"
7. Request approvals (typically 2 approvers required)

**Transfer Details:**
- Source vault: XCOF Trend Redemption (or appropriate redemption vault)
- Destination: Client wallet address (from original redemption)
- Amount: Exact true-up amount (can round to 6 decimals if needed)
- Description: Clear description for audit trail

**Approval Process:**
- Typically requires 2 approvers
- Send screenshot of pending transaction to approval channel
- Channel: XCOF Fireblocks TX approval or XCOF Investor Activities
- Approvers: Nico (final), Aloo (may approve), others as needed
- Wait for blockchain confirmation before adjusting portal

---

## Affiliate Clean-Up (Separate Topic)

### Overview

**Purpose:**
- Clean up inter-fund receivables/payables before year-end
- Correct historical management fee allocation errors
- Separate combined fund accounting into individual fund payments

**Timing:**
- Typically done before year-end
- One-time corrections for historical issues
- Example: Trend USD/SOL management fee correction from December 2024

### Trend USD/SOL Management Fee Correction

**Background:**
- December 2024: Trend USD, Trend SOL, Trend ETH were combined in accounting
- Management fee was paid by Trend USD only (should have been separate)
- Total management fee: 2,670
- Trend USD should have paid: 1,276.64
- Trend SOL should have paid: 1,393.58 (equivalent to 7.38 SOL)

**Correction Process:**
1. Return excess to Trend USD: 1,393.58 USDC from XBTO Main to Trend USD
2. Pay Trend SOL share: 7.38 SOL from Trend SOL to XBTO Main
3. Description: "Return of overpayment for management fees to Trend SOL" (for USD transfer)
4. Description: "XBTOI management fees for December 2024" (for SOL transfer)

**Fireblocks Transfers:**
- Transfer 1: XBTO Main → Trend USD (1,393.58 USDC)
- Transfer 2: Trend SOL → XBTO Main (7.38 SOL)
- Both transfers reference December 2024 management fee correction
- Portal adjustments may be needed (check with Darlene)

**Key Principle:** Each fund class should pay its own management fees, even if accounting is combined. Inter-fund receivables must be cleared before year-end.

---

## Key Contacts

**Approvals:**
- **Nico:** Final approver for Fireblocks transactions
- **Aloo:** May approve Fireblocks transactions
- **Channel:** XCOF Fireblocks TX approval or XCOF Investor Activities

**Portal Adjustments:**
- **Darlene:** Handles portal balance sheet and redemption entries
- **Greg:** Portal technical issues
- **Aloo:** Portal enhancements and configuration

**NAV Communication:**
- **Channel:** XCOF Ops (Slack) or email
- **Team:** NAV team members for consolidated financials

---

# ⬥ Off-Cycle Processing (Late Subscriptions, Switches, Off-Cycle Redemptions)

**⚠️ CRITICAL NOTE: All off-cycle processing is EXCEPTIONAL. Standard process is month-end/first-of-month only.**

## Overview

**Three Types of Off-Cycle Processing:**
1. **Late Subscriptions:** Subscriptions received after EOM cutoff but before NAV finalization
2. **Fund Switches:** Investor moves from one fund to another (redemption + subscription)
3. **Off-Cycle Redemptions:** Redemptions processed mid-month (rare exception)

**Timing Window:**
- Between NAV package approval (6th business day) and 10th business day of month
- NAV must confirm subscription before processing
- **Exception Only:** Not part of standard workflow

---

## Late Subscriptions (Off-Cycle)

### Overview

**Definition:**
- Subscriptions received after EOM cutoff but before NAV finalization
- Requires NAV confirmation before processing
- Usually between BD6-7 and BD10

**Timeline:**
- NAV approves package: BD6-7
- Late subscription arrives: BD6-10
- NAV confirms subscription: Email confirmation required
- Process subscription: After NAV confirmation, before BD10

### Process Workflow

**Step 1: Verify NAV Confirmation**
1. Wait for email from NAV confirming subscription
2. Verify subscription amount and investor name
3. Check fund name and documentation status
4. **Do not process without NAV confirmation**

**Step 2: Process Fireblocks Transfer**
1. Navigate to Fireblocks
2. Select source: External (client account) to Fund Subscription vault
3. **Fireblocks Notes (Critical):**
   - Test transaction: "Test XCOF [Fund] Subscription of [Client Name]"
   - Main transaction: "XCOF [Fund] Subscription of [Client Name]"
4. Send test transaction first (small amount, e.g., 0.01 BTC or $100 USDC)
5. Wait for confirmation
6. Send remaining amount

**Step 3: Update Portal**
1. Navigate to: Portal → Middle Office → [Fund] Input → Subscriptions
2. Create subscription entry
3. **Timestamp:** After 8:00 PM UTC (20:00 UTC) - reflects as next day
4. **Why:** UTC time cutoff ensures proper date alignment
5. Enter amount, currency, USD rate (if applicable)

**Step 4: Take Telegram Snapshots**
1. Before transfer: Send `/aum` and `/equity` to XCOF Mobo Metrics channel
2. After transfer: Send `/aum` and `/equity` again
3. Screenshot both for documentation

**Step 5: Communicate Transaction Hashes to NAV**
1. Email NAV team with transaction hashes
2. Include:
   - Investor name
   - Fund name
   - Amount and currency
   - Transaction hashes (both test and main)
3. CC: BD team (Chloe), Finance team
4. Subject: "XCOF [Fund] Subscription of [Investor Name] - Transaction Hashes"

---

## Fund Switches (Redemption from One Fund → Subscription to Another)

### Overview

**Definition:**
- Investor redeems from one fund and subscribes to another
- Example: Redemption from Trend USD → Subscription to Trend BTC
- Requires two-step process: redemption + conversion + subscription

**Key Principle:** Fund switches involve redemption from source fund, conversion (if different base asset), and subscription to destination fund.

### Process Workflow

**Step 1: Calculate Redemption Amount**
1. Use NAV final number for redemption amount (after NAV finalization)
2. Example: NAV shows $26,825.26 ending balance → Redeem $26,825.26
3. If mid-month switch: Calculate using MTD performance (see Mid-Month Redemptions section)

**Step 2: Transfer from Source Fund to Exchange**
1. Navigate to Fireblocks
2. Select source: [Source Fund] Main vault (e.g., Trend USD)
3. Select destination: Exchange (e.g., Binance Main)
4. **Fireblocks Notes:** "[Source Fund] - Swap to [Destination Fund] - [Investor Name] - True-up amount"
5. Example: "XCOF Trend USD - Swap to Trend BTC - Michael Kolak - True-up amount"
6. Complete transfer

**Step 3: Convert Currency (If Different Base Asset)**
1. Once funds in exchange (e.g., Binance Main)
2. Contact trading team (George or Nico) to execute swap
3. Request: Swap [Source Currency] to [Destination Currency]
4. Example: Swap USDC to BTC
5. Wait for swap confirmation
6. **Record conversion rate and amount received** (needed for weighted average rate calculation - see below)

**Step 3.5: Calculate Weighted Average Rate (For Conversions)**

**⚠️ CRITICAL:** For fund switches involving conversions (e.g., ETH → BTC), you must calculate weighted average rate to communicate final amounts to NAV.

**What is Weighted Average Rate?**
- Average exchange rate across all trades executed for the switch
- Includes both estimated redemption conversion AND true-up conversion
- Used to calculate final subscription amount in destination currency

**When Needed:**
- Switching between funds with different base assets (e.g., DH ETH → DH BTC)
- Need to communicate final total numbers to NAV/BD/CS teams

**Calculation Method:**

**For ETH → BTC Conversion:**
- **Multiply:** ETH amount × BTC/ETH rate = BTC amount
- Example: 176.96843 ETH × 0.03456 BTC/ETH = 6.115 BTC

**For BTC → ETH Conversion:**
- **Divide:** BTC amount ÷ BTC/ETH rate = ETH amount
- Example: 6.115 BTC ÷ 0.03456 BTC/ETH = 176.96843 ETH

**Weighted Average Rate Formula:**
- (Total BTC received from all trades) ÷ (Total ETH sold across all trades) = Weighted Average Rate
- Example: 
  - Estimated redemption: 170 ETH → 5.8 BTC (rate: 0.03412)
  - True-up: 6.96843 ETH → 0.315 BTC (rate: 0.04520)
  - **Weighted Average:** (5.8 + 0.315) BTC ÷ (170 + 6.96843) ETH = 0.03455 BTC/ETH

**Switch Example Workflow (DH ETH → DH BTC):**

**Process Estimated Redemption:**
1. Client requests redemption of 176.96843 ETH (estimated before NAV cut)
2. Process estimated amount: Redeem ETH, convert to BTC
3. Example conversion: 170 ETH → 5.8 BTC (rate recorded)

**After NAV Finalization:**
4. NAV provides final redemption amount: 176.96843 ETH (final)
5. Calculate true-up: 176.96843 ETH (final) - 170 ETH (estimated) = 6.96843 ETH
6. Process true-up: Convert 6.96843 ETH → BTC
7. Example conversion: 6.96843 ETH → 0.315 BTC (rate recorded)

**Calculate Weighted Average Rate:**
8. Total BTC received: 5.8 BTC + 0.315 BTC = 6.115 BTC
9. Total ETH sold: 170 ETH + 6.96843 ETH = 176.96843 ETH
10. Weighted average rate: 6.115 BTC ÷ 176.96843 ETH = 0.03455 BTC/ETH

**Communicate to NAV:**
11. Email NAV with final numbers:
    - Original redemption: 176.96843 ETH
    - Total BTC received: 6.115 BTC
    - Weighted average rate: 0.03455 BTC/ETH
    - Subscription amount: 6.115 BTC into DH BTC fund
12. CC: BD team (for client communication), CS team (for client servicing)

**Why This Matters:**
- NAV needs final conversion amounts to book subscription correctly
- Client needs to know how much they received in destination currency
- Weighted average rate provides transparency on conversion execution

**Step 4: Transfer to Destination Fund**
1. After swap completed, transfer from exchange to destination fund
2. Select source: Exchange (e.g., Binance Main)
3. Select destination: [Destination Fund] subscription vault (e.g., Trend BTC Subscription vault)
4. **Fireblocks Notes:** "XCOF [Destination Fund] Subscription of [Investor Name]"
5. Complete transfer

**Step 5: Update Portal (Both Redemption and Subscription)**
1. **Redemption Entry:**
   - Portal → Middle Office → [Source Fund] Input → Redemptions
   - Timestamp: Last day of month at 5:30 PM (or actual redemption date if mid-month)
   - Enter redemption amount
2. **Subscription Entry:**
   - Portal → Middle Office → [Destination Fund] Input → Subscriptions
   - Timestamp: 1st day of next month at 8:01 PM (or actual subscription date if mid-month)
   - Enter subscription amount (converted to destination currency)

**Step 6: Communicate to NAV**
1. Email NAV team with transaction hashes for both redemption and subscription
2. Include conversion details (if different base asset)
3. CC: BD team, Finance team

---

## Off-Cycle Redemption (Mid-Month)

**⚠️ See "Mid-Month (Off-Cycle) Redemptions" section above for complete details.**

**Key Points:**
- Rare exception (only once historically)
- Requires calculation using MTD performance
- Involves estimated redemption amount with true-up after NAV finalization
- **Exception Only:** Not part of standard workflow

---

## Off-Cycle Processing Timeline

**Standard Timeline:**
- **BD6-7:** NAV package approval
- **BD6-10:** Off-cycle processing window (late subscriptions, switches)
- **BD10:** Management fees payment, redemption execution
- **After BD10:** Portal true-up, liability reduction

**Communication Required:**
- NAV team must confirm all off-cycle activity
- BD team must provide transaction hashes to NAV
- Finance team must update portal entries
- #tech_portal-users-accounting must be notified of portal entry timing issues

---

# ⬥ Subscription Sweeps Process

## Overview

**Purpose:**
- Move subscription funds from subscription/sweep vaults to main fund vaults
- Process subscriptions that have been received and documented
- Update portal with subscription entries
- Communicate completion to NAV and AML team

**Timing:**
- **EOM (End-of-Month) Processing:** Last day of month after 20:00:00 UTC (4:00 PM ET)
- **Standard Processing:** First day of month (for subscriptions received by cutoff)
- **Exception:** Can be mid-month for off-cycle subscriptions (rare exception, not standard process)
- After all documentation received and verified

**⚠️ NOTE: Mid-month subscription sweeps are exceptions. Standard process is EOM (last day) or first day of month only.**

**Key Principle:** Subscription sweeps move funds from segregated vaults (subscription vaults) into main fund vaults where they become part of fund AUM.

---

## Gas Fee Management (Fireblocks Transfers)

### Gas Fee Requirements

**No Gas Fees Required:**
- Transfers within Fireblocks workspace (ETH, BTC, SOL)
- Example: XBTOI old workspace to XBTO Crypto Opportunity Fund LTD workspace

**Gas Fees Required:**
- USDC or USDT transfers on ETH Chain
- Transferring from Trend USD or Original USD funds
- Requires ETH to cover gas fees for on-chain transactions

**Gas Fee Amount:**
- Typically $450 USD worth of ETH should be sufficient
- Check current gas prices if network is congested

### Gas Fee Acquisition Process

**Step 1: Check Gas Fee Availability**
1. Navigate to Fireblocks
2. Check destination fund vault for ETH balance
3. If insufficient ETH, proceed to acquisition process

**Step 2: Obtain ETH for Gas Fees (Priority Order)**

**Option 1: Sell USDC and Buy ETH (Primary Method)**
1. Contact Nico G to request conversion
2. Request: "Please sell USDC and buy 1 ETH for gas fee funding"
3. Specify vault: "Put it in [fund name] vault"
4. Nico will reach out to traders to obtain ETH
5. Wait for confirmation before proceeding with sweep

**Option 2: Borrow from XBTOI (Backup Method)**
1. If traders unavailable, contact Nico G to borrow from XBTOI
2. Request: "Please transfer ETH from XBTOI to [fund name] vault for gas fees"
3. Nico will transfer from XBTOI operational funds
4. **Note:** This is a temporary loan, should be repaid when possible

**Best Practice:**
- Check gas fees **before** starting sweep process
- Avoid delays by ensuring gas fees are available ahead of time
- Factor gas fee acquisition into timeline planning

---

## Pre-Sweep Preparation

### Step 1: Verify Subscription Details

**Process:**
1. Check activity tracker for subscription details
2. Verify investor name (spelling must match agreement)
3. Confirm fund name and amount
4. Verify all documentation received (subscription document, AML if needed)
5. Check gas fees available in Fireblocks (need sufficient gas for transfers)

**Investor Name Verification:**
- Check activity tracker spelling
- Verify against subscription agreement
- Use correct spelling from agreement (not activity tracker if different)
- Example: "Vlachos" (not "Vlacos")

**Gas Fee Check:**
- Verify sufficient gas fees in Fireblocks
- Example: $450 should be sufficient for transfers
- If insufficient, request gas fee addition before proceeding

### Step 2: Notify Team

**Process:**
1. Send message to Telegram channel (XCOF mobiles / mobile metrics)
2. Message format: "Heads up. We are moving [amount] [currency] from [source] into [fund] now."
3. Example: "Heads up. We are moving the 1M USDC from subscription vault into Trend USD now."

**Purpose:**
- Gives team visibility into fund movements
- Allows monitoring of AUM changes
- Provides transparency for operational activities

### Step 3: Capture AUM and Equity Baseline

**Process:**
1. Pull current AUM and equity numbers from portal
2. Note MTD (month-to-date) performance percentage
3. Record timestamp of baseline capture
4. Use for verification after sweep completes

**Purpose:**
- Baseline for verifying AUM update after sweep
- Confirms MTD performance calculation updates
- Helps verify portal updates correctly

### Step 4: Telegram Snapshot Protocol (XCOF Mobo Metrics Channel)

**⚠️ CRITICAL:** Take Telegram snapshots **before and after** subscription moves to track AUM changes accurately.

**Pre-Sweep Snapshot (Before Subscription Move):**
1. Navigate to Telegram: XCOF Mobo Metrics channel
2. Send command: `/aum` (shows Assets Under Management)
3. **Timing:** Take snapshot right before subscription move at 4:00 PM ET (20:00:00 UTC)
4. Screenshot the output for documentation
5. **Purpose:** Establishes baseline AUM before subscription funds are moved

**Post-Sweep Snapshot (After Subscription Move):**
1. After completing Fireblocks transfers, return to Telegram channel
2. Send command: `/equity` (shows equity after subscription)
3. Send command: `/aum` (shows updated AUM)
4. Screenshot both outputs for documentation
5. **Purpose:** Confirms AUM increase matches subscription amount

**⚠️ BOT SYSTEM TIMING ISSUE:**

**Problem:**
- Bot system uses **midnight UTC (8:00 PM EDT)** as end-of-day cutoff
- EOM subscriptions are processed **before midnight UTC** (e.g., at 4:00 PM ET / 20:00 UTC)
- Bot incorrectly reflects EOM subscriptions as **profits** in Telegram output
- Creates temporary mismatch between bot output and actual MTD performance

**Impact:**
- Telegram bot MTD performance temporarily inflated by subscription amounts
- Portal data entry required to correct this mismatch
- Must communicate to #tech_portal-users-accounting to avoid sync issues

**Resolution:**
1. **Immediate:** Communicate bot timing issue to #tech_portal-users-accounting Slack channel
2. **Portal Entry:** Add subscription entry with correct timestamp (see "Portal Entry Timestamp Rules" below)
3. **Goal:** Get portal and Telegram bot MTD calculations back in sync

**Communication Template (Slack #tech_portal-users-accounting):**
```
Heads up: EOM subscription processed before midnight UTC cutoff.
Telegram bot is temporarily showing subscription as profit.
Portal entry will correct MTD calculation. Expected MTD: [X%], Bot showing: [Y%]
```

---

## Sweep Execution Workflow

### Step 1: Transfer from Subscription Vault to Main Fund Vault

**Process:**
1. Navigate to Fireblocks
2. Select source: Fund subscription vault (e.g., "Trend USD Subscription Vault")
3. Select destination: Main fund vault (e.g., "Trend USD Main Vault")
4. Enter amount (exact amount, e.g., 1,000,000 USDC)
5. Add transaction description:
   - Format: "XCOF [Fund Name] subscription of [Investor Name]"
   - Example: "XCOF Trend USD subscription of Georgios Vlachos"
6. Initiate transfer
7. Wait for approval (may require multiple approvers)

**Approval Requirements:**
- XCOF Fireblocks transactions may require multiple approvals
- Check XCOF Fireblocks approval channel
- May need Nico's approval
- Some transfers only need one approval (e.g., Binance transfers)

**Transaction Description Guidelines:**

**Single Investor:**
- Format: "XCOF [Fund] [Subscription/Redemption] [Investor Name]"
- Example: "XCOF Trend USD Subscription Georgios Vlachos"
- Example: "XCOF Trend BTC Redemption Michael Kolak"

**Multiple Investor Sweep:**
- Format: "XCOF [Fund] [Subscription/Redemption] Sweep [Investor 1] [Amount 1] & [Investor 2] [Amount 2]"
- Example: "XCOF Trend USD Subscription Sweep John Doe $500K & Jane Smith $300K"
- **Purpose:** When combining multiple investors in one transfer, list all names and amounts

**Fund Switch/Swap:**
- Format: "Transfer from [Source Fund] to [Destination Fund] ([Investor] [Amount])"
- Example: "Transfer from XCOF Trend USD to XCOF Trend BTC (Michael Kolak $25K)"
- **For multiple investors:** "Transfer from [Source] to [Destination] (Investor1 $X & Investor2 $Y)"

**Why Detailed Notes Matter:**
- NAV uses transaction hashes and notes for reconciliation
- AML procedures require investor names on transactions
- Activity Tracker requires transaction hash in Column J
- Fireblocks notes provide audit trail for accounting team

**Activity Tracker Requirements:**
- Add transaction hash to Column J of Activity Tracker
- Required for NAV records and AML procedures
- Links Fireblocks transfer to investor subscription/redemption request

### Step 2: Capture Transaction Hashes

**Process:**
1. After transfer completes, capture transaction hash
2. For multi-step transfers, capture all transaction hashes:
   - External to subscription vault (original transaction)
   - Subscription vault to main vault (sweep transaction)
3. Copy transaction hashes for NAV communication

**Transaction Hash Types:**
- **Original Transaction:** External wallet to subscription vault (most important for NAV)
- **Sweep Transaction:** Subscription vault to main vault
- **Purpose:** NAV needs transaction hashes for AML and reconciliation

**Example:**
- Original: 100 USDC (test) + 999,900 USDC (main) = Two transaction hashes
- Sweep: 1,000,000 USDC from subscription vault to main vault = One transaction hash

### Step 3: Communicate to NAV

**Process:**
1. Send message to NAV (Slack or email)
2. Include:
   - Investor name
   - Fund name
   - Amount and currency
   - Completion timestamp (e.g., 8:06 PM UTC / 20:06 UTC)
   - Transaction hashes (original transactions most important)
   - Screenshot of completed transfer (optional but helpful)

**Communication Format:**
- Subject/Message: "XCOF [Fund] subscription of [Investor] completed"
- Include transaction hashes with links to block explorer (e.g., Etherscan)
- Copy Danielle Ruiz (for AML processing)

**When to Communicate:**
- **Off-cycle subscriptions:** Always communicate to NAV
- **Standard month-end subscriptions:** Usually handled by Danielle Ruiz (AML team)
- **Rule:** If off-cycle, we communicate. If standard month-end, AML team handles.

### Step 4: Update Portal with Subscription Entry

**Purpose:**
- Book subscription/redemption entries to offset fund movements
- Prevents portal from categorizing transfers as Profit & Loss (P&L)
- Must be booked once Fireblocks transfers are completed

**Key Principle:** Portal entries offset fund movements so they're not counted as P&L. Without entries, portal thinks transfers are profit (inflow) or loss (outflow).

---

## Portal Data Entry Process

### Step 1: Download Activity Tracker

**Process:**
1. Download activity tracker (don't edit original)
2. Filter for subscriptions and redemptions
3. **Filter Logic:**
   - Redemptions: Current month (e.g., June redemptions for June month-end)
   - Subscriptions: Next month (e.g., July subscriptions for June month-end)
   - **Note:** BD team may tag as next month, but accounting term is current month

**Activity Tracker Location:**
- Portal → Fund → Investor Activity Tracker
- Shows all inflows (subscriptions) and outflows (redemptions)
- Organized by fund and date

### Step 2: Navigate to Portal Entry Section

**Location:**
- Portal → Middle Office → [Fund Name] Input
- Example: Middle Office → Diamond Hands Input
- Sections: AUM and Redemption/Subscriptions

**Access Requirements:**
- Need read/write access (not just read-only)
- Request access from Greg if needed
- Access may be limited by entity (XCOF vs XBTOI)

### Step 3: Create Legal Entity (If New Investor)

**When Needed:**
- New investor not in portal system
- Must create legal entity before adding subscription/redemption entry

**Process:**
1. Navigate to: Middle Office → Legal Entities
2. Click "Create New"
3. **Required Fields:**
   - Legal Name: Full legal name from subscription document
   - Short Name: Abbreviated name (for display)
   - Country: Investor's country (e.g., Switzerland, Bermuda)
   - **Optional:** Email address (can add later)

**Finding Legal Entity Information:**
- Source: Subscription document from Docusign
- **Challenge:** Documents not organized in shared folder
- **Current Process:** Dig through Docusign shared folders
  - Go to BD team member's Docusign inbox
  - Check by date or investor name
  - Find subscription document with legal entity details
- **Improvement Opportunity:** Request BD team to maintain shared Google Drive folder with subscription documents

**Key Fields:**
- Legal Name: Must match subscription document exactly
- Short Name: Used for display in portal
- Country: Required for entity creation

### Step 4: Get Currency Conversion Rate (For Crypto)

**When Needed:**
- Crypto subscriptions (BTC, ETH, SOL)
- USDC/USD subscriptions don't need conversion (1:1)

**Process:**
1. Navigate to portal currency conversion section
2. Select date: Subscription date
3. Select currency: BTC, ETH, or SOL
4. Get conversion rate (e.g., BTC to USD rate)
5. **Take screenshot** for reference (rates change frequently)

**Rate Source:**
- Portal provides conversion rates
- Use rate for subscription date
- **Important:** Get rate BEFORE entering subscription amount

### Step 5: Enter Subscription in Portal

**Process:**
1. Navigate to: Middle Office → [Fund] Input → Redemption/Subscriptions
2. Click "New Entry"
3. **Fields to Populate:**
   - **As of Date:** Last day of month (e.g., June 30)
   - **As of Time:** 17:00 UTC (5:00 PM UTC) - **CRITICAL: Must change from default 12:00 AM**
   - **Flow Type:** Subscription
   - **Investor Entity:** Select from list (or create if new)
   - **Fund:** Fund name (e.g., Diamond Hands, Trend BTC, Trend USD)
   - **Currency:** Currency type (BTC, ETH, SOL, USDC, USD)
   - **USD Rate:** Conversion rate (for crypto) or 1.0 (for USDC/USD)
   - **Amount:** Subscription amount in local currency
   - **Amount in USD:** Auto-calculated (if rate entered first)

**Entry Order (CRITICAL for Crypto):**
1. **First:** Change currency to crypto type (BTC, ETH, SOL)
2. **Second:** Enter USD conversion rate
3. **Third:** Enter amount in crypto
4. **Result:** System auto-calculates USD amount

**If Order Wrong:**
- System won't calculate USD correctly
- Must start over with correct order
- **Best Practice:** Get rate first, then enter subscription

**Timestamp Adjustment:**
- **Default:** Portal defaults to 12:00 AM (midnight)
- **Required:** Change to 17:00 UTC (5:00 PM UTC) - NAV uses 5:00 PM UTC
- **Note:** Greg aware of this issue, may fix in future
- **Current Workaround:** Manually adjust timestamp for each entry

**Portal Sensitivity:**
- **Commas:** Portal reads commas as decimals (e.g., "150,000" reads as "150.000")
- **Solution:** Remove commas from amounts (enter "150000" not "150,000")
- **Comments:** Portal is sensitive to comment formatting

### Step 6: Enter Redemption in Portal

**Process:**
1. Navigate to: Middle Office → [Fund] Input → Redemption/Subscriptions
2. Click "New Entry"
3. **Fields to Populate:**
   - **As of Date:** Last day of month (e.g., June 30)
   - **As of Time:** 17:00 UTC (5:00 PM UTC) - **CRITICAL: Must change from default**
   - **Flow Type:** Redemption
   - **Investor Entity:** Select from list (existing investor)
   - **Fund:** Fund name
   - **Currency:** Currency type
   - **Amount:** **Total amount transferred out** (includes hold amounts)

**Redemption Amount:**
- **Total Amount:** Enter total amount transferred out from main vault
- **For Full Redemptions:** 
  - Calculate 100% of estimated redemption amount (no shave)
  - Hold back 5% in reserve vault
  - Enter total amount transferred out (includes both amount sent to customer + hold amount)
- **For Partial Redemptions:** Enter calculated redemption amount based on percentage (no shave, typically no hold)
- **Rationale:** Total amount left main vault, must be recorded
- **Note:** True-up will occur after NAV finalization if needed

**Example (Full Redemption):**
- Estimated redemption: 100,000 USDC (100% of estimated balance, no shave)
- Hold: 5,000 USDC (5% hold in reserve vault)
- Sent to client: 95,000 USDC
- **Portal Entry:** 100,000 USDC (total transferred out from main vault)
- **After NAV Finalization:** True-up to actual NAV amount if different
- **After Audit:** Return 5,000 USDC hold (or adjust if needed)

**Example (Partial Redemption):**
- Estimated redemption: 50,000 USDC (50% of estimated balance, no shave)
- Hold: None (typically no hold for partial redemptions)
- Sent to client: 50,000 USDC
- **Portal Entry:** 50,000 USDC (total transferred out)
- **After NAV Finalization:** True-up to actual NAV amount if different

### Step 7: Update After NAV Finalization

**Timing:**
- **Initial Entry:** Made on first day of month (after 5:00 PM UTC cutoff)
- **Final Update:** After NAV provides final numbers (typically 6th business day)

**Process:**
1. Receive final NAV numbers (first week of month, typically 6th business day)
2. Review NAV package and approve
3. Update subscription/redemption amounts if different from estimate
4. Update AUM in portal (net of redemptions)
5. Adjust "as of" timestamp if needed (NAV uses 5:00 PM UTC)

**AUM Update:**
- **Location:** Middle Office → [Fund] Input → AUM section
- **Amount:** Net AUM after subscriptions and redemptions
- **Timing:** After NAV finalization (6th business day)
- **Purpose:** Portal AUM must match NAV AUM

**Amount Adjustments:**
- **Method:** Edit existing entry (don't create new entry)
- **Reason:** If redemption amount differs from estimate, update same entry
- **Critical:** AUM must be net of actual redemptions (not estimates)

**Key Principle:** Initial entries are estimates. Final entries use NAV's actual numbers. Portal AUM must match NAV AUM after finalization.

---

## Portal Entry Rules

### Single Entry Rule

**Principle:** Only book ONE entry per transfer (not two entries).

**Rationale:**
- Subscription/redemption vaults are NOT captured by portal
- Main vaults ARE captured by portal
- Transfer from main → redemption vault: Portal sees outflow (needs redemption entry)
- Transfer from subscription vault → main: Portal sees inflow (needs subscription entry)
- **Result:** One entry offsets one transfer direction

**Example:**
- Subscription: 300 ETH from subscription vault to main vault
- **Entry:** One subscription entry (not two)
- **Reason:** Portal only sees the inflow to main vault

### Timestamp Standards

**Standard Timestamp:**
- **Date:** Last day of month (e.g., June 30)
- **Time:** 17:00 UTC (5:00 PM UTC)
- **Rationale:** NAV uses 5:00 PM UTC cutoff

**Default vs Required:**
- **Portal Default:** 12:00 AM (midnight) - **WRONG**
- **Required:** 17:00 UTC (5:00 PM UTC) - **CORRECT**
- **Action:** Must manually change for each entry

**Future Fix:**
- Greg aware of timestamp issue
- May fix in portal code (change default to 5:00 PM UTC)
- Until fixed, manually adjust each entry

### Currency Handling

**USDC/USD:**
- Rate: 1.0 (one-to-one)
- Amount in USD = Amount in USDC
- No conversion needed

**Crypto (BTC, ETH, SOL):**
- **CRITICAL:** Must enter rate BEFORE amount
- Get conversion rate from portal (for subscription date)
- Enter rate, then amount
- System auto-calculates USD amount

**Entry Order for Crypto:**
1. Select currency (BTC, ETH, SOL)
2. Enter USD conversion rate
3. Enter amount in crypto
4. System calculates USD amount

### Access Requirements

**Read/Write Access Needed:**
- Cannot edit entries with read-only access
- Request access from Greg
- Specify: Read/write access for XCOF Middle Office section

**Access Levels:**
- **Read-only:** Can view but not edit
- **Read/write:** Can create and edit entries
- **Entity-specific:** Access may be limited to XCOF or XBTOI

---

## Key Principles

**Purpose of Entries:**
- Offset fund movements so they're not counted as P&L
- Without entries, portal thinks transfers are profit/loss
- Entries identify transfers as capital activity (not performance)

**Entry Timing:**
- **Initial:** First day of month (after 5:00 PM UTC cutoff)
- **Final:** After NAV finalization (6th business day)
- **Update:** Adjust amounts and AUM after NAV provides final numbers

**Single Entry Rule:**
- One entry per transfer direction
- Don't book two entries for same transfer
- Portal only sees one side of transfer (main vault side)

**Timestamp Standard:**
- Always use 17:00 UTC (5:00 PM UTC)
- Never use default 12:00 AM
- Manually adjust until Greg fixes default

---

## Portal Entry Timestamp Rules (Critical for MTD Calculations)

### Subscription Timestamp Rules

**EOM Subscription Entry:**
- **Timestamp:** 1st day of next month at **8:01 PM UTC** (20:01 UTC)
- **Why:** EOM subscriptions processed before midnight UTC need to be reflected as next month's activity
- **Impact:** Ensures bot calculations and portal MTD stay in sync

**Standard Subscription Entry:**
- **Timestamp:** 1st day of month at **5:30 PM** (17:30 UTC)
- **Purpose:** After 5:00 PM UTC cutoff, aligns with NAV calendar

**Trade Date Logic:**
- Subscriptions for trade date entries: Reflected as EOM at 8:01 PM UTC
- **Rationale:** Subscription effective date is 1st of next month, not last day of current month

### Redemption Timestamp Rules

**Redemption Entry:**
- **Timestamp:** Last day of month at **5:30 PM** (17:30 UTC)
- **Purpose:** Redemptions effective on last day of month (not 1st of next month)

**Key Difference:**
- **Subscriptions:** 1st day of next month (forward-dated)
- **Redemptions:** Last day of current month (current-dated)

### Portal Entry Order (Critical for Autocalculation)

**⚠️ MUST follow this order for portal autocalculation to work:**

**For USD-based funds:**
1. **Currency:** USD (select first)
2. **USD Rate:** 1.0 (default)
3. **Amount:** [subscription/redemption amount]
4. **Amount in USD:** Autocalculates

**For non-USD funds (BTC, ETH, SOL):**
1. **Currency:** [BTC/ETH/SOL] (select first)
2. **USD Rate:** [conversion rate from Hourly Balance Sheet]
3. **Amount USD:** [USD equivalent] (enter before Amount)
4. **Amount:** [crypto amount] (autocalculates)

**Where to Get Conversion Rate:**
- Navigate to: Hourly Balance Sheet (last day of month)
- Find conversion rate for asset (e.g., BTC/USD, ETH/USD)
- Use rate at time of transaction (e.g., 4:00 PM ET / 20:00 UTC)

**⚠️ CRITICAL:** If you enter fields in wrong order, autocalculation breaks and you'll have to recalculate manually.

---

## AUM Update Process (After NAV Package Review)

### Overview

**Purpose:** Update portal AUM figures manually after receiving NAV package with finalized numbers

**Why Manual Updates Required:**
- Portal MTD (month-to-date) performance relies on accurate AUM figures
- AUM is only updated when NAV package provides prior month's final AUM
- Must update manually to fix MTD calculations

**Timing:** After NAV package review (typically 6th business day of month)

### Update Workflow

**Step 1: Obtain Finalized AUM from NAV Package**

**Source:** NAV Package → XLS File: `Investor capital roll history_[Fund]`

**Data to Extract:**
- Beginning AUM (prior month)
- Performance fees (if applicable)
- Management fees
- Subscriptions/redemptions
- Ending AUM (current month)

**Step 2: Navigate to Portal AUM Section**

**Location:** Portal → Middle Office → [Fund Name] Input → AUM section

**Example Funds Requiring Updates:**
1. Original Input
2. Trend Input USD, BTC, SOL, ETH
3. Diamond Hands Input
4. [Any future funds]

**Step 3: Enter AUM Details**

**Required Fields:**
- **As of Date:** Last day of prior month
- **Beginning AUM:** From NAV capital roll file
- **Performance Fees:** (optional - if available at this point in cycle)
- **Management Fees:** (optional - if available at this point in cycle)
- **Net Subscriptions/Redemptions:** Net change for month
- **Ending AUM:** From NAV capital roll file

**Optional Fields:**
- Performance fees: Enter if calculated and available
- Management fees: Enter if calculated and available
- **Note:** Fees should be available at this point in cycle (after NAV finalization)

**Step 4: Verify MTD Performance Correction**

**Process:**
1. After AUM update, check portal MTD performance
2. Verify MTD calculation now reflects correct AUM base
3. Compare to Telegram bot `/aum` output (should match after correction)
4. If mismatch persists, contact #tech_portal-users-accounting

**Why This Matters:**
- MTD performance calculation = (Current Value - Beginning AUM) / Beginning AUM
- If Beginning AUM wrong, MTD performance wrong
- AUM updates fix MTD performance calculations

---

## Liability Booking (Redemption Processing)

### Overview

**Purpose:** Book redemption liabilities at month-end, then reduce liabilities after true-up on 10th day

**Key Principle:** Redemption creates liability (amount owed to investor). Liability is booked at month-end when redemption calculated, then reduced to zero after payment and true-up completed.

### Month-End Liability Booking

**Timing:** Last day of month (when redemption amount calculated)

**Process:**
1. Calculate redemption amount (estimated, before NAV finalization)
2. **For full redemptions:** Calculate 5% hold amount (buffer for audit adjustments)
3. **Portal Entry:** Book redemption with timestamp = last day of month at 5:30 PM
4. **Chart of Accounts:** Creates liability for redemption amount

**Example:**
- Redemption amount: $1,757,000
- Amount sent to customer (95%): $1,669,150
- Hold amount (5%): $87,850
- **Liability booked:** $1,757,000 (full estimated amount)

### 10th Day True-Up and Liability Reduction

**Timing:** 10th day of month (after NAV finalization and payment)

**Process:**
1. **NAV Finalization:** Receive final redemption amount from NAV package
2. **Calculate Adjustment:** Compare final NAV amount to estimated amount
3. **True-Up Payment:** Adjust payment to customer (if needed)
4. **Activity Tracker:** Update with true-up amount (AJ sweep true-up)
5. **Portal Entry:** Reduce liability to **zero** in Chart of Accounts

**Chart of Accounts Update:**
- Navigate to: Portal → Balances → Chart of Accounts
- Find: Liabilities for Fees / Redemptions
- Action: Zero out liabilities after true-up completed
- **Responsible Party:** Darlaine (Accounting)

**Key Principle:** Liability remains on books from month-end until 10th day when payment finalized and true-up completed.

### Same Fund Transfer Exception

**If redemption/subscription is same fund (transfer between investors):**

**Month-End:**
- Add liability for redemption amount

**10th Day (After Actuals Adjusted):**
- Reduce liability back to zero
- No external payment (funds stay within same fund)

---

### Step 5: Verify Portal Updates

**Process:**
1. Wait 3-5 minutes after portal entry
2. Check AUM and equity numbers
3. Verify MTD performance percentage updated
4. Compare to baseline captured before sweep

**Verification:**
- MTD performance should update after subscription entry
- May take a few minutes to reflect in portal
- If not updating, may need Greg to check portal

**Example:**
- Before: MTD performance 5.69%
- After: MTD performance should change (reflects larger AUM base)
- If not updating: Wait longer or contact Greg

---

## True-Up Process (Fund Switches)

### Overview

**Definition:**
- True-up for fund switches (redemption from one fund, subscription to another)
- Adjusts for differences between estimated and actual amounts
- Example: Michael Kolak switch from Trend USD to Trend BTC

### Process

**Step 1: Identify True-Up Amount**
1. Compare NAV final number to amount originally sent
2. Calculate difference (true-up amount)
3. Example: NAV shows 26,825.26, originally sent 25,167 → True-up needed

**Step 2: Send True-Up to Exchange**
1. Transfer true-up amount from fund vault to Binance Main
2. Add transaction description: "XCOF [Fund] swap to BTC - [Investor Name] true-up"
3. Example: "XCOF Trend USD swap to BTC - Michael Kolak true-up"

**Step 3: Initiate Swap**
1. Once funds in Binance Main, request swap from George or Nico
2. Swap USDC to BTC (or appropriate currency)
3. Transfer from Binance Main to fund sub-account
4. Complete the switch transaction

**Timing:**
- True-ups can be done on 10th day of month (after NAV finalizes)
- Or first day of month if amount already known (partial switches)

---

## Redemption Test Transfers

### Process for Test Redemptions

**Step 1: Move to Redemption Vault**
1. Transfer test amount from main fund vault to redemption vault
2. Example: 0.01 BTC from Trend BTC Main to Trend BTC Redemption vault
3. Wait for transfer to complete

**Step 2: Whitelist Address**
1. Get client's specified address from "ongoing tab" (column L in activity tracker)
2. Check if address already whitelisted in Fireblocks
3. If not whitelisted:
   - Add address to Fireblocks whitelist
   - Name: "Stablehouse [Investor Name]"
   - Include Bitcoin address
   - Request approval

**Step 3: Address Verification**
1. Request screenshot from BD team (Chloe) showing address in Stablehouse
2. Screenshot must show address in client's Stablehouse account
3. Needed for whitelist approval (reviewers need proof)
4. Do NOT send full amount until address verified

**Step 4: Test Transfer**
1. Send test amount from redemption vault to client address
2. Amount: $50 USDC or appropriate test amount
3. Wait for test transfer to complete
4. Verify client received test transfer
5. Confirm address is correct

**Step 5: Full Redemption**
1. Wait for:
   - Test transfer confirmation
   - Address verification screenshot
   - Whitelist approval
2. Send full redemption amount
3. Verify transfer completed

---

## Timeline Considerations

### Standard Month-End Subscriptions

**Timing:**
- First day of month (standard process)
- After NAV package finalized
- After all documentation received

**Process:**
- Sweep happens on first day
- Portal entry happens immediately
- AUM update happens after NAV provides final numbers
- AML team (Danielle Ruiz) handles NAV communication

### Off-Cycle Subscriptions

**⚠️ NOTE: Off-cycle subscriptions are EXCEPTIONS to standard process. We DO NOT conduct mid-month subscription processing by default. Standard process is first day of month only.**

**Timing:**
- Mid-month (special request - exception only)
- Can happen any time during month (rare exception)
- Requires immediate processing (only when exception approved)

**Process:**
- Sweep happens when requested
- We communicate directly to NAV (not AML team)
- Portal entry happens immediately
- AUM update may wait for NAV finalization

### Fund Switches and True-Ups

**Timing:**
- **First day of month:** If amount already known (partial switches)
- **10th day of month:** After NAV finalizes (true-ups)

**Process:**
- True-up amount calculated after NAV finalizes
- Sent to exchange for swap
- George or Nico initiates swap
- Completes fund switch transaction

---

## Key Contacts

**Approvals:**
- **Nico:** Director approval for Fireblocks transactions
- **Channel:** XCOF Fireblocks TX approval or XCOF Investor Activities

**NAV Communication:**
- **Channel:** Slack or email
- **Copy:** Danielle Ruiz (for AML processing)

**Trading Team:**
- **George:** Handles currency swaps for fund switches
- **Nico:** May also initiate swaps

**BD Team:**
- **Chloe:** Provides address verification screenshots from Stablehouse

**Portal Issues:**
- **Greg:** Portal technical issues, AUM updates
- **Aloo:** Portal enhancements and configuration

---

**Sources:**
- Darlaine and Dan XCOF Activities Wrap-Up - July 28, 2025
- Fund Sweeps - July 31, 2025
- Redemption - Georgios Vlachos Mid Month - November 10, 2025
- Subscription Sweep - August 12, 2025

---

# ⬥ Key Contacts and Resources

**Documentation:**
- **AML Preparation:** Danielle Ruiz
- **Signature Approval:** Nico (director)

**Systems:**
- **Capital Roll History:** NAV (link in improvements file, number 8)
- **Activity Tracker:** Portal (incomplete, started Jan/Dec)
- **Status Updates:** Business Development team

**Improvements Needed:**
- Add Nico signature line to redemption documents
- Complete portal activity tracker historical data
- Establish portal's own monitoring (independent of NAV)

---

**Sources:**
- Darlaine and Dan XCOF Activities Wrap-Up - July 28, 2025
- Fund Sweeps - July 31, 2025
- Redemption - Georgios Vlachos Mid Month - November 10, 2025


