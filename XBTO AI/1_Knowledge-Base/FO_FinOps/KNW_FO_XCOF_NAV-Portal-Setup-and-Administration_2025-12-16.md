**File-Type**: Knowledge

**Department**: FinOps

**Topic**: XCOF Funds - NAV Portal Setup and Administration

**Last updated:** December 16, 2025

# ⬥ NAV Portal Setup and Administration

This document covers the administrative setup and ongoing maintenance work for the NAV (Fund Administrator) portal, including adding crypto wallet addresses and creating API keys for fund data access.

---

# ⬥ Overview

## Purpose

**Primary Administrative Tasks:**
- Add new crypto wallet addresses to NAV portal (crypto vaults)
- Create read-only API keys for exchanges
- Maintain fund structure information in NAV portal

**Why This Matters:**
- NAV (Fund Administrator) looks up all transactions based on provided addresses
- NAV accesses fund information through APIs
- Missing addresses or API keys prevent NAV from tracking fund activity

**Key Principle:** Proactive setup prevents NAV from flagging missing information during month-end processing.

---

# ⬥ Adding Crypto Wallet Addresses

## When to Add Addresses

**Triggers for Adding New Addresses:**
- **New fund created:** All funds need subscription/redemption vault addresses
- **New asset purchased:** Fund buys new asset requiring new vault (e.g., ETH for collateral on Deribit)
- **New Fireblocks vault created:** Any new self-custodied address in Fireblocks

**Examples:**
- New fund: Trend ETH fund created → Add subscription/redemption vault addresses
- New asset: XCOF Trend Solana buys ETH for Deribit collateral → Add Fireblocks main vault address for ETH

**Failsafe Mechanism:**
- If address is missed, NAV Fund Admin team will flag to Darlaine
- NAV will say: "We've seen this move but we don't know where the wallet address is"
- Not critical if missed (will be caught), but proactive setup is preferred

## Process: Adding Wallet Address to NAV Portal

**Step 1: Access NAV Portal**
- Log into NAV Fund Services portal
- Navigate to "Crypto Vaults" section

**Step 2: Select Fund**
- Find the fund (e.g., "Trend XCOF wallets" for Trend ETH)
- View existing wallets for that fund

**Step 3: Add New Wallet**
- Click "Add a wallet address"
- Portal pre-populates a name (backspace to remove)
- Enter clear description (e.g., "subs and reds" or "main")
- Select blockchain (e.g., Ethereum blockchain)

**Step 4: Add Notes**
- Include comprehensive notes for repeatability
- Format: "XCOF [Fund Name] Fireblocks [Vault Type] Vault"
- Example: "XCOF Trend ETH Fireblocks XCOF Trend ETH Subs and Reds Vault"
- Purpose: Make process repeatable with all necessary information

**Key Principle:** Include as much information as possible in notes to make the process repeatable.

## Identifying When New Addresses Are Needed

**Proactive Detection:**
- Monitor fund activity discussions
- Listen for new fund creation announcements
- Watch for new asset purchases requiring new vaults
- Example: "We're going to buy some ETH on Binance" → Check if ETH vault exists

**Standardized Check (Proposed):**
- Middle of month: Review wallets in funds
- Check for any new wallets that need to be added to NAV portal
- Create procedure: "Middle of month, come to wallets and see if there's any new wallets in the funds"

**Frequency:**
- Happens very rarely
- Ad hoc requests (not standardized workflow)
- Not urgent if missed (NAV will flag)

---

# ⬥ Creating Read-Only API Keys

## Purpose

**Why API Keys Are Needed:**
- NAV (Fund Administrator) accesses fund information through APIs
- Each exchange requires read-only API key
- NAV uses APIs to pull transaction data and balances

**Key Type:** Read-only API keys only (no withdrawal or trading permissions)

## Process: Creating API Key in NAV Portal

**Step 1: Navigate to API Keys Section**
- Go to "Fund Admin" → "Middle Office documents"
- Find API keys section

**Step 2: Add New Account**
- Click "Add an Account" → "Single Account"
- Select exchange from dropdown (e.g., OKX, Binance)
- Each exchange has unique dropdown list tailored to that exchange

**Step 3: Enter API Credentials**
- **Binance:** API and secret (exchange-specific fields)
- **OKX:** API, secret, and passphrase
- Enter all required fields for the specific exchange

**Step 4: Configure Account Details**
- **Account Name:** Format: "XCOF [Fund Name] [Exchange]"
- Example: "XCOF Trend Solana Binance"
- If unique identifier needed, add number at end
- **Exchange Identifier:** Not required (leave blank)

**Step 5: Set Fetch Dates**
- Select start date for data collection
- If done late in month: Start from beginning of month
- If new account: Start from today (no historical data needed)
- Example: OKX account → Start from today (no prior activity)

**Step 6: Configure IP Whitelisting**
- Select IPs from available options
- Use same IPs as internal portal (found in Slack channel "Exchange Tech [Exchange Name]")
- NAV portal provides IP options to select from

**Step 7: Test API Key**
- **NAV Portal Feature:** "Test API" button
- Click to verify API key works immediately
- If test passes, API is configured correctly
- **Note:** This feature is not available in XBTO portal (wish list item)

**Step 8: Save**
- Once test passes, click save
- API key is configured and working
- No need to go back and check later

