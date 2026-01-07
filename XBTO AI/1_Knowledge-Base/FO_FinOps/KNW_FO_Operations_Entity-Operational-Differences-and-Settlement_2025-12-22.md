---
Type: KNW
Department: FO_FinOps
Entity: Operations
Topic: Entity Operational Differences and Settlement
Description: Comprehensive guide to operational differences between XBTO entities (XBTOi, XBTOS, XBTOT) and Stablehouse, including settlement timing, liquidity, position visibility, and OTC trade processes
Last-Updated: 2025-12-22
Status: Active
---

**Entity Operational Differences and Settlement**

# ⬥ Overview

**Purpose:** Document the operational differences between XBTO entities (XBTOi, XBTOS, XBTOT) and Stablehouse, including settlement timing, liquidity considerations, position visibility, and OTC trade processes.

**Key Entities:**
- **XBTO Global:** Holding company (Bermuda, not licensed for crypto)
- **XBTO Trading (XBTOT):** US entity (Delaware, no crypto trading)
- **XBTO Futures (XBTOF):** US entity (CME options trading)
- **XBTO International (XBTOi):** Bermuda entity (DMM, EMM, fund investments)
- **XBTO Solutions (XBTOS) / Lago:** Family office entity (Philippe and Walton prop trading)
- **Stablehouse:** Bermuda entity (crypto exchange, licensed)

**Core Principle:** Different entities have different settlement capabilities, liquidity, and operational processes. Entity selection depends on trade size, settlement timing, and token support.

---

# ⬥ Entity Structure and Functions

## **XBTO Global (Holding Company)**

**Registration:** Bermuda

**License Status:** NOT licensed for crypto activities

**Function:** Solely a holding company

**Holds:**
- XBTO Trading (XBTOT)
- XBTO International (XBTOi)
- Stablehouse

**Key Principle:** XBTO Global is a holding company only. Not licensed for crypto activities.

---

## **XBTO Trading (XBTOT)**

**Registration:** US entity (Delaware)

**Function:** Houses all US costs and employees

**Crypto Trading Status:** NO crypto trading ongoing (moved away due to unclear US regulations)

**Historical:** Used to be involved in crypto trading, but moved away to avoid litigation or possible fines

**Current Status:** No OTCs ongoing, nothing in current financial year

**Key Principle:** XBTOT is US entity for costs and employees. No crypto trading due to US regulatory uncertainty.

---

## **XBTO Futures (XBTOF)**

**Registration:** US entity

**Function:** Houses account at Marx (Investment Company)

**Usage:** Trade options on CME (Chicago Mercantile Exchange)

**Current Status:** Not trading yet (at current stage)

**Key Principle:** XBTOF is US entity for CME options trading. Not currently active.

---

## **XBTO International (XBTOi)**

**Registration:** Bermuda

**License:** 
- Class F under Digital Asset Business Act (DABA)
- Class B Registered Person under Investment Business Act 2003

**Permitted Activities:**
- Digital asset service vendor (including market-making activities)
- Deal in investments
- Arrange deals in investments
- Provide investment advice
- Promote investments to the public

**Functions:**
- **DMM (Designated Market Making):** Market making activities
- **EMM (Exchange Market Making):** Exchange market making
- **Fund Investments:** Investment management agreement holder
- **VMM (Virtual Market Making):** Virtual market making activities

**Key Principle:** XBTOi is Bermuda-regulated entity for DMM, EMM, and fund investments. Licensed for digital asset activities.

---

## **XBTO Solutions (XBTOS) / Lago**

**Registration:** Not part of XBTOi umbrella

**Function:** Family office entity

**Usage:**
- Houses Philippe and Walton prop trading shop
- Family office operations

**Regulatory Status:** Least oversight entity (not regulated like XBTOi or Stablehouse)

**Key Principle:** XBTOS/Lago is family office entity with least oversight. Not part of XBTOi umbrella.

---

## **Stablehouse**

**Registration:** Bermuda

**License:** Class M (licensed as exchange)

**Permitted Activities:**
- Operate as crypto exchange
- Licensed as exchange
- All activities under Bermuda regulatory guidelines

**Key Principle:** Stablehouse is Bermuda-regulated crypto exchange. Licensed for exchange operations.

---

# ⬥ Settlement Differences

## **Settlement Timing**

**Stablehouse (Pro Trading via Talos):**
- **Settlement:** Daily settlement at 12:00 PM Eastern
- **Timing:** If trade in afternoon, must settle today (lost if transaction only settled next day)
- **Process:** Flows through Talos aggregation

