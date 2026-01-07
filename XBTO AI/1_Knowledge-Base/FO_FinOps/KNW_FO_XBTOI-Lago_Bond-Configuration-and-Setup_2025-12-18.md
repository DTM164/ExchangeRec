---
Type: KNW
Department: FO_FinOps
Entity: XBTOI-Lago
Topic: Bond Configuration and Setup
Description: System access, prerequisites, whitelisting, Talos configuration, and bond subscription structure for XBTOI Lago bond operations
Last-Updated: 2025-12-18
Status: Active
---

**XBTOI Lago Bond Configuration & Setup**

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
- If funding is late, exception processing is required (see Operational Workflows file)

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

# ⬥ Operational Flow (XBTOI as Conduit)

## **Why Everything Goes Through XBTOI**

**Contractual Structure:**
- Contract is between **XBTOI (XBTOI)** and **Obligate** (smart contract technology partner)
- XBTOI's Obligate vault is whitelisted on the smart contract (only vault that can interact)
- **Speculation:** Licensing-related (XBTOI may be licensed to sell digital assets, Lago is a family office)

**Operational Flow:**
1. **XBTOI** subscribes to bond on Obligate platform (using XBTOI Obligate vault)
2. **Obligate** sends bond tokens to XBTOI Obligate vault
3. **XBTOI** moves tokens to **XBTOS Main vault** (Lago's Fireblocks workspace)
4. **Lago** now owns the bonds (held in XBTOS Main vault)
5. **Lago** offers bonds for sale on **Stablehouse platform** (secondary market)
6. **Customers** buy bonds from Lago via Stablehouse

**Key Insight:**
- XBTOI is the **operational conduit** (handles smart contract interaction)
- Lago is the **economic owner** (owns the bonds, provides liquidity)
- Customers are **secondary market buyers** (buy from Lago, not from issuer)

---

## **Funds Flow: XBTOI → Lago**

**Subscription (Primary Market):**
1. Lago sends USDC to XBTOI Obligate vault (funding)
2. XBTOI pays Obligate for bond subscription (using Lago's USDC)
3. Obligate sends bond tokens to XBTOI Obligate vault
4. XBTOI moves tokens to XBTOS Main vault (Lago ownership)

**Coupon Payments:**
1. Issuer funds Obligate smart contract (USDC for coupon payment)
2. XBTOI claims USDC from smart contract (via PolygonScan)
3. XBTOI sends USDC to Stablehouse (for customer distribution)
4. Stablehouse distributes USDC to customers based on bond ownership

**Key Principle:**
- XBTOI handles all smart contract interactions (only whitelisted vault)
- Lago provides capital and owns bonds (economic owner)
- Funds flow: Lago → XBTOI → Obligate → XBTOI → Lago/Stablehouse

---

# ⬥ Customer Communication & Regulatory Compliance

## **Fact Sheet Distribution**

**When New Bond Launches:**
1. **Obligate** sends fact sheet to XBTO Ops team
2. **Ops team** downloads and saves to [Google Drive folder](https://drive.google.com/drive/folders/1tkz-V8TFpL_WDJdC9OEWdlOwec7rKrFK?usp=drive_link)
   - Save to corresponding folder: Agrorefiner or Bermudair
3. **Ops team** sends copy to **DDS (David Santos)** in Slack **#platform_bond-communications**

**Information for DDS:**
- Maturity date
- Issuance date
- When to publish on XBTO website

**DDS May Request:**
- Ops to verify bond details (coupon rate, tenor, denomination, etc.)

---

## **Marketing & Website Publication**

**Daniela (XBTO Marketing):**
- Circulates fact sheet to Marketing and Design Team
- Posts in Slack **#prj-mktg-tokenization** once token listed on Stablehouse
- Updates XBTO website with bond details

**Timeline:**
- Fact sheet distribution: T-4 (4 days before launch)
- Website publication: T (launch day, after Talos configuration complete)

---

# ⬥ Contract Whitelisting (Augusto - CTO)

## **When Whitelisting Required**

**Scenario 1: New Bond Launch**
- Obligate provides 2 contract addresses (eNOTE + Issuance)
- Augusto must whitelist both addresses in XBTOI Fireblocks Obligate vault

**Scenario 2: Bond Rollover**
- New bond issuance (different contract addresses)
- Augusto must whitelist new addresses (2 days before maturity)

---

## **Whitelisting Workflow**

**Step 1: Obligate Provides Addresses (via Telegram)**
- **eNOTE contract address**
- **Issuance contract address**
- **Network:** Polygon

**Step 2: Augusto Initiates Whitelisting**
- Whitelist both addresses in **XBTOI Fireblocks Obligate vault**
- Whitelist for **contract call** (smart contract interaction)
- Update whitelisting wallet addresses on **XBTOS, XBTOI, and Stablehouse FB workspaces**

**Step 3: Approval Required**
- Someone must approve via **Fireblocks mobile app**
- Approval requests shared in Slack: [Approvals Channel](https://xbto-workspace.slack.com/archives/C084KD9GLHK)

**Step 4: Verification**
- Double-check addresses whitelisted in Fireblocks
- Verify eNOTE and Issuance contracts both present
- Test connection (WalletConnect should work after whitelisting)

---

## **Whitelisting Timeline**

**New Bond Launch:**
- **T-2 (2 days before launch):** Obligate provides addresses
- **T-2:** Augusto whitelists addresses
- **T-2:** Approval via Fireblocks mobile app
- **T-1:** Verification complete, ready for subscription

**Bond Rollover:**
- **M-2 (2 days before maturity):** Obligate provides new addresses
- **M-2:** Augusto whitelists new addresses
- **M-2:** Approval via Fireblocks mobile app
- **M-1:** Verification complete, ready for rollover subscription

**Key Constraint:**
- **Obligate limitation:** Only 1 day to subscribe after whitelisting
- If payment window missed, Augusto must redo whitelisting
- **Question for Obligate:** Can payment window be extended to 1 week?

---

# ⬥ Talos Configuration (Secondary Market Trading)

## **Purpose: Enable Customer Trading on Stablehouse**

**What Talos Does:**
- Trading platform for Stablehouse (order matching, execution)
- Enables customers to buy/sell bonds using USD/USDC
- Provides pricing, liquidity, and order book

**When Configuration Required:**
- After new bond launch (T launch day)
- After bond rollover (M+1 after maturity)

---

## **Talos Configuration Workflow**

**Step 1: Augusto Requests Token Addition**
- After whitelisting complete, Augusto requests Talos to add new token
- Whitelisting step reveals token name (e.g., AGRO_12MBND11JUL26)

**Step 2: Talos Confirms Token Configured**
- Talos team confirms token added to platform
- Token now available for trading configuration

**Step 3: Augusto Configures Token**
1. Upload updated spreadsheet to FinX via Python
2. Add token on Talos platform
3. Update internal-FX (foreign exchange rates)
4. Insert price of token (par value, e.g., 100 USDC per bond)
5. Enable token (make available for trading)

**Step 4: Augusto Conducts Test Trade**
- Execute test trade to validate flow
- Verify order execution, settlement, customer account update

**Step 5: Paul Enables Trading**
- **Paul (Stablehouse Trader):** Enable trading in Talos
- Token now live for customer purchases

**Step 6: Paul Updates Bond Spreadsheet**
- Update [Corporate Bond Spreadsheet](https://docs.google.com/spreadsheets/d/1jUMmf7noJqLVBhiqriZmiWdljZRFSsvB/edit?gid=1558265186#gid=1558265186)
- Record bond details, launch date, token name

---

## **Talos Configuration Timeline**

**Launch Day (T):**
- Talos confirms token configured
- Augusto uploads spreadsheet, adds token, updates FX
- Augusto inserts price, enables token
- Augusto conducts test trade
- Paul enables trading
- Paul updates bond spreadsheet

**Key Principle:**
- Configuration happens AFTER initial bond issuance
- Enables customers to buy bonds on Stablehouse using USD/USDC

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
2. Direct conversion Polygon → Ethereum via API
3. Faster, more automated workflow

---

## **Current Status (as of Transcript Date)**

**Paul's Comments:**
- Circle API integration exists but not fully optimized
- Still using external Circle UI for some conversions
- Fireblocks policy may need adjustment for Circle exchange account

**Potential Improvements:**
1. **Circle API integration:** Already connected, can use directly from Fireblocks
2. **Fireblocks policy adjustment:** Need Augusto to enable Circle withdrawals without extra approvals
3. **Obligate direct USDC transfer:** Question raised - why not send USDC directly instead of redemption tokens?

**Potential Process Simplification:**
- If Obligate sends USDC directly → Eliminates PolygonScan smart contract step
- If Circle API fully optimized → Eliminates external UI dependency
- If Fireblocks policy adjusted → Reduces approval bottlenecks

---

# ⬥ Fireblocks Approver Access

## **Who Can Approve Fireblocks Transactions**

**Current Approvers (as of Transcript Date):**
- Diana
- Dan
- Paul (Stablehouse)
- Augusto (CTO)
- Potentially others (check Fireblocks workspace settings)

**Approval Required For:**
- Contract whitelisting (eNOTE, Issuance addresses)
- Large USDC transfers (Lago → XBTOI, XBTOI → Stablehouse)
- Bond token transfers (XBTOI → XBTOS, XBTOS → Stablehouse)
- Circle conversions (USDC Polygon → Ethereum)

---

## **Approval Workflow**

**Step 1: Initiator Creates Transaction**
- Example: Augusto whitelists new contract address
- Example: Diana transfers USDC for bond subscription

**Step 2: Approval Request Sent**
- Fireblocks mobile app notification
- Slack notification in [Approvals Channel](https://xbto-workspace.slack.com/archives/C084KD9GLHK)

**Step 3: Approver Reviews and Approves**
- Open Fireblocks mobile app
- Review transaction details (amount, destination, purpose)
- Approve or reject

**Step 4: Transaction Executes**
- After approval, transaction executes on blockchain
- Transaction hash generated (polygonscan link)
- Record in bond tracking spreadsheet

---

## **Best Practices**

**Availability:**
- Ensure at least 2 approvers available during bond operations
- Coordinate approvals for time-sensitive transactions (coupon payments, maturity)

**Communication:**
- Post approval requests in Slack #approvals channel
- Include context (bond name, purpose, urgency)

**Verification:**
- Double-check transaction details before approving
- Verify destination address matches expected (whitelisted address)
- Confirm amount matches bond tracking spreadsheet

---

# ⬥ Access Requirements Summary

## **Lago Stablehouse Portfolio**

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

## **Stablehouse Backoffice**

**Required Access:**
- Stablehouse backoffice ([backoffice.stablehouse.com](http://backoffice.stablehouse.com))

**Access Purpose:**
- Assign counterparties (Fireblocks deposits)
- Run batch deposits (coupon payment distribution)
- Verify fiat deposit history (USD from Stablehouse to Lago)

---

## **Fireblocks Workspaces**

**Required Access:**
- XBTO-ClientPlatform-BMU-Warm (Stablehouse warm workspace)
- XBTO International Ltd (XBTOI workspace)
- XBTO-ClientPlatform-BMU-Hot-Production (Stablehouse hot workspace)
- XBTOS Lago (Lago workspace)

**Access Purpose:**
- Transfer USDC for bond subscriptions
- Claim USDC from smart contracts (coupon payments)
- Move bond tokens between workspaces
- Execute secondary market settlements

---

# ⬥ Key Principles & Distinctions

## **Lago vs. Customers**

**Lago:**
- Sole bondholder (primary market subscriber)
- Owns 100% of bonds
- Provides liquidity for secondary market
- Receives coupon payments directly from issuer
- Bears principal risk (if issuer defaults)

**Customers:**
- Secondary market buyers only
- Buy bonds from Lago on Stablehouse
- Receive coupon payments from Stablehouse (distributed from Lago's receipts)
- Can sell bonds back to Lago anytime (liquidity provider)
- Do NOT interact with Obligate or issuer directly

---

## **XBTOI vs. Lago**

**XBTOI:**
- Operational conduit (handles smart contract interaction)
- Contract with Obligate (only whitelisted vault)
- Subscribes to bonds on behalf of Lago
- Claims coupon payments from smart contract
- Transfers tokens to Lago (XBTOS Main vault)

**Lago:**
- Economic owner (owns the bonds)
- Provides capital for bond subscriptions
- Receives bond tokens in XBTOS Main vault
- Offers bonds for sale on Stablehouse (secondary market)
- Receives coupon payments (via XBTOI → Stablehouse distribution)

**Key Insight:**
- XBTOI is the "hands" (operational execution)
- Lago is the "wallet" (capital provider, economic owner)
- Separation likely due to licensing/regulatory requirements

---

## **Primary Market vs. Secondary Market**

**Primary Market:**
- Lago subscribes to bonds from issuer (e.g., Agro, Bermuda Air)
- Lago pays full issuance amount (e.g., $5M)
- Lago receives bond tokens in XBTOS Main vault
- Direct relationship: Issuer → Lago (via XBTOI conduit)

**Secondary Market:**
- Customers buy bonds from Lago on Stablehouse
- Customers pay USDC to Lago
- Customers receive bond tokens in Stablehouse account
- Indirect relationship: Customer → Lago → Issuer (Lago intermediates)

**Key Distinction:**
- Primary market = Lago-only (no customer participation)
- Secondary market = Customer-facing (Lago provides liquidity)
- Exception: Some bonds allow investors in primary market (see Operational Workflows file for exception scenario)

---

## **Configuration vs. Operations**

**Configuration (This File):**
- System access setup (Fireblocks, Circle, Stablehouse)
- Contract whitelisting (Augusto workflow)
- Talos configuration (secondary market trading)
- Access approvals (Nico, DDS, etc.)
- Bond subscription structure (Lago model, primary vs. secondary)

**Operations (See Operational Workflows File):**
- Coupon payment execution (daily/monthly workflow)
- Bond maturity processing (quarterly/annual workflow)
- New bond launch subscription (one-time per bond)
- Bond rollover processing (at maturity)
- Secondary market settlement (daily workflow)

**Key Principle:**
- Configuration = Setup once, use many times
- Operations = Execute repeatedly, follow established workflow


