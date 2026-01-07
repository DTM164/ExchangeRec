---
Type: KNW
Department: FO_FinOps
Entity: Operations
Topic: Fireblocks API Setup and Workspace Configuration
Description: Comprehensive guide to Fireblocks API setup, API key types, exchange connections, workspace migration, and vault configuration
Last-Updated: 2025-12-22
Status: Active
---

**Fireblocks API Setup and Workspace Configuration**

# ⬥ Overview

**Purpose:** Document the complete process for setting up Fireblocks API keys, configuring exchange connections, and managing workspace migrations for fund operations.

**Key Systems:**
- **Fireblocks:** Primary wallet management and transaction approval system
- **Exchanges:** Binance, OKX, and other exchanges (connected via API)
- **NAV Portal:** Fund administrator portal (receives read-only API keys)
- **Internal Systems:** Trading and Minotaur (internal API keys)

**Core Principle:** API keys serve different purposes (NAV data access, Fireblocks withdrawals, internal trading). Only Fireblocks keys need to be recreated during workspace migration.

---

# ⬥ API Key Types

## **Three Sets of API Keys**

**1. NAV Keys (Read-Only)**
- **Purpose:** Allow NAV (Fund Administrator) to pull all transactions and history to compute NAV
- **Permissions:** Read-only (NAV should NOT have ability to withdraw funds)
- **Usage:** NAV ingests data for NAV calculation
- **Workspace Migration:** Must be recreated (endpoint changes)

**2. Fireblocks Keys (Withdrawal)**
- **Purpose:** Govern withdrawals and allow Fireblocks to perform withdrawals
- **Permissions:** Withdrawal capabilities (Fireblocks is trusted with security)
- **Usage:** Fireblocks uses these keys to withdraw funds from exchanges
- **Workspace Migration:** Must be recreated (endpoint changes)

**3. Internal Keys (Trading and Minotaur)**
- **Purpose:** Allow trading via APIs and pull data into internal systems
- **Usage:** 
  - Trading: Trade via APIs
  - Minotaur: Pull all data into internal systems to trade, maintain balance, reconcile
- **Interaction:** Do NOT interact with Fireblocks or NAV
- **Workspace Migration:** Do NOT need to be recreated (internal systems, no Fireblocks/NAV interaction)

**Key Principle:** Only Fireblocks keys need to be recreated during workspace migration. Internal Trading and Minotaur keys are independent and do not need to be redone.

---

## **API Key Structure**

**NAV Keys:**
- **Type:** Read-only
- **Purpose:** Data ingestion for NAV calculation
- **Security:** No withdrawal permissions (security requirement)

**Fireblocks Keys:**
- **Type:** Withdrawal permissions
- **Purpose:** Fireblocks withdrawal operations
- **Security:** Fireblocks is trusted with security

**Internal Keys (Trading/Minotaur):**
- **Type:** Trading and data access
- **Purpose:** Internal trading and reconciliation
- **Independence:** No Fireblocks or NAV interaction

**Key Principle:** Three separate sets of API keys serve different purposes. Only Fireblocks keys are affected by workspace migration.

---

# ⬥ API Testing Process

## **Test 1: Balance Tracking**

**Purpose:** Verify that balance shows up in portal for tracking.

**Process:**
1. **API Setup:** API keys configured in portal
2. **Balance Check:** Verify balance appears in portal
3. **Tracking:** Confirm portal can track exchange balance

**Key Principle:** First test confirms balance tracking works correctly.

---

## **Test 2: Fireblocks API Withdrawal**

**Purpose:** Test Fireblocks API withdrawal to exchange (OKX example).

**Process:**
1. **Withdrawal Request:** Initiate withdrawal from Fireblocks to OKX
2. **Exchange Transfer:** Transfer is book entry on exchange (not blockchain transaction)
3. **Risk Level:** Lower risk (faster, moving from one sub-account to another)
4. **Verification:** Confirm withdrawal completes successfully