**XBTO International (XBTOi):**
- **Settlement:** Able to settle transactions same day immediately
- **Timing:** Immediate settlement (depends on trade size and capital availability)
- **Process:** Direct settlement (no daily batch)

**Key Principle:** Stablehouse has daily settlement (12 PM Eastern). XBTOi can settle same day immediately. XBTOi generally settles faster.

---

## **Settlement Speed Comparison**

**Fastest Settlement:**
- **XBTOi:** Generally settles fastest (same day, immediate)
- **XBTOF:** Could also settle quickly (if needed)

**Slower Settlement:**
- **Stablehouse:** Daily settlement at 12 PM Eastern (if trade in afternoon, settles next day)

**Key Principle:** XBTOi generally settles fastest. Stablehouse has daily batch settlement (slower for afternoon trades).

---

## **Settlement Considerations**

**Trade Size:**
- **Large Trades (e.g., $10M):** Need to source funding and ensure sufficient capital on hand
- **Impact:** Settlement timing depends on capital availability

**Capital Availability:**
- **XBTOi:** Must check free capital before settling large trades
- **Stablehouse:** Must check liquidity provider capacity

**Key Principle:** Settlement timing depends on trade size and capital availability. Large trades require capital sourcing.

---

## **Token Type Considerations**

**Approved Tokens on Stablehouse:**
- **Preference:** If token is approved on Stablehouse platform, trade should preferably flow through Stablehouse
- **Benefit:** Centralized settlement, better tracking

**Limitations:**
- **Liquidity Check:** Need to check trade size vs. liquidity provider capacity
- **Capital Parameters:** Trade must be within approved parameters of capital
- **Facility Limits:** May need to increase facility with counterparty or move to XBTOi

**Key Principle:** Approved tokens should flow through Stablehouse if possible. Must check liquidity and capital parameters.

---

## **Liquidity Considerations**

**Liquidity Dependencies:**
- **Settlement Times:** Liquidity depends on settlement times
- **Trade Size:** Large trades may require XBTOi (better bandwidth)
- **Liquidity Providers:** Must check liquidity provider capacity for Stablehouse trades

**Entity Selection:**
- **Thin Liquidity:** May be better to go through XBTOi (faster settlement)
- **Large Trades:** XBTOi has better bandwidth for large trades
- **Ideal Flow:** Everything should flow through Stablehouse if possible (key principle)

**Key Principle:** Liquidity depends on settlement times and trade size. XBTOi has better bandwidth for large trades. Ideal flow is through Stablehouse.

---

# ⬥ Position Visibility and Capital Management

## **Position Visibility Tools**

**XBTO Portal (Live Hive):**
- **Purpose:** View positions and free capital for all entities
- **Location:** XBTO portal (middle back office portal)
- **Usage:** Check free capital before settling trades

**Fireblocks:**
- **Purpose:** View live balances and capital availability
- **Integration:** APIs between Fireblocks and portal (all live balances in one place)
- **Usage:** Check capital availability for trades

**Key Principle:** XBTO portal (Live Hive) and Fireblocks provide position visibility. Portal shows all live balances in one place via API integration.

---

## **Free Capital Check Process**

**Process:**
1. **Identify Trade Location:** Charts of trading identify where trade will occur (e.g., Binance)
2. **Check Free Capital:** Use XBTO portal or Fireblocks to check free capital
3. **Entity Selection:** 
   - If sufficient capital in XBTOi → Trade through XBTOi
   - If insufficient capital → Find liquidity from XBTOS (outside group) or short-term facility
4. **Sub-Account Setup:** Read funds to OTC sub-accounts on XBTOi
5. **Trade Execution:** Perform trade
6. **Reconciliation:** Perform reconciliations after trade
7. **Loan Repayment:** Repay loan immediately after trade

**Key Principle:** Free capital check determines entity selection. Large trades may require liquidity sourcing or short-term facilities.

---

## **Capital Sourcing for Large Trades**

**Scenario: Large Trade on Binance**
1. **Check Capital:** Check free capital in XBTOi
2. **If Insufficient Capital:**
   - Find liquidity from XBTOS (outside group)
   - Or use short-term facility
3. **Fund Transfer:** Read funds to OTC sub-accounts on XBTOi
4. **Trade Execution:** Perform trade
5. **Reconciliation:** Perform reconciliations after trade
6. **Loan Repayment:** Repay loan immediately

**Key Principle:** Large trades may require capital sourcing (XBTOS liquidity or short-term facility). Loan must be repaid immediately after trade.

