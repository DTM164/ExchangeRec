---
Type: KNW
Department: FO_FinOps
Entity: Operations
Topic: Chainlink Rewards Reconciliation
Description: Comprehensive guide to Chainlink (LINK) rewards reconciliation process, including on-chain data tracking, revenue booking, gas fee expenses, and conversion workflows
Last-Updated: 2025-12-22
Status: Active
---

**Chainlink Rewards Reconciliation**

# ⬥ Overview

**Purpose:** Document the complete manual reconciliation process for Chainlink (LINK) oracle rewards, including on-chain data tracking, revenue booking, gas fee expenses, and conversion workflows.

**Key Systems:**
- **Etherscan:** Ethereum blockchain explorer (ERC20 LINK rewards)
- **BSC Scan:** Binance Smart Chain blockchain explorer (BSC LINK rewards)
- **XBTO Portal:** Historical balance snapshots and pricing data
- **Fireblocks:** Wallet management (receives LINK from both chains)
- **Binance Exchange:** LINK conversion and merging (BSC/ERC20 → single LINK)

**Core Principle:** Revenue is booked based on LINK received in the month (not balance difference). Manual reconciliation tracks on-chain data, converts to USD, and reconciles against portal balances.

---

# ⬥ On-Chain Data Tracking

## **Known Addresses**

**Ethereum Network (ERC20):**
- **Address 1:** CF95 (no longer earning, no longer taking gas)
- **Address 2:** DBD0A (still operating, active)

**Binance Smart Chain (BSC):**
- **Address 1:** CF95 (no longer earning)
- **Address 2:** DBD0A (still operating, active)

**Key Principle:** Track known addresses on both networks. If address not disclosed, LINK may be sitting unaccounted for.

---

## **Data Extraction Process**

**Step 1: Track On-Chain Data**
- **Networks:** Ethereum (Etherscan) and Binance Smart Chain (BSC Scan)
- **Frequency:** Monthly tracking
- **Process:** Track all transactions for known addresses on both networks

**Step 2: Extract Transaction Data**
- **Data Points:** Quantity per transaction/hash
- **Source:** Block explorers (Etherscan, BSC Scan)
- **Output:** Raw transaction data with LINK quantities

**Step 3: Extract Pricing**
- **Source:** XBTO portal (pricing hierarchy)
- **Timing:** Price for day rewards were received (end-of-day price)
- **Conversion:** Convert LINK quantity to USD equivalent

**Key Principle:** Monthly on-chain data tracking extracts transaction quantities and assigns end-of-day prices for USD conversion.

---

## **Pricing Hierarchy (XBTO Portal)**

**Pricing Source Priority:**
1. **CoinMarketCap:** First priority (default)
2. **CoinGecko:** Second priority (if not available on CoinMarketCap)
3. **Exchanges:** Third priority (if not available on CoinMarketCap or CoinGecko)
   - **Selection:** Exchange with most volume (if multiple exchanges)

**Pricing Timing:**
- **Capture Frequency:** 5-15 minute intervals (portal updates)
- **End-of-Day:** Midnight UTC balance and rate (memorialized)
- **Historical Access:** Can request Greg for specific time (e.g., May 10 at 10:00 AM UTC)

**Key Principle:** XBTO portal uses pricing hierarchy (CoinMarketCap → CoinGecko → Exchanges). End-of-day pricing is memorialized at midnight UTC.

---

## **Revenue Booking Methodology**

**Revenue Calculation:**
- **Method:** Based on LINK received in the month (NOT balance difference)
- **Formula:** Sum of LINK received × End-of-day price for day received
- **Timing:** End-of-day price (not minute-by-minute)

**NOT Used:**
- **Balance Difference:** NOT using "balance today minus balance last month"
- **Reason:** Rewards may not be fully withdrawn, creating discrepancies

**Key Principle:** Revenue is booked based on LINK received in the month (not balance difference). Uses end-of-day pricing for day rewards were received.

---

## **Total Oracle Rewards**

**Calculation:**
- **ETH Rewards:** Sum of LINK received on Ethereum network
- **BSC Rewards:** Sum of LINK received on Binance Smart Chain
- **Total:** Sum of both ETH and BSC rewards (LINK quantity and USD equivalent)

**Key Principle:** Total oracle rewards are sum of both ETH and BSC rewards. Both networks contribute to total revenue.

---

# ⬥ Manual Reconciliation Process

## **Reconciliation Methodology**

**Process:**
1. **Beginning Balance:** Get ending balance from previous month (portal snapshot)
2. **Rewards Received:** Sum all LINK received in current month (on-chain data)
3. **LINK Sold for Gas:** Track LINK sold for gas fees
4. **Ending Balance:** Get ending balance for current month (portal snapshot)
5. **Reconciliation:** Beginning + Received - Sold = Ending (should match portal)

