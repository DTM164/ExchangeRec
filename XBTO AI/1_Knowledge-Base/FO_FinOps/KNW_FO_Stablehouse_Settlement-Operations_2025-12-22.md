---
Type: KNW
Department: FO_FinOps
Entity: Stablehouse
Topic: Settlement Operations
Description: Comprehensive guide to Stablehouse daily settlement process, including fund collection, LP transfers, clearing transfers, and operational workflows
Last-Updated: 2025-12-22
Status: Active
---

**Stablehouse Settlement Operations**

# ⬥ Overview

**Purpose:** Document the complete daily settlement process for Stablehouse platform, including fund collection from clients, transfers to liquidity providers (LPs), receipt of funds from LPs, and clearing transfers back to clients.

**Key Systems:**
- **Fireblocks:** Wallet management, transaction approval, multi-signature workflows
- **Stablehouse Admin Portal:** Settlement page, ledger booking, transaction identification
- **EDB Bank:** USD wires for Cumberland and Circle
- **Zand Bank:** AED wires for Aquanow
- **BCB Bank:** EUR and GBP wires for Cumberland
- **Crypto.com:** Exchange for buying BTC when short on inventory
- **Talos:** LP price aggregation and spread calculation

**Core Principle:** Settlement is a daily process that collects client funds, transfers to LPs, receives LP funds, and clears funds back to clients. Target completion time: Under 4 hours.

**Frequency:** Once per day (typically after 12:00 PM UTC / 4:00 PM Bermuda time)

---

# ⬥ Settlement Process Overview

## **Settlement Cycle**

**Timing:**
- **Creation Time:** 12:00 PM UTC (4:00 PM Bermuda time)
- **Settlement Period:** Last 144 hours (6 days) of trades
- **Target Completion:** Under 4 hours (internal KPI)
- **Typical Duration:** 2-3 hours (can vary based on approvals, network speed, LP delays)

**Key Dates:**
- **Last Creation Day:** December 11 (example from transcript)
- **Settlement Date:** December 15 (example from transcript)
- **Value Date for Wires:** Next day (December 16 for wires sent on December 15)

**Settlement Window:**
- **If trades on Friday:** 3-day period (Friday, Saturday, Sunday)
- **If no trades on Friday:** 4-day period (Thursday through Sunday)
- **Weekend Trades:** Included in next settlement cycle

---

## **Settlement Steps (High-Level)**

**Step 1: Fund Collection**
- Collect crypto from client omnibus wallet (trading deposit vault) to settlement wallet
- Update USD ledger (instantaneous, no crypto transfer)

**Step 2: Send Fiat to LP**
- Book wire transfer on ledger
- Submit wire for approval (Shane submits, Paul/John approves)
- Wire sent to LP (Cumberland, Circle, Aquanow)

**Step 3: Send Crypto to LP**
- Send crypto (ETH, BTC, etc.) to LP whitelisted address
- Multi-signature approval required (Luigi, Shane, John, George, Ricardo)
- Transaction goes through KYT (Know Your Transaction) screening

**Step 4: Receive Funds from LP**
- Receive fiat wires from LP (next day value date)
- Receive crypto from LP
- Identify unidentified transactions and assign to LP

**Step 5: Create Clearing Transfers**
- Send funds back to clients (crypto and fiat)
- Create blockchain transactions for crypto
- Ledger updates automatically for fiat (EUR, USD)

**Step 6: Settlement Complete**
- All steps green → Settlement complete
- Manual Excel accounting update (credit line borrowings, etc.)

---

# ⬥ Step 1: Fund Collection

## **Process Overview**

**Purpose:** Collect funds from client omnibus wallet (trading deposit vault) to settlement wallet.

**Wallets:**
- **Source:** Client omnibus wallet (trading deposit vault) on Fireblocks (warm workspace)
- **Destination:** Settlement wallet on Fireblocks

**Currency Types:**
- **Crypto (ETH, BTC, etc.):** Requires blockchain transaction, multi-signature approval
- **USD:** Ledger update only (instantaneous, no crypto transfer)

---

## **Crypto Collection Workflow**

**Process:**
1. **Create Transaction:** On Stablehouse Admin Portal settlement page, create collection transfer
2. **Fireblocks Notification:** Receive notification on phone for approval
3. **Multi-Signature Approval:** 
   - First approver: Luigi, George, or Ricardo (based on time zone)
   - Second approver: Paul (signs after first approval)
4. **Transaction Broadcast:** Once approved, transaction broadcast to blockchain
5. **Confirmation:** Transaction hash appears, status changes from yellow (created) to green (confirmed)
6. **Network Confirmations:** Wait for blockchain confirmations (typically 5-15 minutes)

