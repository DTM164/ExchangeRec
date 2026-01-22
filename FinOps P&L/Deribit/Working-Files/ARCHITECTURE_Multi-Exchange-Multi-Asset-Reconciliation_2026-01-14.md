---
Type: ARCHITECTURE
Purpose: Design document for scaling reconciliation to multiple exchanges, accounts, and assets
Date: 2026-01-14
Status: Draft
---

**Multi-Exchange Multi-Asset Reconciliation Architecture**

# ❯ Overview

**Goal:** Scale from single-file, single-asset processing to consolidated reconciliation across:
- Multiple exchanges (Deribit, Binance, etc.)
- Multiple accounts per exchange
- Multiple assets per account (BTC, ETH, etc.)
- Consolidated roll-up views for balance sheet reporting

**Current State:**
- Single script: `reconcile_deribit.py`
- Single file input → Single workbook output
- No metadata tracking (Exchange, Account, Asset)

**Target State:**
- Multi-file processing with metadata extraction
- Consolidated workbook with hierarchical summaries
- Auto-tagging from filenames
- Roll-up views by Exchange → Account → Asset

---

# ❯ File Naming Convention (CRITICAL)

## Current Format (KEEP AS-IS)
- Filename: `transaction_log-{UID}-{ASSET}-{start_date}_{end_date}.csv`
- Example: `transaction_log-306909-BTC-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv`
- **UID** = Account (e.g., 306909)
- **ASSET** = Token (e.g., BTC)
- **Exchange** = Deribit (inferred from context)

## Parser Implementation
- Parse existing filename format (no renaming required)
- Extract: `transaction_log-{UID}-{ASSET}-{rest}`
- Pattern: `transaction_log-(\d+)-([A-Z]+)-`
- Returns: `{'exchange': 'deribit', 'account': '306909', 'asset': 'BTC'}`

---

# ❯ Data Processing Architecture

## Option A: Multi-File Single Run (RECOMMENDED)

**Approach:** Process all files in one script execution, combine into single workbook

**Workflow:**
```
Input: Multiple CSV files in data/raw/
  ↓
Parse filenames → Extract Exchange, Account, Asset
  ↓
Load all CSVs → Add metadata columns (Exchange, Account, Asset)
  ↓
Combine into single Raw DataFrame
  ↓
Generate consolidated workbook:
  - Raw tab: All transactions with Exchange/Account/Asset
  - Normalized tab: All transactions with Exchange/Account/Asset
  - Summary tabs: Hierarchical (Exchange → Account → Asset → Month)
```

**Pros:**
- Single source of truth
- Consistent date ranges across all files
- One workbook for all data
- Easier to maintain formulas

**Cons:**
- Larger workbook (may hit Excel limits)
- All files must be processed together

## Option B: Individual Processing + Aggregation

**Approach:** Process each file individually, then aggregate summaries

**Workflow:**
```
For each CSV file:
  Process individually → Generate individual workbook
  Extract summary data → Store in aggregation table
  ↓
After all files processed:
  Generate consolidated summary workbook
```

**Pros:**
- Can process files incrementally
- Smaller individual workbooks
- Can re-run individual files

**Cons:**
- More complex aggregation logic
- Risk of inconsistencies
- Multiple workbooks to manage

**RECOMMENDATION: Option A** (Multi-file single run)

---

# ❯ Workbook Structure Changes

## Current Structure (Single Asset)
1. **Raw Data** - Original CSV columns
2. **Price Data** - Coingecko prices
3. **Normalized** - Formulas with Month, Type, USD conversions
4. **Monthly Summary** - Token + USD side, single asset

## Proposed Structure (Multi-Asset)
1. **Raw Data** - All transactions, columns: `Exchange | Account | Asset | [original columns]`
2. **Price Data** - Coingecko prices (all assets, date range covers all files)
3. **Normalized** - All transactions, columns: `Exchange | Account | Asset | Month | [normalized columns]`
4. **Summary by Asset** - Current monthly summary, but one section per Exchange/Account/Asset combination
5. **Summary by Account** - Roll-up by Exchange → Account (sum across assets)
6. **Summary by Exchange** - Roll-up by Exchange (sum across accounts/assets)
7. **Grand Total** - Overall roll-up

**Alternative (Simpler):** Single Summary tab with hierarchical grouping:
- Group by Exchange
- Sub-group by Account
- Sub-group by Asset
- Show monthly totals for each combination

---

# ❯ Script Architecture (IMPLEMENTED)

## Single-Token Script: `reconcile_deribit.py` (UNTOUCHED)
- **Status:** Working perfectly, DO NOT MODIFY
- Single file input → Single workbook output
- Single asset processing
- All functions remain as-is

## Multi-Token Script: `reconcile_deribit_multi.py` (NEW)
- **Status:** Created, imports from single-token script
- **Approach:** Imports functions from `reconcile_deribit.py` without modifying it
- Multiple file input → Consolidated workbook output
- Multi-asset processing with metadata columns