**Key Details:**
- **Portal Snapshots:** Rely on XBTO portal snapshots for historical balances (Fireblocks only shows "as of today")
- **Manual Process:** Very manual, requires tracking all movements
- **Verification:** Must verify against portal balance

**Key Principle:** Manual reconciliation tracks beginning balance, rewards received, LINK sold, and ending balance. Must match portal balance.

---

## **Reconciliation Formula**

**Quantity Walk:**
```
Beginning LINK (end of previous month)
+ LINK Received (current month)
- LINK Sold for Gas
- LINK Used for Other Purposes
= Ending LINK (end of current month)
```

**Verification:**
- **Portal Balance:** Compare calculated ending balance with portal balance
- **Discrepancies:** Investigate if calculated balance doesn't match portal
- **Common Issue:** Partial withdrawals leave LINK on node address (not fully pulled)

**Key Principle:** Reconciliation uses quantity walk formula. Calculated ending balance must match portal balance.

---

## **Common Reconciliation Issues**

**Issue 1: Partial Withdrawals**
- **Problem:** Not all LINK pulled from node at end of month
- **Impact:** Discrepancy between rewards earned and rewards withdrawn
- **Example:** Earned 44 LINK, but only pulled 38 LINK (6 LINK still on node)
- **Solution:** Prefer full withdrawal at end of month for accurate reconciliation

**Issue 2: Portal Dependency**
- **Problem:** Must rely on portal snapshots (Fireblocks only shows "as of today")
- **Impact:** If portal breaks, cannot check historical balances
- **Solution:** Portal snapshots are critical for reconciliation

**Issue 3: Manual Tracking**
- **Problem:** Very manual process, requires tracking all movements
- **Impact:** Time-consuming, error-prone
- **Solution:** Future automation with vendor (e.g., Tres)

**Key Principle:** Common issues include partial withdrawals, portal dependency, and manual tracking. Full withdrawals at end of month improve accuracy.

---

# ⬥ LINK Handling and Conversion

## **LINK Receipt (Dual Network)**

**Ethereum Network (ERC20):**
- **Format:** ERC20 LINK tokens
- **Receipt:** Received on Ethereum network
- **Storage:** Sent to Fireblocks (still separate as ERC20)

**Binance Smart Chain (BSC):**
- **Format:** BEP20 LINK tokens (Binance peg)
- **Receipt:** Received on BSC network
- **Storage:** Sent to Fireblocks (still separate as BEP20)

**Key Principle:** LINK rewards received on both networks (ERC20 and BEP20). Both sent to Fireblocks where they remain separate.

---

## **LINK Merging Process**

**Fireblocks to Binance:**
- **Process:** Send both ERC20 and BEP20 LINK from Fireblocks to Binance
- **Merging:** Binance automatically merges both into single LINK asset
- **Result:** One LINK balance on Binance (regardless of original chain)

**Key Details:**
- **Fireblocks:** Shows two separate LINK assets (ERC20 and BEP20)
- **Binance:** Shows one merged LINK asset
- **Bridge:** Binance conducts bridge/conversion automatically (not visible to user)

**Key Principle:** Fireblocks shows separate LINK assets (ERC20 and BEP20). Binance automatically merges both into single LINK asset.

---

## **LINK Conversion Workflow**

**Step 1: Receive Rewards**
- **Source:** Node addresses on Ethereum and BSC networks
- **Process:** Nico withdraws rewards from nodes
- **Destination:** Fireblocks (separate ERC20 and BEP20 LINK)

**Step 2: Send to Binance**
- **Source:** Fireblocks (ERC20 and BEP20 LINK)
- **Process:** Send both types to Binance
- **Result:** Binance merges into single LINK asset

**Step 3: Allocate for Gas Fees**
- **Purpose:** Cover future network fees (sustainable operation)
- **Allocation:** Sell some LINK to get USDT, BNB, and ETH
- **Amount:** Based on estimated gas needs (e.g., 20 BNB, 5 ETH, 10,000 USDT)

**Step 4: Convert Remainder to Working Capital**
- **Process:** Sell remaining LINK and convert to USDC
- **Usage:** Working capital for operations
- **Destination:** USDC for operations

**Key Principle:** LINK conversion workflow: Receive → Binance → Allocate for gas → Convert remainder to USDC. Ensures sustainable operation.

---

## **Gas Fee Management**

**Gas Fee Types:**
- **USDT:** For gas fees on certain networks
- **BNB:** For gas fees on Binance Smart Chain
- **ETH:** For gas fees on Ethereum network

**Expense Booking:**
- **Method:** Expense outright when sent to node
- **Process:** When gas sent to node, expense it immediately (burned tokens)
- **Reconciliation:** No reconciliation done on gas balances (expensed immediately)