**Key Details:**
- **Example:** 0.36008 ETH from trading deposit vault to settlement wallet
- **Status Colors:** Yellow = created, Green = confirmed
- **Hash Generation:** Hash appears when transaction is broadcast (not when created)
- **Network Time:** Depends on blockchain (ETH typically faster than BTC)

**Approval Workflow:**
- **Request Approval:** Post on Slack group with screenshot (from Fireblocks or Admin Portal)
- **Approval Time:** Typically 5-15 minutes (depends on approver availability)
- **Signing:** Paul signs after first approval received
- **Confirmation:** Transaction hash appears, then network confirmations

---

## **Fiat Collection (USD Ledger Update)**

**Process:**
- **USD Collection:** Ledger update only (no crypto transfer)
- **Timing:** Instantaneous (no network delay)
- **Status:** Shows as complete immediately

**Key Principle:** USD is ledger-only, no blockchain transaction required.

---

# ⬥ Step 2: Send Fiat to LP

## **Process Overview**

**Purpose:** Send fiat wire transfers to liquidity providers (LPs) for settlement.

**LPs and Banks:**
- **Cumberland (USD):** EDB Bank
- **Circle (USD):** EDB Bank
- **Cumberland (EUR):** BCB Bank
- **Cumberland (GBP):** BCB Bank
- **Aquanow (AED):** Zand Bank

**Key Principle:** Bank selection is by currency, not by LP. EDB for USD, BCB for EUR/GBP, Zand for AED.

---

## **Wire Transfer Workflow**

**Process:**
1. **Book on Ledger:** Create fiat withdrawal on settlement page (this is booking, not actual wire)
2. **Amount Calculation:** 
   - Take total amount to send to LP
   - Round to 2 decimal places (e.g., 3074.31 → 31)
   - Add $35 USD fixed banking wire fee (if sender bears fee)
3. **Submit Wire:** Shane (financial controller) submits wire on bank portal
4. **Approve Wire:** Paul or John approves wire on bank portal (authorization)
5. **Wire Sent:** Wire sent to LP (value date = next day)
6. **Mark Complete:** Approver marks wire as "complete" on ledger (manual step, independent from bank wire)

**Key Details:**
- **Booking vs. Actual Wire:** Booking on ledger is separate from actual bank wire
- **Wire Fee:** $35 USD fixed fee (if sender bears fee, full amount reaches LP)
- **Value Date:** Next day (e.g., wire sent December 15 → arrives December 16 at 12:30 PM)
- **Reference Code:** Each LP has reference code (e.g., Cumberland EUR/USD reference code)
- **Reason for Payment:** "Other" (BCB has "Settlements" option, EDB does not)

**Approval Workflow:**
- **Submitter:** Shane submits wire on bank portal
- **Approver:** Paul or John approves on bank portal (cannot approve own wire - control check)
- **Notification:** Shane notifies Paul: "Hi Paul, I submitted two USD wires for review"
- **Approval Process:** Paul goes to bank portal → Authorizations → Approves wire
- **Verification:** Check amount, reference code, beneficiary details
- **Mark Complete:** Approver marks wire as "complete" on ledger (manual step)

**Key Principle:** Wire booking on ledger and actual bank wire are independent processes. Both must be completed for settlement.

---

## **Aquanow Fiat Transfer (Special Case)**

**Difference from Cumberland:**
- **Cumberland:** Send wire directly to Cumberland account
- **Aquanow:** Request withdrawal on Aquanow platform (they send wire from their Zand account to our Zand account)

**Process:**
1. **Book on Ledger:** Create fiat withdrawal on settlement page (AED to Aquanow)
2. **Request on Aquanow:** Request fiat withdrawal on Aquanow platform
3. **Aquanow Sends Wire:** Aquanow sends wire from their Zand account to our Zand account
4. **Receive Wire:** Receive wire on our Zand account
5. **Mark Complete:** Mark as complete on ledger

**Key Principle:** Aquanow uses platform-based withdrawal requests, not direct wire transfers.

---

# ⬥ Step 3: Send Crypto to LP

## **Process Overview**

**Purpose:** Send crypto (ETH, BTC, etc.) to liquidity provider (LP) whitelisted addresses.

**LPs:**
- **Cumberland:** Receives ETH, sends BTC, EUR, USD
- **Circle:** Receives USD, sends USDC (via Circle-Fireblocks API)
- **Aquanow:** Receives crypto, sends AED

**Key Principle:** All LP addresses are whitelisted in Fireblocks for security.

---

## **Crypto Transfer Workflow**