**Key Details:**
- **Transfer Type:** Book entry (not blockchain transaction)
- **Speed:** Faster than blockchain transaction
- **Risk:** Lower risk (sub-account to sub-account transfer)
- **Status:** Shows as "verified" on exchange when complete

**Key Principle:** Fireblocks API withdrawals to exchanges are book entries (faster, lower risk) rather than blockchain transactions.

---

## **Common API Errors**

**Error: Vault Name Mismatch**
- **Issue:** OTC vault name in Fireblocks doesn't match name on exchange
- **Impact:** API connection fails for all API keys with same naming issue
- **Solution:** Must amend connections (vault name must match exchange sub-account name)
- **Prevention:** Ensure vault names match exchange sub-account names exactly

**Key Principle:** Vault names must match exchange sub-account names exactly. Mismatch causes API connection errors.

---

# ⬥ Workspace Migration Process

## **Migration Overview**

**Purpose:** Migrate fund operations to new workspace to limit risk by separating everything in same workspace.

**Key Benefits:**
- **Risk Limitation:** Separates funds in different workspace
- **One-Time Cleanup:** One-time process to reorganize structure
- **Better Organization:** Funds in dedicated workspace

**Key Principle:** Workspace migration is one-time cleanup to limit risk. Separates funds into dedicated workspace.

---

## **Pre-Migration Planning**

**Contact Fireblocks:**
- **Question:** Can exchange be linked to two workspaces?
- **Expected Answer:** No, exchange cannot be linked to two workspaces
- **Action:** Must disconnect linked exchanges before migration (or confirm process with Fireblocks)

**Key Principle:** Must confirm with Fireblocks whether exchanges can be linked to multiple workspaces before migration.

---

## **Workspace Setup Checklist**

**Step 1: Create Vaults for Each Fund**
- **Subscription Vault:** Create subscription vault for each fund
- **Redemption Vault:** Create redemption vault for each fund (separate from subscription)
- **Naming Convention:** Name vaults exactly as currently named
  - Example: "OKX Diamond Hands Subscription"
  - Example: "OKX Diamond Hands Redemption"

**Key Principle:** Subscription and redemption vaults should be separate (not mixed). Better organization and risk management.

**Step 2: Create Bitcoin Wallets**
- **Purpose:** Create Bitcoin wallet for funds (e.g., "Diamond Hands BTC")
- **Process:** Create wallet after vaults are created
- **Naming:** Use fund name + asset (e.g., "Diamond Hands BTC")

**Step 3: Update NAV with New Addresses**
- **Purpose:** NAV needs new wallet addresses to track transactions
- **Process:** Update NAV portal with new wallet addresses
- **Timing:** After wallets are created

**Step 4: Update Business Development Team**
- **Purpose:** BD team needs new addresses for contract whitelisting
- **Process:** Provide new addresses to BD team
- **Usage:** BD team whitelists addresses in contracts

**Step 5: Update Stablehouse Team (George and Paul)**
- **Purpose:** Stablehouse team needs new addresses for whitelist service
- **Process:** Provide new addresses to George and Paul
- **Usage:** Whitelist service for stablecoins for high-net-worth individuals
- **Requirement:** Addresses must be whitelisted so transactions show as flowing to whitelisted address

**Step 6: Reconnect Exchanges**
- **Exchanges:** Binance, OKX (start with these), then others
- **Process:** Recreate API keys and link exchanges via Fireblocks connection
- **Timing:** After vaults and wallets are created

**Key Principle:** Workspace setup follows specific sequence: vaults → wallets → NAV update → BD/Stablehouse updates → exchange connections.

---

## **Vault Configuration**

**Vault Structure:**
- **Subscription Vault:** Separate vault for subscriptions (one per fund)
- **Redemption Vault:** Separate vault for redemptions (one per fund)
- **Bitcoin Wallet:** Separate wallet for Bitcoin (one per fund)

