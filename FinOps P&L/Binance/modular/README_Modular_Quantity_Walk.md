---
Type: DOCUMENTATION
Purpose: Source of truth for reproducing the Binance Quantity Walk pipeline end-to-end
Date: 2026-01-27
Status: Active
---

**Binance Quantity Walk (modular)**

# ❯ Canonical technical spec (read this first)

For the complete audit-grade specification (inputs, transformations, inclusions/exclusions, pricing rules, Excel tab schema, and the month-by-month operator checklist), see:

- `FinOps P&L/Binance/documentation/Binance_Quantity_Walk_Modular_Technical-Spec-and-Runbook_2026-01-30.md`

# ❯ One-command recreate (source of truth)

Run the full month build in one command.  
This regenerates `balances.csv`, `activities.csv`, the Excel workbook, and the reconcile check.

## Windows PowerShell 5.x (bulletproof runner, recommended)

PowerShell 5.x does not support `&&` chaining and can mis-parse paths containing `&` unless quoted.  
Use the wrapper script so you never have to troubleshoot shell quoting again.

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
powershell -ExecutionPolicy Bypass -File 'FinOps P&L\Binance\modular\modules\run_qw.ps1' -Month '2025-06' -OutVersion 28 -ForceTxSlice
```

## Windows PowerShell 5.x (direct runner, fallback)

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
python 'FinOps P&L\Binance\modular\modules\run_quantity_walk_pipeline.py' --month 2025-06 --out-version 28 --force-tx-slice
```

```bash
cd "FinOps P&L/Binance/modular/modules"
python run_quantity_walk_pipeline.py --month 2025-06 --out-version 28 --force-tx-slice
```

What it does:
- Builds `balances.csv` from statements (includes USDⓈ-Margined Futures (USD-M) wallet-balance logic)
- Builds `activities.csv` from raw exports (includes Spot trade dedupe and futures-transfer backfill)
- Builds the formulaic Excel workbook (`Binance_Quantity_Walk_YYYYMM_vN.xlsx`)
- Runs the reconcile check (Opening + Activity = Closing, variances near/at zero)

Optional flags:
- `--force-tx-slice`: rebuilds the month-stamped Transaction Records slice from the master ZIP (overwrites the month-stamped CSV)
- `--rebuild-tx-slices-year 2025`: rebuilds Transaction Records month slices for the full year and exits

# ❯ Fresh chat prompt (copy/paste)

Use this prompt in a fresh Cursor chat to get the correct behavior immediately:

```text
Run the Binance modular Quantity Walk pipeline for month 2025-06 using the canonical runner:
FinOps P&L/Binance/modular/modules/run_quantity_walk_pipeline.py

Requirements:
- Output version: v28
- Force rebuild Transaction Records month slice
- Run via the PowerShell wrapper to avoid shell parsing issues:
  powershell -ExecutionPolicy Bypass -File 'FinOps P&L\Binance\modular\modules\run_qw.ps1' -Month '2025-06' -OutVersion 28 -ForceTxSlice
- Do not run legacy build_quantity_walk_v3.py (or any earlier build scripts)
- After generation, verify Raw_Transaction_Records row count matches the month-stamped CSV row count (June = 240,061 data rows)
```

# ❯ Canonical entrypoint (do not use legacy builders)

The ONLY supported entrypoint for month recreation is:
- `FinOps P&L/Binance/modular/modules/run_quantity_walk_pipeline.py`

Legacy scripts like `build_quantity_walk_v3.py` exist for history but are deprecated for production recreation.

# ❯ Outputs (written into the month folder)

- `balances.csv`
- `activities.csv`
- `quantity_walk.csv` (reconcile output)
- `Binance_Quantity_Walk_YYYYMM_vN.xlsx`

# ❯ Overview

The Quantity Walk is a balance reconciliation report that verifies:

```
Opening Balance + All Activity = Closing Balance
```

For each **Account × Asset × Wallet** combination:
- Token quantities (BTC, ETH, USDT, etc.)
- USD values (formulaic conversion using `Pricing_Data`)

---

# ❯ Current modules (source of truth)

- `load_statements.py`  
  Builds `balances.csv` from statement exports.  
  Implements USD-M wallet-balance logic for USDT opening and closing.