**Key Functions:**
1. `parse_filename(filename: str) -> dict` - Extract Exchange, Account, Asset from existing filename format
2. `load_all_raw(csv_paths: List[Path]) -> pd.DataFrame` - Load all CSVs, add metadata columns
3. `build_normalized_formulas_multi(...)` - Add Exchange/Account/Asset columns at start
4. `build_summary_by_asset(...)` - Generate summary per Exchange/Account/Asset combination
5. `generate_workbook_multi(...)` - Write consolidated workbook

**Imports from `reconcile_deribit.py`:**
- `load_raw()` - Load single CSV
- `build_normalized_formulas()` - Reference for formula structure
- `build_summary_formulas()` - Reference for summary structure
- `fetch_daily_prices_coingecko()` - Price fetching
- `attach_prices()` - Price attachment
- All other utility functions

---

# ❯ Implementation Plan

## Phase 1: Add Second Asset (COMPLETE)
**Goal:** Prove multi-asset processing works

**Status:** ✅ Script created, ready for testing

**Implementation:**
1. ✅ Created `reconcile_deribit_multi.py` script
2. ✅ Added filename parser function (parses existing format)
3. ✅ Created `load_all_raw()` to combine multiple files with metadata
4. ✅ Created `build_normalized_formulas_multi()` with Exchange/Account/Asset columns
5. ✅ Created `build_summary_by_asset()` for per-asset summaries
6. ⏳ **Next:** Test with two files (BTC + ETH)

**Deliverable:** Working multi-asset script ready for testing

## Phase 2: Multi-Level Summary
**Goal:** Add hierarchical summary views

**Steps:**
1. Create `build_summary_by_asset()` - Current summary logic, but filtered by Exchange/Account/Asset
2. Create `build_summary_by_account()` - Roll-up by Exchange/Account
3. Create `build_summary_by_exchange()` - Roll-up by Exchange
4. Create `build_summary_grand_total()` - Overall totals
5. Add all summary tabs to workbook

**Deliverable:** Complete hierarchical summary structure

## Phase 3: Multi-File Processing
**Goal:** Process all files in one run

**Steps:**
1. Create `reconcile_multi.py` script
2. Implement `load_all_raw()` function
3. Implement filename parsing
4. Combine all Raw Data into single DataFrame
5. Generate consolidated workbook

**Deliverable:** Single script that processes all files

## Phase 4: Exchange Abstraction
**Goal:** Support multiple exchanges

**Steps:**
1. Create exchange-specific normalization modules
2. Create exchange registry/detection
3. Route to correct normalizer based on filename
4. Test with Deribit + Binance (or mock Binance data)

**Deliverable:** Multi-exchange support

---

# ❯ File Management Structure

## Current
```
FinOps P&L/
  data/
    raw/
      transaction_log-306909-BTC-1_1_2025...csv
    processed/
  outputs/
    excel/
    csv/
```

## Proposed
```
FinOps P&L/
  data/
    raw/
      deribit/
        306909/
          deribit_306909_BTC_2025-01-01_2026-01-14.csv
          deribit_306909_ETH_2025-01-01_2026-01-14.csv
      binance/
        main/
          binance_main_BTC_2025-01-01_2026-01-14.csv
    processed/
      [timestamped processed files]
  outputs/
    excel/
      consolidated/
        reconciliation_2026-01-14.xlsx
      individual/
        [optional: per-file workbooks]
    csv/
      consolidated/
        reconciliation_2026-01-14.csv
```

**Alternative (Simpler):** Keep flat structure, use filename convention:
```
FinOps P&L/
  data/
    raw/
      deribit_306909_BTC_2025-01-01_2026-01-14.csv
      deribit_306909_ETH_2025-01-01_2026-01-14.csv
      binance_main_BTC_2025-01-01_2026-01-14.csv
```

**RECOMMENDATION: Flat structure with filename convention** (easier to manage, sortable)

---

# ❯ Next Steps (Immediate)

## Step 1: Rename Existing File
- Rename to: `deribit_306909_BTC_2025-01-01_2026-01-14.csv`
- Update script to use new filename

## Step 2: Add Filename Parser
- Create `parse_filename()` function
- Extract Exchange, Account, Asset from filename
- Add to `load_raw()` function

## Step 3: Add Second Asset
- Get ETH extract (or use mock data)
- Rename to: `deribit_306909_ETH_2025-01-01_2026-01-14.csv`
- Modify script to process both files

## Step 4: Update Normalized Tab
- Add Exchange, Account, Asset columns at start of Normalized tab
- Populate from filename metadata

## Step 5: Test & Verify
- Run script with both files
- Verify Normalized tab shows both assets correctly
- Verify formulas work with new column structure

---

# ❯ Questions for Discussion

1. **File Organization:** Flat structure vs. nested folders? (Recommendation: Flat with filename convention)
2. **Summary Structure:** Multiple tabs vs. single hierarchical tab? (Recommendation: Multiple tabs for clarity)
3. **Backward Compatibility:** Keep `reconcile_deribit.py` or migrate fully to `reconcile_multi.py`? (Recommendation: Keep both, migrate gradually)
4. **Date Ranges:** What if files have different date ranges? (Recommendation: Use union of all date ranges for Price Data)
5. **Opening Balances:** How to handle opening balances per Exchange/Account/Asset? (Recommendation: Config file or command-line per combination)

---

**Status:** Ready for review and discussion