---

# ⬥ OTC Trade Verification Process

## **Telegram Trade Request**

**Process:**
1. **Customer Request:** Customer requests trade via Telegram
2. **Account Verification:** Arnold checks if customer has account on Stablehouse platform
3. **KYC Verification:** If customer has account, they have passed KYC
4. **Trade Execution:** If account exists and KYC passed, trade can proceed

**Key Principle:** OTC trade verification involves checking Stablehouse account and KYC status. Account existence confirms KYC completion.

---

## **Account Verification Process**

**Stablehouse Admin Tool:**
- **Purpose:** Check if customer has account on Stablehouse platform
- **Location:** Stablehouse admin tool
- **Process:** Search for customer account

**KYC Verification:**
- **Requirement:** Customer must have passed KYC to have account
- **Confirmation:** If account exists, KYC is confirmed
- **Alternative:** Can ping Aja (compliance) to confirm KYC status if needed

**Key Principle:** Account existence in Stablehouse admin tool confirms KYC completion. Can verify with compliance team if needed.

---

## **Telegram Group Communication**

**Process:**
- **Communication:** Telegram group with customer for trade coordination
- **Verification:** Account verification through Stablehouse admin tool
- **Due Diligence:** Arnold handles due diligence process (risk team may have additional questions)

**Key Principle:** Telegram groups facilitate OTC trade communication. Account verification confirms KYC status.

---

# ⬥ Token Support Process

## **New Token Support Steps**

**Step 1: Reach Out to Compliance**
- **Action:** Submit token due diligence (DD) to compliance
- **Purpose:** Compliance review and approval

**Step 2: Set Up Fireblocks**
- **Action:** Set up Fireblocks for crypto tokens
- **Alternative:** Set up Tasa Pay for fiat tokens
- **Purpose:** Wallet and custody setup

**Step 3: Turn On Asset Pair in Talos**
- **Action:** Enable asset pair in Talos if pair not supported with existing LPs
- **Purpose:** Enable trading through Talos aggregation

**Step 4: Connect to New LP (If Needed)**
- **Action:** Connect to new liquidity provider if asset pair not supported
- **Purpose:** Ensure liquidity for token trading
- **Settlement:** Determine where trade will settle

**Step 5: Determine Trade Execution Method**
- **Scenarios for Client Trade Execution (Instead of App):**
  - Token not supported on Talos for any exchanges
  - Talos limitation of some sort
  - Other outlier scenarios

**Key Principle:** New token support requires compliance approval, Fireblocks/Tasa Pay setup, Talos configuration, and LP connection. Trade execution method depends on token support.

---

## **Token Support Limitations**

**Talos Limitations:**
- **Issue:** Token not supported on Talos for any exchanges
- **Solution:** Execute trade on client's behalf (instead of app)
- **Alternative:** Connect to new LP if needed

**LP Limitations:**
- **Issue:** Asset pair not supported with existing LPs
- **Solution:** Connect to new LP or increase facility with counterparty
- **Alternative:** Move trade to XBTOi if has sufficient capital

**Key Principle:** Token support limitations (Talos, LP) determine trade execution method. May need to execute on client's behalf or connect to new LP.

---

# ⬥ Entity Selection Decision Framework

## **Decision Factors**

**1. Settlement Timing:**
- **Fast Settlement Needed:** XBTOi (same day, immediate)
- **Daily Settlement OK:** Stablehouse (12 PM Eastern daily batch)

**2. Trade Size:**
- **Large Trades:** XBTOi (better bandwidth, capital availability)
- **Small-Medium Trades:** Stablehouse (if token approved)

**3. Token Support:**
- **Approved Token:** Stablehouse (preferred if liquidity available)
- **Unapproved Token:** XBTOi (may need compliance approval first)

**4. Liquidity:**
- **Thin Liquidity:** XBTOi (faster settlement)
- **Sufficient Liquidity:** Stablehouse (if within LP capacity)

**5. Capital Availability:**
- **Sufficient Capital in XBTOi:** Trade through XBTOi
- **Insufficient Capital:** Source liquidity (XBTOS, short-term facility) or use Stablehouse

**Key Principle:** Entity selection depends on settlement timing, trade size, token support, liquidity, and capital availability. Ideal flow is through Stablehouse if possible.

---

## **Ideal Flow**

**Preference:** Everything should flow through Stablehouse if possible.

**Rationale:**
- Centralized settlement
- Better tracking
- Regulatory compliance
- Platform integration

