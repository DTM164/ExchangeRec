---
Type: KNW
Department: FO_FinOps
Entity: XBTOI-DMM
Topic: DMM Operations Overview
Description: Foundational overview of XBTOI Designated Market Making (DMM) operations, including Fireblocks setup, loan receipt, premium payments, and loan returns
Last-Updated: 2025-12-18
Status: Active
---

**XBTOI DMM Operations Overview**

# ⬥ Business Model Overview

## **What is DMM (Designated Market Making)?**

**Core Purpose:** Provide market-making services for token issuers on cryptocurrency exchanges

**Revenue Model:**
- **NO retainer fee** (unlike traditional market making)
- Revenue comes from **warrants (call options)** granted by token issuers
- Warrants provide the right to purchase tokens at predetermined strikes
- If warrants are "in the money," they generate profit to offset operational costs

**Key Components:**
1. **Loan:** Token issuer loans tokens to XBTO (provides inventory for trading)
2. **Market-Making Service:** XBTO provides liquidity on agreed exchanges (KPIs, uptime, spread)
3. **Warrants (Options):** Right to purchase tokens at strike prices (compensation for service)
4. **Trading Algorithms:** Generate profit through market-making and delta hedging

**Contract Structure:**
- **Service agreement:** Market-making service (primary obligation)
- **Loan agreement:** Token loan to enable market making
- **Option agreement:** Warrants as compensation (typically 4 options at different strikes)

---

## **Three Core Components (Loic's Framework)**

**Component 1: Market-Making Algorithms**
- **Purpose:** Fulfill KPI requirements (uptime, spread, liquidity)
- **Strategy:** Buzzing Bees, Hornets (provide liquidity on order books)
- **Expected Outcome:** Small losses (normal for providing liquidity service)
- **Why Losses:** Will sell in rising market, buy in falling market (service provision, not profit-maximizing)

**Component 2: Trading Algorithms (Profit Generation)**
- **Purpose:** Generate profit to compensate for warrant risk and market-making losses
- **Strategies:** Delta Hedger B, T-WAP (gamma scraping, volatility harvesting)
- **Expected Outcome:** Significant profits (offset warrant going to zero)
- **Why Profits:** Buy low, sell high; capture time decay of warrants

**Component 3: Warrants (Free Money if In the Money)**
- **Purpose:** Compensation for market-making service (instead of retainer)
- **Structure:** 4 warrants at different strikes (100%, 120%, 140%, 160% of T-WAP)
- **Value:** If in the money → Free money to pay back loan at discount
- **Risk:** If out of the money → Goes to zero (trading algorithms must compensate)

**Key Principle:**
- **Market-Making:** Service provision (expect small losses)
- **Trading:** Profit generation (offset warrant risk)
- **Warrants:** Compensation (bonus if in the money)
- **Net Result:** Trading profits + Warrant profits - Market-Making losses = Overall P&L

---

## **Four P&L Scenarios (Loic's Framework)**

**Scenario 1: Warrant → Zero, Trading → Profit**
- **Warrant:** Out of the money (expires worthless)
- **Trading:** Delta Hedger makes money (gamma scraping successful)
- **Result:** Profit from trading compensates for warrant loss
- **Example:** Pith deal (warrant out of money, but $2M profit from Delta Hedger)

**Scenario 2: Warrant → Profit, Trading → Flat**
- **Warrant:** In the money (significant intrinsic value)
- **Trading:** Delta Hedger flat or small loss
- **Result:** Warrant profit compensates for trading loss
- **Example:** Token surges, warrant deeply in the money

**Scenario 3 (Win-Win): Warrant → Profit, Trading → Profit**
- **Warrant:** In the money (exercise at discount)
- **Trading:** Delta Hedger makes money (volatility + gamma scraping)
- **Result:** Maximum profitability (both components profitable)
- **Example:** Ideal outcome (rare but possible)

**Scenario 4 (Worst Case): Warrant → Zero, Trading → Loss**
- **Warrant:** Out of the money (expires worthless)
- **Trading:** Delta Hedger loses money (volatility against us, bad execution)
- **Result:** Net loss on deal
- **Example:** Extreme scenario (badly managed, wrong parameters)

**Key Insight:**
- **Scenarios 1-3:** Deal is profitable (at least one component wins)
- **Scenario 4:** Deal is unprofitable (both components lose - rare, requires mismanagement)
- **Design Goal:** Trading algorithms should compensate if warrant goes to zero

---

## **XTS Engine & Portal Infrastructure**

**XTS (Execution System):**
- **Purpose:** Engine where algorithms run
- **Function:** Executes trades, manages positions, monitors deltas
- **Access:** Tech team (Greg, Vassal, Vincent) configure and manage

**Portal (Front-End Interface):**
- **Purpose:** View all data from XTS + manual entries
- **Function:** 
  - Read-only view of algo activity
  - Manual entry capability (OTC Loans, Trade Input, DMM Activity)
  - Financial reporting (P&L, balance sheet)
- **Access:** 
  - Allan (read + write)
  - Diana (read + write)
  - Finance team (read-only)

**Key Principle:**
- **XTS = Backend** (algo execution, automated trading)
- **Portal = Frontend** (data visualization, manual overrides)
- Not everything flows through automated system (manual entries required for some activities)

---

## **Sub-Account Challenges & Fireblocks Vault Strategy**

**Problem: Commingling of Funds Without Sub-Accounts**
- **Issue:** Multiple DMM strategies running on same exchange without sub-accounts
- **Risk:** Cannot separate P&L by strategy (everything mixes together)
- **Example:** T-WAP and Delta Hedger B on same exchange → Cannot isolate which strategy made/lost money
- **Impact:** Difficult to evaluate individual strategy performance

**Solution: Fireblocks Vault Strategy**
- **Approach:** Use Fireblocks vaults to separate strategies
- **How It Works:**
  - Each strategy gets dedicated vault
  - Vault 1 → T-WAP strategy
  - Vault 2 → Delta Hedger B strategy
  - Vault 3 → Buzzing Bees strategy
- **Benefit:** Can isolate P&L by strategy even on same exchange

**Key Principle:**
- **Sub-accounts (ideal):** Exchange-level separation (preferred if available)
- **Fireblocks vaults (workaround):** Wallet-level separation (when sub-accounts unavailable)
- **Goal:** Isolate P&L by strategy to evaluate performance

---

## **Profit Extraction & Loan Lifecycle**

**End of Cycle Profit Extraction:**
- **When:** After warrant expires or loan concludes
- **How:** Transfer profit from DMM vaults back to main treasury
- **Process:**
  1. Calculate net P&L (Trading + Warrant - Market-Making)
  2. Extract profit from Fireblocks vaults
  3. Return loaned tokens to issuer (if applicable)
  4. Book profit in financial statements

**Loan Lifecycle Scenarios:**

**Scenario 1: Extend Loan**
- **When:** Deal is profitable, want to continue
- **Action:** Negotiate extension with issuer
- **Impact:** Continue running algos, new warrant terms

**Scenario 2: Reduce Notional**
- **When:** Want to reduce exposure, partial wind-down
- **Action:** Return portion of loaned tokens, scale down algos
- **Impact:** Reduce position size, maintain some activity

**Scenario 3: Stop Strategies**
- **When:** Deal unprofitable, warrant expired, issuer requests termination
- **Action:** Stop all algos, return loaned tokens, extract profit
- **Impact:** Close out deal, book final P&L

**Key Principle:**
- **Profit extraction:** Transfer money out of DMM vaults at cycle end
- **Loan lifecycle:** Extend, reduce, or stop based on performance and issuer relationship
- **Financial reporting:** Book P&L when deal concludes

---

# ⬥ Fireblocks Setup & Token Support

## **Finding Supported Tokens**

**Key Resource:** Google "Fireblocks supported tokens"

**Token Categories:**

**1. ERC20 Tokens (Ethereum-Based):**
- **Easily Supported:** Can create wallet directly in Fireblocks
- **Not Pre-Configured:** Need contract address, send to Augusto (CTO) to add wallet
- **Key Principle:** All Ethereum-based tokens in DMM wallets share the same address (only smart contract differs)

**2. Layer 1 Tokens (Non-ERC20):**
- **Generic Layer 1 Tokens:** Some are supported by Fireblocks (check supported tokens list)
- **Not Supported:** ~99% chance Layer 1 tokens not supported by Fireblocks
- **Workaround:** Hold on exchange directly (not in Fireblocks)

---

## **Creating Wallets for New Tokens**

**Process:**

**Step 1: Obtain Contract Address**
- Source: Due diligence document (page 2) prepared by Sumit
- Alternative: Request from token issuer or find on blockchain explorer

**Step 2: Request Wallet Creation**
- Send contract address to **Augusto (CTO)**
- Request: "Hey, this token, here's smart contract, please add it in DMM"
- Augusto creates wallet in **DMM vault**

**Step 3: Verify Wallet Created**
1. Go to **Fireblocks** → **Accounts** → Search for **DMM**
2. Click **Create Wallet** (top right)
3. Check if token appears in list
4. If token present, wallet is ready

**Key Principle:**
- Wallet creation is **CTO-dependent** (requires Augusto)
- Contract address is **mandatory** for ERC20 tokens
- All wallets are created in **DMM vault** (centralized custody)

---

# ⬥ Sub-Accounts (Exchange Trading Venues)

## **Definition: Sub-Account = Trading Venue**

**What is a Sub-Account:**
- A trading venue (e.g., Binance sub-account dedicated to DMM)
- Each exchange has its own sub-account structure
- Created within **main account** (overall access point for exchange)

**Current Status:**
- All sub-accounts are **already set up** (as of transcript date)
- Creating new sub-account is **unnecessary** unless launching on new exchange

**When New Sub-Account Required:**
- New exchange onboarding (e.g., launching DMM on Woo Exchange)
- Multiple DMM strategies on same exchange (to segregate funds)

---

## **Creating Sub-Accounts (Exchange-Specific)**

**Process:**
1. Log into **main account** on exchange (e.g., Binance)
2. Navigate to sub-account creation (exchange-specific location)
3. Create sub-account with descriptive name (e.g., "DMM - Pith")
4. Configure permissions (trading, withdrawals, API access)

**Key Resources:**
- **Google:** "How to create [Exchange] sub-account"
- **Exchange Support:** Use exchange communication groups for guidance
- **Trial and Error:** Each exchange has unique nuances

