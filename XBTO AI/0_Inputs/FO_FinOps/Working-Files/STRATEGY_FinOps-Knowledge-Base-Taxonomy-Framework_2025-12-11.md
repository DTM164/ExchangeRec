---
Type: STRATEGY
Purpose: Taxonomy framework for FinOps knowledge base organization
Date: 2025-12-11
Status: Draft
---

# FinOps Knowledge Base Taxonomy Framework

## Context

FinOps operations span four distinct verticals with frequent interplay between entities. This framework establishes the taxonomy for organizing FinOps knowledge files based on entity structure, operational flows, and day-to-day work categories.

---

## Entity Structure

### Primary Entities (4 Verticals)

**1. XBTOI (XBTO International Ltd)**
- **Primary operating entity** - majority of operational flows occur here
- Class F + Class B licenses (BMA)
- Investment manager for XCOF funds
- Market making activities
- Fund investment operations

**2. XCOF (XBTO Crypto Opportunities Fund SAC Ltd)**
- Fund management operations
- Multiple cells: Original, Trend, Diamond Hands BTC
- Investment manager: XBTO International Ltd
- Fund administration, NAV, subscriptions, redemptions

**3. Platform (Stablehouse Ltd)**
- Digital asset platform operations
- XBTO Hub / Stablehouse Platform
- Custody, trading, OTC desk
- Client onboarding and account management

**4. LAGO (Private Family Office)**
- Private family office operations
- Not listed in corporate structure (private entity)
- Separate operational flows from public entities

**Key Note:** Primary focus is XBTOI, but there is frequent interplay between all four entities in day-to-day operations.

---

## Proposed Taxonomy Structure

### Three Broad Categories

**Category 1: Entity-Specific Operations**
- Operations unique to each entity (XBTOI, XCOF, Platform, LAGO)
- Entity-specific processes, workflows, and systems
- Entity-specific reporting and compliance

**Category 2: Cross-Entity Operations**
- Operations that involve multiple entities
- Inter-entity workflows and processes
- Shared systems and infrastructure
- Entity interplay and coordination

**Category 3: Functional Operations**
- Day-to-day work systems and processes
- Functional workflows (accounting, treasury, reporting, etc.)
- Tools and systems used across entities
- Standard operating procedures

---

## Knowledge File Naming Convention

**Format:** `KNW_FO_[Entity/Cross/Functional]_[Topic]_[Name]_YYYY-MM-DD.md`

**Examples:**
- `KNW_FO_XBTOI_Treasury-Management_2025-12-11.md` (Entity-specific)
- `KNW_FO_XCOF_NAV-Calculation_2025-12-11.md` (Entity-specific)
- `KNW_FO_Platform_Client-Onboarding_2025-12-11.md` (Entity-specific)
- `KNW_FO_LAGO_Operations_2025-12-11.md` (Entity-specific)
- `KNW_FO_Cross_Inter-Entity-Settlements_2025-12-11.md` (Cross-entity)
- `KNW_FO_Cross_Fund-Subscription-Flows_2025-12-11.md` (Cross-entity)
- `KNW_FO_Functional_Accounting-Workflows_2025-12-11.md` (Functional)
- `KNW_FO_Functional_Reporting-Systems_2025-12-11.md` (Functional)

---

## Refined Taxonomy Based on Month-End Processing Handoff

**Analysis of cornerstone document reveals specific operational areas:**

### Month-End Processing (Cross-Entity - XCOF, XBTOI, Platform)

**Core Process Areas:**
1. **NAV Package Review**
   - Download and file management
   - Package rejection/re-upload workflow
   - File naming conventions

2. **Reconciliation Processes**
   - Portal vs NAV balance reconciliation
   - Exchange balance reconciliation (20 UTC vs 24 UTC)
   - Crypto notebook reconciliation
   - Balance sheet reconciliation
   - Discrepancy investigation and resolution