**Key Principle:** Gas fees (USDT, BNB, ETH) are expensed outright when sent to node. No reconciliation on gas balances.

---

## **Profitability Analysis (Sense Check)**

**Current Method:**
- **Approach:** "Sense check" for ratio of gas burned to rewards
- **Limitation:** Difficult to tell if making money without granular analysis
- **Goal:** Get more granular on gas spent each month for better profitability analysis

**Gas-to-Reward Ratio:**
- **High Burn Period:** Example: 10 BNB per week burned, but astronomical rewards (3,000 LINK per chain = 6,000 LINK per month)
- **Low Burn Period:** Lower gas burn, lower rewards
- **Sense Check:** If burning as much as getting rewards, operation is sustainable (not cannibalizing)

**Key Principle:** Current profitability analysis is sense check (gas-to-reward ratio). Future goal is more granular gas tracking for better profitability analysis.

---

# ⬥ Future Improvements and Automation

## **Tres Vendor (Potential Solution)**

**Tres Capabilities:**
- **Beginning/Ending Balance:** Tracks beginning and ending balances
- **Rewards Tracking:** Tracks rewards specific to the month
- **Time Capsule Function:** View wallet balance on any given past date
- **On-Chain Data:** Pulls on-chain data automatically (no CSV exports needed)
- **P&L Calculation:** Calculates P&L based on price entering vs. price exiting
- **Fireblocks Integration:** Has Fireblocks partnership, plugs in directly

**Benefits:**
- **Automation:** Eliminates manual reconciliation
- **Historical Data:** Time capsule function for past balances
- **P&L Tracking:** Automatic P&L calculation for trading activities
- **Data Consolidation:** Consolidates all on-chain data

**Key Principle:** Tres vendor can automate reconciliation, track beginning/ending balances, and calculate P&L. Has Fireblocks integration.

---

## **Pricing Model Improvements**

**Current Pricing:**
- **Source:** End-of-day pricing (midnight UTC)
- **Timing:** Price for day rewards were received
- **Granularity:** Daily (not minute-by-minute)

**Potential Improvements:**
- **AmberData:** More granular pricing (down to the minute)
- **XBTO Portal:** Check if portal stores price data every 5 minutes (if available, use that)
- **Principal Market:** Use principal market analysis (total volume across exchanges, pick most relevant)

**Key Principle:** Current pricing is end-of-day. Future improvements could use more granular pricing (minute-by-minute) for more accurate revenue calculation.

---

## **Gas Fee Granularity**

**Current Method:**
- **Approach:** Expense gas fees outright, sense check for profitability
- **Limitation:** Not granular enough for profitability analysis

**Future Goal:**
- **Granular Tracking:** Track gas spent each month (USDT, BNB, ETH) by network
- **Profitability Analysis:** Run better profitability analysis (burn-to-reward ratio)
- **System Support:** Vendor system (e.g., Tres) can track gas fees automatically

**Key Principle:** Future goal is more granular gas fee tracking for better profitability analysis. Current method is expense outright with sense check.

---

# ⬥ Reconciliation Timing and Process

## **Monthly Reconciliation Timing**

**Ideal Timing:**
- **Data Finalization:** End of month (data finalized at that point)
- **Report Generation:** By 1st of following month (e.g., April data → May 1 report)
- **Timeline:** 3 weeks to complete month-end (current process)

**Future Goal:**
- **Day 1 Report:** Have data ready by day 1 of following month
- **Fast Month-End:** Post report immediately (makes month-end really fast)
- **Automation:** With right systems, can generate report automatically

**Key Principle:** Ideal timing is end of month for data finalization, report by day 1 of following month. Future goal is day 1 report with automation.

---

## **Reconciliation Process Steps**

**Step 1: Extract On-Chain Data**
- **Source:** Etherscan and BSC Scan
- **Data:** All LINK transactions for known addresses
- **Output:** Raw transaction data with quantities

**Step 2: Extract Pricing**
- **Source:** XBTO portal
- **Timing:** End-of-day price for day rewards were received
- **Output:** USD equivalent for each transaction

**Step 3: Calculate Revenue**
- **Method:** Sum of LINK received × End-of-day price
- **Output:** Total oracle rewards (LINK quantity and USD equivalent)

**Step 4: Manual Reconciliation**
- **Beginning Balance:** End of previous month (portal snapshot)
- **Rewards Received:** Sum of LINK received (current month)
- **LINK Sold:** Track LINK sold for gas
- **Ending Balance:** End of current month (portal snapshot)
- **Verification:** Beginning + Received - Sold = Ending (must match portal)

**Key Principle:** Reconciliation process: Extract on-chain data → Extract pricing → Calculate revenue → Manual reconciliation. Must match portal balance.

---

# ⬥ Key Operational Principles

## **Core Principles**