**Allan's Advice:**
- "Don't retain knowledge that can be copied from somewhere else at a future date"
- Reference existing sub-account setup when creating new ones
- Use same logic across exchanges (copy boxes ticked, permissions granted)

---

# ⬥ Whitelisting Addresses (Premium Payments & Loan Returns)

## **When Whitelisting Required**

**Scenario 1: Paying Option Premium**
- Need to send USDT/USDC to counterparty's wallet
- Counterparty wallet address must be whitelisted in Fireblocks

**Scenario 2: Returning Loan**
- Need to send tokens back to token issuer's wallet
- Issuer wallet address must be whitelisted in Fireblocks

**Key Principle:**
- **CANNOT send crypto to non-whitelisted addresses** (Fireblocks security)
- Whitelisting is **mandatory** before any outbound transaction

---

## **Whitelisting Workflow**

**Step 1: Obtain Counterparty Wallet Address**
- Request from token issuer or counterparty
- Verify address is correct (double-check via email or Telegram)

**Step 2: Add Address to Fireblocks**
1. Go to **Fireblocks** → **Accounts** → Select **DMM vault**
2. Navigate to **Whitelisted Addresses** (left sidebar)
3. Click **Add Address**
4. Enter counterparty wallet address
5. Add label (e.g., "Pith Foundation - Premium Payment")
6. Submit for approval

**Step 3: Provide Supporting Documentation**
- Post in Slack **#fireblocks-whitelisting** channel
- Include:
  - Screenshot of wallet address
  - Purpose (premium payment, loan return, etc.)
  - Counterparty name
  - Contract reference

**Step 4: Approval Required**
- **Two approvers required** (multi-sig approval)
- Approvers review supporting documentation
- Approve via Fireblocks interface or mobile app

**Step 5: Verification**
- Check that address appears in **Whitelisted Addresses** list
- Verify address is correct (no typos)
- Ready for transaction execution

---

# ⬥ Loan Receipt Process

## **Overview**

**What is a Loan Receipt:**
- Token issuer sends loan tokens to XBTO DMM wallet
- Tokens provide inventory for market-making activities
- Loan is tracked in portal for financial reporting

**Timing:**
- At contract inception (after contract signed)
- Before market-making activities begin
- Before T-WAP execution (if applicable)

---

## **Loan Receipt Workflow**

**Step 1: Test Transaction (MANDATORY)**
- Token issuer sends **test amount** (e.g., 100 tokens)
- XBTO receives in **DMM wallet** (Fireblocks)
- Verify receipt in Fireblocks UI (check amount, token type)

**Step 2: Confirm Receipt with Counterparty**
- Send confirmation via email to DMM Ops
- Example: "Test transaction received: 100 [TOKEN] in DMM wallet. Please proceed with remaining amount."

**Step 3: Receive Full Loan Amount**
- Token issuer sends remaining tokens
- XBTO verifies receipt in Fireblocks
- Confirm total amount matches contract (e.g., 20M tokens)

**Step 4: Portal Entry (MANDATORY)**
- **ALL loans must be entered in portal** (regardless of Layer 1, Layer 2, or Fireblocks support)
- Navigate to **Portal** → **OTC Loans** page
- Enter loan details:
  - Token name
  - Loan amount
  - Trade date (date loan received)
  - Counterparty name
  - Notes field: Include if received on exchange (e.g., "Received on XC and Gate directly")

**Why Portal Entry is Critical:**
- Tracking mechanism for all loans
- Rolls up to Finance team for financial reporting
- Enables loan repayment tracking

---

## **Loan Receipt for Layer 1 / Exchange-Held Tokens**

**Scenario:** Token not supported by Fireblocks (e.g., Layer 1 token)

**Process:**
- Loan received directly on exchange (e.g., Binance, Gate.io)
- **STILL enter in portal** (same as Fireblocks-held loans)
- Notes field: Specify exchange where loan is held (e.g., "Received on Binance sub-account DMM-Water")

**Key Principle:**
- Portal entry is **ALWAYS required** (Fireblocks or exchange, Layer 1 or Layer 2)
- Enables Finance team to track all outstanding loans
- Provides audit trail for loan lifecycle

---

# ⬥ Option Premium Payment Process

## **Overview**

**What is an Option Premium:**
- Fee paid to token issuer for the right to exercise warrants (call options)
- Typically paid in stablecoin (USDT or USDC)
- Paid at contract inception or at each option period

**Timing Rules:**
- **DO NOT pay premium until loan is received** (or very close to transaction start)
- Premium tied to option period (some contracts have zero first premium)
- Future premiums are **TBD** and renegotiated at each option expiration

---

## **Premium Payment Workflow**

**Step 1: Verify Premium is Due**
- Check **contract summary** (last page) for premium amount and timing
- Confirm with Trading team (Douglas/Nico) that premium should be paid
- Verify loan has been received (prerequisite for premium payment)

**Step 2: Whitelist Counterparty Address**
- Follow whitelisting workflow (see `# ⬥ Whitelisting Addresses`)
- Add token issuer's wallet address to Fireblocks whitelisted addresses
- Provide supporting documentation in Slack #fireblocks-whitelisting

**Step 3: Execute Test Transaction (MANDATORY)**
- Send small amount (e.g., $100 USDT) to counterparty
- Confirm receipt with counterparty via email
- Wait for confirmation before proceeding

**Step 4: Send Residual Amount**
- Send remaining premium amount (total minus test transaction)
- Add Fireblocks note: "Option premium payment - [Contract Name] - Option [N]"
- Approve transaction (two approvers required)

**Step 5: Confirmation Email (Audit Evidence)**
- Send email to counterparty (DMM Ops email)
- Confirm payment details:
  - Amount paid
  - Transaction hash (blockchain link)
  - Option period (Option 1, Option 2, etc.)
- Request confirmation of receipt

**Key Principle:**
- Premium is paid **PER option period** (not upfront for all options)
- Premium frequency varies by contract (quarterly, at expiration, etc.)
- If token issuer has done well, premium is paid; if market conditions poor, premium may be zero or renegotiated

---

## **Premium Payment for Fiat Transactions**

**Scenario:** Premium is in fiat (USD), not crypto

**Process:**
- Hand over to **Alhou (Finance team)**
- Alhou handles wire transfer
- Diana/FinOps does NOT handle fiat premium payments

**Key Principle:**
- Fiat payments are **Finance-only** (not FinOps responsibility)
- Crypto premiums (USDT/USDC) are handled by FinOps

---

## **Premium Renegotiation at Option Expiration**

**Context:** Future premiums (Options 2, 3, 4) are often **TBD** in contract

**Process:**
1. At first option expiration, assess:
   - Market conditions (bull vs. bear market)
   - Token performance
   - XBTO P&L on deal
2. Renegotiate premium with token issuer:
   - If market strong and token performing: Pay premium
   - If market weak and losses incurred: Request zero premium or reduced premium
3. Document renegotiated premium in **Jira** or contract amendment

**Example (from Transcript):**
- **Pith:** Paid premiums every quarter (token performed well)
- **Other deals:** Zero premiums during bear market (market conditions poor, losses incurred)

**Action Item:**
- Add Jira task at option expiration: "Reassess premium for [Token] - Option [N]"
- Contract review to confirm premium amount
- Coordinate with Trading team (Douglas/Nico) for decision

---

# ⬥ Loan Return Process

## **Overview**

**When Loan Return Occurs:**
- At contract expiry (end of term, e.g., 90 days, 180 days, 1 year)
- When option is **NOT exercised** (out of the money)
- Return tokens to token issuer (extinguish loan obligation)

**Loan Return Amount:**
- **Determined by contract** (not by current holdings)
- Example: Contract says "Return 100,000 tokens at expiry" → Return exactly 100,000 tokens
- Amount is fixed in contract (not variable based on trading activity)

---

## **Loan Return Workflow**

**Process:** Same as option premium payment (whitelist, test, send, confirm)

**Step 1: Whitelist Counterparty Address**
- Add token issuer's wallet address to Fireblocks whitelisted addresses
- Follow same process as premium payment whitelisting

**Step 2: Send Test Transaction (MANDATORY)**
- Send small amount (e.g., 100 tokens) to counterparty
- Email counterparty: "Did you receive test transaction?"
- Wait for confirmation before proceeding

**Step 3: Send Residual Amount**
- Send remaining tokens (total loan amount minus test transaction)
- Add Fireblocks note: "Loan return - [Contract Name] - Contract Expiry [Date]"
- Approve transaction (two approvers required)

**Step 4: Confirmation Email (Audit Evidence)**
- Send email to counterparty (DMM Ops email)
- Confirm loan repayment details:
  - Amount returned (tokens)
  - Transaction hash (blockchain link)
  - Contract expiry date
  - Outstanding balance: **Nil** (loan fully extinguished)
- Request confirmation of receipt

**Step 5: Portal Entry (Loan Repayment)**
- Navigate to **Portal** → **OTC Loans** → Select loan
- Go to **Repayments** section
- Enter repayment details:
  - Principal amount (tokens returned)
  - Date of repayment
  - Transaction hash (blockchain link)
- Submit entry

**Key Principle:**
- Loan return is **identical to premium payment workflow** (whitelist → test → send → confirm)
- Email confirmation is **mandatory** (audit evidence, prevents disputes)
- Portal entry is **mandatory** (Finance team tracking)

---

## **Why Email Confirmation Matters**

**Allan's Rationale:**
- **Telegram is editable** (messages can be changed after sending)
- **Email is immutable** (audit evidence, legal protection)
- If counterparty claims loan not returned, email provides proof of settlement

**Example Communication:**
```
Subject: Loan Repayment Confirmation - [Token Name] - [Contract Expiry Date]

Dear [Counterparty],

Confirming we have returned the loan for [Contract Name]:
- Tokens returned: [Amount] [Token]
- Transaction hash: [Blockchain link]
- Date: [Date]
- Outstanding balance: Nil

Please confirm receipt.

Best regards,
XBTO DMM Ops
```

---

# ⬥ Fireblocks Transaction Approval & Safety Protocols

## **Multi-Level Approval System**

**Approval Requirements:**
- **Two approvers required** for all transactions (multi-sig security)
- Approvers review transaction details before signing
- Provides "second set of eyes" on all crypto movements