3. **Fee Calculations**
   - Management fee calculation and verification
   - Performance/incentive fee calculation
   - Fee base determination (AUM thresholds)
   - High-water mark tracking

4. **Operating Expenses**
   - Admin fees
   - Legal fees (CML, Walkers)
   - Audit fees (RSM)
   - AUM-based expense allocation (>$10M vs <$10M)

5. **Capital Activity**
   - Subscriptions (initial and additions)
   - Redemptions (full vs partial)
   - Capital history tracking
   - AML documentation requirements
   - Signature requirements (Nico)

6. **AUM Calculations**
   - Portal-based AUM calculation
   - NAV-based AUM calculation
   - Currency conversion (BTC base)
   - Materiality thresholds

7. **Systems and Tools**
   - NAV system/portal
   - XBTO Portal (mobile portal)
   - Excel workbooks (crypto notebook, capital roles, financial reports)
   - Google Drive file structure
   - Balance sheet export functionality

**Key Operational Challenges Identified:**
- Timestamp discrepancies (20 UTC vs 24 UTC)
- Exchange balance reconciliation (Binance USDT differences)
- Manual reconciliation processes
- Portal vs NAV data source validation

---

## Updated Taxonomy Structure

### Category 1: Entity-Specific Operations
- **XBTOI:** Treasury, market making operations, investment management
- **XCOF:** Fund-specific operations (per cell: Original, Trend, Diamond Hands BTC)
- **Platform:** Client onboarding, custody operations, trading operations
- **LAGO:** Private family office operations

### Category 2: Cross-Entity Operations
- **Month-End Processing** (Primary process - involves XCOF, XBTOI, Platform)
  - NAV package review and reconciliation
  - Fee calculations and expense allocation
  - Capital activity processing
  - AUM calculations and reporting
- **Inter-Entity Settlements**
- **Fund Subscription/Redemption Flows** (Platform → XCOF → XBTOI)
- **Reporting and Compliance** (cross-entity)

### Category 3: Functional Operations
- **Accounting Workflows**
- **Reconciliation Processes** (systematic approaches)
- **Reporting Systems**
- **Tools and Systems** (Excel, portals, APIs)
- **Data Management** (file organization, naming conventions)

---

## Knowledge File Examples (Refined)

**Month-End Processing (Cross-Entity):**
- `KNW_FO_Cross_Month-End-NAV-Package-Review_2025-12-11.md`
- `KNW_FO_Cross_Month-End-Reconciliation-Process_2025-12-11.md`
- `KNW_FO_Cross_Month-End-Fee-Calculations_2025-12-11.md`
- `KNW_FO_Cross_Month-End-Operating-Expenses_2025-12-11.md`
- `KNW_FO_Cross_Month-End-Capital-Activity_2025-12-11.md`
- `KNW_FO_Cross_Month-End-AUM-Calculations_2025-12-11.md`

**Entity-Specific:**
- `KNW_FO_XCOF_Fund-Operations-Original_2025-12-11.md`
- `KNW_FO_XCOF_Fund-Operations-Trend_2025-12-11.md`
- `KNW_FO_XCOF_Fund-Operations-Diamond-Hands-BTC_2025-12-11.md`
- `KNW_FO_XBTOI_Treasury-Management_2025-12-11.md`
- `KNW_FO_Platform_Client-Onboarding_2025-12-11.md`

**Functional:**
- `KNW_FO_Functional_Reconciliation-Methodology_2025-12-11.md`
- `KNW_FO_Functional_Excel-Workbook-Structure_2025-12-11.md`
- `KNW_FO_Functional_Portal-Systems-Reference_2025-12-11.md`

---

## Next Steps

1. **Create Month-End Processing knowledge files** (cornerstone process)
2. **Map additional transcripts** to refine taxonomy further
3. **Create entity-specific knowledge files** as content becomes available
4. **Document functional workflows** and tools
5. **Build cross-references** between related processes

---

**Status:** Draft - Refined based on month-end processing handoff document