- `load_activities_v2.py`  
  Builds `activities.csv` from activity exports.  
  Includes Spot trade deduplication.  
  Includes futures-transfer backfill from Transaction Records.  
  Applies deterministic residuals as the final tie step when activity exports remain incomplete.

- `build_quantity_walk_v8.py`  
  Builds the formulaic Excel workbook.  
  Supports `--out-version N` so versions publish side-by-side.

- `reconcile_quantity_walk.py`  
  Confirms ties: Opening + Activity = Closing.

- `run_quantity_walk_pipeline.py`  
  Orchestrates the end-to-end build.  
  Auto-slices Transaction Records into the month folder when a master ZIP is available.

# ❯ Required month inputs (minimum set)

Each month folder contains a `Raw Files/` directory plus `prices.csv`.

Statements:
- `statement_spot.csv`
- `statement_um_asset.csv`
- `statement_um_position.csv`
- `statement_cross_margin.csv`

Activity:
- `activity_trades_spot.csv`
- `activity_trades_um.csv`
- `activity_transfers.csv`
- `activity_deposits_crypto.csv`
- `activity_withdrawals_crypto.csv`
- `activity_funding_fees.csv`

Optional activity (recommended for futures transfer completeness):
- `activity_transaction_records_YYYY-MM.csv`  
  Schema: `User_ID, UTC_Time, Account, Operation, Coin, Change, Remark`
  This file is created automatically from the master Transaction Records ZIP when available.

Prices:
- `prices.csv`

# ❯ Confirmed Binance rules implemented

## USD-M Futures wallet balance for USDT

Wallet balance is derived from statements as:  
\( \text{Wallet balance} = \text{Margin balance} - \sum(\text{Unrealized PnL}) \)  
Summation is across all symbols per UID per day.  
This is applied for USD-M Futures USDT opening and closing using `statement_um_position.csv`.

## Withdrawal fees

When the withdrawal fee is deducted from the source account, it is included as part of outflow in the withdrawal asset.  
This is applied in `Full_Detail → Withdrawals` as (Withdraw Amount + Transaction Fee), displayed as negative.

## Spot trade duplicates

Spot trade rows are deduplicated deterministically to avoid double counting in both activity aggregation and workbook raw tabs.

# ❯ Versioning convention

The workbook name is:  
`Binance_Quantity_Walk_YYYYMM_vN.xlsx`

Each version is published side-by-side in the month folder so prior versions remain available.

---

# ❯ Archive (legacy content below)

## Design Principles

- **Modular:** Each module has a single responsibility
- **Verifiable:** Each module produces checkable output against raw files
- **Cached:** Prices and intermediate data cached to avoid redundant work
- **Incremental:** Build and verify one module at a time

## Folder Structure

```
FinOps P&L/Binance/modular/
├── README_Modular_Quantity_Walk.md    # This file
├── config/
│   └── config.json                    # Account mappings, paths, settings
├── modules/
│   ├── 0a_generate_price_table.py     # Price fetching and caching
│   ├── 0b_extract_monthly_data.py     # Extract month from multi-month files
│   ├── 1_load_statements.py           # Opening/closing balances
│   ├── 2_load_deposits.py             # External deposits (lots at FMV)
│   ├── 3_load_withdrawals.py          # External withdrawals
│   ├── 4_load_trades.py               # Buys/sells (lot creation/consumption)
│   ├── 5_load_transfers.py            # Internal account transfers
│   ├── 6_load_funding.py              # Funding fees
│   ├── 7_lot_tracking.py              # FIFO engine, realized P&L
│   └── 8_build_excel.py               # Final workbook assembly
├── data/
│   ├── price_cache.json               # Persistent price cache (all dates/tokens)
│   ├── lot_state.json                 # Current lot inventory (carries forward)
│   └── intermediate/                  # Module outputs (per month)
│       └── 2025-01/
│           ├── statements_jan25.csv
│           ├── deposits_jan25.csv
│           └── ...
└── outputs/
    └── 2025-01/
        └── Binance_Quantity_Walk_Jan25.xlsx
```

## Google Drive Output Location

