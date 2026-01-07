---
Type: KNW
Department: FO_FinOps
Entity: XBTOI-Lago
Topic: Bond Operations Overview
Description: Foundational overview of XBTOI Lago bond operations, subscription structure, operational flow, and coupon/maturity processes
Last-Updated: 2025-12-18
Status: Active
---

**XBTOI Lago Bond Operations Overview**

# ⬥ System Access Requirements & Prerequisites

## **Required Fireblocks Workspaces**

**XBTOI Bond Operations Require Access To:**
1. **XBTO-ClientPlatform-BMU-Warm** - Stablehouse trading deposit, customer coupon distribution
2. **XBTO International Ltd** - XBTOI Obligate vault, smart contract interaction
3. **XBTO-ClientPlatform-BMU-Hot-Production** - Stablehouse bonds settlement wallet, Circle conversion
4. **XBTOS Lago** - Lago holdings, separate entity bond ownership

**Additional Access:**
- **Stablehouse Circle** - USDC network conversion (Polygon ↔ Ethereum)

---

## **Bond Tracking Spreadsheet**

**Google Sheets URL:** [Bond Sheet](https://docs.google.com/spreadsheets/d/1jUMmf7noJqLVBhiqriZmiWdljZRFSsvB/edit?gid=1558265186#gid=1558265186)

**Purpose:** Track each bond payment (coupon and maturity)

**Recorded Information:**
- Date of processing
- Smart contract address
- Amount of tokens held at Stablehouse and Lago
- USDC equivalent generated from smart contract
- Customer description and internal notes

**Validation Rule:**
- Sum of tokens in warm workspace (Stablehouse) + XBTOS (Lago) MUST = Issuance amount / Denomination
- Example: 10,000 bonds = (8,379 Stablehouse + 1,621 Lago)

---

## **Key Contacts & Funding Timeline**

### **Issuer Funding Requirements**

**Agroref (Agro Refiner):**
- **Contact:** Robert LaSalle (CFO of Derivee)
- **Timeline:** Must fund coupon payments **2 days prior** to coupon payout day
- **Method:** Deposits to Obligate smart contract

**Bermudair (Bermuda Air):**
- **Contact:** Carole G (CFO of Bermudair)
- **Timeline:** Must fund coupon payments **2 days prior** to coupon payout day
- **Method:** Deposits to Obligate smart contract

**Key Principle:**
- Issuers are responsible for funding coupon payments 2 days in advance
- If funding is late, exception processing is required (see below)

---

## **Exception Processing (Late Issuer Funding)**

### **When Exception Occurs**

**Scenario:** Issuer (Robert LaSalle or Carole G) does NOT fund coupon payments on time (2 days prior)

**Impact:** Cannot process coupon payments without USDC in Obligate smart contract

**Solution:** **Lago Accounting** sources funds temporarily, **Lago Ops** executes workflow

---

### **Exception Workflow (Lago Sourcing)**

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

## **Key URLs & Tools**

**Polygon Scan:**
- URL: [www.polygonscan.com](http://www.polygonscan.com)
- Purpose: Smart contract interaction (claim USDC from coupon tokens)

**Stablehouse Backoffice:**
- URL: [www.backoffice.stablehouse.com](http://www.backoffice.stablehouse.com)
- Purpose: Assign counterparties, batch deposit, customer distribution

**Bond Tracking Spreadsheet:**
- URL: [Bond Sheet](https://docs.google.com/spreadsheets/d/1jUMmf7noJqLVBhiqriZmiWdljZRFSsvB/edit?gid=1558265186#gid=1558265186)
- Purpose: Record all bond transactions, amounts, dates

---

# ⬥ Bond Subscription Structure

## **Lago as Sole Bondholder**

**Core Model:**
- **Lago** is the only direct subscriber to bonds (e.g., Agro Refiner, Bermuda Air)
- Lago pays 100% of the bond issuance amount (e.g., $5M for Agro Refiner)
- Lago owns the bonds and receives coupon payments directly
- **Operational Role:** Family office investment + secondary market liquidity provider

**Why Lago, Not Direct Customer Subscriptions:**
- Customers do NOT subscribe to bonds directly
- Customers buy bonds from Lago on the **secondary market** via Stablehouse platform
- Lago acts as the **liquidity provider** for all customer trades

**Customer Flow:**
1. Customer wants to buy bond → Buys from Lago on Stablehouse
2. Customer wants to sell bond → Sells back to Lago on Stablehouse
3. Lago provides USDC to customer when they sell

**Key Distinction:**
- **Primary Market:** Lago subscribes to bond from issuer (e.g., Agro, Bermuda Air)
- **Secondary Market:** Customers buy/sell bonds from/to Lago via Stablehouse

---

## **New Bond Launch Subscription Process (Prior to Bond Launch)**

### **Overview: Capital Collation for Primary Market**

**Purpose:** Lago needs to purchase all or lion's share of bonds to sell on secondary market

**Timeline:** Typically 5-7 days before bond launch

**Key Collaborators:**
- **Alhou (Finance):** Capital sourcing, collation
- **Phil (Finance):** Capital sourcing strategy
- **Diana/Dan (Ops):** Obligate subscription execution
- **Augusto (CTO - Stablehouse):** Contract whitelisting
- **DDS - David Santos (Product):** Website publication, fact sheet review

---

### **Step 1: Move USDC to XBTOI Fireblocks Obligate Vault**

**Amount:** Typically $3M-$5M (full bond issuance amount)

**Transfer:**
- **From:** Lago Fireblocks Main (XBTOS FB)
- **To:** XBTOI Fireblocks Obligate vault

**Why:** XBTOI Obligate vault is whitelisted on Obligate smart contract (only vault that can pay for subscription)

---

### **Step 2: Download and Distribute Fact Sheet**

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

### **Step 3: Subscribe to Bond on Obligate Platform**

**When:** Obligate confirms subscription is open (telegram notification)

**Workflow:**
1. Diana/Dan logs into [Obligate Marketplace](https://app.obligate.com/marketplace)
2. Click **Subscribe** on the bond listing
3. Follow WalletConnect workflow (see Bond Rollover section for detailed steps)

---

### **Step 4: Augusto Whitelists Contract Addresses**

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

### **Step 5: Connect Wallet and Pay for Subscription**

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

### **Step 6: Book Loan Entry (If Applicable)**

**Rule of Thumb:** When issuing a bond, always check where funds were sourced. If it's a loan, MUST book an entry in portal.

**Why:** Prevents jump on asset side of Balance Sheet (ensures accurate accounting)

---

#### **Scenario 1: Borrowed BTC to Fund Bond (Bermudair Tranche A Example)**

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

#### **Scenario 2: Loan Repayment Used to Fund Bond (Bermudair Tranche B Example)**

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

### **New Bond Launch Checklist**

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

# ⬥ Operational Flow (XBTOI as Conduit)

## **Why Everything Goes Through XBTOI**

**Contractual Structure:**
- Contract is between **XBTOI (XBTOI)** and **Obligate** (smart contract technology partner)
- XBTOI's Obligate vault is whitelisted on the smart contract (only vault that can interact)
- **Speculation:** Licensing-related (XBTOI may be licensed to sell digital assets, Lago is a family office)

**Fund Flow:**
1. **Subscription:**
   - USDC is sent from XBTOI to fund the bond
   - Bond is received on XBTOI platform initially
   - Bond is then transferred to "live workspace"
   - Bond is finally transferred to Lago

2. **Why Not Direct to Lago:**
   - Contract was originally set up with XBTOI
   - Likely license-related compliance requirement
   - XBTOI Obligate vault is the only whitelisted vault on smart contract

**Operational Entities:**
- **Lago:** Family office, sole bondholder, liquidity provider
- **XBTOI (XBTOI):** Operational conduit, contract holder with Obligate
- **Obligate:** Smart contract technology partner (not the issuer)
- **Issuer:** Bond issuer (e.g., Agro Refiner, Bermuda Air) - the entity raising capital
- **Stablehouse:** Secondary market platform where customers buy/sell bonds from/to Lago

---

# ⬥ Customer Communication & Regulatory Compliance

## **Fact Sheet & Disclosures**

**How Customers Receive Information:**
- **Website:** All bond information is advertised on XBTO website
- **Disclosures:** Legal statement included in bond fact sheet (published on website)
- **Regulatory Response:** FSR (regulator) questioned how clients receive fact sheet
- **Answer:** Customers don't receive fact sheet directly, but can retrieve it from website

**Regulatory Requirements:**
- Customers can access fact sheet themselves from website
- Disclosures are included on website in response to regulator
- If additional disclosures are required, FSR will flag them

**Reporting:**
- Unclear if reporting is required to be sent to customers directly
- Up to FSR to determine if additional reporting is needed

---

# ⬥ Coupon Payment Process

## **Overview**

**Frequency:**
- Coupon payments are made periodically based on bond terms
- Process is replicated for each workspace (Bermuda, UAE)

**Key Participants:**
- **Paul:** Responsible for coupon and maturity processes
- **Issuer (e.g., Agro, Bermuda Air):** Funds the coupon payment
- **Obligate:** Smart contract holds coupon payment tokens
- **XBTOI:** Receives coupon tokens initially, transfers to Lago
- **Lago:** Distributes USDC to customers via Stablehouse

## **Detailed Workflow**

**Step 1: Issuer Funds Coupon**
- Issuer (e.g., Agro, Bermuda Air) deposits USDC into Obligate smart contract
- Same process as initial bond subscription (USDC Polygon deposit)

**Step 2: Coupon Tokens Issued**
- Obligate smart contract issues **payment tokens** (interest coupon tokens)
- Payment tokens are issued on the payment date (not visible during most of bond lifecycle)
- Number of payment tokens = Number of bond tokens held by customers

**Example:**
- Customer has 10 bond tokens → Receives 10 interest payment tokens on payment date

**Step 3: Claim USDC from Obligate**
- Paul claims USDC from Obligate smart contract using payment tokens
- USDC is received on XBTOI workspace initially
- USDC is transferred to Lago

**Step 4: Distribute USDC to Customers**
- Paul uses **batch deposit tool** to distribute USDC to customers
- USDC is sent from Lago to customer accounts on Stablehouse
- Distribution is based on number of bond tokens held by each customer

## **Workspace Replication (Bermuda + UAE)**

**Dual Workspace Operations:**
- **Bermuda Workspace:** Customers who bought bonds in Bermuda
- **UAE Workspace:** Customers who bought bonds in UAE

**Paul's Workflow (Duplicated for Each Workspace):**
1. Receive interest coupon tokens on workspace (Bermuda or UAE)
2. Claim USDC from Obligate smart contract
3. Send USDC to omnibus of that workspace
4. Distribute USDC to customers using batch deposit tool

**Key Principle:**
- Everything Paul does on Bermuda workspace is replicated exactly on UAE workspace
- Separate transactions for each workspace (Bermuda and UAE)

## **Coupon Payment Example (Carol Withdrawal)**

**Context:**
- Carol made a withdrawal of $37,250 USDC from her Stablehouse account
- Carol was using Stablehouse to acquire USDC Polygon and send it to Obligate smart contract
- This was NOT a required part of the bond process (customer preference)

**What Happened:**
1. Carol had $250 USDC already in her account
2. Carol withdrew additional $37,250 USDC to her account
3. Carol bought USDC Polygon on Stablehouse
4. Carol sent USDC to Obligate smart contract to fund coupon payment

**Key Clarification:**
- This was Carol's preference to use Stablehouse for USDC acquisition
- She could have used Binance or any other platform
- This is NOT part of the standard bond coupon process
- Standard process: Issuer funds coupon payment, XBTOI claims USDC, Lago distributes to customers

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

## **Rollover Process (Separate Workflow)**

### **Overview**

**Rollover Definition:** Investor exchanges old bond for new bond (does NOT receive principal back)

**Who's Involved:**
- Rolling-over investors (e.g., Olivia, Augusto, XBTO Ventures)
- Obligate (must set up new bond subscription first)
- Business Development/Client Services (collect rollover decisions)

**Timing:**
- Ideally same day as bond maturity
- Contingent on Obligate subscription setup
- Worst case: Rollover executed on next business day (Monday)

---

### **Rollover OTC Trade Process**

**Process (Not Executed in This Recording):**
1. **Lock old bonds** on Stablehouse (for each rolling-over investor)
2. **Create OTC trade on Talos:**
   - Sell: Old bond (e.g., Agro July 11, 2025)
   - Buy: New bond (e.g., Agro July 11, 2026)
   - Counterparty: Lago
3. **Book trade on customer side** (Stablehouse)
4. **Settlement:** Old bond burned, new bond issued

**Key Principle:**
- Liquidate old bond → Use funds to subscribe to new bond
- Obligate must confirm subscription is ready before executing rollover OTC trades
- Same process executed 3 times (for each rolling-over investor)

**Talos Pair Example:**
- Old bond: Agro July 11, 2025
- New bond: Agro July 11, 2026
- Pair exists on Talos for rollover trading

---

### **Contingencies**

**Rollover Depends On:**
1. Obligate subscription setup (new bond must be ready)
2. Terms agreed between issuer and Lago (e.g., Bermuda Air rollover)
3. Business Development confirmation (all rollover decisions collected)

**If Subscription Not Ready:**
- Rollover delayed to next business day
- Investors temporarily without bond (gap between old expiry and new issuance)

**Communication Protocol:**
- Paul tags relevant parties (e.g., Phil for Bermuda Air bond)
- Awaits confirmation before executing rollover OTC trades

---

## **Network Complexity (Stablehouse vs Lago)**

### **Stablehouse Workflow (Complex - Polygon → Ethereum)**

**Why Complex:**
- Stablehouse customers require USDC on **Ethereum network**
- Obligate operates on **Polygon network**
- Requires conversion via Circle

**Workflow:**
1. Redeem coupon tokens on Polygon (PolygonScan smart contract)
2. Receive USDC on Polygon (XBTOI Obligate vault)
3. Send USDC to **hot workspace** (Polygon)
4. Send to **Circle** (Polygon deposit)
5. Withdraw from Circle (Ethereum)
6. Send back to **warm workspace** (Ethereum)
7. Batch deposit to customers (Ethereum USDC)

**Analogy:** "Pulling your right ear with your left hand" - convoluted but necessary

---

### **Lago Workflow (Simple - Stays on Polygon)**

**Why Simple:**
- Lago accepts USDC on **Polygon network**
- No Circle conversion required

**Workflow:**
1. Redeem coupon tokens on Polygon (PolygonScan smart contract)
2. Receive USDC on Polygon (XBTOI Obligate vault)
3. Send USDC back to **Lago** (Polygon)
4. Done

**Key Principle:**
- Lago holds majority of bonds (larger allocations)
- Simpler workflow = faster execution
- Avoids Circle conversion entirely

---

## **Circle-Fireblocks API Integration Discovery**

### **Before Discovery**

**Manual Process:**
1. Send USDC from Fireblocks to Circle (whitelisted address)
2. Log into Circle website (external UI)
3. Convert USDC Polygon → USDC Ethereum
4. Withdraw USDC Ethereum from Circle
5. Send back to Fireblocks (warm workspace)

**Pain Point:**
- Requires leaving Fireblocks interface
- Manual steps in Circle UI
- Slower workflow

---

### **After Discovery (During This Call)**

**Discovered:**
- Circle API already connected to Fireblocks (Stablehouse warm workspace)
- Can deposit AND withdraw directly from Fireblocks (no Circle UI needed)

**New Process:**
1. In Fireblocks: Go to **Exchanges** → Select **Circle**
2. Choose network (Polygon, Ethereum, Base)
3. Deposit or withdraw directly within Fireblocks
4. No need to log into Circle website

**Benefits:**
- Centralized workflow (everything in Fireblocks)
- Faster execution (no external UI)
- Fewer manual steps

---

### **Outstanding Optimization (After Discovery)**

**Current Block:**
- Fireblocks policy still requires approvals for Circle withdrawals
- Need Augusto to adjust policy (allow Circle withdrawals without extra approvals)

**Future State:**
- If policy adjusted: Circle API fully optimized (deposit + withdraw seamlessly)
- If not adjusted: Still need approvals (but at least within Fireblocks, not Circle UI)

**Action Item:**
- Augusto to review Fireblocks policy for Circle exchange account
- Adjust withdrawal policy to streamline bond process

---

## **Documentation & Tracking**

### **Bond Payment Spreadsheet**

**Purpose:** Track each bond payment (coupon and maturity)

**Recorded Information:**
1. **Date:** Payment date (e.g., July 11, 2025)
2. **Stablehouse Holdings:** Number of bonds held by Stablehouse customers
3. **Lago Holdings:** Number of bonds held by Lago
4. **Total Bonds:** Sum of Stablehouse + Lago (e.g., 10,000 bonds)
5. **USDC Redeemed:** Amount of USDC received from smart contract
6. **Contract Address:** Obligate smart contract address (for PolygonScan)
7. **Internal Description:** Customer-facing description (e.g., "Payment Agro Refiner Token")

**Example:**
- Bond: Agro 11.5% July 11, 2025
- Stablehouse: 8,379 bonds
- Lago: 1,621 bonds
- Total: 10,000 bonds
- USDC Redeemed: $2,413.52 (Stablehouse) + $467 (Lago) = $2,880.52 total

---

### **Batch Deposit Screenshot Protocol**

**Purpose:** Record batch deposit details before submission (page disappears after)

**Required Screenshot:**
- All bondholders listed with USDC amounts
- Reference date, customer description, book
- **CRITICAL:** Screenshot BEFORE clicking "Confirm" (page is lost after submission)

**Example Screenshot Content:**
- Daniel: $XXX USDC (non-rolling-over)
- Olivia: $XXX USDC (rolling over)
- Augusto: $XXX USDC (rolling over)
- XBTO Ventures: $XXX USDC (rolling over)

---

## **Settlement Timing & Business Day Rules**

### **Timing Rules**

**Maturity Date:**
- Bond expiration date (e.g., July 11, 2025)
- Final coupon payment due on this date

**Principal Redemption:**
- If OTC trade executed after settlement cutoff → Settles next business day
- If OTC trade executed before settlement cutoff → Settles same day (rare)

**Business Day Adjustment:**
- If maturity date falls on weekend/holiday → Moves to next business day
- All payments follow business day calendar

---

### **Typical Timeline Example**

**Thursday (July 11):**
- Bond matures
- Coupon payment executed (all bondholders)
- OTC trade executed for Daniel (non-rolling-over) - after cutoff

**Monday (July 14):**
- OTC trade settles
- Daniel receives principal (original capital returned)

**Rollover (Contingent):**
- If Obligate subscription ready: Execute rollover OTC trades Thursday
- If not ready: Execute Monday after subscription confirmed

---

## **Key Principles & Best Practices**

### **Pricing Rules**

**Denomination vs Market Rate:**
- **Principal redemption:** Always use denomination (100)
- **Coupon payment:** N/A (interest payment, not principal)
- **Rollover:** Depends on terms (usually par value)

**Why Denomination for Principal:**
- Ensures customer receives exact original capital
- No profit/loss on principal (only on interest)
- Spread = 0 (no trading profit)

**Example:**
- Customer paid $500 for 5 bonds → Receives $500 back at maturity
- If market rate used (102.45): Customer would receive $512.25 (incorrect)

---

### **Workflow Separation**

**Stablehouse vs Lago:**
- Execute separately to segregate USDC receipts
- Prevents confusion in amounts (each entity tracked independently)

**Coupon vs Principal:**
- Coupon ALWAYS first (covers all bondholders)
- Principal second (only non-rolling-over investors)
- Never execute principal before coupon completes

---

### **Approval Dependencies**

**Fireblocks Approvals:**
- Two approvers required (Dan, Diana, George, Augusto, John)
- Can delay bond process if approvers unavailable
- Plan ahead: Notify approvers of upcoming bond maturity

**Obligate Dependencies:**
- Coupon tokens must be received from Obligate before execution
- Sometimes 1 day late (based on Obligate's processes)
- Cannot start process until tokens received

---

## **Total Process Duration**

**Typical Timing:**
- **Coupon payment only:** 30 minutes to 1 hour
- **Coupon + principal (maturity):** 1 to 1.5 hours
- **Depends on:** Fireblocks approvals, network confirmation times

**Bottlenecks:**
- Fireblocks approval delays
- Circle conversion (if not using API)
- PolygonScan smart contract confirmation (blockchain speed)

---

## **Communication Protocol**

**After Completion:**
- Paul posts in **Bond Communication Slack channel**
- Message: "Payouts complete" (coupon payments distributed)

**For Principal Redemption:**
- OTC trade confirmation sent to relevant parties
- Settlement date communicated (next business day if after cutoff)

**For Rollover:**
- Await Obligate subscription confirmation
- Notify Business Development when rollover OTC trades ready
- Execute rollover trades after confirmation

---

## **Future Optimizations Identified**

**During This Call:**
1. **Circle API integration:** Already connected, can use directly from Fireblocks
2. **Fireblocks policy adjustment:** Need Augusto to enable Circle withdrawals without extra approvals
3. **Obligate direct USDC transfer:** Question raised - why not send USDC directly instead of redemption tokens?

**Potential Process Simplification:**
- If Obligate sends USDC directly → Eliminates PolygonScan smart contract step
- If Circle API fully optimized → Eliminates external UI dependency
- If Fireblocks policy adjusted → Reduces approval bottlenecks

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

## **Bond Rollover Process (Detailed)**

### **Overview: Rollover vs. New Issuance**

**Key Principle:** When an existing bond matures and rolls over to a new issuance:
- **NO capital flow required** via Obligate (unlike new bond launch which requires full payment)
- Existing bondholders can choose to **roll over** (continue with new bond) or **redeem** (get principal back)
- **Non-rolling-over bondholders:** Receive principal via OTC trade (Lago purchases their tokens)
- **Rolling-over bondholders:** Continue with new bond, no action required

**Timeline:**
- Token minting: 2 days before bond maturity date
- Settlement: Next business day after bond maturity

---

### **Step 1: XBTOI Subscription to New Bond (Rollover)**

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

### **Step 2: Coupon Distribution During Rollover**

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

### **Step 3: Token Minting for Rollover**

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
- **Settlement:** Bonds will settle from XBTOS Main vault (see Settlement SOP)

**Key Principle:**
- **Rule for rollover:** No capital needed to flow via Obligate (unlike new bond launch)
- **Non-rolling-over bondholders:** Lago does OTC trade to cover that portion (purchases their tokens)
- Minted tokens MUST be moved to XBTOS workspace before settlement can occur

---

### **Step 4: Processing Non-Rolling-Over Bondholders**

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

### **Rollover Communication Protocol**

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

### **Stablehouse Processing for Rollover**

**Video Walkthrough:** [Google Drive Link](https://drive.google.com/file/d/1-11-rD36jNAP3RgzJiB8xl1QsszMIyU7/view?usp=drive-slack&ts=686e8691)

**Key Steps:**
1. **Coupon payment process:** Same as regular coupon payment (Step 1 above)
2. **Non-rolling-over bondholders:** Principal redemption via OTC trade (Step 2)
3. **Rolling-over bondholders:** Intact, continue with new bond (coupon payments with new bond)

**Settlement Timeline:**
- Settlement happens **next business day** after bond maturity
- Non-rolling-over bondholders receive USDC principal
- Rolling-over bondholders continue with new bond

---

### **Rollover Checklist**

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

# ⬥ Circle API Integration (USDC Conversion)

## **Paul's USDC Conversion Process**

**Need:**
- Convert USDC Polygon → USDC Ethereum
- Required for transferring USDC between different blockchain networks

**Current Process (Manual):**
1. Send USDC Polygon to Circle via Fireblocks
2. Go to Circle website (external UI)
3. Withdraw USDC Ethereum from Circle
4. Send to target Fireblocks vault (e.g., omnibus on warm workspace)

**Desired Process (API Integration - "Tap Update"):**
1. Use Circle API within Fireblocks (no external UI needed)
2. Convert USDC Polygon → USDC Ethereum directly in Fireblocks
3. Centralize all operations within Fireblocks interface

**Status:**
- **Outstanding Item:** Augusto needs to update "tap" (Circle API integration)
- **Current Workaround:** Paul uses Circle website manually
- **Impact:** Convenience only (not a blocker)
- **Benefit:** Faster, centralized workflow (no need to leave Fireblocks)

**Technical Note:**
- Still requires blockchain transactions (fees apply)
- No difference in terms of cost savings
- Only benefit is convenience (centralizing in Fireblocks)

---

# ⬥ Settlement Process (Bond Maturity Without Rollover)

## **When Bond Matures and Customer Doesn't Roll Over**

**Process:**
1. Bond matures (expiration date reached)
2. Customer decides NOT to roll over to new bond
3. Paul executes OTC trade:
   - **Customer gives:** Old bonds (expired)
   - **Customer receives:** Initial capital (USDC)
4. Trade is recorded in settlements

**Example (from transcript):**
- Daniel and Augusto had bonds that matured
- No rollover, so Paul executed 2 separate OTC trades
- Sold them old bonds for their initial capital
- Represented the "USDC bond exchange"

**Settlement Workflow:**
- OTC trades are lumped into batch settlement with Cumberland
- All interdependent trades in batch must be completed together
- Individual client accounts cannot be fulfilled until entire batch settles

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

## **Access Requirements: Lago Stablehouse Portfolio**

**Required Access:**
- Lago Stablehouse portfolio ([app.stablehouse.com/portfolio](https://app.stablehouse.com/portfolio))

**Approval Required From:**
- **Nico Genechesi** (Stablehouse/XBTO executive)

**Access Purpose:**
- Send bond tokens to Stablehouse Pro Trading wallet
- Verify USD/USDC receipts from Stablehouse
- Execute secondary market settlements

**Key Principle:**
- Limited access (not all Ops team members have Lago portfolio access)
- Request access from Nico Genechesi if needed for settlement operations

---

## **Troubleshooting: Bonds Not Available for Settlement**

**Problem:** Specified bonds not available in XBTOS Main vault for settlement transfer

**Most Likely Cause:** **Token minting was not moved into XBTOS FB workspace**

**Solution:**
1. Check if tokens are still in **XBTOI Obligate vault** (not yet moved to XBTOS)
2. See [Token Minting](Bond%20Roll%20Over%20process%202299a0d59e4980449691d487ef6140ce.md) section
3. **Ops must move tokens:** XBTOI Obligate vault → XBTOS Main vault
4. After move, bonds will be available for settlement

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

# ⬥ Expired Bonds (Archive Process)

## **What Happens to Expired Bonds**

**Current State:**
- Expired bonds remain in XBTOI workspace (specifically in a vault)
- Bonds are worthless after expiration
- Bonds create "noise" (clutter) in operational vaults
- No plan to burn them

**Cleanup Process:**
- **Archive Vault:** XBTO S archive vault exists within XBTOI workspace
- **Agreed Protocol:** Move expired bonds to archive vault
- **Status:** Not being consistently executed (needs operational discipline)

**Action Item:**
- Diana to run cleanup exercise to move expired bonds to archive vault
- Good housekeeping to separate active bonds from expired bonds

---

# ⬥ Fireblocks Approver Access

## **Outstanding Item**

**Need:**
- Paul and Dan require Fireblocks approver access
- Currently, John must approve Paul's transactions manually

**Status:**
- Request sent to John for approval
- No response received yet
- Blocking Paul's ability to approve transactions independently

**Context:**
- John had to approve one of Paul's approvals manually
- If John wants process to run smoothly, Paul, Dan, and Diana should have approver access

---

# ⬥ Talos Configuration (Bond Issuance)

## **Configuration for New Bonds**

**When New Bond is Issued:**
1. **Augusto configures:**
   - Add bond to Talos
   - Configure receiving wallets on Lago (in Fireblocks)
   - Enable fiat pair (USD, USDC) for customers to buy bonds

2. **What NOT to Configure:**
   - **Payment tokens:** NOT configured in Talos (only in Fireblocks)
   - Payment tokens are operational tokens, not customer-facing

**Timing:**
- Configuration happens AFTER initial bond issuance
- Enables customers to buy bonds on Stablehouse using USD/USDC

---

# ⬥ Exception Scenario: Primary Market Investor Participation

## **Overview: Alternative Bond Subscription Model**

**Standard Model (Documented Above):**
- **Lago** owns 100% of bonds in primary market
- Customers buy bonds from Lago in **secondary market** via Stablehouse

**Exception Model (This Section):**
- **Both investors AND Lago** participate in primary market
- Instead of Lago fronting all capital, investors also subscribe directly to bonds
- Lago still acts as operational conduit (XBTOI) but doesn't own 100% of bonds

**Why Exception:**
- Standard model requires Lago to collate full capital (e.g., $5M)
- Exception model allows investors to participate from start (split ownership)
- Reduces Lago's capital requirements
- Investors get direct primary market access (not just secondary market)

**Note:** This is a **rare exception**. Most bonds follow standard model (Lago-only primary, customer secondary).

---

## **Capital Collation Procedure (Exception Model)**

**Scenario:** FAR (investor) wants to participate in primary market with $250K investment

**Workflow:**

**Step 1: FAR Converts to USDC**
- FAR converts $250K fiat → USDC

**Step 2: FAR Lends to Lago**
- **Lender:** FAR
- **Borrower:** Lago
- **Amount:** $250K USDC
- **Interest Rate:** 0% (temporary loan for bond subscription)

**Step 3: Lago Lends to Bond Issuer**
- **Lender:** Lago
- **Borrower:** Bond Issuer (e.g., BDAir, Agro Refiner)
- **Amount:** $250K USDC
- **Interest Rate:** 0%
- **Purpose:** Provide temporary capital for bond minting

**Step 4: Legal Prepares Loan Agreement**
- **Agreement:** FAR (Lender) ↔ Lago (Borrower)
- **Terms:** 0% loan, repayment via bond tokens

**Step 5: Lago Mints New Tokens**
- Lago uses borrowed $250K + Lago's own money (Alhou sources funding)
- Subscribes to bond on Obligate platform
- Receives bond tokens in XBTOI Obligate vault

**Step 6: Bond Issuer Repays Lago**
- Bond issuer (BDAir) repays $250K back to Lago
- Repayment comes from bond subscription proceeds

**Step 7: Lago Sends Bond Tokens to FAR (Albo)**
- Lago sends portion of bond tokens to FAR as loan repayment
- FAR now owns bond tokens (primary market participation)
- Tokens represent FAR's $250K investment

**Key Principle:**
- Temporary loan structure allows investors to participate in primary market
- Lago still acts as operational conduit (XBTOI subscription) but doesn't own 100% of bonds
- Investor (FAR) ends up with bond tokens directly (not via secondary market)

---

## **Exception Model: Bond Launch Timeline**

**Similar to standard model but with investor participation:**

### **T-5 (Launch Prep)**

**Alhou (XBTO Finance):**
- Collate capital (obtain internal approvals)
- Coordinate with investors (e.g., FAR) who want primary market access
- **Note:** Not needed for rolling into new bond issuance (no capital flow for rollover)

---

### **T-4 (Launch Prep)**

**Kim (XBTO Ops):**
- Reach out to Obligate on Telegram for new fact sheet
- Information needed for marketing and pre-configuration:
  - Internal code (derived from UTC time from Obligate)
  - Customer ticker (derived from UTC time)
  - Amount, Yield %, CCY (USDC), Tenor, Coupon frequency, Denomination, Type, Blockchain
  - Bookbuilding deadline (not needed for rollover)
  - Issue date

**Augusto (Stablehouse CTO):**
- Start coding after receipt of new fact sheet

**Bond Issuer:**
- Create bond order in Obligate platform

---

### **T-2 (Launch Prep)**

**Alhou (Lago/XBTOS):**
- Subscribe to bond order
- **Note:** Not needed for rollover (no subscription payment for rollover)

**Obligate:**
- Provides smart contract address via Telegram

**Augusto (Stablehouse CTO):**
1. Whitelist contract address on Stablehouse for XBTOI
   - **Obligate limitation:** Only 1 day to subscribe (otherwise need to redo whitelisting)
   - **Question:** Can Obligate extend to 1 week payment window?
2. Whitelist contract address for contract call (smart contract)
3. Whitelist smart contract to connect XBTO FB workspace (opens payment window)
4. Update whitelisting wallet addresses on XBTOS, XBTOI, and Stablehouse FB workspaces

**Alhou (Lago/XBTOS):**
- Pays bond order (combined Lago + investor capital)
- **Note:** Not needed for rollover
- After payment, Stablehouse platform can sell tokens (subject to Talos setup)

**Obligate:**
- Sends tokens to connected XBTO FB workspace (XBTOI Obligate vault)

**Alhou (XBTO Ops):**
1. Move tokens from XBTOI Obligate vault → XBTOS Main vault (Lago's portion)
2. Send investor's portion of tokens to investor wallet (e.g., FAR/Albo)
3. Confirm receipt of funds from XBTOS

**Augusto (Stablehouse CTO):**
- Request Talos to add new token (whitelisting step reveals token name)

**Kim (XBTO Ops):**
- Update FinX spreadsheet (may move earlier after Augusto reviews file)

---

### **T (Launch Day)**

**Talos:**
- Confirms token configured on Talos platform

**Augusto (Stablehouse CTO):**
1. Upload updated spreadsheet to FinX via Python
2. Add token on Talos platform
3. Update internal-FX
4. Insert price of token
5. Enable token
6. Conduct test trade for flow validation

**Paul (Stablehouse Trader):**
- Enable trading in Talos

**Daniela (XBTO Marketing):**
- Circulate fact sheet to Marketing and Design Team
- Post in Slack **#prj-mktg-tokenization** once token listed

**Paul (Stablehouse Ops):**
- Update [Corporate Bond Spreadsheet](https://docs.google.com/spreadsheets/d/1jUMmf7noJqLVBhiqriZmiWdljZRFSsvB/edit?gid=1558265186#gid=1558265186)

---

## **Exception Model: Coupon Payments**

**Process:** Same as standard model (Steps 1-10 documented in Coupon Payment Detailed Operational Workflow section)

**Key Steps (Summary):**
1. Bond issuer deposits USD → Stablehouse account
2. Bond issuer trades USD → USDC Polygon
3. Bond issuer withdraws USDC to Obligate address
4. Obligate creates payment tokens
5. Obligate deposits payment tokens into address with bond token
6. Paul (XBTO/Stablehouse) exchanges payment tokens for USDC (whitelisting required)
7. Obligate deposits USDC into address with bond token
8. Paul transfers USDC to Stablehouse
9. Paul (Stablehouse) distributes USDC via "kit" based on token ownership ("as of date")
10. Daniel R (Stablehouse) sends email to customer about coupon payment

**No Difference:** Coupon payment process is identical for exception model (investor ownership doesn't change operational workflow)

---

## **Exception Model: Bond Maturity**

**Timeline:** M = Maturity date

### **M-10 (Pre-Maturity)**

**Kim (XBTO BD):**
- Discuss with bond issuer: Will they roll maturing bond into new issuance?
- If NOT rolling: Bond issuer should prepare to fund principal redemption
- **Initiated by:** Business Development team

---

### **Bond Maturity with New Issuance (Rollover)**

#### **M-7 (Customer Rollover Decisions)**

**Daniel R (Stablehouse Customer Service):**
1. Send notice to customers asking if they want to participate in new issuance
2. Track which customers want to roll over vs. redeem

#### **M-4 (Legal & Technical Prep)**

**Kim (Stablehouse Ops):**
- Ensure XBTO legal agreement signed with Obligate

**Obligate:**
- Start process to issue new bond token

**Team:**
- Start "Adding tokenized bond steps" (T-5 to T launch timeline above)

**New Bond Naming Convention (Rollover):**
- Everything identical to current bond EXCEPT issuance date and expiration
- **Internal code format:** `<Four letter issuer>_<duration in months>MBND<UTC expiration date>`
  - Example: `AGRO_12MBND11JUL26` (annual bond)
- **Public code format:** `<Four letter issuer> <interest percentage> <UTC expiration date>`
  - Example: `AGRO 115 11JUL26`

#### **M-1 (Trading Halt)**

**Paul (Stablehouse Trader):**
1. Stop all trading capabilities for token/bond
2. Set price to par

#### **M (Maturity Day)**

**Team:**
- Complete "Adding tokenized bond steps" (launch timeline)

**For Customers NOT Rolling Over:**
1. **Paul (Stablehouse Trader):** Place OTC trade for maturing bond token → USDC
2. **Paul (Stablehouse Ops):** Trade settled during Stablehouse settlement process
3. **Daniel R (Stablehouse CS):** Send email to customer notifying return of principal

#### **M+1 (Settlement for Rollover Customers - Before 9AM EST / 1AM UTC)**

**For Customers Rolling Over:**
- **Two trades per participant/customer** (both in same settlement window):
  1. **Paul (Stablehouse Trader):** OTC trade for maturing bond token → USDC
  2. **Paul (Stablehouse Trader):** OTC trade for USDC → new bond token
- **Paul (Stablehouse Ops):** Settle trades during Stablehouse settlement process
- **Paul (Stablehouse Ops):** Update price of maturing tokens to 0
- **Daniel R (Stablehouse CS):** Send email to customer notifying rollover to new bond
- **Paul (Stablehouse Ops):** Update [Corporate Bond Spreadsheet](https://docs.google.com/spreadsheets/d/1jUMmf7noJqLVBhiqriZmiWdljZRFSsvB/edit?gid=1558265186#gid=1558265186)

---

## **JIRA Naming Convention (Exception Model)**

**Bond Issuance:**
- Format: `Bond [AGRO_24MBND21NOV26] Issuance **Initiate New Bond Checklist`

**Coupon Payments:**
- Format: `Bond [AGRO_24MBND21NOV26] Coupon Payment #1 - 19Feb25 **Add Coupon Payment checklist template`
- Format: `Bond [AGRO_24MBND21NOV26] Coupon Payment #2 - 20May25 **Add Coupon Payment checklist`

**Bond Maturity:**
- Format: `Bond [AGRO_24MBND21NOV26] Maturity **Initiate Final Bond Checklist`

---

## **Key Differences: Standard vs. Exception Model**

| **Aspect** | **Standard Model** | **Exception Model** |
|---|---|---|
| **Primary Market** | Lago owns 100% | Investors + Lago split ownership |
| **Capital Requirement** | Lago fronts full amount (e.g., $5M) | Reduced Lago capital (e.g., $3M if investor pays $2M) |
| **Investor Access** | Secondary market only (buy from Lago) | Primary market participation (direct subscription) |
| **Loan Structure** | May borrow to fund (Loan #468, #412 examples) | Investor lends to Lago, Lago lends to issuer |
| **Operational Flow** | Same (XBTOI conduit) | Same (XBTOI conduit) |
| **Coupon Payments** | Same workflow | Same workflow |
| **Bond Maturity** | Lago handles all rollover/redemption | Both Lago and investor handle rollover/redemption |

**Key Insight:**
- Exception model is **operationally similar** to standard model
- Main difference is **ownership structure** (split vs. Lago-only)
- XBTOI still acts as operational conduit in both cases

---

# ⬥ Key Principles & Distinctions

## **Lago vs. Customers**

**Lago:**
- Sole bondholder (primary market subscriber)
- Owns 100% of bonds
- Receives coupon payments from issuer
- Acts as liquidity provider for secondary market

**Customers:**
- Buy bonds from Lago (not from issuer)
- Trade on secondary market (Stablehouse)
- Receive USDC when selling bonds back to Lago
- Do NOT subscribe to bonds directly

## **XBTOI vs. Lago**

**XBTOI (XBTOI):**
- Operational conduit (contract holder with Obligate)
- Receives bonds and USDC initially
- Transfers bonds and USDC to Lago
- Licensing-related requirement

**Lago:**
- Final destination for bonds and USDC
- Distributes USDC to customers
- Family office (not licensed to sell digital assets)

## **Obligate vs. Issuer**

**Obligate:**
- Smart contract technology partner (NOT the issuer)
- Creates smart contract infrastructure
- Holds USDC for coupon payments
- Issues payment tokens

**Issuer (e.g., Agro, Bermuda Air):**
- Entity raising capital
- Issues the bond (borrows money)
- Pays coupon payments (interest)
- Pays back principal at maturity

---

# ⬥ Quick Reference

**Key Workspaces:**
- **XBTOI Workspace:** Operational conduit (contract holder)
- **Lago Workspace:** Final destination (bondholder)
- **Bermuda Workspace:** Customers who bought bonds in Bermuda
- **UAE Workspace:** Customers who bought bonds in UAE
- **XBTO S Archive Vault:** Archive vault for expired bonds

**Key Tools:**
- **Fireblocks:** Wallet management, USDC transfers
- **Talos:** Bond configuration, fiat pair enablement
- **Circle:** USDC conversion (Polygon ↔ Ethereum)
- **Obligate:** Smart contract platform
- **Stablehouse:** Secondary market platform

**Key Personnel:**
- **Paul:** Coupon and maturity process owner
- **Augusto:** Talos configuration, Fireblocks setup
- **Diana:** Operational support, settlement coordination
- **Dan:** FinOps lead, process oversight
- **John:** Fireblocks approval authority

---

**Source:** `Augusto _ Paul - bond overview - 2025_10_21 18_55 GMT+04_00 - Recording.md`