**Process:**
1. **Create Transfer:** On settlement page, create crypto transfer to LP
2. **Whitelisted Address:** LP address is whitelisted (pre-approved)
3. **Review and Submit:** Review transfer details, submit
4. **Fireblocks Approval:** Multi-signature approval required
5. **Approval Request:** Post on Slack group with screenshot
6. **First Approval:** Luigi, Shane, John, George, or Ricardo approves
7. **Paul Signs:** Paul signs after first approval
8. **Transaction Broadcast:** Transaction hash appears
9. **Network Confirmations:** Wait for blockchain confirmations
10. **Status Update:** Status changes from yellow (created) to green (confirmed)

**Key Details:**
- **Example:** ETH sent to Cumberland (0.36008 ETH)
- **Approval Time:** Typically 5-15 minutes (depends on approver availability)
- **Network Time:** ETH typically 5-15 minutes, BTC can take longer
- **KYT Screening:** All transactions go through KYT (Know Your Transaction) screening (brief period)

**Multi-Signature Approvers:**
- **ETH Settlement → Cumberland:** Shane, John, Luigi (any one can approve)
- **USDC Credit Line → Crypto.com:** George, Luigi, Ricardo (any one can approve)
- **BTC Credit Line → Settlement:** John, Shane, Luigi (any one can approve)

**Approval Workflow:**
- **Request:** Post on Slack: "Hi Luigi, can you approve this transaction please?"
- **Screenshot:** Include screenshot from Fireblocks or Admin Portal (focus on specific transaction)
- **Approval:** Approver receives notification on phone, approves
- **Signing:** Paul signs after approval received
- **Confirmation:** Transaction hash appears, then network confirmations

**Key Principle:** Crypto transfers require multi-signature approval and network confirmations, creating time delays in settlement process.

---

# ⬥ Step 4: Receive Funds from LP

## **Process Overview**

**Purpose:** Receive fiat wires and crypto from liquidity providers (LPs) for settlement.

**Receipt Types:**
- **Fiat Wires:** USD, EUR, GBP, AED (value date = next day)
- **Crypto:** BTC, ETH, USDC (network confirmations required)

**Key Principle:** Must receive all funds from LP before creating clearing transfers.

---

## **Fiat Wire Receipt**

**Process:**
1. **LP Notification:** LP sends email notification (e.g., Cumberland: "We have BTC, ETH, EUR, USD. We are receiving ETH and USD. We are sending 0.22 BTC and EUR")
2. **Book on Ledger:** Manually book fiat deposit on ledger (e.g., EUR from Cumberland)
3. **Wire Arrival:** Wire arrives next day (value date)
4. **Verification:** Verify amount, reference code, beneficiary details
5. **Mark Complete:** Mark as complete on ledger

**Key Details:**
- **Value Date:** Next day (e.g., wire sent December 15 → arrives December 16)
- **EUR Auto-Update:** EUR ledger may auto-update due to previous large EUR transfer (Cumberland-specific)
- **Manual Booking:** Still book manually for consistency (even if auto-updates)

**LP Notifications:**
- **Cumberland:** Email notification with details (receiving/sending amounts)
- **Timing:** Typically 6+ minutes after settlement creation
- **Content:** Lists all currencies being received and sent

---

## **Crypto Receipt & Identification**

**Process:**
1. **Transaction Arrives:** Crypto transaction arrives on Fireblocks
2. **Unidentified Transaction:** Transaction appears in "Unidentified Transactions" section
3. **Identify Transaction:** Assign transaction to LP (e.g., "Assign to Cumberland")
4. **Status Update:** Transaction status changes to identified
5. **Settlement Update:** Settlement page shows transaction as received

**Key Details:**
- **Unidentified Transactions:** All incoming crypto transactions appear here first
- **Identification:** Must manually identify and assign to LP
- **Example:** BTC from credit line → Identify as Cumberland (even though sent from credit line, assign to Cumberland for settlement)
- **Status Colors:** Unidentified = yellow, Identified = green

**Credit Line Transactions:**
- **Scenario:** BTC shortage → Buy BTC on Crypto.com → Withdraw to credit line → Send to settlement
- **Identification:** Even though sent from credit line, identify as LP (Cumberland) for settlement purposes
- **Accounting:** Manually track credit line borrowings in Excel (date borrowed, date returned)

**Key Principle:** All incoming crypto transactions must be identified and assigned to LP before settlement can complete.

---

# ⬥ Step 5: Create Clearing Transfers

## **Process Overview**

**Purpose:** Send funds back to clients (crypto and fiat) after receiving funds from LP.

**Clearing Transfer Types:**
- **Crypto (BTC, ETH, etc.):** Requires blockchain transaction, multi-signature approval
- **Fiat (EUR, USD, etc.):** Ledger update only (automatic, no manual step)

**Key Principle:** Clearing transfers return client funds after LP settlement is complete.

---

## **Clearing Transfer Workflow**