**Who Can Approve (as of Transcript Date):**
- Diana
- Dan
- Allan
- Augusto
- Nico
- Others (check Fireblocks workspace settings)

---

## **Allan's Approval Protocol (Best Practices)**

**Key Principle:** "I question every single transaction"

**Why Questioning Matters:**
- **Crypto is a bearer asset** (holder has ownership rights)
- Irreversible transactions (blockchain finality)
- One mistake can result in total loss

**Approval Decision Logic:**

**Red Flags (STOP and Investigate):**
- ❌ Transaction to unknown address (e.g., "Allan private wallet")
- ❌ Transaction to non-whitelisted address
- ❌ Large value transaction (e.g., $1M+) without prior verification
- ❌ First-time transaction to new counterparty

**Green Lights (Likely Safe):**
- ✅ Transaction to known exchange (e.g., "Ato tokens going to BitMart")
- ✅ Token has been traded on that exchange for months
- ✅ Address is whitelisted
- ✅ Transaction matches expected workflow (premium payment, loan return)

---

## **Verification Using Transaction History**

**Purpose:** Confirm address has been used before (reduces risk)

**Process:**

**Step 1: Open Transaction History**
1. Go to **Fireblocks** → **Transaction History** (left sidebar)
2. Click **Filter** (right side, next to "Generate Report")

**Step 2: Filter by Destination**
1. Select **External Whitelist** under Destination
2. Click **All** → Select specific destination address
3. Filter transactions

**Step 3: Filter by Asset**
1. Under **Assets**, search for token (e.g., LMR)
2. Select token
3. Click **Filter Transactions**

**Step 4: Review Historical Transactions**
- Check if previous transactions exist to same destination
- Verify amounts, dates, approval history
- Confirm transaction pattern matches current request

**Example:**
- Sending 3,000 SOL to exchange
- Filter shows previous 1 SOL test transaction sent to same address (December 5, 2022)
- Confirms address is correct and previously used
- Safe to proceed

**Key Principle:**
- **If uncomfortable with transaction, check history FIRST**
- Historical transactions provide confidence (same address used before)
- If no historical transactions found, **extra caution required** (test transaction mandatory)

---

## **Test Transaction Best Practice**

**Allan's Rule:** "If you don't feel comfortable, just do a test"

**Why Test Transactions Matter:**
- Blockchain is **irreversible** (cannot recover if wrong address)
- Better to pay $5-$10 in gas fees than lose $60,000
- Easier to explain extra gas fees than explaining total loss

**When to Test:**
- ✅ **First-time transaction** to new address (always test)
- ✅ **Large value transaction** (e.g., $100,000+) even if address is whitelisted
- ✅ **Second-guessing yourself** (trust your instincts, test if uncertain)

**Test Transaction Process:**
1. Send small amount (e.g., $100 USDT or 100 tokens)
2. Confirm receipt with counterparty
3. Send residual amount (total minus test)
4. Document both transactions (Fireblocks notes, email confirmation)

**Allan's Track Record:**
- "I've spent an extra $1,000 in gas fees over my life here because I wanted to make sure every transaction went through"
- "I'd rather tell somebody 'I messed up a $100 transaction' than 'I lost $100,000'"

---

## **Fireblocks Approval Workflow**

**Step 1: Initiator Creates Transaction**
- Example: Diana initiates premium payment to token issuer
- Add Fireblocks note (purpose, contract reference)
- Submit transaction

**Step 2: Approval Request Sent**
- Fireblocks mobile app notification (to approvers)
- Slack notification in **#fireblocks-approvals** channel (if applicable)

**Step 3: Approvers Review Transaction**
- Open Fireblocks (desktop or mobile)
- Review transaction details:
  - Destination address (whitelisted?)
  - Amount (matches expected?)
  - Purpose (makes sense?)
  - Historical transactions (address used before?)

**Step 4: Approve or Reject**
- If everything checks out: **Approve**
- If red flags present: **Reject** and request clarification

**Step 5: Transaction Executes**
- After two approvals, transaction executes on blockchain
- Transaction hash generated (blockchain confirmation)
- Record transaction hash in portal (loan receipt or repayment entry)

---

## **Safety Checks Before Signing**

**Allan's Protocol (Self-Check Before Signing):**

**Question 1:** Have I sent to this address before?
- Check transaction history (filter by destination)
- If YES: Likely safe (historical precedent)
- If NO: Extra caution (test transaction mandatory)

**Question 2:** Is this address whitelisted?
- Verify address appears in Whitelisted Addresses list
- If NO: Cannot proceed (must whitelist first)

**Question 3:** Does the amount make sense?
- Compare to contract (matches premium or loan amount?)
- Check for decimal errors (e.g., 100,000 vs 1,000,000)
- Verify currency (USDT vs USDC)

**Question 4:** What is the purpose?
- Understand why transaction is being executed
- Verify timing (premium paid after loan receipt?)
- Confirm counterparty (correct token issuer?)

**If ANY question has uncertain answer: STOP. Investigate before approving.**

---

# ⬥ Fireblocks DeFi Wallet & Token Cleanup

## **DeFi Wallet Overview**

**What is DMM DeFi Wallet:**
- **Purpose:** Separate Fireblocks wallet used for DeFi transactions (decentralized exchange trading)
- **Name in Fireblocks:** "DMM DeFi" or "Fireblocks PITH MM"
- **Use Case:** When selling tokens on DeFi protocols (Uniswap, Curve, etc.)
- **Relationship to DMM Vault:** DeFi wallet is separate from main DMM vault (where all other assets live)

**When Assets End Up in DeFi Wallet:**
- After DeFi transactions (selling tokens on decentralized exchanges)
- After liquidity pool operations
- After staking/farming activities
- **Result:** Tokens scattered across DeFi wallet and DMM vault

**Why Token Cleanup Is Needed:**
- **Fragmentation:** Assets split between DeFi wallet and DMM vault
- **Liquidation:** Need all tokens in one place for efficient liquidation
- **Reconciliation:** Easier to track assets when consolidated in DMM vault
- **Inventory Management:** Central location simplifies inventory tracking

---

## **Token Cleanup Workflow (DeFi Wallet → DMM Vault)**

**Step 1: Identify Tokens to Move**
- Navigate to Fireblocks
- Search for DMM DeFi wallet (or "Fireblocks PITH MM")
- Identify token balance to transfer (e.g., 1.9 RTB)

**Step 2: Initiate Outflow Transaction**
- Click on token to transfer (e.g., RTB)
- Click **Outflow** (withdrawal button)
- Select destination: **DMM Vault** (or "DMM All Tokens")
- Click **Max** to transfer entire balance
- Add note: "DMM cleanup [token symbol]"
- Click **Transfer**

**Step 3: Approval Process**
- Transaction enters "Pending Approval" status
- Check who can approve (click information icon)
- **Authorized approvers:** Allan, Diana, Dan, Augusto, Nico (check current list in Fireblocks)
- **First approver:** Reviews transaction details and approves

**Step 4: Signature Process**
- Transaction moves to "Pending Signature" status
- **Signer:** Uses Fireblocks mobile app to sign transaction
- **Process:** Open Fireblocks app → Review transaction → Sign
- **Why Mobile:** Multi-factor authentication (physical device + biometrics)

**Step 5: Verify Transfer Completion**
- Navigate to Fireblocks asset list (left sidebar → + icon → Assets)
- Search for token (e.g., RTB)
- Verify all tokens now show in DMM vault (not DeFi wallet)
- **Confirmation:** Asset balance reflects consolidated total

---

## **Liquidation Context (Collating Tokens from Multiple Locations)**

**Common Token Locations Before Cleanup:**
1. **DMM Vault:** Main wallet (majority of tokens)
2. **DMM DeFi Wallet (PITH MM):** Tokens from DeFi transactions
3. **Exchanges:** Bitmart, Maxi, etc. (tokens on centralized exchanges)
4. **Sub-Accounts:** Exchange sub-accounts (if configured)

**Liquidation Preparation Steps:**
1. **Consolidate DeFi wallet → DMM vault** (this workflow)
2. **Consolidate exchange balances → DMM vault** (if needed)
3. **Verify total token count** (sum all locations)
4. **Get approval to liquidate** (from Mike or deal lead)
5. **Transfer to exchange for liquidation** (final step)

**Key Principle:**
- **Consolidation before liquidation:** Gather all tokens into DMM vault first
- **Single source of truth:** DMM vault as central repository
- **Final transfer:** DMM vault → Exchange (for actual liquidation)

---

## **Fireblocks Navigation for Token Cleanup**

**Finding DMM DeFi Wallet:**
- **Search bar:** Type "DMM DeFi" or "PITH MM"
- **Vault list:** Scroll to find DeFi wallet
- **Asset view:** Search by token symbol to see all locations

**Finding DMM Vault:**
- **Search bar:** Type "DMM Vault" or "DMM All Tokens"
- **Default view:** DMM vault usually shows first
- **Asset view:** Confirms all tokens after cleanup

**Checking Transaction Status:**
- **Transactions tab:** View pending approvals/signatures
- **Asset list:** Verify final balances after transfer

**Key Principle:**
- **Vault = Checking account** (main repository, DMM vault)
- **Exchanges = Other bank accounts** (external accounts)
- **DeFi wallet = Secondary account** (for DeFi-specific operations)

---

# ⬥ Portal Tracking & Data Entry

## **Portal Access**

**Who Has Access:**
- Allan (read + write)
- Diana (read + write - as of transcript date)
- Finance team (read access for reporting)

**Portal Structure:**
- **OTC Loans:** Loan receipt and repayment tracking
- **DMM Activity:** Option exercise, P&L tracking
- **DMM Inputs:** Trading activity, inventory positions
- **Trade Input:** Manual trades (e.g., Uniswap sales)

---

## **OTC Loans Page (Loan Tracking)**

**Purpose:** Track all outstanding loans, repayments, and balances

**Data Fields:**
1. **Currency:** Token name (e.g., Ato, Pith, Alamar)
2. **Initial Amount:** Original loan amount (e.g., 12.5M tokens)
3. **Outstanding Amount:** Current loan balance (reduces with repayments)
4. **Trade Date:** Date loan received
5. **Counterparty:** Token issuer name
6. **Notes:** Additional context (exchange held, Fireblocks vault, etc.)