**Naming Convention:**
- **Format:** "[Exchange] [Fund Name] [Type]"
- **Examples:**
  - "OKX Diamond Hands Subscription"
  - "OKX Diamond Hands Redemption"
  - "Diamond Hands BTC"

**Key Principle:** Subscription and redemption vaults should be separate (not mixed). Better organization and risk management.

---

## **Export Address and Balances (Checklist Tool)**

**Purpose:** Generate checklist of all vaults for workspace setup.

**Process:**
1. **Export:** Click "Export Address and Balances" button in Fireblocks
2. **Output:** CSV/Excel file with all vaults and addresses
3. **Usage:** Use as checklist for workspace setup
4. **Checklist Items:**
   - Create vault for each fund
   - Create subscription vault for each fund
   - Create redemption vault for each fund
   - Create Bitcoin wallet for each fund

**Key Principle:** Export function provides checklist for workspace setup. Ensures all vaults and wallets are created.

---

## **API Key Recreation**

**Keys to Recreate:**
- **Fireblocks Keys:** Must recreate all Fireblocks API keys (endpoint changes)
- **NAV Keys:** Must recreate NAV API keys (endpoint changes)

**Keys NOT to Recreate:**
- **Trading Keys:** Do NOT need to recreate (internal systems, no Fireblocks/NAV interaction)
- **Minotaur Keys:** Do NOT need to recreate (internal systems, no Fireblocks/NAV interaction)

**Key Principle:** Only Fireblocks and NAV keys need to be recreated. Internal Trading and Minotaur keys are independent.

---

## **Exchange Connection Process**

**Process:**
1. **Create API Keys:** Create new API keys on exchange
2. **Link to Fireblocks:** Link API keys to Fireblocks via Fireblocks connection
3. **Verify Connection:** Test connection (balance tracking, withdrawal test)
4. **Repeat:** Repeat for each exchange (Binance, OKX, then others)

**Key Details:**
- **Exchange Generates Keys:** Exchange generates API keys (secret and key)
- **Plug into Fireblocks:** Take secret and key, plug into Fireblocks
- **Fireblocks Keys Change:** Only Fireblocks keys need to be amended (not exchange keys)

**Key Principle:** Exchange generates API keys. Only Fireblocks keys need to be amended during workspace migration.

---

## **Test Transfer Process (Fund Setup)**

**Purpose:** Test Fireblocks to Exchange transfer connection after fund setup or API key configuration.

**Test Transfer Workflow:**
1. **Get Approval:** For fund-related money transfers, get approval from authorized person (e.g., Nico)
   - **Reason:** Moving external third-party money requires approval
   - **Process:** Chat with approver to get approval before transfer
2. **Set Up Test Transfer:** Set up small test amount (e.g., $100 USDC)
3. **Approve Transaction:** Approve Fireblocks transaction (multi-signature approval)
4. **Monitor Status:** Check status shows "Pending Exchange Confirmation"
5. **Verify on Exchange:** Check exchange (e.g., OKX) to confirm deposit
6. **Verify Withdrawal Details:** Double-check withdrawal address and transaction ID
7. **Wait for Confirmation:** Deposit typically takes ~7 minutes to confirm

**Key Details:**
- **Test Amount:** Small amount (e.g., $100) for testing
- **Approval Required:** Fund-related transfers require approval (external third-party money)
- **Status Tracking:** Monitor "Pending Exchange Confirmation" status
- **Verification:** Verify withdrawal address and transaction ID match
- **Confirmation Time:** ~7 minutes for deposit to confirm on exchange

**Sub-Account vs. Main Account:**
- **Main Account:** Governs all activity, better to send straight to main account
- **Sub-Accounts:** Can move between sub-accounts, but main account is preferred for tracking
- **Best Practice:** Send test transfer directly to main account for easier tracking