**Process:**
1. **All Steps Green:** Ensure all previous steps are complete (funds collected, sent to LP, received from LP)
2. **Create Clearing Transfers:** On settlement page, create clearing transfers
3. **Crypto Clearing:** Create blockchain transaction for crypto (BTC, ETH, etc.)
4. **Fiat Clearing:** Ledger updates automatically for fiat (EUR, USD, etc.)
5. **Approval:** Multi-signature approval required for crypto
6. **Transaction Broadcast:** Transaction hash appears
7. **Network Confirmations:** Wait for blockchain confirmations
8. **Settlement Complete:** Once confirmed, settlement shows as complete

**Key Details:**
- **Crypto Example:** BTC sent back to client (requires blockchain transaction)
- **Fiat Example:** EUR sent back to client (ledger updates automatically)
- **Gas Priority:** Can set high gas priority for faster confirmation
- **Confirmation Time:** Typically 5-10 minutes (can vary based on network congestion)

**Approval Workflow:**
- **Create Transaction:** Create blockchain transaction on settlement page
- **Phone Notification:** Receive notification on phone
- **Approve:** Approve transaction on phone (Paul signs)
- **Transaction Hash:** Hash appears when transaction broadcast
- **Network Confirmations:** Wait for confirmations (5-10 minutes typically)
- **Status Update:** Status changes from yellow (created) to green (confirmed)

**Key Principle:** Clearing transfers are the final step before settlement completion. Crypto requires blockchain transaction, fiat updates automatically.

---

# ⬥ BTC Shortage Resolution

## **Problem Scenario**

**Issue:** Settlement requires more BTC than available in settlement wallet.

**Example from Transcript:**
- **Need:** 0.22 BTC
- **Have:** 0.17 BTC
- **Shortage:** 0.05 BTC (need to buy ~5,000 USDC worth of BTC)

**Key Principle:** When short on crypto inventory, must buy from exchange (Crypto.com) and withdraw to credit line, then send to settlement.

---

## **BTC Shortage Resolution Workflow**

**Process:**
1. **Identify Shortage:** Check settlement wallet balance vs. required amount
2. **Calculate Amount Needed:** Determine how much BTC to buy (e.g., 0.05 BTC = ~5,000 USDC)
3. **Send USDC to Crypto.com:** 
   - Send USDC from credit line to Crypto.com
   - Multi-signature approval required (George, Luigi, Ricardo)
   - Network time: 5-10 minutes
4. **Buy BTC on Crypto.com:**
   - Log into Crypto.com (Stablehouse account, 2FA via OnePassword)
   - Trade USDC for BTC (market order)
   - Order fills immediately
5. **Withdraw BTC to Credit Line:**
   - Withdraw BTC from Crypto.com to credit line wallet address (whitelisted)
   - 2FA required (OnePassword)
   - Processing time: 7-15 minutes
6. **Send BTC from Credit Line to Settlement:**
   - Send BTC from credit line to settlement wallet
   - Multi-signature approval required (John, Shane, Luigi)
   - High gas priority for faster confirmation
   - Network time: 5-10 minutes
7. **Identify Transaction:** Assign BTC transaction to LP (Cumberland) for settlement
8. **Accounting:** Manually track credit line borrowing in Excel (date borrowed, date returned)

**Key Details:**
- **Exchange:** Crypto.com (Stablehouse account, 2FA via OnePassword)
- **Trading Pair:** USDC → BTC (market order)
- **Withdrawal Address:** Credit line wallet address (whitelisted on Crypto.com)
- **Gas Priority:** Set high priority for faster confirmation
- **Accounting:** Track in Excel: "0.22 BTC borrowed on December 15, returned on December 16"

**Timing:**
- **USDC Transfer:** 5-10 minutes
- **BTC Purchase:** Immediate (market order)
- **BTC Withdrawal:** 7-15 minutes
- **BTC Transfer to Settlement:** 5-10 minutes
- **Total Time:** ~20-40 minutes (can delay settlement)

**Key Principle:** BTC shortage resolution adds 20-40 minutes to settlement time. Must buy from exchange, withdraw to credit line, then send to settlement.

---

# ⬥ Spread Calculations

## **Spread Structure**

**Components:**
- **Stablehouse Spread:** Fixed charge per trading pair (e.g., 40 bps for most pairs)
- **LP Spread:** Additional charge from liquidity provider (e.g., 20 bps from Cumberland)
- **Total Customer Spread:** Stablehouse + LP (e.g., 40 + 20 = 60 bps)

**Key Principle:** Customer sees total spread (Stablehouse + LP), but Stablehouse only receives Stablehouse portion.

---

## **Spread Rates**