Final deliverables go to:
```
G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\
└── [MM]. [Month]\
    ├── Binance_Quantity_Walk_[Mon][YYYY].xlsx
    └── price_table_[mon][yy].csv
```

---

# ❯ Confirmed Decisions

## Cost Basis Method

| Parameter | Decision |
|-----------|----------|
| **Method** | FIFO (First In, First Out) |
| **Fresh Start Date** | January 1, 2025 |
| **Fresh Start Cost Basis** | FMV (price × qty) on Jan 1, 2025 |
| **Internal Transfers** | Keep original cost basis |
| **External Deposits** | FMV at deposit date |
| **External Withdrawals** | FIFO lot removal |

## Per-Exchange Isolation

Each exchange is treated as isolated for cost basis purposes:
- Binance only tracks lots acquired ON Binance or deposited TO Binance
- Deposits from external sources: Cost basis = FMV at deposit time
- No cross-exchange FIFO (simplified approach)
- Rationale: Assets are frequently traded, no significant hidden gains from cross-exchange transfers

---

# ❯ Build Order

## Phase 0: Foundations (No Dependencies)

### Module 0A: Price Table
- Fetches prices for all required dates/tokens
- Caches persistently (never fetch same date/token twice)
- Standalone, verifiable against Binance daily klines (1d close)

### Module 0B: Monthly Data Extraction
- Extracts one month's data from multi-month source files
- Produces clean CSVs for each data type
- Verifiable against source files

## Phase 1: Data Loaders (Each Standalone)

| Order | Module | Responsibility | Lot Impact |
|-------|--------|----------------|------------|
| 1 | `load_statements` | Opening/closing balances | Defines fresh start lots |
| 2 | `load_deposits` | External inflows | Creates lots at FMV |
| 3 | `load_withdrawals` | External outflows | Removes lots (FIFO) |
| 4 | `load_trades` | Buys and sells | Creates/consumes lots |
| 5 | `load_transfers` | Internal movements | Moves lots between accounts |
| 6 | `load_funding` | Funding fees | No lot impact (P&L only) |

## Phase 2: Logic & Output

| Order | Module | Responsibility |
|-------|--------|----------------|
| 7 | `lot_tracking` | FIFO engine, realized P&L calculation |
| 8 | `build_excel` | Final workbook assembly |

---

# ❯ Module 0A: Price Table

## Purpose

Standalone price reference for all assets and dates needed in a month.

## Inputs

1. **Token List:** Scanned from:
   - Extracted monthly data (all unique tokens in activity)
   - Opening balances (tokens held at month start)
   
2. **Date List:**
   - Start of month (for opening balance FMV)
   - End of month (for closing balance FMV, MTM)
   - Activity dates (deposit dates, trade dates)

3. **Existing Cache:** `data/price_cache.json`

4. **Cross-Project Cache:** Can pull from other FinOps projects:
   - `FinOps P&L/Bitmex/data/price_cache/`
   - Any other cached price data

## Outputs

1. **Monthly Price Table:**
   ```
   G:\...\Quantity Walk\Binance\PNL 2025\[MM]. [Month]\prices.csv
   ```

2. **Updated Caches (persistent, local):**
   - `data/binance_price_cache.json`
   - `data/binance_symbol_cache.json`

## Output Format

```csv
Date,Asset,Price_USD,Source
2025-05-31,BTC,107340.58,binance_klines_1d_close:BTCUSDT
2025-06-01,BTC,105900.12,binance_klines_1d_close:BTCUSDT
2025-06-01,USDT,1.0,stablecoin
...
2025-06-30,BTC,109250.34,binance_klines_1d_close:BTCUSDT
```

## Price Source Priority

1. **Local Cache** - `data/binance_price_cache.json` + `data/binance_symbol_cache.json`
2. **Binance API** - `GET /api/v3/klines` (interval `1d`, close price, UTC)

## Stablecoin Handling

Hardcoded to $1.00 (no API calls):
- USDT
- USDC
- BUSD
- DAI
- TUSD
- FDUSD

## Caching Rules

- **Historical prices are immutable** - Once fetched and verified, cache permanently.
- **Price cache key:** `{symbol}|{YYYY-MM-DD}` (e.g., `BTCUSDT|2025-06-30`).
- **Symbol cache key:** `{asset} -> {symbol}` (e.g., `AXL -> AXLUSDT`).

