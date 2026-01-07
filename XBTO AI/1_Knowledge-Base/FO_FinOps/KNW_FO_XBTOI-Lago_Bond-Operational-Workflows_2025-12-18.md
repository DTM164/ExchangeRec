---
Type: KNW
Department: FO_FinOps
Entity: XBTOI-Lago
Topic: Bond Operational Workflows
Description: Day-to-day operational workflows for coupon payments, bond maturity, new bond launch, rollover, and secondary market settlement
Last-Updated: 2025-12-18
Status: Active
---

**XBTOI Lago Bond Operational Workflows**

**Note:** For system access, prerequisites, configuration, and setup information, see `KNW_FO_XBTOI-Lago_Bond-Configuration-and-Setup_2025-12-18.md`

---

# ⬥ Exception Processing (Late Issuer Funding)

## **When Exception Occurs**

**Scenario:** Issuer (Robert LaSalle or Carole G) does NOT fund coupon payments on time (2 days prior)

**Impact:** Cannot process coupon payments without USDC in Obligate smart contract

**Solution:** **Lago Accounting** sources funds temporarily, **Lago Ops** executes workflow

---

## **Exception Workflow (Lago Sourcing)**

**Note:** This is **Lago-specific** exception handling (not XBTOI standard workflow)

**Step 1: Lago FB Pro Trading → USDC Polygon**
- Convert USDT (or other assets) → USDC Polygon
- Usually executed on Binance

**Step 2: Binance Main USDT → Binance CMI 10 USDT**
- Transfer to Binance CMI 10 account

**Step 3: Binance CMI 10 USDC Poly → Binance Main USDC**
- Convert USDC Polygon in CMI account

**Step 4: Binance Main USDC → Lago Fireblocks Main**
- Withdraw to Lago Fireblocks

**Step 5: Lago Fireblocks Main → Obligate External Wallet**
- Send to Obligate smart contract wallet (provided by Robert LaSalle or Carole G)
- **CRITICAL:** If new address, perform TEST TRANSACTION first
- Check transaction history to verify address

**Step 6: Book Loan in Portal**
- **Lago Ops:** Record loan to Agro Ref or Bermudair in portal
- Include Fireblocks transaction hash (txn ID)
- This documents that Lago fronted the funds (issuer owes repayment)

**Key Principle:**
- This is a **temporary loan** from Lago to issuer
- Issuer must repay Lago
- Lago Accounting tracks loan via portal entry

---

## **Troubleshooting: Tokens Not Received**

### **If Payment Tokens Not in Fireblocks Workspace**

**Problem:** Payment tokens not visible in XBTO-ClientPlatform-BMU-Warm workspace

**Action:**
1. Verify maturity/coupon date (Obligate sends tokens upon expiry)
2. Contact Obligate to confirm payment tokens were issued and sent
3. Wait for Obligate confirmation before proceeding with workflow

**Expected Timeline:**
- Obligate should send tokens upon bond expiry
- Sometimes delayed by 1 day based on Obligate's internal processes

---

# ⬥ Coupon Payment Detailed Operational Workflow

## **Overview**

**Purpose:** Step-by-step operational execution for processing bond coupon payments

**Key Tools:**
- **Fireblocks:** Wallet management, USDC transfers, transaction signing
- **Stablehouse:** Batch deposit tool for customer distribution
- **Talos:** Customer balance verification, account activity tracking
- **Polygon Scan:** Smart contract interaction for payment token exchange
- **Circle:** USDC conversion (Ethereum ↔ Polygon)

**Key Personnel:**
- **Paul/Augusto:** Execution lead
- **Alan:** Technical oversight, verification protocols
- **George:** Transaction approval authority

---

## **Step 1: USDC Transfer to Workspace**

### **Initial Setup**

**Process:**
1. Transfer USDC from hot workspace to warm workspace (trading deposit)
2. Use **Ethereum network** (not Polygon) for this transfer
3. **MANDATORY:** Execute $100 test transaction first to verify address

**Example Amounts:**
- Test transaction: $100 USDC
- Main transfer: $37,245 USDC (after test)
- Total dispersal amount: $37,345 USDC

**Verification Protocol:**
1. **Confirm test transaction received** (check transaction hash)
2. **Double-check balances** in Circle (deposits received)
3. **Calculate remaining amount** after test (total minus $100)
4. **Always verify transaction hashes** (omnibus wallet requires extra caution)

**Technical Note:**
- Address format: 5-digit identifier (e.g., `33545`)
- Network: Ethereum USDC (not Polygon USDC at this stage)
- Source: Hot workspace → Circle → Warm workspace trading deposit

---

## **Step 2: Assign Counterparties in Stablehouse**

### **Unidentified Transactions**

**Problem:**
- Circle deposits arrive as "unidentified transactions" (no counterparty assigned)
- Cannot disperse funds to customers until counterparty is assigned

**Solution:**
1. Go to **Crypto** → **Unidentify Transactions** in Stablehouse
2. See transactions from Circle (e.g., $37,245 and $100)
3. Click **Assign Counterparties**
4. Select **Fireblocks** as temporary counterparty
5. Confirm assignment

**Key Principle:**
- This is **temporary assignment** (Fireblocks balance goes back to zero after customer distribution)
- Allows batch deposit tool to recognize funds as available for dispersal
- Fireblocks acts as internal counterparty placeholder

---