**Key Principle:** Test transfers verify exchange connections work correctly. Fund-related transfers require approval. Main account is preferred for tracking.

---

## **Exchange Address Whitelisting Process**

**Purpose:** Whitelist Fireblocks addresses on exchanges to enable withdrawals.

**Key Principle:** All withdrawals from exchanges are governed by main accounts. Main account is where all administration happens (whitelisting, withdrawals).

---

## **Whitelisting Workflow**

**Step 1: Navigate to Withdrawal Section**
- **Location:** Exchange withdrawal section (Wallets → Withdrawal)
- **Action:** Look for "Manage Address" or "Withdrawal Address" option
- **Note:** Exchanges often hide withdrawal options (easier to deposit, harder to withdraw)
- **Best Practice:** Check "Manage Addresses" section across all exchanges to verify whitelisting

**Step 2: Verify Existing Whitelisting**
- **Action:** Check "Manage Addresses" section to see if address already whitelisted
- **ERC-20 Tokens:** If token is on Ethereum blockchain, Ethereum address is generally approved (anything on Ethereum will be approved as whitelisted)
- **Verification:** Check withdrawal history to see if withdrawn recently

**Step 3: Add Withdrawal Address (If Not Whitelisted)**
- **Action:** Click "Add Withdrawal Address" or "Manage Address"
- **Source:** Copy address from Fireblocks (deposit address for the token)
- **Verification:** Always check beginning and end letters of address (Ctrl+F to verify)
- **Example:** Address ends with "b4" or "920" - verify it matches Fireblocks address

**Step 4: Select Network/Token Type**
- **ERC-20 Tokens:** Select Ethereum network (ERC-20)
- **Generic Address:** ERC-20 address can be used for any token on Ethereum network
- **Verification:** Can double-check by viewing deposit address in Fireblocks

**Step 5: Save Address**
- **Action:** Save whitelisted address
- **Verification:** Confirm address is saved correctly
- **Note:** Address is now whitelisted for withdrawals

**Key Principle:** Whitelisting process: Check existing whitelisting → Add address if needed → Select network → Save. ERC-20 tokens on Ethereum are generally approved if whitelisted.

---

## **Test Transaction Process**

**Purpose:** Perform test transaction after whitelisting to verify connection works.

**When to Perform Test Transaction:**
- **Haven't Withdrawn in a While:** If no withdrawals in recent history (e.g., since November), perform test
- **Uncomfortable:** If you don't feel comfortable with the process
- **Material Amount:** If withdrawing material amount of money
- **First-Time Address:** If first time using this address/token combination

**Test Transaction Workflow:**
1. **Check Withdrawal History:** Check withdrawal history to see if withdrawn recently
2. **Move Funds to Main Account:** If trading in sub-account, move funds from sub-account to main account first
3. **Initiate Withdrawal:** Go to withdrawal section, select whitelisted address
4. **Enter Amount:** Enter small test amount (e.g., 10,000 tokens for low-value tokens like RTB = $45)
5. **Check Token Value:** Use CoinMarketCap to verify test amount value (e.g., 10,000 RTB = $45)
6. **Check Withdrawal Fee:** Exchange will show withdrawal fee (need sufficient amount to cover fee)
7. **Ensure Team Available:** Make sure El Ho or Nico available to provide code (2FA requirement)
8. **Request Email Code:** Exchange sends email code (security feature)
9. **Get Code from Team:** Reach out to El Ho or Nico to get email code (security feature - not everyone has access)
10. **Enter Code:** Enter code within 15 minutes (time-sensitive)
11. **Submit Withdrawal:** Submit withdrawal request
12. **Monitor Status:** Check status (pending, processing, completed)
13. **Verify Transaction:** Once processed, get transaction hash and verify on blockchain explorer