**Example:**
- **Alamar:** Initial loan 12.5M, Outstanding 6.25M (two repayments made)
- **Water:** Initial loan [amount], Outstanding [amount], Notes: "Received on XC and Gate directly"

---

## **Repayments Section (Loan Repayment Tracking)**

**Purpose:** Record each loan repayment (option exercise or full loan return)

**Process:**
1. Navigate to **OTC Loans** → Select loan
2. Go to **Repayments** section (hamburger menu, left side)
3. Click **Repay Principal Amount**
4. Enter repayment details:
   - **Principal Amount:** Tokens returned (e.g., 3.125M tokens)
   - **Date:** Repayment date
   - **Principal Transaction Hash:** Blockchain link (Fireblocks transaction)

**Example (Alamar):**
- **Option Expiry 1:** 3.125M tokens repaid (transaction hash: [link])
- **Option Expiry 2:** 3.125M tokens repaid (transaction hash: [link])
- **Outstanding Balance:** 6.25M tokens (50% of original loan)

**Key Principle:**
- **MANDATORY portal entry** for all repayments (Finance team tracking)
- Transaction hash provides audit trail (reperformable verification)
- Outstanding balance automatically updates after each repayment

---

## **Live Hive Access (Real-Time Balance Tracking)**

**Purpose:** Provide live balance view across all exchanges and wallets

**Access:**
- Allan will grant Diana access to **Live Hive** (formerly Live Rescue)
- Navigate to **Middle Office** (top banner: XBTO → Front Office → Research → **Middle Office**)

**Use Case:**
- Trading team asks: "How many tokens do we have?"
- Diana can provide live balance instantly (no manual calculation)
- Aggregates balances across all exchanges, Fireblocks vaults, DeFi wallets

---

# ⬥ Setting Up Exchanges & Connecting to Portal

## **Overview**

**Complexity:** Half-day to full-day task per exchange

**Topics Covered (Future Session):**
- Creating exchange accounts
- Generating API keys
- Connecting APIs to portal
- Sub-account configuration
- Troubleshooting exchange-specific nuances

**Allan's Approach:**
- Google for exchange-specific instructions
- Reference existing exchange setups (copy API settings, permissions)
- Reach out to exchange support if issues arise
- Trial and error (each exchange has unique nuances)

**Key Principle:**
- "Most of it is super intuitive. Little arrows you click, hover, it tells you what to do."
- "Can't really break anything because so many levels of approval"
- "If you're setting up for the first time, reference what was done on another exchange"

---

# ⬥ Key Contacts & Team Structure

## **FinOps Team (Loan Receipt, Premium Payment, Loan Return)**

**Diana Sung:**
- Primary FinOps contact for DMM operations
- Handles loan receipt, premium payments, loan returns
- Portal data entry (loan tracking, repayments)

**Dan:**
- FinOps lead
- Fireblocks approver

---

## **Trading Team (Deal Negotiation, Option Decisions)**

**Douglas Comin:**
- Trader (options expert)
- Negotiates DMM deals
- Decides whether to exercise options (in the money vs out of the money)
- Calculates premium renegotiations

**Nico:**
- Trading team
- Works with Douglas on deal structuring
- Fireblocks approver

---

## **Technical Team (Algo Setup, Portal Development)**

**Augusto:**
- CTO (Stablehouse)
- Creates Fireblocks wallets for new tokens
- Whitelists contract addresses
- Fireblocks approver

**Vincent:**
- Quant (algorithm developer)
- Sets up trading algorithms (T-WAP, Delta Hedger, Buzzing Bees)
- Calculates warrant values and strikes

**Greg:**
- Tech team (portal development)
- Provides portal access
- Works on data aggregation and reporting

---

## **Finance Team (Reporting, Fiat Payments)**

**Alhou:**
- Finance lead
- Handles fiat premium payments (wire transfers)
- Receives portal data for financial reporting

**Mark:**
- Finance team
- Works with Alhou on treasury management

---

## **Operations Team (Fireblocks, Exchange Management)**

**Allan Van Der Meer:**
- Operations lead (Bermuda-based)
- Extensive Fireblocks experience (4.5 years)
- Manages exchange relationships
- Provides training and guidance to Diana

**Key Knowledge:**
- "I don't retain knowledge that can be copied from somewhere else"
- "Key to this job is Google"
- Fireblocks power user (super intuitive, no complaints)

---

# ⬥ Key Principles & Best Practices

## **1. Always Test First-Time Transactions**

**Rule:** Test transaction is **MANDATORY** for first-time addresses

**Why:**
- Blockchain is irreversible
- Better to lose $10 in gas fees than $100,000 in principal
- Provides confidence before sending large amounts

---

## **2. Question Every Transaction**

**Rule:** Understand what every transaction is before approving

**Why:**
- Crypto is a bearer asset (holder has ownership)
- Approvers provide second set of eyes
- Prevents errors, fraud, or accidental loss

---

## **3. Use Transaction History for Verification**

**Rule:** Check historical transactions before sending to address

**Why:**
- Confirms address has been used before (safe precedent)
- Identifies potential typos or errors
- Provides confidence for large transactions

---

## **4. Document Everything via Email**

**Rule:** Send confirmation emails for all premium payments and loan returns

**Why:**
- Telegram messages are editable (not audit-proof)
- Email provides immutable audit evidence
- Prevents disputes ("you didn't pay us" vs "yes we did, here's proof")

---

## **5. Portal Entry is ALWAYS Required**

**Rule:** Enter ALL loans in portal (Fireblocks or exchange, Layer 1 or Layer 2)

**Why:**
- Finance team relies on portal data for financial reporting
- Provides centralized tracking for all outstanding loans
- Enables loan lifecycle management (receipt → repayment → extinguish)

---

## **6. Premium Paid AFTER Loan Receipt**

**Rule:** Do NOT pay premium until loan is received (or very close to transaction start)

**Why:**
- Premium is compensation for market-making service
- Service cannot start until inventory (loan) is received
- Paying premium before loan creates risk (no recourse if loan not received)

---

# ⬥ Quick Reference: Common Workflows

## **New Token Launch Checklist**

**Pre-Launch:**
- [ ] Obtain contract address (from due diligence doc or token issuer)
- [ ] Send contract address to Augusto (request wallet creation in DMM vault)
- [ ] Verify wallet created in Fireblocks (check DMM vault accounts)

**Loan Receipt:**
- [ ] Receive test transaction (verify in Fireblocks UI)
- [ ] Confirm receipt with counterparty via email
- [ ] Receive full loan amount
- [ ] Enter loan in portal (OTC Loans page, include all details)

**Premium Payment:**
- [ ] Verify premium is due (check contract summary)
- [ ] Whitelist counterparty address (if not already whitelisted)
- [ ] Send test transaction ($100 USDT/USDC)
- [ ] Confirm receipt with counterparty
- [ ] Send residual premium amount
- [ ] Send confirmation email (audit evidence)

**Loan Return:**
- [ ] Verify contract expiry date
- [ ] Whitelist counterparty address (if not already whitelisted)
- [ ] Send test transaction (100 tokens)
- [ ] Confirm receipt with counterparty
- [ ] Send residual loan amount
- [ ] Send confirmation email (audit evidence)
- [ ] Enter repayment in portal (OTC Loans → Repayments section)

---

## **Fireblocks Safety Checklist**

**Before Approving Any Transaction:**
- [ ] Understand what transaction is (purpose, counterparty, amount)
- [ ] Check transaction history (has address been used before?)
- [ ] Verify address is whitelisted
- [ ] Confirm amount matches expected (contract, email, Telegram)
- [ ] Check for red flags (unknown destination, large value, first-time address)
- [ ] If uncomfortable: STOP. Send test transaction or request clarification.

# ⬥ Contract Structure & Option Mechanics

## **Contract Components (Three Parts)**

**Part 1: Service Agreement (Primary Obligation)**
- **Service:** Market-making on agreed exchanges
- **KPIs:** Uptime, spread, liquidity requirements
- **Compensation:** No retainer fee, paid via warrants (options)

**Part 2: Loan Agreement (Enables Service)**
- **Purpose:** Provide inventory for market-making activities
- **Loan Term:** Typically 1 year (with quarterly option periods)
- **Repayment:** Via option exercise (if in the money) or token return (if out of the money)

**Part 3: Option Agreement (Compensation)**
- **Warrants:** Right to purchase tokens at strike prices
- **Structure:** Typically 4 options over 1 year (quarterly)
- **Strikes:** Multiple strikes at different volatility levels (100%, 120%, 140%, 160% of T-WAP)
- **Premium:** Paid for each option period (amount negotiable, often TBD for future options)

**Key Principle:**
- Market-making service is **primary obligation** (not the loan)
- Loan is **secondary** (enables market making by providing inventory)
- Options are **compensation** (instead of retainer fee)

---

## **New Contract Structure (Quarterly Options)**

**Timeline:** 1-year contract with 4 quarterly option periods

**Loan Structure:**
- **Year 1 Start:** Receive full loan (e.g., 12.5M tokens)
- **Quarter 1 (90 days):** Option to exercise 25% of loan (e.g., 3.125M tokens)
- **Quarter 2 (90 days):** Option to exercise another 25% (e.g., 3.125M tokens)
- **Quarter 3 (90 days):** Option to exercise another 25%
- **Quarter 4 (90 days):** Option to exercise final 25%

**Key Principle:**
- Can only repay **one-fourth of loan per quarter** (via option exercise or token return)
- Cannot take money out between quarters (locked in until option expiry)
- If option exercised: Loan balance reduces by notional amount
- If option not exercised: Return tokens, loan balance remains for next quarter

**Example (Lumiring Contract):**
- **Initial Loan:** 12.5M tokens
- **Option 1 Notional:** 3.125M tokens (25%)
- **Option 1 Strike:** [Strike price]
- **If Exercised:** Pay (3.125M × strike price) USDT, loan reduces to 9.375M
- **If Not Exercised:** Return 3.125M tokens, loan remains 12.5M for next quarter

---

## **Old Contract Structure (Reference)**

**Context:** Older contracts had different structure (mentioned in transcript for comparison)

**Key Differences:**
- Some contracts had loan tied directly to option repayment (option as repayment tool)
- Some contracts had no premium paid for options
- New contracts clearly separate service, loan, and options (cleaner structure)