## **Step 3: Batch Deposit Tool (Customer Distribution)**

### **Tool Setup**

**Navigation:**
- Stablehouse → Batch Deposit Tool

**Required Fields:**
1. **Counterparty:** Fireblocks (where the money is)
2. **Token:** Bond token being paid (e.g., August 25 bond token)
3. **Reference Token:** Payment token identifier (e.g., P2)
4. **Amount:** Total USDC to disperse (e.g., $37,350)
5. **Reference Date:** Ex-coupon date (date when bondholders qualified for payment)
6. **Customer Description:** What customers see on statement

### **Example: August Bond Payment**

**Bond Details:**
- **Token:** August 25 bond token
- **Ex-Coupon Date:** February 17
- **Total Payment:** $75,000 (100% of bond tokens)
- **Stablehouse Holders:** $37,500
- **Lago Holdings:** $37,500 (separate process)

**Process:**
1. Select token: August 25
2. Enter amount: $37,350 (without commas)
3. Enter reference date: February 17 (ex-coupon date)
4. Enter customer description: "Interest payment, Bermuda Air token [ticker]"
5. Select book: **Trading** (where assets are held)

**Customer Description Format:**
- Template: `Interest payment, [Bond Name] token [Ticker]`
- Example: `Interest payment, Bermuda Air token P-Air 15`
- **Public vs Internal Names:** Use public display name (e.g., `P-Air 15`), not internal code

**Key Principle:**
- **Reference date = Ex-coupon date** (date when bondholders qualified, NOT payment date)
- **Ex-coupon date:** Whoever held bonds on this date qualifies for payment
- **Payment numbering:** P0 = first quarter, P1 = second quarter, P2 = third quarter, P3 = fourth quarter

---

## **Step 4: Verification Against Talos**

### **Customer Balance Verification**

**Purpose:** Confirm customer holdings match expected payment distribution

**Process:**
1. Go to **Talos** → **Dealer** → **Balances**
2. Filter for specific bond token (e.g., Bermuda Air August 25)
3. Verify customer holdings match batch deposit tool output

**Example Verification:**
- **2Prime:** 984 tokens → $37,350 payment
- **Melissa:** 11 tokens → $XXX payment
- **Augusto (test account):** 1 token → $XXX payment

**Key Principle:**
- Holdings in Talos must match holdings in batch deposit preview
- This confirms interest is paid correctly to all customers
- Largest holder receives proportionally largest payment

**Red Flag:**
- If holdings don't match, STOP and investigate before confirming payment

---

## **Step 5: Payment Execution & Customer Confirmation**

### **Final Confirmation**

**Process:**
1. Review batch deposit summary (all customers listed with amounts)
2. Verify all numbers are correct
3. **Confirm** payment execution
4. Check that all customers receive USDC in their accounts

**Post-Execution:**
- All customers receive USDC proportionally to their bond holdings
- Fireblocks balance returns to zero (temporary counterparty cleared)
- Transaction is recorded in Stablehouse

---

## **Step 6: Historical Payment Check (May Bond Example)**

### **Checking for Duplicate Payments**

**Scenario:** May bond payment token (105 USDC) received

**Question:** Was this payment already made?

**Investigation Process:**
1. **Identify payment token:** P1 token (second quarter payment)
2. **Determine reference date:** Look up P1 in spreadsheet → November 22
3. **Check customer accounts:** Go to Talos → Accounts → Activity
4. **Search for payment:** Look for payment on or after reference date

**Result (Example):**
- **Found:** $105 payment on November 25 by Arnold (firm funds)
- **Conclusion:** Payment already made, do NOT pay again
- **Action:** Return $105 USDC to firm (not to customers)

**Key Tools:**
- **Talos Account Activity:** Shows all transactions for specific customer
- **Spreadsheet Reference:** Maps payment token (P0, P1, P2) to reference dates

**Payment Token Numbering:**
- **P0:** First quarter (Q1)
- **P1:** Second quarter (Q2)
- **P2:** Third quarter (Q3)
- **P3:** Fourth quarter (Q4)

**Spreadsheet Reference:**
- Use spreadsheet to map P1 → Column R/S → Reference date (e.g., November 22)
- Freeze first column to keep token name visible while scrolling

---

## **Step 7: Exchanging Lago Payment Tokens for USDC**

### **Overview**

**Purpose:** Convert Lago's payment tokens to USDC on Polygon

**Example:**
- **Payment tokens received:** 1,004 P2 tokens (1,003 from Lago + 1 test from Alan)
- **Action:** Exchange P2 tokens → USDC on Polygon
- **Location:** XBTOS Obligate vault

### **Finding the Smart Contract**

**Process:**
1. Go to **Fireblocks** → **XBTOS Workspace** → **Obligate Vault**
2. Identify payment tokens (e.g., P2 tokens: 1,004 total)
3. **Remove "P2" from search** to find the bond token (not payment token)
4. Find the **bond token contract** (the one WITHOUT "P" in the name)
5. Copy the contract address

**Key Distinction:**
- **Payment token contract:** Used to hold payment tokens (has "P2" in name)
- **Bond token contract:** Used to CLAIM USDC (NO "P" in name)
- **You need:** Bond token contract (to execute "Claim Payment" function)

**Common Mistake:**
- Using payment token contract instead of bond token contract
- Result: Transaction fails or doesn't execute

### **Polygon Scan Execution**