**Key Advantage:** NAV portal's "Test API" feature ensures API works before saving (wish XBTO portal had this).

---

# ⬥ Fund Structure Overview

## Master Accounts vs Sub-Accounts

**Conceptual Model:**
- **Master Account:** Like checking account (can make wires, has card, can withdraw)
- **Sub-Account:** Like savings account or credit card (can spend but cannot withdraw)

**Purpose of Sub-Accounts:**
- Segregate P&L activity
- Prevent co-mingling of funds
- Separate trading venues (spot vs futures)

**Withdrawal Rights:**
- **Master Account:** Has withdrawal rights (can withdraw funds)
- **Sub-Account:** No withdrawal rights (cannot withdraw, only transfer)
- **Fireblocks API Keys:**
  - Master account: Has withdrawal rights
  - Sub-account: No withdrawal feature, but has transfer feature

**Transfer Rules:**
- Sub-account to sub-account: Exchange-specific (some prefer going through main account)
- Sub-account to master: Allowed (transfer feature)
- Master to sub-account: Allowed

**Key Principle:** Sub-accounts prevent co-mingling by requiring funds to flow through master account for withdrawal.

---

# ⬥ Fund Administration Overview

## Fund List

**Seven XCOF Funds:**
1. OG Fund
2. Diamond Hands ETH
3. Diamond Hands Bitcoin
4. Trend USD
5. Trend Solana
6. Trend BTC
7. Trend ETH

## Fund Structure

**Roles:**
- **Fund Manager:** XBTOI (XBTO International Ltd)
- **Asset Manager:** Nico
- **Fund Administrator:** NAV Consulting (one of only crypto fund administrators)

## Subscriptions and Redemptions

**Timing:**
- **Subscriptions:** Effective first day of the month
- **Redemptions:** Effective last day of the month
- **Processing:** Handled internally by Business Development team
- **AML Requirements:** All subscriptions and redemptions must flow through Stablehouse to obtain AML letters

**Transfer Agency:**
- Done internally (not outsourced)
- Business Development team handles subscriptions and redemptions
- No external vendor for transfer agency

**Bottleneck:**
- Beginning and end of month: "Mad runaround" due to communication issues
- Stablehouse platform has backlogs
- Funds get stuck in system
- Main bottleneck in subscription/redemption process

## NAV Finalization

**Frequency:**
- Once per month (end of month)
- Monthly NAV (not daily like ETFs)

**Redemption Settlement:**
- Redemptions execute once NAV is finalized
- Paid out just before 10th of following month
- Example: January NAV finalized → Redemptions paid before February 10th

**Off-Cycle Redemptions:**
- Very rare (only happened once)
- Special request from investor
- Not standard process

## NAV Review Process

**Purpose:** Ensure NAV reports are "reasonable"

**Review Process:**
1. **Live P&L Monitoring:** Use Equity Checker (live P&L monitoring tool)
2. **Portal Balance Check:** Check ending balances in portal vs NAV
3. **Position Verification:** Check positions in portal vs NAV
4. **Variance Assessment:** Verify alignment within acceptable variance (managed by finance team)
5. **Approval:** Once verified, approve and release statements to investors

**Client Reporting:**
- Clients receive monthly statements
- No daily P&L reporting (unlike some fund structures)
- Monthly NAV and statements only

**Key Principle:** Review for reasonableness, not detailed reconciliation (that's done separately).

---

# ⬥ Administrative Responsibilities

## Primary Administrative Tasks

**What This Role Does:**
- Create sub-accounts (when needed)
- Whitelist addresses (when needed)
- Add API keys to NAV portal
- Add wallet addresses to NAV portal

**What This Role Does NOT Do:**
- Approve Fireblocks transactions (requires deeper knowledge of fund activity)
- Rebalance collateral levels (John's responsibility)
- Process subscriptions/redemptions (Business Development team)
- Detailed NAV reconciliation (finance team)

**Key Principle:** Administrative setup only, not operational decision-making.

---

# ⬥ Tools and Resources

## NAV Portal Features

**Crypto Vaults:**
- Location: NAV Fund Services portal
- Purpose: Store all wallet address information
- Organization: By fund (e.g., "Trend XCOF wallets")

**API Key Management:**
- Location: Fund Admin → Middle Office documents
- Features: Exchange-specific dropdowns, IP whitelisting, Test API function
- Advantage: Test API function verifies key works before saving

## Internal Resources

**IP Addresses:**
- Location: Slack channel "Exchange Tech [Exchange Name]"
- Example: "Exchange Tech Binance"
- Use same IPs for NAV portal as internal portal

**Fund Timeline:**
- Updated by Darlaine
- Sent to groups
- Covers business day schedule for month-end process
- Provides visibility into what happens on which day

---

# ⬥ Future Improvements

## Process Standardization

**Proposed Standardization:**
- Middle of month: Review wallets in funds
- Check for new wallets that need to be added to NAV portal
- Create procedure: "Middle of month, come to wallets and see if there's any new wallets in the funds"

**Current State:**
- Ad hoc requests (not standardized)
- Proactive detection through observation
- Failsafe: NAV will flag if missed

## XBTO Portal Enhancement

**Wish List Item:**
- "Test API" function in XBTO portal (like NAV portal has)
- Would verify API keys work before saving
- Currently: No way to test API keys in XBTO portal

---

**Source:** Fund NAV Setup - January 27, 2025