**Standard Spreads (Post-July 2024):**
- **Most Pairs (Crypto-to-Fiat, Crypto-to-Crypto):** 40 basis points (bps) for bid and offer
- **Stablecoin Pairs:** 10 basis points (bps) for stablecoin-to-fiat or stablecoin-to-stablecoin
  - **Stablecoins:** USDC (Ethereum and Polygon), USDT, EURC
  - **Fiats:** USD, EUR
  - **Pairs:** USDC/USD, USDC/EUR, USDT/USD, EURC/EUR, USDC/USDT, etc.

**Bond Spreads:**
- **Bond Pairs:** Different rates (restricted fees, client-specific)
- **Example:** UCO bond pairs have different pricing rules

**Key Principle:** 40 bps for most pairs, 10 bps for stablecoin pairs. Bond pairs have separate pricing.

---

## **Spread Calculation Formula**

**Formula:**
```
Stablehouse Spread (bps) = (Stablehouse Price / Customer Price - 1) × 10,000
LP Spread (bps) = (LP Price / Customer Price - 1) × 10,000
Total Spread (bps) = Stablehouse Spread + LP Spread
```

**Example from Transcript:**
- **Customer Price:** 60 bps (what customer sees)
- **Stablehouse Price:** 40 bps (Stablehouse charge)
- **LP Price (Aquanow):** 20 bps (LP charge)
- **Calculation:**
  - Stablehouse: (40 / 60 - 1) × 10,000 = 20 bps (incorrect - should be 40 bps)
  - LP: (20 / 60 - 1) × 10,000 = 20 bps
  - Total: 40 + 20 = 60 bps

**Midpoint Pricing:**
- **Practice:** Use midpoint between bid and offer for customer price
- **Purpose:** Fair pricing for customer trades

**Key Principle:** Spreads are calculated using midpoint pricing and basis point formulas. Customer sees total, Stablehouse receives Stablehouse portion.

---

## **Spread Sources**

**Data Sources:**
- **Talos:** LP price aggregation (shows LP prices, Stablehouse prices, customer prices)
- **Settlement Admin Portal:** Shows customer trade prices
- **Spread Sheet:** Documented spread rates per trading pair

**Key Principle:** Spreads are calculated from Talos data and documented in spread sheet.

---

# ⬥ Operational Systems & Tools

## **Fireblocks**

**Purpose:** Primary wallet management and transaction approval system.

**Key Features:**
- **Multi-Signature Approval:** M-of-N approval required for transactions
- **Whitelisted Addresses:** LP addresses pre-approved for security
- **Transaction Status:** Created → Started → Hash → Confirmed
- **KYT Screening:** All transactions go through Know Your Transaction screening
- **Phone Notifications:** Approvers receive notifications on phone
- **Workspace Management:** Warm workspace for trading deposit vault, settlement wallet, credit line

**Key Workflows:**
- **Approval Requests:** Post on Slack with screenshot, request approval
- **Approval Process:** Approver receives notification, approves on phone
- **Signing:** Paul signs after first approval
- **Transaction Tracking:** Monitor transaction status (yellow → green)

**Key Principle:** Fireblocks is the primary tool for crypto transaction management and approval.

---

## **Stablehouse Admin Portal**

**Purpose:** Settlement page, ledger booking, transaction identification.

**Key Features:**
- **Settlement Page:** Main settlement interface (shows all steps, status colors)
- **Ledger Booking:** Book fiat withdrawals, fiat deposits
- **Transaction Identification:** Identify unidentified crypto transactions
- **Status Tracking:** Yellow (created) → Green (complete)
- **Clearing Transfers:** Create clearing transfers for final step

**Key Workflows:**
- **Fund Collection:** Create collection transfers from client wallet to settlement wallet
- **Fiat Withdrawals:** Book fiat withdrawals to LP (separate from actual bank wire)
- **Crypto Transfers:** Create crypto transfers to LP
- **Transaction Identification:** Assign unidentified transactions to LP
- **Clearing Transfers:** Create clearing transfers back to clients

**Key Principle:** Admin Portal is the central interface for settlement operations and ledger management.

---

## **Bank Portals**

**EDB Bank (USD):**
- **Purpose:** USD wires for Cumberland and Circle
- **Access:** Paul's company email, 2FA
- **Workflow:** Shane submits wire, Paul/John approves
- **Authorization:** Cannot approve own wire (control check)

**BCB Bank (EUR, GBP):**
- **Purpose:** EUR and GBP wires for Cumberland
- **Access:** Company email, 2FA
- **Workflow:** Shane submits wire, Paul/John approves
- **Reason for Payment:** "Settlements" option available

**Zand Bank (AED):**
- **Purpose:** AED wires for Aquanow
- **Access:** Company email, 2FA
- **Workflow:** Shane submits wire, Paul/John approves
- **Special Case:** Aquanow uses platform-based withdrawal requests