**Process:**
1. Go to **Polygon Scan**
2. Paste bond token contract address
3. Go to **Contract** tab → **Write Contract**
4. Find **"Claim Payment"** function
5. Enter amount of payment tokens to exchange (e.g., 1,004)
6. Execute transaction via Fireblocks

**Troubleshooting:**
- If transaction fails, exit completely and restart process
- Double-check contract address (bond token, not payment token)
- Verify "Claim Payment" function is selected
- Check for typos in amount field

**Technical Note:**
- DeFi transactions don't show up cleanly in Fireblocks UI
- May not see "connected to Polygon Scan" notification (normal)
- Use transaction history to verify past successful transactions

### **Receiving USDC**

**Process:**
1. After transaction confirms, USDC is received in **Obligate vault** (same location where payment tokens were sent)
2. USDC is on **Polygon network**
3. Amount: Proportional to payment tokens exchanged (e.g., $37,650 USDC)

**Timing:**
- Transaction pending signature → Confirm in Fireblocks
- Wait for blockchain confirmation (usually 1-2 minutes)
- USDC appears in Obligate vault once confirmed

---

## **Step 8: Final Transfer to XBTOS Main Vault**

### **Returning USDC to Firm**

**Purpose:** Return Lago's USDC to XBTOS main vault (Polygon USDC)

**Process:**
1. Go to **Fireblocks** → **XBTOS Workspace** → **Obligate Vault**
2. Send USDC (Polygon) to **XBTOS Main Vault**
3. Amount: Full USDC balance from payment token exchange (e.g., $37,650)
4. Network: Polygon (Alan prefers Polygon USDC, no need to convert to Ethereum)

**Verification Protocol (MANDATORY):**
1. **Before signing:** Check transaction history
2. Filter by **External Whitelist** → Search for "XBTOS"
3. Confirm address has been used before (e.g., December 5, 2022 by Arnold)
4. Verify destination address is correct
5. **George approves transaction** (approval authority)

**Why Verification is Critical:**
- Different workspace structure than standard process
- Omnibus-style vault requires extra caution
- Historical transactions provide confidence (same address used before)

**Gas Fees:**
- Don't worry about gas fees (negligible on Polygon)
- Not a concern for this transfer

---

## **Step 9: Process Documentation Updates**

### **Lessons Learned & Improvements**

**Action Items After Each Coupon Payment:**
1. **Update process documentation** immediately after execution
2. **Add contract addresses to spreadsheet** (avoid searching each time)
3. **Document any missing gaps** in workflow
4. **Record small wins** (efficiency improvements)

**Suggested Improvements:**
- Add bond token contract addresses to spreadsheet (never change)
- Add payment token contract addresses to spreadsheet
- Document ex-coupon dates in advance (avoid lookup during execution)
- Create checklist for verification steps

**Key Principle:**
- Update documentation IMMEDIATELY after execution (while fresh)
- Identify what wasn't documented during actual process
- Add missing details to process document (Google Drive)

**Process Document Location:**
- **Google Drive:** Middle Office documents → Tokenized bonds → Folder #4 → Process

---

## **Summary: Complete Coupon Payment Workflow**

**End-to-End Process:**
1. **Transfer USDC** to warm workspace (Ethereum network, test first)
2. **Assign counterparties** in Stablehouse (Fireblocks temporary)
3. **Execute batch deposit** using Stablehouse tool
4. **Verify against Talos** (customer holdings match payment distribution)
5. **Confirm payment** to customers
6. **Check historical payments** (avoid duplicate payments)
7. **Exchange Lago payment tokens** for USDC (Polygon Scan)
8. **Transfer USDC to XBTOS** main vault (Polygon network)
9. **Update documentation** (lessons learned, contract addresses)

**Key Verification Gates:**
- Test transaction before main transfer
- Transaction hash verification (omnibus wallet)
- Talos balance matching
- Historical payment check (avoid duplicates)
- Destination address verification (before signing)

**Next Cycle:**
- Receive new payment tokens on Monday
- Repeat process for next coupon payment

---

# ⬥ New Bond Launch Subscription Process (Prior to Bond Launch)

## **Overview: Capital Collation for Primary Market**

**Purpose:** Lago needs to purchase all or lion's share of bonds to sell on secondary market

**Timeline:** Typically 5-7 days before bond launch

**Key Collaborators:**
- **Alhou (Finance):** Capital sourcing, collation
- **Phil (Finance):** Capital sourcing strategy
- **Diana/Dan (Ops):** Obligate subscription execution
- **Augusto (CTO - Stablehouse):** Contract whitelisting
- **DDS - David Santos (Product):** Website publication, fact sheet review

---

## **Step 1: Move USDC to XBTOI Fireblocks Obligate Vault**

**Amount:** Typically $3M-$5M (full bond issuance amount)

**Transfer:**
- **From:** Lago Fireblocks Main (XBTOS FB)
- **To:** XBTOI Fireblocks Obligate vault

**Why:** XBTOI Obligate vault is whitelisted on Obligate smart contract (only vault that can pay for subscription)

---

## **Step 2: Download and Distribute Fact Sheet**

**When:** Obligate sends new bond fact sheet