---

# ⬥ Option Exercise Mechanics

## **Scenario 1: Out of the Money (Do NOT Exercise)**

**Definition:** Token price is below strike price (not profitable to exercise)

**Example:**
- **Strike:** $0.50
- **Market Price:** $0.30
- **Decision:** Do NOT exercise (cheaper to buy on market than exercise at $0.50)

**Repayment Method:** Return tokens (not USDT)

**Process:**
1. **Build Inventory:** If short on tokens, execute T-WAP to buy tokens at market price
2. **Collate Tokens:** Aggregate from exchanges, Fireblocks, DeFi wallets
3. **Return Tokens:** Send tokens back to issuer (follow loan return workflow)
4. **Portal Entry:** Record loan repayment in portal (OTC Loans → Repayments)

**Key Principle:**
- Repayment is in **tokens** (what the issuer wants)
- T-WAP executed **a few days before expiry** (ensures sufficient inventory)
- Allan collates inventory, Douglas confirms exercise decision

---

## **Scenario 2: In the Money (Exercise Option)**

**Definition:** Token price is above strike price (profitable to exercise)

**Example:**
- **Strike:** $0.50
- **Market Price:** $0.70
- **Decision:** Exercise option (buy at $0.50, immediate profit of $0.20 per token)

**Repayment Method:** Pay USDT (strike price × notional), reduce loan balance

**Process:**
1. **Douglas Decides to Exercise:** Sends email to Allan confirming exercise decision
2. **Calculate Payment:** Notional × Strike Price = USDT owed
3. **Send USDT to Issuer:** Follow premium payment workflow (whitelist, test, send, confirm)
4. **Loan Balance Reduces:** Portal automatically updates (loan reduced by notional exercised)
5. **Portal Entry:** Update DMM Inputs (tracks P&L from option exercise)

**Key Principle:**
- Option exercise **reduces loan balance** (loan amount decreases by notional exercised)
- Remaining loan continues for future option periods
- P&L is realized when option is exercised (bought tokens at strike, can sell at market)

**Example (Lumiring):**
- **Initial Loan:** 12.5M tokens
- **Option 1 Exercised:** 3.125M tokens at strike price
- **New Loan Balance:** 9.375M tokens (12.5M - 3.125M)
- **Options 2-4:** Continue with reduced loan amount

---

## **Scenario 3: Partial Exercise (Multiple Strikes)**

**Definition:** Contract has multiple strikes (e.g., $0.50 and $1.00), token price between strikes

**Example:**
- **Strike 1:** $0.50 (50,000 tokens)
- **Strike 2:** $1.00 (50,000 tokens)
- **Market Price:** $0.70
- **Decision:** Exercise Strike 1 only ($0.50), do NOT exercise Strike 2 ($1.00)

**Repayment Method:** **Mixed** (USDT for in-the-money strike, tokens for out-of-the-money strike)

**Process:**
1. **Exercise Strike 1:** Pay (50,000 × $0.50) = $25,000 USDT
2. **Do NOT Exercise Strike 2:** Return 50,000 tokens
3. **Mixed Repayment:** Send both USDT and tokens to issuer
4. **Portal Entry:** Record both repayment types

**Key Principle:**
- Can exercise **partial strikes** (not all-or-nothing)
- Right to be "stupid" (can exercise out-of-the-money if inventory management requires it)
- Operational risk management may dictate exercising slightly out-of-the-money strikes

---

## **Option Exercise Decision Logic (Douglas - Trader)**

**Decision Factors:**

**1. Market Price vs Strike Price:**
- If market > strike: Exercise (profitable)
- If market < strike: Do NOT exercise (cheaper to buy on market)

**2. Inventory Considerations:**
- If low inventory and token illiquid: May exercise slightly out-of-the-money to avoid buying on market (slippage risk)
- If sufficient inventory: Follow strict in-the-money vs out-of-the-money logic

**3. Delta Management:**
- Options are **linear in time** (delta adjusts daily)
- Not a last-minute decision (monitored throughout option period)
- Day before expiry: Douglas sends courtesy message to Allan ("looks good, expect to exercise")
- Day of expiry: Douglas sends formal email with exercise decision

**Communication Protocol (Douglas → Allan):**
```
Subject: Option Exercise Decision - [Token] - Option [N]

Dear Allan,

Option expiry for [Token] - [Date]

Exercise decision:
- Strike 1 ($0.50, 50,000 tokens): EXERCISE - Pay $25,000 USDT
- Strike 2 ($1.00, 50,000 tokens): DO NOT EXERCISE - Return 50,000 tokens

Total repayment:
- USDT: $25,000
- Tokens: 50,000 [TOKEN]

Please send to counterparty: [Email/Telegram]

Best regards,
Douglas
```

---

## **Loan Reduction Mechanics (When Option Exercised)**

**Key Principle:** Exercising option **reduces loan balance** for remainder of contract

**Example Timeline:**

**Initial State:**
- Loan: 12.5M tokens
- Contract: 1 year, 4 quarterly options
- Each option notional: 3.125M tokens (25% of loan)

**After Option 1 Exercised (Quarter 1):**
- Loan: 9.375M tokens (12.5M - 3.125M)
- Options 2-4: Continue with reduced loan balance

**After Option 2 Exercised (Quarter 2):**
- Loan: 6.25M tokens (9.375M - 3.125M)
- Options 3-4: Continue with reduced loan balance

**After Option 3 NOT Exercised (Quarter 3):**
- Loan: 6.25M tokens (no change, returned 3.125M tokens instead)
- Option 4: Continue with same loan balance

**After Option 4 Exercised (Quarter 4):**
- Loan: 3.125M tokens (6.25M - 3.125M)
- Contract ends, return remaining 3.125M tokens

**Key Principle:**
- Loan balance is **dynamic** (reduces with each option exercise)
- If option NOT exercised: Loan balance remains unchanged (tokens returned, not loan reduced)
- At contract end: Return **outstanding loan balance** (may be full amount or reduced amount)

---

# ⬥ Inventory Management & T-WAP Execution

## **T-WAP (Time-Weighted Average Price)**

**Purpose:** Buy tokens at market price over time (if short on inventory for loan return)