**Key Principle:** Bank selection is by currency, not by LP. EDB for USD, BCB for EUR/GBP, Zand for AED.

---

## **Crypto.com**

**Purpose:** Exchange for buying BTC when short on inventory.

**Key Features:**
- **Account:** Stablehouse account (email, 2FA via OnePassword)
- **Trading:** USDC → BTC (market orders)
- **Withdrawal:** BTC to credit line wallet (whitelisted address)
- **Processing Time:** 7-15 minutes for withdrawals

**Key Workflows:**
- **Deposit USDC:** Send USDC from credit line to Crypto.com
- **Buy BTC:** Market order (fills immediately)
- **Withdraw BTC:** Withdraw to credit line wallet (whitelisted)
- **Accounting:** Track credit line borrowings in Excel

**Key Principle:** Crypto.com is used for BTC inventory management when short on settlement requirements.

---

## **Talos**

**Purpose:** LP price aggregation and spread calculation.

**Key Features:**
- **Price Data:** Shows LP prices, Stablehouse prices, customer prices
- **Spread Calculation:** Used to calculate spreads for customer trades
- **LP Integration:** Aggregates prices from multiple LPs (Cumberland, Aquanow, Circle)

**Key Principle:** Talos provides price data for spread calculations and customer trade pricing.

---

## **Slack**

**Purpose:** Communication and approval requests.

**Key Features:**
- **Approval Requests:** Post transaction screenshots, request approvals
- **Notifications:** Team members receive notifications for approval requests
- **Communication:** Coordinate with approvers (Luigi, Shane, John, George, Ricardo)

**Key Principle:** Slack is the primary communication tool for settlement coordination and approval requests.

---

## **Excel (Manual Accounting)**

**Purpose:** Track credit line borrowings and settlement accounting.

**Key Features:**
- **Credit Line Tracking:** Date borrowed, amount, date returned
- **Settlement Accounting:** Manual updates for daily settlements
- **No Export Function:** No export option from Admin Portal, manual entry only

**Key Workflows:**
- **BTC Borrowing:** Track when BTC borrowed from credit line (e.g., "0.22 BTC borrowed on December 15")
- **BTC Return:** Update when BTC returned (e.g., "Returned on December 16")
- **Daily Updates:** Update Excel file after each settlement

**Key Principle:** Excel is used for manual accounting tracking (credit line borrowings, settlement records).

---

# ⬥ Multi-Signature Approval Workflows

## **Approval Requirements**

**M-of-N Approval:**
- **M:** Minimum number of approvals required
- **N:** Total number of approvers
- **Example:** 2-of-5 means 2 approvals required from 5 possible approvers

**Key Principle:** Multi-signature approval provides security and separation of duties.

---

## **Approver Roles**

**Primary Approvers:**
- **Luigi:** France time zone (likely to approve during European hours)
- **Shane:** Bermuda time zone (8:30 AM Bermuda = likely available)
- **John:** US time zone (7:30 AM US = likely available)
- **George:** Available during European hours
- **Ricardo:** Available (may not approve all transaction types)

**Key Principle:** Approver availability depends on time zone and working hours.

---

## **Approval Workflow**

**Process:**
1. **Create Transaction:** Paul creates transaction on Admin Portal or Fireblocks
2. **Request Approval:** Post on Slack with screenshot and transaction details
3. **Approver Notification:** Approver receives notification on phone
4. **First Approval:** First approver approves transaction
5. **Paul Signs:** Paul signs transaction after first approval
6. **Transaction Broadcast:** Transaction hash appears
7. **Network Confirmations:** Wait for blockchain confirmations

**Key Details:**
- **Screenshot:** Include screenshot from Fireblocks or Admin Portal (focus on specific transaction)
- **Notification:** "Hi Luigi, can you approve this transaction please?"
- **Approval Time:** Typically 5-15 minutes (can vary based on approver availability)
- **Follow-Up:** If no approval after 15-30 minutes, follow up or request from another approver

**Key Principle:** Approval workflow requires coordination and communication via Slack. Approvers may be busy or in meetings, causing delays.

---

# ⬥ Spam Transaction Management

## **Spam Transaction Problem**

**Issue:** Constant stream of small spam transactions to Fireblocks addresses.

**Characteristics:**
- **Small Amounts:** Very small amounts (negligible value)
- **Frequency:** Constant stream of transactions
- **Purpose:** Potential address replication attack (try to replicate address, cause panic, trick users into transferring money)

**Key Principle:** Spam transactions are a common issue on public blockchains due to address visibility.

---

## **Spam Transaction Handling**

**Process:**
1. **Identify Spam:** Review transactions, identify spam transactions
2. **Assign to Spam:** Assign transactions to "spam" category on ledger
3. **Daily Review:** Review spam transactions daily (regardless of settlements)
4. **Gas Reserve:** Spam transactions can be used as gas reserve (very negligible amounts)