## Usage

```bash
cd "FinOps P&L/Binance/modular/modules"
python build_price_table_binance.py --month 2025-06
```

## Verification

After running, manually verify:
- [ ] Spot-check 3-5 tokens vs Binance `GET /api/v3/klines` (interval `1d`, close)
- [ ] All tokens from activity are covered
- [ ] Stablecoins = $1.00
- [ ] No missing dates for activity

---

# ❯ Module 0B: Monthly Data Extraction

## Purpose

Extract one month's data from multi-month source files. Creates clean, pre-filtered CSVs that downstream modules use.

## Inputs

Multi-month source files on G: Drive:
```
G:\...\Raw Files\
├── Account Statements\
│   └── Account_Statement_Spot_20200101-20260120\
├── Trading Reports\
│   ├── Trading_Report_Spot_20200101-20260120\
│   └── Trading_Report_UM_Futures_20200101-20260120\
├── Funding Fee Reports\
│   └── Funding_Fee_All_20200101-20260120\
├── Transfer Reports\
│   └── Transfer_Report_All_20200101-20260120\
├── Deposit Reports\
│   └── Deposit_Report_Crypto_20200101-20260120\
└── Withdrawal Reports\
    └── Withdraw_Crypto_20200101-20260120\
```

## Outputs

Extracted monthly data in `data/intermediate/{month}/`:
```
data/intermediate/2025-01/
├── statements_jan25.csv       # Account balances (month start + end dates)
├── spot_trades_jan25.csv      # Spot trading activity
├── um_trades_jan25.csv        # UM Futures trading (if applicable)
├── funding_jan25.csv          # Funding fees
├── transfers_jan25.csv        # Internal transfers
├── deposits_jan25.csv         # External deposits
├── withdrawals_jan25.csv      # External withdrawals
└── extraction_log.json        # Row counts, date ranges, verification
```

## Extraction Log

```json
{
  "month": "2025-01",
  "extracted_at": "2026-01-22T10:30:00",
  "files": {
    "statements": {"rows": 1250, "date_range": ["2025-01-01", "2025-01-31"]},
    "spot_trades": {"rows": 8432, "date_range": ["2025-01-01", "2025-01-31"]},
    "deposits": {"rows": 15, "date_range": ["2025-01-03", "2025-01-28"]},
    ...
  }
}
```

## Usage

```bash
cd "FinOps P&L/Binance/modular/modules"
python 0b_extract_monthly_data.py --month 2025-01
```

## Verification

After running, manually verify:
- [ ] Row counts match filtering source files manually
- [ ] Date ranges are correct (no data outside month)
- [ ] All accounts present in extracted data
- [ ] No truncation or missing columns

---

# ❯ Lot State Structure

The lot state file tracks all open lots for FIFO processing.

## Format

```json
{
  "as_of_date": "2025-01-31",
  "accounts": {
    "Main": {
      "BTC": [
        {
          "lot_id": "2025-01-01-FRESH-001",
          "qty": 10.5,
          "cost_per_unit": 94500.00,
          "total_cost": 992250.00,
          "date": "2025-01-01",
          "source": "fresh_start"
        },
        {
          "lot_id": "2025-01-15-DEP-001",
          "qty": 2.0,
          "cost_per_unit": 99000.00,
          "total_cost": 198000.00,
          "date": "2025-01-15",
          "source": "deposit_fmv"
        }
      ],
      "ETH": [...]
    },
    "Strategy 1": {...}
  }
}
```

## Lot Sources

| Source | Description | Cost Basis |
|--------|-------------|------------|
| `fresh_start` | Opening balance on Jan 1, 2025 | FMV on Jan 1, 2025 |
| `deposit_fmv` | External deposit | FMV on deposit date |
| `buy` | Purchase on Binance | Actual purchase price |
| `transfer_in` | Transfer from another Binance account | Original cost basis (inherited) |

## Fresh Start (January 1, 2025)

For the first month (Jan 2025):
1. Load opening balances from statements (Jan 1, 2025)
2. For each account/asset with balance > 0:
   - Create lot with `source: fresh_start`
   - `cost_per_unit` = Price from price table on Jan 1, 2025
   - `total_cost` = qty × price