**Key Details:**
- **Sub-Account Transfer:** Must move funds from sub-account to main account first (if trading in sub-account)
- **Email Code:** Security feature - need to reach out to El Ho or Nico for code
- **Time Sensitivity:** Code valid for 15 minutes (countdown timer shows when can request new code)
- **Heads Up:** Give team heads up before requesting code (time-sensitive nature)
- **Team Availability:** Ensure El Ho or Nico available before starting (need code for 2FA)

**Key Principle:** Test transaction process: Check history → Move funds to main account → Initiate withdrawal → Get email code → Submit → Verify. Always perform test if haven't withdrawn in a while, uncomfortable, or material amount.

---

## **Email Code Security**

**Security Feature:**
- **Purpose:** Not everyone with main account access has access to email
- **Process:** Must reach out to El Ho or Nico to get email code
- **Timing:** Code valid for 15 minutes (time-sensitive)
- **Heads Up:** Give team heads up before requesting code (time-sensitive)

**Key Principle:** Email code is security feature. Must get code from El Ho or Nico. Code valid for 15 minutes. Give team heads up before requesting.

---

## **Withdrawal Status Monitoring**

**Status Types:**
- **Pending:** Withdrawal pending processing
- **Processing:** Withdrawal being processed
- **Completed:** Withdrawal successful (has transaction ID)

**Status Tracking:**
- **Location:** Click on exchange, select "Track Status"
- **Details:** See status (pending, processing, completed)
- **Transaction ID:** Once transaction ID appears, transaction is broadcast on blockchain
- **Blockchain Follow:** Can follow transaction on blockchain explorer to see confirmations

**Common Issues:**
- **Withholding:** Exchange withholding withdrawal (pending for abnormal time - 30 minutes to 1 hour)
- **Solution:** Message exchange in chat: "Hey, user ID [ID], we need our withdrawal processed now"
- **Blockchain Transaction:** Withdrawals are blockchain transactions (take time to process)

**Key Principle:** Monitor withdrawal status via "Track Status". Transaction ID means broadcast on blockchain. Can follow transaction to see confirmations. If pending for 30+ minutes, contact exchange.

---

## **Transaction Verification**

**Transaction Hash:**
- **Purpose:** Verify withdrawal was correct transaction
- **Process:** Get transaction hash from exchange after withdrawal completes
- **Verification:** Check transaction hash on blockchain explorer (Etherscan for ERC-20)

**Etherscan Verification:**
- **Process:** Go to Etherscan, search transaction hash
- **Details:** See "From" (exchange address), "To" (Fireblocks address), token amount
- **Wallet Check:** Click on exchange address to see all tokens in wallet
- **Balance Check:** Verify exchange has sufficient tokens for large withdrawals

**Key Principle:** Always verify transaction hash on blockchain explorer. Check exchange wallet balance before large withdrawals.

---

## **Test Transaction Best Practices**

**Universal Principle:**
- **Same Process:** Whether withdrawing from exchange or from Fireblocks, process is the same
- **Always Test:** Always perform test transaction if:
  - Haven't withdrawn in a while (e.g., 3+ months)
  - Don't feel comfortable with the process
  - Material amount of money involved
  - First-time address/token combination

**Cost-Benefit:**
- **Gas Fee:** Small gas fee for test transaction (e.g., $5-10) is acceptable
- **Risk:** Losing money due to wrong address or failed transaction is much worse
- **Principle:** No one will complain about small gas fee for test transaction

**Key Principle:** Always perform test transaction if uncomfortable, material amount, or haven't withdrawn in a while. Small gas fee is better than losing money. Same process for exchange and Fireblocks withdrawals.

---

## **Large Withdrawal Considerations**

**Pre-Withdrawal Checks:**
1. **Check Exchange Wallet Balance:** Use Etherscan to check exchange wallet balance
2. **Verify Sufficient Tokens:** Ensure exchange has enough tokens for withdrawal
3. **Hot Wallet Movement:** If large withdrawal, may need hot wallet movement from exchange
4. **Security Blocks:** Large withdrawals may trigger security blocks (need to contact exchange)