**Key Details:**
- **Assignment:** Assign to "spam" field on ledger
- **Frequency:** Daily review (not just during settlements)
- **Gas Use:** Can use spam amounts for gas fees (very small amounts)
- **Ledger Tracking:** Track spam transactions on ledger for accounting purposes

**Key Principle:** Spam transactions are assigned to spam category and can be used as gas reserve, but amounts are negligible.

---

# ⬥ Settlement KPI & Performance Tracking

## **Internal KPI**

**Target:** Complete settlement under 4 hours.

**Performance Levels:**
- **Green:** 0-5 instances per month above 4 hours
- **Amber:** 6-10 instances per month above 4 hours
- **Red:** 11+ instances per month above 4 hours

**Reporting:**
- **Frequency:** Monthly KPI report (filled on Friday)
- **Recipient:** John (risk officer)
- **Content:** Settlement history, instances above 4 hours, reasons for delays

**Key Principle:** 4-hour target is internal KPI. Most settlements complete in 2-3 hours, but delays can occur due to approvals, network speed, LP delays.

---

## **Common Delay Reasons**

**1. Approval Delays:**
- **Cause:** Approvers busy, in meetings, different time zones
- **Impact:** 15-30 minute delays per transaction
- **Mitigation:** Multi-task, submit multiple transactions, wait for approvals

**2. Network Delays:**
- **Cause:** Blockchain network congestion (BTC slower than ETH)
- **Impact:** 5-15 minutes per transaction (can be longer for BTC)
- **Mitigation:** Set high gas priority for faster confirmation

**3. LP Delays:**
- **Cause:** LP doesn't send funds on time, GBP delays
- **Impact:** Hours of delay (must wait for LP funds before clearing)
- **Mitigation:** Use credit line when possible, communicate with LP

**4. Technical Issues:**
- **Cause:** Fireblocks bugs, transaction not reflecting, Pax G clearing issues
- **Impact:** Hours of delay (requires tech team resolution)
- **Mitigation:** Escalate to Rafael/tech team, document issues

**5. BTC Shortage:**
- **Cause:** Need to buy BTC from exchange, withdraw to credit line
- **Impact:** 20-40 minutes additional time
- **Mitigation:** Maintain BTC inventory, use credit line when possible

**Key Principle:** Delays are typically justified (approvals, network, LP, technical). Always document reasons for KPI reporting.

---

## **Settlement History (Example from Transcript)**

**November 2024:**
- **4 Instances Above 4 Hours:**
  1. **Pax G Clearing Issue:** Transaction triggered but not reflected properly (Fireblocks tech team resolution)
  2. **Large Amount > Credit Line:** Had to wait for LP settlement (November 24)
  3. **GBP Delay:** LP didn't send GBP on time, domino effect (November 25)
  4. **Pax G Issue:** Transaction showing on Fireblocks but not on backend (November 28)

**Trend:**
- **Spring 2024:** 5-10 instances per month above 4 hours
- **Summer 2024:** 3-5 instances per month
- **Fall 2024:** 3-4 instances per month
- **Improvement:** Significant improvement over time (especially after credit line implementation)

**Key Principle:** Settlement performance has improved over time. Credit line and process improvements have reduced delays.

---

# ⬥ Key Operational Principles

## **Core Principles**

**1. Settlement is Daily Process:**
- **Frequency:** Once per day (after 12:00 PM UTC)
- **Timing:** 2-3 hours typically, target under 4 hours
- **Key Principle:** Daily settlement ensures client funds are processed promptly

**2. Multi-Signature Security:**
- **Requirement:** All crypto transactions require multi-signature approval
- **Approvers:** Luigi, Shane, John, George, Ricardo (based on transaction type)
- **Key Principle:** Multi-signature provides security and separation of duties

**3. Ledger Booking vs. Actual Transfer:**
- **Ledger Booking:** Booking on ledger is separate from actual bank wire or crypto transfer
- **Both Required:** Both must be completed for settlement
- **Key Principle:** Ledger booking and actual transfer are independent processes

**4. Bank Selection by Currency:**
- **EDB:** USD (Cumberland, Circle)
- **BCB:** EUR, GBP (Cumberland)
- **Zand:** AED (Aquanow)
- **Key Principle:** Bank selection is by currency, not by LP

**5. BTC Shortage Resolution:**
- **Process:** Buy from Crypto.com, withdraw to credit line, send to settlement
- **Timing:** Adds 20-40 minutes to settlement
- **Key Principle:** Credit line provides flexibility for inventory management