**Ops Team Actions:**
1. **Download fact sheet** from Obligate
2. **Save to shared drive:** [Bond Documents Folder](https://drive.google.com/drive/folders/1tkz-V8TFpL_WDJdC9OEWdlOwec7rKrFK?usp=drive_link)
   - Save to corresponding folder: Agrorefiner or Bermudair
3. **Send copy to DDS** (David Santos) in Slack **#platform_bond-communications**

**Information to Include for DDS:**
- Maturity date
- Issuance date
- When to publish on XBTO website

**DDS May Request:**
- Ops to verify bond details (coupon rate, tenor, denomination, etc.)

---

## **Step 3: Subscribe to Bond on Obligate Platform**

**When:** Obligate confirms subscription is open (telegram notification)

**Workflow:**
1. Diana/Dan logs into [Obligate Marketplace](https://app.obligate.com/marketplace)
2. Click **Subscribe** on the bond listing
3. Follow WalletConnect workflow (see Bond Rollover section for detailed steps)

---

## **Step 4: Augusto Whitelists Contract Addresses**

**Required Addresses (Provided by Obligate in Telegram):**
1. **eNOTE contract address**
2. **Issuance contract address**

**Network:** Polygon

**Purpose:** Link new token contract to XBTOI Fireblocks Obligate vault

**Approval Process:**
- Augusto initiates whitelisting
- Someone must approve via Fireblocks mobile app
- Approval requests shared in Slack: [Approvals Channel](https://xbto-workspace.slack.com/archives/C084KD9GLHK)

**Verification:**
- Double-check addresses whitelisted in Fireblocks
- Verify eNOTE and Issuance contracts both present

---

## **Step 5: Connect Wallet and Pay for Subscription**

**When:** After whitelisting complete

**Workflow:**
1. Diana/Dan logs into Obligate
2. Click **Connect Wallet** (upper right)
3. Follow WalletConnect workflow:
   - Select **XBTOI FB Workspace**
   - Select **XBTOI Obligate vault**
   - Approve connection
4. Click **Pay Now** on Obligate platform
5. Scan QR code via Fireblocks mobile app
6. Approve payment (3M or 5M USDC)

**Email Confirmation:**
- Confirmation email sent to **info@xbto.com**

**Telegram Confirmation:**
- Reach out to Obligate in Telegram to confirm payment received

**Note for Rollover:**
- If existing bond is **rolling over**, there is **NO subscription payment** (skip this step)

---

## **Step 6: Book Loan Entry (If Applicable)**

**Rule of Thumb:** When issuing a bond, always check where funds were sourced. If it's a loan, MUST book an entry in portal.

**Why:** Prevents jump on asset side of Balance Sheet (ensures accurate accounting)

---

### **Scenario 1: Borrowed BTC to Fund Bond (Bermudair Tranche A Example)**

**Date:** May 22-27, 2025  
**Bond Amount:** $3 million

**Funding Source:**
- **Borrowed:** BTC from DCA (internal entity)
- **Conversion:** Sell BTC → USDC to fund bond issuance

**Action Required:**
- **Book loan in portal:** From Phiton (Loan #468)
- **Loan details:**
  - **Lender:** Phiton (or DCA)
  - **Borrower:** Lago (or XBTOI, depending on accounting structure)
  - **Amount:** $3M USDC
  - **Purpose:** Fund Bermudair Tranche A bond subscription

---

### **Scenario 2: Loan Repayment Used to Fund Bond (Bermudair Tranche B Example)**

**Date:** September 2, 2025  
**Bond Amount:** $5 million

**Funding Source:**
- **Received:** $5M USD from Comer Trading (loan repayment)
- **Conversion:** Sell USD → USDC to fund bond issuance

**Action Required:**
- **See Loan #412** in portal (loan repayment entry)
- **No new loan booking** (funds came from existing loan repayment, already tracked)

---

### **Loan Booking Decision Tree**

**Question 1:** Where did funds come from to pay for bond subscription?

**If BORROWED (from another entity or fund):**
- ✅ **MUST book loan entry** in portal
- Include lender, borrower, amount, purpose, reference to bond issuance

**If LOAN REPAYMENT (funds received from another party):**
- ✅ **Reference existing loan entry** in portal (e.g., Loan #412)
- ❌ **Do NOT create new loan** (repayment already tracked)

**If OWN FUNDS (Lago's own capital, no borrowing):**
- ❌ **No loan entry needed** (no debt created)

**Key Principle:**
- Loan booking ensures balance sheet accuracy
- Prevents unexplained asset jumps
- Tracks inter-entity debt relationships (e.g., Lago owes DCA for borrowed BTC)

---

## **New Bond Launch Checklist**

**Pre-Launch (T-5 to T-2):**
- [ ] Alhou/Phil: Source capital for bond subscription
- [ ] Move USDC to XBTOI Fireblocks Obligate vault
- [ ] Obligate sends fact sheet → Ops downloads and distributes
- [ ] Ops sends fact sheet to DDS in Slack #platform_bond-communications
- [ ] Augusto: Whitelist eNOTE and Issuance contract addresses
- [ ] Verify addresses whitelisted in Fireblocks

**Launch Day (T):**
- [ ] Diana/Dan: Subscribe to bond on Obligate platform
- [ ] Connect wallet via WalletConnect (XBTOI Obligate vault)
- [ ] Pay subscription amount (3M or 5M USDC)
- [ ] Confirm payment with Obligate in Telegram
- [ ] Book loan entry in portal (if funds were borrowed)

**Post-Launch:**
- [ ] Tokens arrive in XBTOI Obligate vault
- [ ] Ops moves tokens to XBTOS Main vault (Lago ownership)
- [ ] Update bond payment spreadsheet with bond details
- [ ] Augusto: Request Talos to add new token (for secondary market trading)

---

# ⬥ Bond Maturity Process

## **Overview**

**Bond Maturity Definition:**
- **Final coupon payment** (last interest payment to all bondholders)
- **Principal redemption** (return of original capital to non-rolling-over investors)
- **Rollover option** (investors can choose to roll into next bond)

**Key Participants:**
- **Business Development/Client Services:** Notify FinOps of rollover decisions
- **Paul:** Execute bond maturity workflow
- **Obligate:** Issue new bonds for rollover investors (separate process)
- **Dan/Diana:** Fireblocks approval authority

**Timing:**
- Maturity date: Bond expiration date (e.g., July 11, 2025)
- Principal redemption: After OTC settlement completes (usually next business day if after cutoff)
- Settlement timing: Business day-based (if maturity on weekend/holiday, moves to next business day)

---

## **Workflow Sequence (CRITICAL)**

### **Step 1: Coupon Payment (For ALL Bondholders)**

**Purpose:** Final coupon payment to all bondholders (rolling over AND non-rolling-over)

**Process:** Same as standard coupon payment workflow (see `# ⬥ Coupon Payment Detailed Operational Workflow`)

**Key Principle:**
- Coupon payment ALWAYS comes first (before principal redemption)
- ALL bondholders receive coupon payment (regardless of rollover decision)
- Coupon payment must be completed before proceeding to principal redemption

**Example:**
- Total bondholders: 4
- Rolling over: 3 (Olivia, Augusto, XBTO Ventures)
- Non-rolling-over: 1 (Daniel)
- **ALL 4 receive final coupon payment**

---

### **Step 2: Principal Redemption (Non-Rolling-Over Investors Only)**

**Purpose:** Return original capital to investors NOT rolling into next bond

**Mechanism:** OTC trade on Talos

**Who Gets Principal:**
- Only non-rolling-over investors
- Rolling-over investors keep bonds (swap old bond for new bond)

**Timing:**
- After coupon payment completes
- After OTC settlement cutoff = Principal paid next business day
- Before OTC settlement cutoff = Principal paid same day (rare)

---

## **OTC Trade Process (Principal Redemption)**

### **Overview**

**Purpose:** Sell investor's old bonds to Lago for USDC (return principal)

**Pricing:**
- Bonds redeemed at **denomination value** (usually 100)
- NOT at market rate (e.g., 102.45)
- Ensures investor receives exact original capital back

**Example:**
- Daniel has 5 bonds
- Denomination: 100
- Principal returned: 5 × 100 = $500 USDC

---

### **Step 1: Lock Bonds on Stablehouse**

**Process:**
1. Go to customer's account (Daniel)
2. Navigate to **Pro Trading** (where funds are locked)
3. Select bond to lock (e.g., Agro July 11, 2025)
4. Lock 5 bonds using USDC as counterparty
5. Submit lock

**Purpose:**
- Prevent customer from trading bonds during OTC execution
- Reserve bonds for OTC trade

---

### **Step 2: Create OTC Trade on Talos**

**Process:**
1. Go to **Talos**
2. Find bond pair (e.g., Agro July 11, 2025)
3. Create **Sell Order**:
   - Selling: 5 bonds (customer's holdings)
   - Buying: USDC
   - Counterparty: Lago
4. **Rate: 100** (denomination value, NOT market rate)
5. Place sell order

**Key Principle:**
- Rate = Denomination (usually 100)
- Spread = 0 (no profit on principal redemption)
- Lago receives bonds, customer receives original capital

**Example Calculation:**
- 5 bonds × 100 (denomination) = $500 USDC
- Customer receives exactly what they paid initially

---

### **Step 3: Book Trade on Customer Side (Stablehouse)**

**Process:**
1. Go to **Stablehouse** → Customer account
2. Select bond (e.g., Agro July 11, 2025 - internal code)
3. Direction: **Sell** (same as Talos)
4. **Rate: 100** (must match denomination)
5. Submit OTC trade

**Key Principle:**
- As if customer went to Talos to sell their own bonds
- Paul executes on customer's behalf
- Rate MUST be 100 (denomination) to return exact principal

**Technical Note:**
- If rate = 102.45 (market rate), customer would receive profit
- If rate = 100 (denomination), customer receives original capital (correct)
- **Augusto's rule:** Rate must equal denomination for principal redemption

---

### **Step 4: Trade Settlement**

**Timing:**
- OTC trade appears in **Talos settlements**
- If executed after OTC settlement cutoff → Settles next business day (e.g., Monday)
- If executed before OTC settlement cutoff → Settles same day (rare)

**Result:**
- Lock is released after OTC trade is booked
- Trade is held in settlements until settlement cycle completes
- Customer receives USDC principal on settlement date

**Example:**
- Bond maturity: July 11 (Thursday)
- Coupon payment executed: July 11 afternoon (after OTC cutoff)
- Principal settlement: July 14 (Monday)

---

## **Quick Reference: Bond Maturity Checklist**

**Pre-Maturity:**
- [ ] Collect rollover decisions from Business Development/Client Services
- [ ] Verify Obligate has issued coupon tokens
- [ ] Confirm Fireblocks approvers available
- [ ] Update bond payment spreadsheet with bond details

**Execution (Maturity Day):**
- [ ] Execute coupon payment (all bondholders) - See coupon payment workflow
- [ ] Wait for coupon payment completion
- [ ] Execute OTC trade for non-rolling-over investors (principal redemption)
- [ ] Lock bonds → Talos sell order → Stablehouse OTC trade → Settlement
- [ ] Post completion message in Bond Communication Slack channel

**Post-Maturity:**
- [ ] Confirm principal settlement (next business day if after cutoff)
- [ ] Execute rollover OTC trades (if Obligate subscription ready)
- [ ] Update bond payment spreadsheet with final amounts
- [ ] Screenshot batch deposit summary (before submission)

---

# ⬥ Bond Rollover Process (Detailed)

## **Overview: Rollover vs. New Issuance**

**Key Principle:** When an existing bond matures and rolls over to a new issuance:
- **NO capital flow required** via Obligate (unlike new bond launch which requires full payment)
- Existing bondholders can choose to **roll over** (continue with new bond) or **redeem** (get principal back)
- **Non-rolling-over bondholders:** Receive principal via OTC trade (Lago purchases their tokens)
- **Rolling-over bondholders:** Continue with new bond, no action required

**Timeline:**
- Token minting: 2 days before bond maturity date
- Settlement: Next business day after bond maturity

---

## **Step 1: XBTOI Subscription to New Bond (Rollover)**

**Scenario:** Obligate confirms subscription is open for new bond issuance (telegram notification)

**Workflow:**

**Step 1.1: Log into Obligate Platform**
- **URL:** [app.obligate.com/marketplace](https://app.obligate.com/marketplace)
- Navigate to **Marketplace** on the left sidebar

**Step 1.2: Amend Investment Amount**
- Match **available amount** (shown on platform)
- Click **Connect to Wallet** → **WalletConnect**

**Step 1.3: Scan QR Code (Fireblocks Mobile App)**
- Open **Fireblocks mobile app** on phone
- Scan QR code displayed on Obligate platform
- If multiple workspaces, select **XBTOI workspace** → **XBTOI Obligate vault**

**Step 1.4: Approve Fireblocks Connection**
- Approve connection between Fireblocks and Obligate dApp
- Verify connection successful (check Web3 Access in Fireblocks)

**Step 1.5: Confirm Subscription**
- Successful subscription generates confirmation message on Obligate platform
- Reach out to **Telegram Chat XBTO<>Obligate** to confirm completion

**Key Principle:**
- Rollover subscription is **shorter** than new bond launch (no funding step required)
- Existing bond tokens automatically roll over to new bond (no payment needed)

---

## **Step 2: Coupon Distribution During Rollover**

**Scenario:** Need to claim and distribute coupon payment to bondholders during rollover process

**Workflow:**

**Step 2.1: Connect Fireblocks Wallet to PolygonScan**
- Use **XBTOI Obligate Vault – XBTOI** (Polygon network)
- Connect via **WalletConnect** on [polygonscan.com](http://www.polygonscan.com)

**Step 2.2: Run `claimPayment()` on Smart Contract**
- Navigate to smart contract address → **Write as Proxy**
- Execute `claimPayment()` function
- This triggers smart contract to send USDC coupon to **same wallet** (XBTOI Obligate Vault)

**Step 2.3: Transfer Claimed USDC to Stablehouse**
- Send USDC from **XBTOI Obligate Vault** → **XBTO-ClientPlatform-BMU-Hot-Production** (Stablehouse hot vault)
- Add note: **"bond token payments"**

**Step 2.4: Stablehouse Conversion & Batch Processing**
- Stablehouse converts **USDC Polygon → USDC ERC-20**
- Receives in omnibus wallet
- Stablehouse Ops assigns transfer in [backoffice.stablehouse.com](http://backoffice.stablehouse.com)
- Runs **batch deposit** to distribute funds to bondholders

**Key Principle:**
- Coupon distribution during rollover follows **same process** as regular coupon payment
- Must complete coupon payment **before** processing principal redemption for non-rolling-over bondholders

---

## **Step 3: Token Minting for Rollover**

**Scenario:** Obligate mints new bond tokens for rollover issuance

**Timeline:** 2 days before bond maturity date

**Prerequisites:**
- Augusto whitelists new token addresses (provided by Obligate in Telegram):
  - **Issuance contract address**
  - **eNote contract address**

**Workflow:**

**Step 3.1: Obligate Confirms Token Minting**
- Obligate sends confirmation in **Telegram Chat XBTO<>Obligate**
- Tokens arrive in **XBTO International workspace** → **XBTOI Obligate vault** first

**Step 3.2: Move Tokens to XBTOS Workspace**
- **Action:** Ops team moves tokens from **XBTOI Obligate vault** → **XBTOS Main vault**
- **Why:** Bonds must stay in XBTOS workspace (Lago ownership)
- **Settlement:** Bonds will settle from XBTOS Main vault

**Key Principle:**
- **Rule for rollover:** No capital needed to flow via Obligate (unlike new bond launch)
- **Non-rolling-over bondholders:** Lago does OTC trade to cover that portion (purchases their tokens)
- Minted tokens MUST be moved to XBTOS workspace before settlement can occur

---

## **Step 4: Processing Non-Rolling-Over Bondholders**

**Scenario:** Some bondholders choose NOT to roll over (want principal back)

**Timeline:** Bond maturity date

**Workflow:**

**Step 4.1: Client Receives Coupon Payment**
- Non-rolling-over client receives USDC interest via **normal coupon payment flow**
- Same as all bondholders (no distinction at this step)

**Step 4.2: Bond Maturity Date - OTC Trade**
- **Client holdings:** Bond tokens back to par (<Tokens × denomination> USDC)
- **Stablehouse executes OTC trade:**
  - Non-rolling-over participant sends bond tokens
  - Lago sends <tokens × denomination> USDC principal amount

**Step 4.3: End of Day (Bond Maturity Day)**
- **Non-rolling-over participant:** Has USDC principal + interest in Stablehouse account
- **Lago:** Holds tokens from non-rolling-over participant (which will roll over to new tokens)

**Step 4.4: Settlement (Next Business Day)**
- **Non-rolling-over bondholders:** Receive USDC principal
- **Rolling-over bondholders:** Continue with new bond (no action)

**Key Principle:**
- Non-rolling-over bondholders are **bought out** by Lago via OTC trade
- Rolling-over bondholders stay intact, undergo coupon payments with new bond

---

## **Rollover Communication Protocol**

**Business Development Team:**
- M-10 days: Discuss with bond issuer if rolling bond into new issuance
- M-7 days: Obtain list of bondholders NOT rolling over

**Stablehouse Ops Team:**
- Receives automated message for settlement
- Posts in Slack **#team_lago-sh-pro-trading** with settlement details

**Lago Ops Team:**
- Confirms receipt of USDC from Stablehouse
- Sends bond tokens to Stablehouse Pro Trading wallet
- Responds in Slack with Polygonscan transaction hash

---

## **Rollover Checklist**

**Pre-Rollover (M-10 to M-2):**
- [ ] BD team confirms with issuer: rollover or principal redemption?
- [ ] BD team obtains list of non-rolling-over bondholders
- [ ] Augusto whitelists new token addresses (issuance + eNote contracts)
- [ ] Obligate mints tokens (2 days before maturity)
- [ ] Ops moves tokens from XBTOI Obligate vault → XBTOS Main vault

**Bond Maturity Day:**
- [ ] Process coupon payment (all bondholders) via standard workflow
- [ ] Execute OTC trade for non-rolling-over bondholders (principal redemption)
- [ ] Lago purchases non-rolling-over tokens via OTC trade

**Post-Maturity (M+1):**
- [ ] Settlement completes (next business day)
- [ ] Non-rolling-over bondholders receive USDC principal
- [ ] Rolling-over bondholders continue with new bond
- [ ] Update bond payment spreadsheet with rollover details

---

# ⬥ Secondary Market Settlement Operations

## **Overview: Customer Purchases Bonds from Lago on Stablehouse**

**Scenario:**
- Lago owns bonds in primary market (purchased from issuer via Obligate)
- Lago offers bonds for sale on **Stablehouse platform** (secondary market)
- Customer purchases bonds from Lago using USD/USDC
- Settlement must occur: Customer sends USDC, Lago sends bond tokens

**Key Systems:**
- **Stablehouse platform:** Customer-facing trading platform
- **Fireblocks:** Lago's bond custody (XBTOS Main vault)
- **Slack #team_lago-sh-pro-trading:** Settlement coordination channel

---

## **Settlement Workflow: Customer Buys Bonds from Lago**

### **Step 1: Stablehouse Ops Initiates Settlement**

**Trigger:** Customer purchases bond on Stablehouse platform (automated trade execution)

**Stablehouse Ops Team Action:**
- Receive automated message from Stablehouse system
- Post settlement request in Slack **#team_lago-sh-pro-trading**

**Message Format:**
```
GM @<tag Lago individual>

Settlement DD MM YYYY
SH sends XXX USDC

Lago sends <insert bond name> (e.g., BRMD_15MBND(BAIR_15_19JUL25))
USDC-<insert polygonscan link with txn hash>: ie:0x598b3e882e4c8090d98a88aa288f5a636f2d2f0b68bd975c781edcadb4dd9cd7
```

**Purpose:**
- Notify Lago Ops team that settlement is required
- Provide settlement details (date, USDC amount, bond name, transaction hash)
- Verify Stablehouse has sent USDC to Lago

---

### **Step 2: Lago Ops Verifies USD Receipt**

**Purpose:** Confirm Stablehouse has sent USDC before sending bond tokens

**Method 1: Stablehouse Account (Lago Login)**
1. Log into [Lago Stablehouse Account](https://app.stablehouse.com/portfolio/d3123ea3-0f44-4bf0-88ec-1cca12d59ca5?tabIndex=Activity)
2. Navigate to **Trading Cash & Cash** → **Pro Trading Settlements**
3. Select **Activity** tab
4. Filter by **Transaction Type** (look for incoming USDC)
5. Verify USDC amount matches settlement request

**Method 2: Stablehouse Backoffice (Lago Login)**
1. Log into [Stablehouse Backoffice](https://backoffice.stablehouse.com/)
2. Navigate to **Activity** (side menu) → **Fiat Deposit History** tab
3. Look for **Lagodivilla, Ltd** in Organization column
4. Verify USD deposit matches settlement request

**Key Principle:**
- **NEVER send bonds before confirming USDC receipt**
- Use either method (account or backoffice) to verify
- Ensures settlement is atomic (both sides complete or neither)

---

### **Step 3: Lago Ops Sends Bonds to Stablehouse**

**After USD Receipt Confirmed:**

**Workflow:**
1. **Log into Lago Stablehouse Portfolio:** [app.stablehouse.com/portfolio/overview](https://app.stablehouse.com/portfolio/overview)
2. **Send bond tokens:**
   - **From:** XBTOS Main vault (Fireblocks)
   - **To:** External wallet for SH Pro Trading (whitelisted address in Fireblocks)
   - **Amount:** Number of bond tokens per settlement request

3. **Add Fireblocks Note:**
   - Format: `"Settlement <insert date> SH sends <insert USD amount> Lago sends <Bond amount and Bond name>"`
   - Example: `"Settlement 16 Jun 2025 SH sends 50,000 USDC Lago sends 500 BRMD_15MBND(BAIR_15_19JUL25)"`

4. **Respond in Slack #team_lago-sh-pro-trading:**
   - Format: `<Bond company> <polygonscan link with txn hash>`
   - Example: `BDAIR https://polygonscan.com/tx/0x93b81d4e198acd90d197ba18336cd0ef9e6a53f439cd13b6cda8756e09381d75`

**Key Principle:**
- Always include transaction hash (polygonscan link) for traceability
- Fireblocks note documents full settlement details (both sides of trade)
- Slack response confirms settlement completion to Stablehouse Ops

---

### **Step 4: Stablehouse Ops Confirms Settlement Complete**

**Stablehouse Ops Action:**
- Verify bond tokens received in SH Pro Trading wallet
- Confirm blockchain explorer link (polygonscan) matches transfer
- Mark settlement as complete in Stablehouse system

**Customer Account Update:**
- Customer's Stablehouse account reflects bond token ownership
- USDC deducted from customer account
- Settlement complete

---

## **Settlement Communication Protocol**

### **Stablehouse Ops Team Message Template**

**Format:**
```
GM @<tag Lago individual>

Settlement DD MM YYYY
SH sends XXX USDC

Lago sends <insert bond name ie:BRMD_15MBND(BAIR_15_19JUL25)>
USDC-<insert polygonscan link with txn hash>
```

**Example:**
```
GM @Diana

Settlement 16 Jun 2025
SH sends 50,000 USDC

Lago sends BRMD_15MBND(BAIR_15_19JUL25)
USDC-https://polygonscan.com/tx/0x598b3e882e4c8090d98a88aa288f5a636f2d2f0b68bd975c781edcadb4dd9cd7
```

---

### **Lago Ops Team Response Template**

**Format:**
```
<Bond company> <polygonscan link with txn hash>
```

**Example:**
```
BDAIR https://polygonscan.com/tx/0x93b81d4e198acd90d197ba18336cd0ef9e6a53f439cd13b6cda8756e09381d75
```

---

## **Fireblocks Note Formatting Standards**

**For Outgoing Bond Transfers (Settlement):**

**Format:** `"Settlement <date> SH sends <USD amount> Lago sends <bond amount and name>"`

**Examples:**
- `"Settlement 16 Jun 2025 SH sends 50,000 USDC Lago sends 500 BRMD_15MBND(BAIR_15_19JUL25)"`
- `"Settlement 25 Aug 2025 SH sends 100,000 USDC Lago sends 1,000 AGRO_12MBND11JUL26"`

**Purpose:**
- Documents both sides of settlement in Fireblocks transaction history
- Enables audit trail (can search for "Settlement" + date)
- Links USDC receipt to bond transfer (clear cause-effect relationship)

---

## **Troubleshooting: Bonds Not Available for Settlement**

**Problem:** Specified bonds not available in XBTOS Main vault for settlement transfer

**Most Likely Cause:** **Token minting was not moved into XBTOS FB workspace**

**Solution:**
1. Check if tokens are still in **XBTOI Obligate vault** (not yet moved to XBTOS)
2. **Ops must move tokens:** XBTOI Obligate vault → XBTOS Main vault
3. After move, bonds will be available for settlement

**Key Principle:**
- Bonds must be in **XBTOS Main vault** to settle with customers
- If bonds are in XBTOI Obligate vault, they are NOT available for customer trades
- This is the most common cause of "bonds not available" settlement issues

---

## **Secondary Market Settlement Checklist**

**Stablehouse Ops:**
- [ ] Customer purchases bond on Stablehouse platform (automated)
- [ ] Post settlement request in Slack #team_lago-sh-pro-trading
- [ ] Include: Date, USDC amount, bond name, polygonscan link

**Lago Ops:**
- [ ] Verify USDC receipt (via Stablehouse account or backoffice)
- [ ] Log into Lago Stablehouse portfolio
- [ ] Send bond tokens from XBTOS Main → SH Pro Trading wallet
- [ ] Add Fireblocks note: "Settlement [date] SH sends [USDC] Lago sends [bonds]"
- [ ] Post polygonscan link in Slack #team_lago-sh-pro-trading

**Stablehouse Ops (Final):**
- [ ] Verify bond tokens received
- [ ] Confirm polygonscan link matches
- [ ] Mark settlement complete in system
- [ ] Customer account updated (bonds credited, USDC debited)

---

**For configuration, system access, and setup information, see:**
`KNW_FO_XBTOI-Lago_Bond-Configuration-and-Setup_2025-12-18.md`