**Process:**
1. **Get Transaction Hash:** After test transaction, get transaction hash
2. **Check Exchange Wallet:** Click on exchange address in Etherscan
3. **View Token Balance:** See number of tokens exchange has in wallet
4. **Verify Sufficiency:** Ensure exchange has enough tokens for large withdrawal
5. **Contact Exchange:** If insufficient or security block, contact exchange to expedite

**Key Principle:** Before large withdrawals, check exchange wallet balance on Etherscan. Verify sufficient tokens available. May need to contact exchange for security blocks.

---

## **Exchange-Specific Considerations**

**Token Naming Variations:**
- **Issue:** Exchanges may have different names for same token
- **Example:** "$STAR" vs "STAR" (small assets, sponsor)
- **Solution:** Always double-check token name matches (may be listed differently)

**Bitmart 30-Day Lock:**
- **Issue:** Bitmart requires market making for 30+ days before allowing withdrawals
- **Impact:** If token listed less than 30 days, all coins are blocked
- **Workaround:** Would require de-listing token (client wouldn't want this)
- **Recommendation:** Should be stated in contract (market making requirement)

**Key Principle:** Exchanges have different token naming and withdrawal requirements. Bitmart has 30-day market making requirement. Should be stated in contracts.

---

## **Sub-Account to Main Account Transfers**

**Process:**
1. **Navigate to Sub-Account Management:** Go to sub-account management section
2. **Asset Management:** Select "Asset Management" or "Markets Transfer"
3. **Select Accounts:** Select sending account (sub-account) and receiving account (main account)
4. **Select Token:** Select token to transfer (e.g., STAR)
5. **Enter Amount:** Enter amount to transfer
6. **Confirm Transfer:** Confirm transfer

**Key Details:**
- **Direction:** From sub-account (e.g., Markets2/DMM) to main account
- **Token Selection:** May need to check token name (exchanges have different names)
- **Verification:** Verify transfer completes successfully

**Key Principle:** Sub-account to main account transfers required before withdrawals. Process: Sub-account management → Asset management → Select accounts → Transfer.

---

## **Deposit vs. Withdrawal Address**

**Question:** Are deposit and withdrawal addresses the same?

**Answer:** Yes, Fireblocks address is the "bank account number"
- **Deposit:** Exchange sends to Fireblocks address (deposit)
- **Withdrawal:** Exchange sends from exchange to Fireblocks address (withdrawal)
- **Same Address:** Fireblocks address is used for both deposit and withdrawal

**Key Principle:** Deposit and withdrawal use same Fireblocks address. Fireblocks address is the "bank account number" for both directions.

---

## **First-Time Address Creation**

**New Token/New Address:**
- **Balance Display:** Balance shows as null (no tokens received yet)
- **Test Transaction:** Once test transaction received, balance will update
- **Notification:** Fireblocks will show notification when tokens received
- **Secondary Check:** Always check wallet to verify balance increased by amount received

**UI Display Issues:**
- **Issue:** UI may not display actual balance immediately
- **Solution:** Check right-hand side indicator (may show tokens received even if UI doesn't update)
- **Verification:** Always verify balance increased by checking wallet directly

**Key Principle:** First-time address creation shows null balance. After test transaction, verify balance increased. Check wallet directly if UI doesn't update.

---

## **Communication Protocol**

**Proactive Approach:**
- **Practice:** Proactive whitelisting and test transactions (semi-judgment call)
- **Communication:** Communicate plan in Slack before executing
- **Example:** "I will work with Diana to whitelist and perform test transaction over small amounts once given go-ahead. Will look at moving all tokens to Fireblocks if needed. Tagging everyone involved."

**Key Details:**
- **Timing:** If client says "24 hours," start process immediately (don't wait)
- **Communication:** Explain exactly what will be done (whitelist, test, then large transfer)
- **Approval:** Wait for go-ahead from team before large transfers
- **Documentation:** Document process and results

**Key Principle:** Proactive approach: Whitelist and test first, then communicate plan. Don't wait if client has urgent timeline. Always communicate before large transfers.

---

## **Exchange Wallet Balance Checking**

**Purpose:** Check exchange wallet balance before large withdrawals to verify sufficient tokens.

**Process:**
1. **Get Transaction Hash:** After test transaction, get transaction hash from exchange
2. **Go to Etherscan:** Search transaction hash on Etherscan
3. **Click Exchange Address:** Click on "From" address (exchange address)
4. **View Wallet:** See all tokens in exchange wallet
5. **Check Token Balance:** Verify exchange has sufficient tokens for large withdrawal

**Example:**
- **Ascendex:** Has 442,000 tokens in wallet
- **Portal:** Shows 121,500 tokens available for withdrawal
- **Large Withdrawal:** If client requests 1 million tokens, need to check if exchange has enough

**Key Principle:** Always check exchange wallet balance on Etherscan before large withdrawals. Verify sufficient tokens available. May need to buy if short.

---

## **Shortfall Management**

**Scenario:** Client requests large withdrawal (e.g., 1 million tokens), but exchange doesn't have enough.

**Process:**
1. **Send Everything Available:** Send all tokens available on exchange
2. **Calculate Shortfall:** Determine how many tokens short
3. **Evaluate Buying:** Evaluate where to buy remaining tokens (best execution, order book depth)
4. **Trader Decision:** Traders decide best execution (not operations realm)
5. **Considerations:** 
   - Market order would create price impact (artificial price rise)
   - Need to evaluate cost of action
   - Withdrawal could be seen as "polish" (taking coins off exchange)

**Key Principle:** If short on tokens, send everything available first, then evaluate buying remaining. Traders decide best execution. Not operations realm.

---

## **Test Transfer Verification**

**Withdrawal Details to Verify:**
- **Withdrawal Address:** Verify address matches exchange sub-account
- **Transaction ID:** Verify transaction ID is correct
- **Amount:** Verify amount matches test transfer amount

**Exchange Confirmation:**
- **Status:** Check exchange shows deposit as confirmed
- **Timing:** Typically ~7 minutes for deposit to confirm
- **Verification:** Confirm deposit appears in exchange balance

**Key Principle:** Test transfer verification includes withdrawal address, transaction ID, and exchange confirmation. Ensures connection works correctly.

---

# ⬥ Workspace Migration Workflow

## **Complete Migration Process**

**Phase 1: Pre-Migration Planning**
1. Contact Fireblocks to confirm exchange linking process
2. Export current vault addresses and balances (checklist)
3. Plan vault structure (subscription/redemption separation)

**Phase 2: Vault and Wallet Creation**
1. Create subscription vault for each fund
2. Create redemption vault for each fund
3. Create Bitcoin wallet for each fund
4. Verify all vaults and wallets created (use export checklist)

**Phase 3: Address Updates**
1. Update NAV portal with new wallet addresses
2. Provide new addresses to BD team (contract whitelisting)
3. Provide new addresses to Stablehouse team (George and Paul - whitelist service)

**Phase 4: Exchange Connections**
1. Disconnect linked exchanges from old workspace (if required)
2. Create new API keys on exchanges (Binance, OKX, then others)
3. Link API keys to Fireblocks via Fireblocks connection
4. Test connections (balance tracking, withdrawal test)

**Phase 5: API Key Recreation**
1. Recreate Fireblocks API keys (endpoint changes)
2. Recreate NAV API keys (endpoint changes)
3. Verify all API keys working correctly

**Key Principle:** Workspace migration follows five phases: planning → vault creation → address updates → exchange connections → API key recreation.

---

# ⬥ Key Operational Principles

## **Core Principles**

**1. API Key Independence:**
- **Principle:** Internal Trading and Minotaur keys are independent of Fireblocks/NAV
- **Implication:** Do NOT need to be recreated during workspace migration
- **Benefit:** Reduces migration complexity

**2. Vault Separation:**
- **Principle:** Subscription and redemption vaults should be separate (not mixed)
- **Benefit:** Better organization and risk management
- **Requirement:** Create separate vaults for each fund

**3. Naming Convention:**
- **Principle:** Vault names must match exchange sub-account names exactly
- **Requirement:** Use exact naming convention: "[Exchange] [Fund Name] [Type]"
- **Benefit:** Prevents API connection errors

**4. Address Updates:**
- **Principle:** New addresses must be updated in NAV, BD team, and Stablehouse team
- **Requirement:** Update all stakeholders with new addresses
- **Benefit:** Ensures all systems have correct addresses

**5. Exchange Connection:**
- **Principle:** Exchange generates API keys, Fireblocks uses them
- **Requirement:** Only Fireblocks keys need to be amended (not exchange keys)
- **Benefit:** Exchange keys remain unchanged

---

## **Best Practices**

**1. Use Export Checklist:**
- **Practice:** Export "Address and Balances" to generate checklist
- **Benefit:** Ensures all vaults and wallets are created
- **Time Savings:** Reduces manual tracking

**2. Separate Subscription/Redemption Vaults:**
- **Practice:** Create separate vaults for subscriptions and redemptions
- **Benefit:** Better organization and risk management
- **Requirement:** One subscription vault + one redemption vault per fund

**3. Verify Vault Names Match Exchange:**
- **Practice:** Ensure vault names match exchange sub-account names exactly
- **Benefit:** Prevents API connection errors
- **Requirement:** Exact match required

**4. Test API Connections:**
- **Practice:** Test balance tracking and withdrawal after connection
- **Benefit:** Identifies errors early
- **Requirement:** Test all connections before going live

**5. Update All Stakeholders:**
- **Practice:** Update NAV, BD team, and Stablehouse team with new addresses
- **Benefit:** Ensures all systems have correct addresses
- **Requirement:** All stakeholders must be updated

**6. Contact Fireblocks Before Migration:**
- **Practice:** Confirm exchange linking process with Fireblocks before migration
- **Benefit:** Prevents issues during migration
- **Requirement:** Must confirm whether exchanges can be linked to multiple workspaces

---

# ⬥ Quick Reference: Workspace Setup Checklist

## **Vault and Wallet Creation**

**For Each Fund:**
- [ ] Create subscription vault (name: "[Exchange] [Fund Name] Subscription")
- [ ] Create redemption vault (name: "[Exchange] [Fund Name] Redemption")
- [ ] Create Bitcoin wallet (name: "[Fund Name] BTC")
- [ ] Verify all vaults and wallets created (use export checklist)

**Example:**
- OKX Diamond Hands Subscription
- OKX Diamond Hands Redemption
- Diamond Hands BTC

---

## **Address Updates**

- [ ] Update NAV portal with new wallet addresses
- [ ] Provide new addresses to BD team (contract whitelisting)
- [ ] Provide new addresses to Stablehouse team (George and Paul - whitelist service)

---

## **Exchange Connections**

- [ ] Disconnect linked exchanges from old workspace (if required)
- [ ] Create new API keys on exchanges (Binance, OKX, then others)
- [ ] Link API keys to Fireblocks via Fireblocks connection
- [ ] Test connections (balance tracking, withdrawal test)

---

## **API Key Recreation**

- [ ] Recreate Fireblocks API keys (endpoint changes)
- [ ] Recreate NAV API keys (endpoint changes)
- [ ] Verify all API keys working correctly
- [ ] Do NOT recreate Trading/Minotaur keys (internal systems, no Fireblocks/NAV interaction)

---

**Last Updated:** 2025-12-22
**Source:** API set up and structure - 2025_02_06 14_00 EST - Recording 4.md