**6. Spread Structure:**
- **Components:** Stablehouse spread + LP spread = Total customer spread
- **Rates:** 40 bps for most pairs, 10 bps for stablecoin pairs
- **Key Principle:** Customer sees total, Stablehouse receives Stablehouse portion

**7. Transaction Identification:**
- **Requirement:** All incoming crypto transactions must be identified and assigned to LP
- **Process:** Manual identification in "Unidentified Transactions" section
- **Key Principle:** Transaction identification is required before settlement can complete

**8. Clearing Transfers:**
- **Purpose:** Send funds back to clients after LP settlement
- **Crypto:** Requires blockchain transaction
- **Fiat:** Ledger updates automatically
- **Key Principle:** Clearing transfers are final step before settlement completion

---

## **Best Practices**

**1. Multi-Task During Approvals:**
- **Practice:** Submit transactions, wait for approvals, do other tasks in meantime
- **Benefit:** Efficient use of time, don't wait idly
- **Key Principle:** Settlement involves waiting periods, use time efficiently

**2. Communicate Clearly:**
- **Practice:** Post clear screenshots, specific transaction details, polite requests
- **Benefit:** Faster approvals, less confusion
- **Key Principle:** Clear communication reduces approval delays

**3. Set High Gas Priority:**
- **Practice:** Set high gas priority for time-sensitive transactions (BTC shortage, clearing transfers)
- **Benefit:** Faster network confirmations
- **Key Principle:** Gas priority affects confirmation time

**4. Track Credit Line Borrowings:**
- **Practice:** Manually track credit line borrowings in Excel (date, amount, return date)
- **Benefit:** Accurate accounting, audit trail
- **Key Principle:** Credit line borrowings must be tracked for accounting purposes

**5. Document Delays:**
- **Practice:** Document reasons for delays in KPI report (approvals, network, LP, technical)
- **Benefit:** Performance tracking, process improvement
- **Key Principle:** Delays are justified, but must be documented

**6. Verify Before Approving:**
- **Practice:** Verify amount, reference code, beneficiary details before approving wires
- **Benefit:** Prevents errors, maintains accuracy
- **Key Principle:** Verification is critical for wire approvals

**7. Identify Transactions Promptly:**
- **Practice:** Identify unidentified transactions as soon as they arrive
- **Benefit:** Faster settlement completion
- **Key Principle:** Transaction identification is required before clearing transfers

---

# ⬥ Quick Reference: Settlement Workflow

## **Daily Settlement Checklist**

**Step 1: Fund Collection**
- [ ] Collect crypto from client omnibus wallet to settlement wallet
- [ ] Update USD ledger (instantaneous)
- [ ] Wait for crypto transaction confirmations

**Step 2: Send Fiat to LP**
- [ ] Book fiat withdrawal on ledger
- [ ] Shane submits wire on bank portal
- [ ] Paul/John approves wire on bank portal
- [ ] Mark wire as "complete" on ledger

**Step 3: Send Crypto to LP**
- [ ] Create crypto transfer to LP (whitelisted address)
- [ ] Request approval on Slack
- [ ] First approver approves
- [ ] Paul signs transaction
- [ ] Wait for network confirmations

**Step 4: Receive Funds from LP**
- [ ] Receive LP email notification
- [ ] Book fiat deposit on ledger (if needed)
- [ ] Identify unidentified crypto transactions
- [ ] Assign transactions to LP

**Step 5: Create Clearing Transfers**
- [ ] Verify all steps are green
- [ ] Create clearing transfers
- [ ] Approve crypto clearing transactions
- [ ] Wait for network confirmations

**Step 6: Settlement Complete**
- [ ] All steps green
- [ ] Settlement shows as complete
- [ ] Update Excel accounting (credit line borrowings)

---

## **Common Scenarios**

**Scenario 1: BTC Shortage**
1. Identify shortage (need 0.22, have 0.17)
2. Send USDC to Crypto.com
3. Buy BTC on Crypto.com
4. Withdraw BTC to credit line
5. Send BTC from credit line to settlement
6. Identify transaction as LP
7. Track in Excel

**Scenario 2: Approval Delay**
1. Submit transaction
2. Request approval on Slack
3. Wait 15-30 minutes
4. If no approval, follow up or request from another approver
5. Multi-task during wait time

**Scenario 3: LP Delay**
1. Send funds to LP
2. Wait for LP email notification
3. If delay, communicate with LP
4. Use credit line if possible
5. Document delay in KPI report

**Scenario 4: Network Congestion**
1. Set high gas priority
2. Wait for confirmations (can take 10-15 minutes for BTC)
3. Monitor transaction status
4. Document if delay exceeds 4 hours

---

**Last Updated:** 2025-12-22
**Source:** Live Settlement Call - Sq 2 & Paul (2025-12-15 17:30 GMT+05:30) - Recording