**When T-WAP Executed:**
- A few days before option expiry
- Only if NOT exercising option (need to return tokens)
- Only if short on inventory (don't have enough tokens to return)

**Example:**
- **Loan to return:** 100,000 tokens
- **Current inventory:** 60,000 tokens (short 40,000)
- **Action:** Execute T-WAP to buy 40,000 tokens over 3-5 days
- **Result:** Have 100,000 tokens ready to return at expiry

**Who Executes:**
- Trading team (Douglas, Nico) enters T-WAP order
- Algorithms execute T-WAP over designated time period
- Allan collates tokens from exchanges to Fireblocks for return

**Key Principle:**
- T-WAP is **contingency** (only if short on inventory)
- Executed **before expiry** (not last-minute)
- Ensures XBTO can fulfill loan return obligation

---

## **Building Inventory During Contract**

**Market-Making Generates Inventory:**
- Buzzing Bees (market-making algorithms) buy and sell tokens continuously
- If net buyer: Accumulate tokens (reduces need for T-WAP at expiry)
- If net seller: Reduce tokens (may need T-WAP at expiry)

**Delta Hedger Adjusts Inventory:**
- If warrants are in the money: Delta Hedger sells tokens (reduces inventory)
- If warrants are out of the money: Delta Hedger buys tokens (increases inventory)
- Goal: Maintain delta-neutral position relative to warrant exposure

**Result:**
- By expiry, inventory position reflects warrant status
- If out of the money: Generally have sufficient inventory (Delta Hedger bought tokens)
- If in the money: Generally short on inventory (Delta Hedger sold tokens, will exercise option)

---

# ⬥ Portal Tracking for Loan Lifecycle

## **Initial Loan Entry (Day 1)**

**Process:**
1. Navigate to **Portal** → **OTC Loans**
2. Enter full loan value (e.g., 12.5M tokens)
3. Record trade date (loan receipt date)
4. Record counterparty (token issuer name)

**Portal Display:**
- **Currency:** Token name
- **Initial Amount:** 12.5M
- **Outstanding Amount:** 12.5M (full loan at start)

---

## **Quarterly Updates (Each Option Expiry)**

**Scenario A: Out of the Money (Do NOT Exercise)**

**Process:**
1. Navigate to **Portal** → **OTC Loans** → Select loan
2. Go to **Repayments** section
3. Record loan repayment:
   - Principal Amount: Tokens returned (e.g., 3.125M)
   - Date: Expiry date
   - Transaction Hash: Blockchain link
4. Outstanding balance updates automatically (12.5M → 9.375M)
5. Trading team updates **DMM Activity page** (new option parameters)

**Portal Display After Repayment:**
- **Initial Amount:** 12.5M (unchanged)
- **Outstanding Amount:** 9.375M (reduced by 3.125M repayment)

---

**Scenario B: In the Money (Exercise Option)**

**Process:**
1. Navigate to **Portal** → **DMM Inputs**
2. Record option exercise:
   - Notional exercised: Tokens purchased (e.g., 3.125M)
   - Strike price: Price paid per token
   - USDT paid: (Notional × Strike)
   - Date: Expiry date
3. Portal tracks P&L from option exercise
4. Outstanding loan balance reduces automatically (12.5M → 9.375M)

**Portal Display After Exercise:**
- **Initial Amount:** 12.5M (unchanged)
- **Outstanding Amount:** 9.375M (reduced by 3.125M exercised)
- **P&L:** Captured in DMM Inputs (tracks profit from option)

---

## **Contract Termination (End of Year)**

**Scenario A: All Options Exercised**
- Outstanding loan: 0 tokens (all notional exercised over 4 quarters)
- No tokens to return
- P&L realized from all 4 option exercises

**Scenario B: No Options Exercised**
- Outstanding loan: 12.5M tokens (full original loan)
- Return all tokens to issuer
- P&L comes from trading algorithms only (no option profit)

**Scenario C: Mixed (Some Exercised, Some Not)**
- Outstanding loan: Partial amount (e.g., 6.25M if 2 options exercised)
- Return remaining tokens at contract end
- P&L comes from exercised options + trading algorithms

---

# ⬥ P&L Calculation & Financial Reporting

## **Balance Sheet View (Assets - Liabilities)**

**Assets:**
1. **Coin Positions:** Total tokens held across all exchanges and Fireblocks
2. **USDT/USDC Positions:** Dollar balances from trading activities
3. **Coin Value:** Mark-to-market value of token positions

**Liabilities:**
1. **Coin Liability (Out of the Money):** Tokens owed to issuer (if not exercising)
2. **USD Liability (In the Money):** USDT owed to issuer (if exercising) = Notional × Strike

**Net Position:**
- **Assets minus Liabilities** = P&L from trading
- **Plus Warrant Value** (if in the money) = Total P&L

---

## **P&L Calculation at Contract End**

**Formula:**
```
Total P&L = (Inventory Value - Loan Value) + Warrant Profit

Where:
- Inventory Value = Sum of all token + USDT holdings across exchanges/Fireblocks
- Loan Value = Outstanding loan balance (tokens owed)
- Warrant Profit = Sum of all exercised options (bought at strike, can sell at market)
```

**Example (Simplified):**
- **Initial Loan:** 12.5M tokens
- **Outstanding Loan at End:** 6.25M tokens (2 options exercised)
- **Inventory:** 6.25M tokens + $3.3M USDT
- **Loan Return:** 6.25M tokens (extinguish loan)
- **Remaining:** $3.3M USDT (net P&L)

**Breakdown:**
- $4.2M proceeds from initial T-WAP (sold 10M tokens at $0.42)
- Minus $260K cost to buy back 7.7M tokens (Delta Hedger bought at low prices)
- Equals ~$3.9M profit from T-WAP + Delta Hedger
- Minus ~$600K losses from market-making algorithms (Buzzing Bees, Hornets)
- Equals ~$3.3M net P&L

---

## **Realized vs Unrealized P&L (Note)**

**Issue Identified in Transcript:**
- "Realized" vs "Unrealized" P&L can be misleading (dollar-myopic)
- If out of the money: Most P&L shows as "unrealized" (held in tokens, not sold for dollars)
- If in the money: Most P&L shows as "realized" (tokens sold, converted to dollars)

**Key Principle:**
- **Realized/Unrealized distinction is NOT the right metric** for DMM deals
- Better metric: **Total assets minus total liabilities** (balance sheet view)
- At contract end, P&L is calculated as: Inventory minus Loan plus Warrant profit

---

# ⬥ Key Roles & Responsibilities

## **Allan Van Der Meer (Operations Lead)**

**Responsibilities:**
- Collate inventory from exchanges and Fireblocks
- Execute loan returns and premium payments
- Manage Fireblocks transactions and approvals
- Provide operational guidance and training

**Knowledge Base:**
- 4.5 years Fireblocks experience
- Extensive exchange management experience
- Safety-first approach (test transactions, verification protocols)

**Communication:**
- Available for questions via Slack/Telegram
- "If you're spinning your wheels, don't spin. Call me. Happy to help."

---

## **Douglas Comin (Trader - Options Expert)**

**Responsibilities:**
- Decide whether to exercise options (in the money vs out of the money)
- Negotiate premiums at each option expiration
- Monitor warrant values and deltas
- Execute T-WAPs (if short on inventory before expiry)

**Knowledge Base:**
- Options trading expert
- Works closely with Vincent (quant) on warrant valuation
- Manages multiple DMM deals simultaneously

**Communication:**
- Sends exercise decision email at option expiry (Day-1: courtesy, Day 0: formal)
- Email includes: Strike prices, exercise decision, repayment breakdown (USDT + tokens)

---

## **Diana Sung (FinOps - DMM Operations)**

**Responsibilities:**
- Execute loan return and premium payment workflows
- Portal data entry (loan tracking, repayments)
- Fireblocks transaction approval
- Coordinate with Trading team (Douglas) and Operations (Allan)

**Learning Phase:**
- As of transcript date: Training on DMM operations
- Building muscle memory for Fireblocks and portal workflows

---

## **Sumit Bose (Business Development)**

**Responsibilities:**
- Negotiate DMM contracts with token issuers
- Prepare due diligence documents (includes contract address, token details)
- Coordinate premium renegotiations at option expiry
- Facilitate between Trading team and token issuers

**Note:**
- Does NOT have Fireblocks or exchange access (as of transcript date)
- Facilitates and coordinates, does not execute transactions

---

# ⬥ Contract Summary Page (Quick Reference)

## **Where to Find All Contract Details**

**Location:** Last page of contract (after signatures)

**Schedule D (Contract Summary):**
- **Loan Amount:** Total tokens loaned (e.g., 2M STAR tokens)
- **Loan Repayment Date:** 90 days after commencement
- **Repayment Amount:** Tokens to return if not exercising (e.g., 500,000 tokens)
- **Number of Options:** Typically 1-4 options
- **Notional Value per Option:** Amount covered by each option (e.g., 500,000 tokens)
- **Strike Prices:** Price per token for each option
- **Option Premium:** Fee paid for each option
- **Basis:** Reference price for strike calculations

**Why This Page is Critical:**
- **One-page summary** of all pertinent contract terms
- **Quick reference** for loan receipt, premium payment, option exercise decisions
- **Avoids reading 20-page contract** every time

**Allan's Approach:**
- "When I want to view the whole contract, I look at this page"
- "This one-page summary is everything we need to know"

**Example (Star Contract):**
- **Token:** STAR
- **Loan Amount:** 2M tokens
- **Loan Repayment:** 90 days after start, return 500,000 tokens
- **Options:** 1 option, notional 500,000 tokens
- **Strike:** $0.20
- **Premium:** [Amount] USDT

**Using Contract Summary for Operations:**
1. **Loan Receipt:** Check loan amount (2M STAR) → Verify receipt in Fireblocks
2. **Premium Payment:** Check premium amount → Pay within 90 days
3. **Option Exercise:** Check strike ($0.20) and notional (500,000) → Calculate USDT owed if exercising
4. **Loan Return:** Check repayment amount (500,000) → Return if not exercising

---

# ⬥ Premium Payment Timing & Frequency

## **When Premiums are Paid**

**Timing Rule:**
- Premium is paid **AFTER loan is received** (or very close to transaction start)
- Do NOT pay premium before loan receipt (creates risk)

**Frequency by Contract:**
- **Upfront:** Some contracts require premium at inception (Option 1 premium paid immediately)
- **Quarterly:** Some contracts require premium at each option expiry (before next option period)
- **Variable:** Some contracts have zero first premium, subsequent premiums TBD

**Example (Pith):**
- **Option 1-4:** Premiums paid quarterly
- **Reason:** Token performed well (generated profit for XBTO)
- **Result:** Paid premiums every 3 months

**Example (Other Deals During Bear Market):**
- **Option 1:** Zero premium (bear market, losses incurred)
- **Options 2-4:** Zero premiums (renegotiated based on market conditions)
- **Reason:** Market weak, XBTO lost money on trading
- **Result:** Token issuer agreed to waive premiums

---

## **Premium Renegotiation Protocol**

**At Each Option Expiry:**
1. **Assess Market Conditions:**
   - Bull market vs bear market
   - Token price performance
   - Liquidity conditions

2. **Assess XBTO P&L:**
   - Trading algorithms profitable or loss-making?
   - Warrant in the money or out of the money?
   - Overall deal profitability

3. **Negotiate with Token Issuer:**
   - If performing well: Pay premium as agreed (or higher)
   - If performing poorly: Request zero premium or reduced premium
   - Document agreement via email or contract amendment

4. **Update Contract Documentation:**
   - Record renegotiated premium in contract summary
   - Update Jira with new premium amount
   - Communicate to FinOps (Diana) for execution

**Key Principle:**
- Future premiums (Options 2-4) are often **TBD** in initial contract
- Renegotiation based on **market conditions + token performance + XBTO P&L**
- Token issuers are generally flexible (not professional option traders, open to discussion)

---

# ⬥ Key Insights from Allan

## **1. Google is Your Best Friend**

**Allan's Advice:**
- "The key to this job is Google"
- "Most items you can actually do, I just Google a lot of the stuff"
- **Examples:**
  - "Fireblocks supported tokens" → Find full list
  - "How to create Binance sub-account" → Step-by-step guide
  - Exchange-specific issues → Google or contact exchange support

---

## **2. Fireblocks is Intuitive (Can't Break Anything)**

**Allan's Experience:**
- 4.5 years using Fireblocks (no complaints)
- Product has developed significantly over time
- Super intuitive (little arrows, hover tooltips)
- Multi-level approval prevents mistakes (can't send to wrong address without review)

**Key Principle:**
- "You can't really break anything because so many levels of approval"
- Safe to explore and learn by doing
- Mistakes are caught by approval process before execution

---

## **3. Test Transactions Are Worth the Cost**

**Allan's Philosophy:**
- "Easier to explain paying an extra $5-$10 in gas fees than losing $60,000"
- "I've spent an extra $1,000 in gas fees in my life because I wanted to make sure every transaction went through"
- "I'd rather explain 'I messed up a $100 transaction' than 'I lost $100,000'"

**When to Test:**
- First-time transactions (always)
- Large value transactions (even if address is known)
- Any time you're second-guessing yourself (trust your instincts)

---

## **4. Don't Retain Knowledge That Can Be Copied**

**Allan's Approach:**
- "I don't retain knowledge that can be copied from somewhere else at a future date"
- Reference existing setups when creating new ones (API settings, exchange configs)
- Use transaction history to verify addresses
- Google for exchange-specific nuances (don't memorize)

**Application:**
- When creating new sub-account: Reference existing sub-account setup
- When configuring new exchange API: Copy settings from previous exchange
- When whitelisting address: Check if similar address was whitelisted before

---

# ⬥ Quick Reference: Loan Lifecycle

**1. Contract Signed:**
- [ ] Obtain contract summary (last page)
- [ ] Note loan amount, strike prices, premiums, expiry dates
- [ ] Add to Jira (timeline for premiums, option expiries)

**2. Loan Receipt:**
- [ ] Receive test transaction (verify in Fireblocks)
- [ ] Receive full loan amount
- [ ] Enter loan in portal (OTC Loans page)
- [ ] Confirm receipt with counterparty via email

**3. Premium Payment (If Applicable):**
- [ ] Verify premium is due (contract summary)
- [ ] Whitelist counterparty address (if not already whitelisted)
- [ ] Send test transaction
- [ ] Send residual premium amount
- [ ] Send confirmation email

**4. Market-Making Activities:**
- [ ] Trading algorithms execute (Buzzing Bees, Delta Hedger)
- [ ] Monitor inventory positions
- [ ] Coordinate with Trading team (Douglas) on option exercise outlook

**5. Option Expiry (Quarterly):**
- [ ] Douglas decides: Exercise or not?
- [ ] If exercising: Send USDT (strike × notional), reduce loan balance
- [ ] If not exercising: Build inventory via T-WAP (if needed), return tokens
- [ ] Portal entry (repayment or exercise)
- [ ] Renegotiate next option premium (if applicable)

**6. Contract End:**
- [ ] Return outstanding loan balance (tokens)
- [ ] Calculate final P&L (inventory - loan + warrant profit)
- [ ] Transfer profit to treasury wallet (operational funds)

---

# ⬥ Daily Reporting Structure & Data Sources

## **Purpose of Daily Reports**

**Goal:** Provide daily P&L and position view for each DMM deal

**Key Stakeholders:**
- **Finance Team:** Financial reporting, balance sheet accuracy
- **Trading Team:** P&L tracking, risk management
- **Operations Team:** Inventory management, loan tracking

**Report Objective:**
- Test and rely on report accuracy
- Understand source of each category
- Enable reconciliation and validation

---

## **Report Categories & Data Sources**

### **Category 1: Loan (Liability)**

**Source:** Portal → OTC Loans page

**What it Shows:**
- Current outstanding loan amount (e.g., 20M tokens)
- Coin liability (tokens owed to issuer)

**Data Entry:**
- Allan enters initial loan value at contract inception
- Portal automatically updates with repayments/exercises

**Example (Pith):**
- **Initial Loan:** 20M PITH
- **Outstanding:** 20M PITH (no repayments yet)
- **Source:** Portal database (OTC Loans)

---

### **Category 2: Portfolio Positions (Assets)**

**Source:** All trades across all exchanges → Aggregated by portfolio

**Portfolio Types:**
1. **T-WAP Portfolio:** Initial short position (sold tokens at T-WAP price)
2. **Delta Hedger B Portfolio:** Dynamic hedging (buys/sells to maintain delta neutral)
3. **USD DMM Portfolio:** Market-making algorithms (Buzzing Bees, Hornets)

**What it Shows:**
- **Coin Position:** Net tokens held (long or short)
- **Dollar Position:** Net USDT/USDC held (residual from trading)
- **P&L:** Cumulative profit/loss from trading

**Data Source:**
- All executions across all exchanges
- Filtered by portfolio assignment
- Aggregated position and P&L

---

### **Category 3: P&L (Realized + Unrealized)**

**Source:** Execution data → Position × Price = P&L

**How Calculated:**
1. Pull all trades for each portfolio
2. Calculate net position (buys minus sells)
3. Mark position to market price
4. Compute P&L (trading price vs current price)

**Note on Realized/Unrealized:**
- **Realized:** Portion of P&L that's been sold for dollars
- **Unrealized:** Portion of P&L still in token position
- **Issue:** Can be misleading (dollar-myopic, see P&L Calculation section above)

---

## **Portfolio Breakdown (Pith Example)**

**Initial State:**
- **Loan Received:** 20M PITH tokens

**T-WAP Portfolio:**
- **Action:** Sold 10M PITH (initial short to create synthetic short)
- **Proceeds:** $4.2M USDT (weighted average price: $0.42)
- **Purpose:** Generate dollar collateral, create short position to hedge warrants
- **Result:** Short 10M PITH, Long $4.2M USDT

**Delta Hedger B Portfolio:**
- **Action:** Buy back PITH over 10 months (as warrants move out of the money)
- **Bought:** 7.7M PITH
- **Cost:** $263K USDT (net cost after P&L)
- **P&L:** $2M profit (bought at low prices, offset T-WAP short)
- **Result:** Long 7.7M PITH, Short $263K USDT, $2M P&L captured

**USD DMM Portfolio (Market-Making):**
- **Strategies:** Buzzing Bees (OKX, Gate), Hornets (OKX), Pith Perp (OKX)
- **Purpose:** Fulfill KPI requirements (uptime, spread, liquidity)
- **P&L:** Small losses (~$600K across all market-making strategies)
- **Result:** Net short position, losses from providing liquidity in volatile market

**Net Position (Current State - 10 Months In):**
- **Coin Assets:** 10M (original loan) - 10M (T-WAP sold) + 7.7M (Delta Hedger bought) = 7.7M PITH held
- **Dollar Assets:** $4.2M (T-WAP proceeds) - $263K (Delta Hedger cost) - $600K (market-making losses) = ~$3.3M USDT
- **Loan Liability:** 20M PITH (no options exercised yet)
- **Net Short:** 2.2M PITH (need to buy back 2.2M before loan return)

**At Contract End (If Not Exercising):**
- Delta Hedger will buy back remaining 2.2M PITH (as warrants go to zero)
- Final position: 20M PITH (ready to return) + $3.3M USDT (net P&L)
- Return 20M PITH to issuer, keep $3.3M USDT as profit

---

## **Position Roll-Forward (How Inventory Changes)**

**Purpose:** Track inventory from loan inception to current state

**Calculation:**
```
Current Inventory = Initial Loan + Net Trades

Where:
- Initial Loan = Starting token amount (e.g., 20M PITH)
- Net Trades = Sum of all buys minus all sells across all portfolios
```

**Example (Pith - 10 Months In):**
- **Starting:** 20M PITH (loan received)
- **T-WAP:** -10M PITH (sold)
- **Delta Hedger:** +7.7M PITH (bought)
- **Buzzing Bees:** -0.5M PITH (net sold from market-making)
- **Current:** 17.2M PITH held
- **Loan Owed:** 20M PITH
- **Net Short:** 2.8M PITH (need to buy before return)

**Report Provides:**
- Dollar value of inventory (mark-to-market)
- Position in both tokens and dollars
- Net position (assets minus liabilities)

---

## **Liability Calculations (In vs Out of the Money)**

**Out of the Money (Do NOT Exercise):**
- **Liability Type:** Coin liability (tokens owed)
- **Calculation:** Outstanding loan balance (e.g., 20M tokens)
- **Repayment:** Return tokens (not dollars)

**In the Money (Exercise Option):**
- **Liability Type:** USD liability (dollars owed)
- **Calculation:** Notional × Strike Price
- **Example:** 3.125M tokens × $0.50 strike = $1,562,500 USDT owed
- **Repayment:** Send USDT (not tokens)

**Partial Exercise (Multiple Strikes):**
- **Mixed Liability:** USD for in-the-money strikes, tokens for out-of-the-money strikes
- **Example:**
  - Strike 1 ($0.50, 50K tokens): In the money → $25K USDT liability
  - Strike 2 ($1.00, 50K tokens): Out of the money → 50K tokens liability
  - **Total Repayment:** $25K USDT + 50K tokens

**Key Principle:**
- Report shows **contingent liability** (changes based on in/out of money status)
- If out of money: Shows coin liability (tokens to return)
- If in the money: Shows USD liability (dollars to pay)

---

## **Report Validation & Reconciliation**

**Purpose:** Ensure report accuracy before relying on it

**Validation Process:**

**Step 1: Reconcile Loan Amount**
- Compare report "Loan" line to portal OTC Loans page
- Should match exactly (current outstanding balance)

**Step 2: Reconcile Coin Positions**
- Sum all "Coin Asset" lines by portfolio
- Compare to actual holdings (Live Hive, Fireblocks, exchanges)
- Variance should be minimal (within rounding)

**Step 3: Reconcile Dollar Positions**
- Sum all "Dollar Asset" lines by portfolio
- Compare to actual USDT/USDC balances
- Should match cumulative trading proceeds

**Step 4: Verify P&L Logic**
- Check if P&L aligns with position and price
- Example: If bought 7.7M tokens for $263K → Average price ~$0.034
- If current price $0.27 → P&L should be ~$2M (7.7M × ($0.27 - $0.034))

**Step 5: Check for Anomalies**
- **Red Flags:**
  - P&L of $64 trillion (obvious error - bad price data)
  - Negative positions that don't make sense
  - Liabilities that don't match contract terms
- **If Found:** Investigate data source (likely bad price from exchange or algo issue)

**Common Report Issues (from Transcript):**
- **Manual trades not captured:** Uniswap trades may not pull into report (requires manual entry)
- **Bad price data:** Delisted tokens show zero price or absurd values
- **Algo-specific issues:** If balance moved manually, algo doesn't know (still thinks it has old position)

---

## **Portfolio-Level P&L (Pith Example - Detailed)**

### **T-WAP Portfolio**

**Activity:**
- Sold 10M PITH at $0.42 average
- Generated $4.2M USDT proceeds

**P&L:**
- If PITH at $0.27 now: Unrealized gain of $1.5M (sold at $0.42, now at $0.27)
- But: Need to buy back 10M PITH to return loan (future cost)

---

### **Delta Hedger B Portfolio**

**Activity:**
- Bought 7.7M PITH over 10 months
- Net cost: $263K USDT

**P&L:**
- Bought at average price ~$0.034
- Current price $0.27
- P&L: 7.7M × ($0.27 - $0.034) = ~$1.8M profit

**Key Insight:**
- Delta Hedger "got PITH for free" (cost only $263K to buy $2.1M worth of PITH)
- $2M P&L baked into position

---

### **USD DMM Portfolio (Market-Making)**

**Strategies Included:**
- Historical Hornets (OKX) - Small loss (~$6K)
- Buzzing Bees (OKX, Gate) - Small losses
- Pith Perp (OKX) - Small losses
- **Total Losses:** ~$600K across all market-making strategies

**Why Losses Are Expected:**
- Market-making is a **service** (fulfilling KPIs, not profit-maximizing)
- Will lose money when selling in rising market
- Will lose money when buying in falling market
- **Losses are normal** (compensated by warrant profit and Delta Hedger gains)

**Bill's Comment (from Transcript):**
- "These strategies are NOT intended to make money"
- "People pay us a lot of money to provide liquidity (via warrants)"
- "We're going to take losses sometimes because that's the service"

---

## **Net Position Calculation (Pith Example)**

**Assets:**
- **Coin:** 17.2M PITH (calculated from roll-forward)
- **Dollar:** $3.3M USDT (net proceeds after all trading)

**Liabilities:**
- **Loan:** 20M PITH (outstanding balance, no options exercised)

**Net Position:**
- **Coin:** Short 2.8M PITH (17.2M assets - 20M liability)
- **Dollar:** Long $3.3M USDT

**If Contract Ends Today:**
- Need to buy 2.8M PITH at market price (~$0.27) = ~$756K cost
- After return: $3.3M - $756K = ~$2.5M net profit

**If Warrants Go to Zero (Expected):**
- Delta Hedger will buy back remaining 2.8M PITH (over next 2 months)
- Final position: 20M PITH + $3.3M USDT
- Return 20M PITH, keep $3.3M USDT (final profit)

---

## **Report Line-by-Line Breakdown (Pith)**

**From Allan's Reconciliation:**

**Line 1: Loan (Liability)**
- **Value:** 20M PITH
- **Source:** Portal OTC Loans page
- **Meaning:** Total tokens owed to Pith Foundation

**Line 2: Coin T-WAP**
- **Value:** -10M PITH (short position)
- **Source:** T-WAP execution trades
- **Meaning:** Sold 10M PITH at inception ($0.42 average)

**Line 3: Coin Delta Hedger B**
- **Value:** +7.7M PITH (long position)
- **Source:** Delta Hedger trades (all buys minus all sells)
- **Meaning:** Bought back 7.7M of the 10M T-WAP short

**Line 4: Dollar Delta Hedger B**
- **Value:** -$263K USDT (net cost)
- **Source:** Cumulative contrabalance of all Delta Hedger trades
- **Meaning:** Net cost to buy 7.7M PITH (baked in $2M P&L)

**Line 5: USD DMM (Market-Making)**
- **Value:** [Various sub-portfolios]
- **Source:** Buzzing Bees (OKX, Gate), Hornets (OKX), Pith Perp (OKX)
- **Meaning:** Market-making activity (expected small losses)

**Line 6: Current P&L Delta Hedger B**
- **Value:** $1.7M - $2M
- **Source:** Position × Price (7.7M PITH × current price)
- **Meaning:** Total profit from Delta Hedger strategy

**Line 7: Coin Liability (Out of Money)**
- **Value:** 20M PITH
- **Source:** Contract terms (if not exercising, return full loan)
- **Meaning:** Tokens to return at contract end

**Line 8: USD Liability (In the Money)**
- **Value:** $0 (if out of money) or Notional × Strike (if in the money)
- **Source:** Contract summary + current market price
- **Meaning:** Contingent USDT liability if exercising option

---

## **Balance Sheet View (Assets - Liabilities + Warrants)**

**Formula:**
```
Net P&L = Total Assets - Total Liabilities + Warrant Value

Where:
- Total Assets = Coin Value (mark-to-market) + Dollar Balances
- Total Liabilities = Loan Value (tokens owed or USDT owed if exercising)
- Warrant Value = Intrinsic value if in the money (0 if out of the money)
```

**Example (Pith - 10 Months In):**
- **Coin Assets:** 17.2M PITH × $0.27 = $4.6M
- **Dollar Assets:** $3.3M USDT
- **Total Assets:** $7.9M
- **Loan Liability:** 20M PITH × $0.27 = $5.4M
- **Warrant Value:** ~$150K-$200K (2 months until expiry, out of money but has time value)
- **Net P&L:** $7.9M - $5.4M + $0.2M = **$2.7M profit**

**At Contract End (Warrants Expire Worthless):**
- **Coin Assets:** 20M PITH (Delta Hedger bought back all tokens)
- **Dollar Assets:** $3.3M USDT
- **Loan Liability:** 20M PITH (return to issuer)
- **Warrant Value:** $0 (expired out of the money)
- **Net P&L:** $3.3M profit (only dollar residual remains)

---

## **Report Data Flow (Where Numbers Come From)**

**Step 1: Trades Executed**
- Algorithms execute trades on exchanges (Binance, OKX, Gate, etc.)
- Each trade tagged with portfolio identifier (T-WAP, Delta Hedger B, USD DMM)

**Step 2: Data Aggregated**
- Portal pulls all trades from exchanges (via API connections)
- Aggregates by portfolio
- Calculates net position (buys - sells)

**Step 3: Price Applied**
- Uses trading price (execution price) for cost basis
- Uses current market price for mark-to-market valuation
- Computes P&L (current value - cost basis)

**Step 4: Report Generated**
- Daily report shows:
  - Coin positions (by portfolio)
  - Dollar positions (by portfolio)
  - P&L (by portfolio)
  - Liabilities (loan + option strike if applicable)
  - Net position (assets - liabilities)

**Key Principle:**
- Report is **database-driven** (not manual)
- All numbers come from **actual trades** (not estimates)
- Reconciliation validates report accuracy (compare to portal, Live Hive, Fireblocks)

---

## **Report Limitations & Known Issues**

### **Issue 1: Manual Trades Not Captured**

**Problem:** Manual trades (e.g., Uniswap sales) may not pull into automated report

**Example (Long Cat):**
- Sold 4.6M LONG tokens on Uniswap to reduce inventory
- Trade not reflected in automated portfolio report
- Result: Report shows incorrect position (doesn't include Uniswap sale)

**Solution:**
- Check **Trade Input** page on portal (manual trade entries)
- If manual trade not showing in report, investigate why
- May need to add manual trade to report calculation manually

---

### **Issue 2: Bad Price Data (Delisted Tokens)**

**Problem:** Delisted tokens or low-liquidity tokens show bad prices (zero or absurd values)

**Example (Juice, Woo):**
- Report showed $64 trillion P&L (obviously wrong)
- Report showed -$37M P&L (also wrong)
- **Cause:** Token delisted, price feed shows zero or corrupt data

**Solution:**
- Identify anomalies (absurdly large P&L, negative P&L when shouldn't be)
- Check if token is delisted or has bad price data
- Manually correct price or exclude from report

---

### **Issue 3: Algo-Specific Balance Issues**

**Problem:** Algo only knows about its own trades (doesn't see manual moves)

**Example:**
- Algo bought 100 tokens
- Balance manually moved to another exchange
- Algo still thinks it has 100 tokens (doesn't know balance was moved)

**Solution:**
- Tech team working on improvements (not using algo-published data anymore)
- Use actual exchange balances (not algo-reported balances)
- Reconcile frequently (catch discrepancies early)

---

### **Issue 4: Fees Not Included**

**Problem:** Gas fees for moving crypto on/off exchanges not included in P&L

**Impact:** Immaterial (gas fees are negligible compared to trading P&L)

**Diana's Question:** Should we include gas fees?

**Allan's Response:** "That's going to be immaterial"

**Bill's Comment:** "Most trades are maker (not taker), so we actually earn maker rebates. Small net positive (~$100 per $1M volume)."

**Conclusion:** Gas fees and trading fees are **NOT included** in current reports (immaterial impact)

---

## **Long Cat Example (Reconciliation Issue)**

**Reported Position:** 24M LONG tokens

**Actual Position (After Investigation):**
- **Loan Received:** 20M LONG
- **Net Bought:** 4M LONG (from market-making)
- **Sold on Uniswap:** 4.6M LONG (manual trade to reduce inventory)
- **Expected Position:** 19.4M LONG (20M + 4M - 4.6M)

**Issue Identified:**
- Uniswap trade (4.6M LONG sold) not captured in report
- Report shows 24M LONG (incorrect)
- Missing manual trade entry

**Resolution:**
- Verify Uniswap trade in **Trade Input** page on portal
- If not showing, add manual entry
- Reconcile report to reflect correct position

---

## **Contract Variations (Different Deal Structures)**

**Pith (4 Options, Full Notional):**
- 1-year contract
- 4 quarterly options
- Each option covers full remaining loan (not 25%)
- **Unique:** Can exercise full loan at each quarterly option

**Alamar, Long Cat (4 Options, 25% Each):**
- 1-year contract
- 4 quarterly options
- Each option covers 25% of loan (3.125M of 12.5M)
- **Standard:** Can only exercise/repay 25% per quarter

**Ato (1 Option, 180 Days):**
- 180-day contract (not 1 year)
- 1 option only (not quarterly)
- No option renewal
- **Simple:** In or out at 180 days, single decision

**Key Principle:**
- Each contract has **unique structure** (not one-size-fits-all)
- Read contract summary page to understand specific terms
- Portal tracks each deal independently (different liability calculations)

---

## **Understanding the Report (Bill's Explanation)**

**Key Concepts:**

**1. Contrabalance (Dollar Position):**
- Cumulative dollar balance from all buys and sells
- Example: Delta Hedger bought 7.7M PITH for net cost $263K (contrabalance is -$263K)
- Reflects **net cost** to achieve current position

**2. Baked-In P&L:**
- P&L is embedded in contrabalance
- Example: Bought $7.7M worth of PITH for only $263K → $2M P&L baked in
- **Net cost to achieve position includes P&L** (not separate)

**3. Mark-to-Market:**
- Coin positions valued at **current market price** (not cost basis)
- Enables real-time P&L view
- But: Realized/unrealized split is dollar-myopic (see P&L Calculation section)

---

## **Action Items (from Transcript)**

**Allan's Next Steps:**
1. **Document data source for each category** (enable testing and reliance)
2. **Review other deals** (Long Cat, Alamar) for reconciliation
3. **Identify missing manual trades** (Uniswap, other DEXs)
4. **Fix report anomalies** (bad price data, algo balance issues)

**Finance Team (Greg, Vassal):**
1. **Session with Allan:** Understand how to get information into portal
2. **P&L Tracking Tool:** Build requirements (Douglas to define with clear examples)
3. **Liability Line:** Build full liability calculation (loan minus options minus tokens on hand)

**Douglas (Trader):**
1. **Define P&L Requirements:** Provide clear examples for tech team
2. **Accounting Treatment:** Session with attorney to discuss option accounting (embedded derivative vs standalone)

---

**Sources:** 
- `Copy of DMM training sessions - 2025_01_07 13_59 EST - Recording (1).md`
- `DMM Loan repayment discussion (2024-07-12 10_04 GMT-4).md`
- `DMM project – 2024_09_04 14_01 ADT – Recording.md`