**Exceptions:**
- Large trades (better bandwidth in XBTOi)
- Fast settlement needed (XBTOi same day)
- Token not supported on Stablehouse (XBTOi)
- Insufficient liquidity on Stablehouse (XBTOi)

**Key Principle:** Ideal flow is through Stablehouse. Exceptions include large trades, fast settlement, unsupported tokens, and insufficient liquidity.

---

# ⬥ Key Operational Principles

## **Core Principles**

**1. Settlement Timing Matters:**
- **Principle:** Different entities have different settlement capabilities
- **XBTOi:** Same day, immediate settlement
- **Stablehouse:** Daily batch settlement (12 PM Eastern)
- **Impact:** Entity selection depends on settlement timing requirements

**2. Trade Size Affects Entity Selection:**
- **Principle:** Large trades may require XBTOi (better bandwidth)
- **Process:** Check free capital, source liquidity if needed
- **Impact:** Trade size determines entity and capital sourcing requirements

**3. Token Support Determines Flow:**
- **Principle:** Approved tokens should flow through Stablehouse if possible
- **Limitations:** Must check liquidity and capital parameters
- **Impact:** Token support affects entity selection and trade execution method

**4. Position Visibility is Centralized:**
- **Principle:** XBTO portal and Fireblocks provide centralized position visibility
- **Tools:** Live Hive (portal), Fireblocks (live balances)
- **Impact:** Capital checks and position visibility are centralized

**5. Ideal Flow is Through Stablehouse:**
- **Principle:** Everything should flow through Stablehouse if possible
- **Exceptions:** Large trades, fast settlement, unsupported tokens, insufficient liquidity
- **Impact:** Entity selection prioritizes Stablehouse with exceptions for specific scenarios

---

## **Best Practices**

**1. Check Capital Before Trading:**
- **Practice:** Always check free capital in XBTO portal or Fireblocks before settling trades
- **Benefit:** Ensures sufficient capital for trade
- **Requirement:** Must verify capital availability before trade execution

**2. Verify Account and KYC:**
- **Practice:** Verify customer has Stablehouse account (confirms KYC) before OTC trades
- **Benefit:** Ensures compliance and risk management
- **Requirement:** Account existence confirms KYC completion

**3. Prefer Stablehouse Flow:**
- **Practice:** Route trades through Stablehouse if token approved and liquidity available
- **Benefit:** Centralized settlement, better tracking
- **Requirement:** Must check liquidity and capital parameters

**4. Source Liquidity for Large Trades:**
- **Practice:** Check capital availability, source liquidity if needed (XBTOS, short-term facility)
- **Benefit:** Enables large trade execution
- **Requirement:** Must repay loan immediately after trade

**5. Document Entity Selection Rationale:**
- **Practice:** Document why specific entity was selected for trade
- **Benefit:** Audit trail, process improvement
- **Requirement:** Should document settlement timing, trade size, token support, liquidity considerations

---

# ⬥ Quick Reference: Entity Selection

## **Entity Selection Decision Tree**

**Question 1: Settlement Timing Required?**
- **Fast (Same Day):** → XBTOi
- **Daily Batch OK:** → Continue to Question 2

**Question 2: Trade Size?**
- **Large Trade:** → XBTOi (better bandwidth)
- **Small-Medium:** → Continue to Question 3

**Question 3: Token Approved on Stablehouse?**
- **Yes, Liquidity Available:** → Stablehouse (ideal flow)
- **No or Insufficient Liquidity:** → XBTOi

**Question 4: Capital Availability?**
- **Sufficient in XBTOi:** → Trade through XBTOi
- **Insufficient:** → Source liquidity (XBTOS, short-term facility) or use Stablehouse

---

## **Settlement Speed Comparison**

| Entity | Settlement Timing | Best For |
|--------|------------------|----------|
| **XBTOi** | Same day, immediate | Fast settlement, large trades |
| **Stablehouse** | Daily batch (12 PM Eastern) | Approved tokens, centralized settlement |
| **XBTOF** | Could settle quickly (if needed) | CME options (not currently active) |

---

## **Position Visibility Tools**

| Tool | Purpose | Usage |
|------|---------|-------|
| **XBTO Portal (Live Hive)** | View positions and free capital | Check capital before trades |
| **Fireblocks** | View live balances | Check capital availability |
| **Stablehouse Admin Tool** | Verify customer accounts | OTC trade verification |

---

**Last Updated:** 2025-12-22
**Source:** Discussions on differences between XBTOi XBTOS XBTOT and stablehouse (2024-06-10 14_38 GMT-4).md