**1. Revenue Based on Receipt:**
- **Principle:** Revenue is booked based on LINK received in the month (not balance difference)
- **Method:** Sum of LINK received × End-of-day price for day received
- **Benefit:** Accurate revenue recognition

**2. Manual Reconciliation Required:**
- **Principle:** Very manual process, requires tracking all movements
- **Limitation:** Portal dependency, manual tracking, time-consuming
- **Future:** Automation with vendor (e.g., Tres) can eliminate manual work

**3. Dual Network Tracking:**
- **Principle:** Track rewards on both Ethereum and BSC networks
- **Process:** Extract data from both Etherscan and BSC Scan
- **Output:** Sum of both networks for total rewards

**4. Portal Snapshots Critical:**
- **Principle:** Must rely on portal snapshots for historical balances
- **Reason:** Fireblocks only shows "as of today" balance
- **Risk:** If portal breaks, cannot check historical balances

**5. Full Withdrawal Preferred:**
- **Principle:** Prefer full withdrawal at end of month for accurate reconciliation
- **Benefit:** Rewards received = rewards withdrawn (no discrepancies)
- **Timing:** Withdraw as close to end of month as possible (UTC midnight)

---

## **Best Practices**

**1. Track Known Addresses:**
- **Practice:** Maintain list of known addresses for both networks
- **Benefit:** Ensures all rewards are captured
- **Risk:** If address not disclosed, LINK may be unaccounted for

**2. Use End-of-Day Pricing:**
- **Practice:** Use end-of-day price for day rewards were received
- **Benefit:** Consistent pricing methodology
- **Future:** Could use more granular pricing (minute-by-minute) for accuracy

**3. Full Withdrawal at Month-End:**
- **Practice:** Withdraw all LINK from node at end of month
- **Benefit:** Accurate reconciliation (rewards received = rewards withdrawn)
- **Timing:** As close to UTC midnight as possible

**4. Track Gas Fees Separately:**
- **Practice:** Track LINK sold for gas separately
- **Benefit:** Clear separation of rewards vs. gas expenses
- **Future:** More granular gas tracking for profitability analysis

**5. Verify Against Portal:**
- **Practice:** Always verify calculated ending balance against portal balance
- **Benefit:** Ensures accuracy and catches discrepancies
- **Requirement:** Must match portal balance

**6. Document Process:**
- **Practice:** Document reconciliation process and methodology
- **Benefit:** Audit trail, process improvement
- **Requirement:** Should document for auditors and process improvement

---

# ⬥ Quick Reference: Reconciliation Checklist

## **Monthly Reconciliation Checklist**

**Step 1: Extract On-Chain Data**
- [ ] Track known addresses on Ethereum (Etherscan)
- [ ] Track known addresses on BSC (BSC Scan)
- [ ] Extract transaction quantities per hash
- [ ] Sum rewards received on both networks

**Step 2: Extract Pricing**
- [ ] Get end-of-day prices from XBTO portal
- [ ] Match price to day rewards were received
- [ ] Convert LINK quantities to USD equivalent

**Step 3: Calculate Revenue**
- [ ] Sum LINK received (ETH + BSC)
- [ ] Calculate USD equivalent (LINK × End-of-day price)
- [ ] Document total oracle rewards

**Step 4: Manual Reconciliation**
- [ ] Get beginning balance (end of previous month - portal snapshot)
- [ ] Add rewards received (current month)
- [ ] Subtract LINK sold for gas
- [ ] Subtract LINK used for other purposes
- [ ] Calculate ending balance
- [ ] Verify against portal balance (must match)

**Step 5: Document and Report**
- [ ] Document reconciliation results
- [ ] Note any discrepancies
- [ ] Prepare report for month-end
- [ ] Share with relevant stakeholders

---

## **LINK Conversion Checklist**

**Step 1: Receive Rewards**
- [ ] Nico withdraws rewards from node addresses
- [ ] Receive ERC20 LINK on Ethereum network
- [ ] Receive BEP20 LINK on BSC network
- [ ] Send both to Fireblocks

**Step 2: Send to Binance**
- [ ] Send ERC20 LINK from Fireblocks to Binance
- [ ] Send BEP20 LINK from Fireblocks to Binance
- [ ] Verify Binance merges into single LINK asset

**Step 3: Allocate for Gas Fees**
- [ ] Determine gas fee needs (USDT, BNB, ETH)
- [ ] Sell LINK to get USDT, BNB, and ETH
- [ ] Allocate to gas fee reserves

**Step 4: Convert Remainder**
- [ ] Sell remaining LINK
- [ ] Convert to USDC
- [ ] Allocate to working capital

---

**Last Updated:** 2025-12-22
**Source:** Link Pool recon for rewards - 2025_05_12 09_00 EDT - Recording.md