---

# ❯ Account Mappings

```python
ACCOUNT_MAPPING = {
    '35343395': 'Main',
    '40795201': 'Main USD Sub',
    '827604674': 'Link Rewards',
    '840541806': 'OTC',
    '907085415': 'HFT hedge Account',
    '912184433': 'Strategy 2',
    '942106028': 'Strategy 3',
    '948551508': 'Strategy 3 USD Sub',
    '950288990': 'Strategy 3 BTC Sub',
    '962699097': 'Strategy 4 BTC Sub',
    '969344492': 'Strategy 4',
    '1017364010': 'Strategy 1',
    '1023460964': 'DMM',
    '1089181156': 'Solana DMM',
    '1089181292': 'Solana DMM Sub 1',
    '1089181306': 'Solana DMM Sub 2',
    '1089181430': 'Solana DMM Sub 3',
    '1089181447': 'Solana DMM Sub 4',
    '1096823677': 'Solana DMM USD Sub',
}
```

---

# ❯ CoinGecko Configuration

## API Details

```python
COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_PRO_URL = "https://pro-api.coingecko.com/api/v3"
COINGECKO_PUBLIC_URL = "https://api.coingecko.com/api/v3"
```

## Token to CoinGecko ID Mapping

```python
TOKEN_TO_COINGECKO = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "BNB": "binancecoin",
    "XRP": "ripple",
    "DOGE": "dogecoin",
    "ADA": "cardano",
    "AVAX": "avalanche-2",
    "LINK": "chainlink",
    "DOT": "polkadot",
    "MATIC": "matic-network",
    "UNI": "uniswap",
    "ATOM": "cosmos",
    "LTC": "litecoin",
    "ETC": "ethereum-classic",
    "XLM": "stellar",
    "ALGO": "algorand",
    "VET": "vechain",
    "FIL": "filecoin",
    "HBAR": "hedera-hashgraph",
    # Add more as needed
}

STABLECOINS = {"USDT", "USDC", "BUSD", "DAI", "TUSD", "FDUSD"}
```

---

# ❯ Quantity Walk Formula

## Token Quantities

```
Opening + Spot_PnL + Fees + Funding + Trans_In - Trans_Out + Deposits - Withdrawals = Expected
Expected vs Actual = Variance (should be ~0)
```

## USD Values

Same structure, but all quantities multiplied by relevant prices:
- Opening: qty × Start-of-Month Price
- Activity: qty × Event Price (or approximated)
- Closing: qty × End-of-Month Price

## Mark-to-Market (MTM)

Captures price change on opening balance:
```
MTM = Opening Qty × (End Price - Start Price)
```

## Final Reconciliation

```
USD Variance - MTM = Net (should be ~0)
```

---

# ❯ Verification Checklist

After each module runs, verify:

## Module 0A (Price Table)
- [ ] All tokens from activity have prices
- [ ] Start and end of month dates covered
- [ ] Stablecoins = $1.00
- [ ] Spot-check 3-5 prices against CoinGecko website

## Module 0B (Extraction)
- [ ] Row counts reasonable
- [ ] Date ranges within month only
- [ ] All accounts present
- [ ] No missing columns

## Module 1-6 (Data Loaders)
- [ ] Output totals match source file totals
- [ ] Account names mapped correctly
- [ ] Dates parsed correctly
- [ ] Amounts have correct signs (+/-)

## Module 7 (Lot Tracking)
- [ ] FIFO order correct (oldest lots consumed first)
- [ ] Lot state balances match statement closing balances
- [ ] Realized P&L calculations correct

## Module 8 (Excel Output)
- [ ] All tabs present
- [ ] Formulas reference correct cells
- [ ] Token variance < threshold
- [ ] USD variance - MTM ≈ 0

---

# ❯ Next Steps

1. **Build Module 0A (Price Table)** - Standalone, no dependencies
2. **Verify** - Check against CoinGecko, validate caching
3. **Build Module 0B (Extraction)** - Depends on nothing
4. **Verify** - Check against source files
5. **Continue module by module...**

---

**Last Updated:** 2026-01-22
**Author:** XBTO AI Assistant
