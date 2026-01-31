# ⬥ Binance Quantity Walk (Modular) — Technical Spec + Operator Runbook (Audit-Grade)

**File-Type**: Documentation  
**Department**: FO (FinOps)  
**Topic**: Binance P&L Reconciliation (Quantity Walk)  
**Description**: Complete technical specification and step-by-step runbook for reproducing the monthly Binance Quantity Walk Excel workbooks (2025+) with full audit traceability from raw exports → standardized raw tabs → reconciliation checks.

# ⬥ Executive summary (what this is, and what it is not)

## What this report is

### A monthly, audit-grade balance reconciliation (“quantity walk”)

For each **Account × Wallet × Asset**, the report verifies the identity:

\[
\text{Opening Balance} + \text{All Activity} = \text{Closing Balance}
\]

### Two parallel views

**Quantity view (native units):**
- Asset quantities (e.g., BTC, ETH, USDT) by wallet and account.

**USD view (valuation):**
- The same walk, valued in USD using explicit price tables:
  - **Daily close prices** (Binance Vision 1d klines close) in `Pricing_Data`
  - Optional **intraday event-time prices** (Binance-provided) in `Pricing_Data_BN`

### Output artifacts (per month)

In the month folder (e.g., `PNL 2025\08. August\`), the pipeline produces:
- `balances.csv` (standardized balances by account/wallet/asset)
- `activities.csv` (standardized activity by account/wallet/asset)
- `quantity_walk.csv` (reconcile output: opening + activity − closing, with classification)
- `Binance_Quantity_Walk_YYYYMM_vN.xlsx` (formulaic workbook)

## What this report is not

### Not a FIFO cost-basis realized P&L engine

This pipeline is **balance-based** and focuses on auditability of:
- balances
- cashflows
- transfer classification
- fee sign conventions
- pricing traceability

Any cost-basis realized P&L reconstruction (FIFO) is **out of scope** for this report unless explicitly added as a separate module/tab set.

# ⬥ Folder orientation (where everything lives)

## Workspace (code)

Repository root (local workspace):
- `C:\Users\DanPeterson\xbto-ai-workspace\`

Canonical code location:
- `FinOps P&L\Binance\modular\`

Primary modules used by the pipeline:
- `FinOps P&L\Binance\modular\modules\run_quantity_walk_pipeline.py` (orchestrator)
- `FinOps P&L\Binance\modular\modules\run_qw.ps1` (PowerShell bulletproof wrapper)
- `FinOps P&L\Binance\modular\modules\load_statements.py` (balances)
- `FinOps P&L\Binance\modular\modules\load_activities_v2.py` (activities)
- `FinOps P&L\Binance\modular\modules\build_price_table_binance.py` (daily prices via Binance Vision)
- `FinOps P&L\Binance\modular\modules\build_quantity_walk_v8.py` (Excel builder)
- `FinOps P&L\Binance\modular\modules\reconcile_quantity_walk.py` (reconcile)

## Google Drive (inputs + outputs)

Monthly folders:
- `G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\` … `12. December\`

Monthly required structure (per month folder):
- `Raw Files\` (raw exports for that month)
- `prices.csv` (daily close price table for that month, includes prior-month EOD for start price)
- Output files created by the pipeline (listed above)

# ⬥ The canonical “one command” to reproduce a month

## Windows PowerShell (recommended, bulletproof)

This avoids the PowerShell parsing pitfalls with spaces and `&` in paths.

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
powershell -ExecutionPolicy Bypass -File 'FinOps P&L\Binance\modular\modules\run_qw.ps1' -Month '2025-08' -OutVersion 28
```

## Python entrypoint (fallback)

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
python 'FinOps P&L\Binance\modular\modules\run_quantity_walk_pipeline.py' --month 2025-08 --out-version 28
```

## Critical guardrail

The only supported Excel builder is `build_quantity_walk_v8.py`.

Do **not** run legacy builders (`build_quantity_walk_v3.py` or earlier).

# ⬥ Report scope: what is included vs excluded

## Balances (included)

Balances are loaded from monthly statement exports (by wallet):
- **Spot**: `statement_spot.csv`
- **USDⓈ-M Futures (UM Futures)**:
  - `statement_um_asset.csv` (margin balance by asset)
  - `statement_um_position.csv` (unrealized P&L by symbol, used to derive wallet balance for USDT)
- **Cross Margin**: `statement_cross_margin.csv`

### USDⓈ-M Futures USDT wallet balance rule (critical)

Binance’s P&L definition uses **Wallet Balance**, not Margin Balance.

For USDⓈ-M Futures **USDT** rows, the pipeline derives:

\[
\text{Wallet Balance}=\text{Margin Balance}-\sum(\text{Unrealized PnL})
\]

This is implemented in:
- `load_statements.py` (to populate `balances.csv`)
- and mirrored formulaically in the workbook for transparency where relevant.

## Activities (included)

Activity sources (monthly raw exports):
- **Spot trades**: `activity_trades_spot.csv`
  - Deduplication applied (deterministic key-based) to avoid double counting.
- **UM Futures trades**: `activity_trades_um.csv`
  - Used primarily for fee/commission flows (the futures trading P&L mechanics are not reconstructed here).
- **Cross Margin trades**: `activity_trades_cross_margin.csv`
- **Transfers**: `activity_transfers.csv`
  - Includes special handling for “internal within parent/subaccount” moves (see below).
- **Deposits**: `activity_deposits_crypto.csv`
- **Withdrawals**: `activity_withdrawals_crypto.csv`
  - Withdrawal fees are treated as part of outflow (see fee/sign rules).
- **Funding fees**: `activity_funding_fees.csv`

### Transaction Records backfill (included, but scoped)

Additional activity source:
- `activity_transaction_records_YYYY-MM.csv` (“Assets History → Export Transaction Records”)

This is used to backfill **futures/cross-margin wallet transfers** that can be missing from standard transfer exports.

Scope in `activities.csv`:
- Only **transfer-like** operations.
- Only for wallets:
  - `USD-M Futures`
  - `Cross Margin`
- Spot-side transfers are intentionally excluded (Spot is covered by `activity_transfers.csv`).

Scope in the workbook `Raw_Transaction_Records`:
- A larger but still bounded subset: “PDF-flow” operations:
  - Deposit
  - Withdraw
  - Transfer (and “Asset - Transfer”)
  - Distribution
  - Airdrop Assets

Rationale:
- Transaction Records exports can be multi-million rows.
- Excel has a strict row cap.
- The workbook only needs the subset that affects Binance PDF net inflows and transfer backfills.

## Activities (excluded)

This pipeline does not attempt to reconstruct:
- Full realized trading P&L from futures position lifecycle (entry/exit prices, realized P&L per trade).
- FIFO cost basis realized P&L for Spot.
- Intraday “spot last” price matching for every event unless Binance provides event-time pricing (see pricing sections).

# ⬥ Sign conventions (critical to auditability)

## General rule

Across the standardized tables and the Excel formulas, **outflows are negative** and **inflows are positive** wherever possible, so that totals can be computed as simple sums.

## Fees (Spot and futures)

Fees are treated as **negative outflows**:
- Spot trade fees (and UM commission) are stored as negative in the Excel builder so that “Total Activity” is a straight sum.

## Withdrawals include withdrawal fee

In the workbook, the “Withdrawals” amount is:
- **Withdraw Amount + Transaction Fee**
- Displayed as negative outflow.

This matches the economic effect and aligns with Binance’s net inflow definition where withdrawal fees reduce net outflow.

# ⬥ Special transfer logic: -60 / -61 (internal sub-account moves)

Some transfer types (e.g., `Tran Type = -60/-61`) can represent movements between a parent UID and a sub-account UID.

If the system only sees one side in a given export, naïvely counting it creates a false net transfer.

The pipeline includes a guardrail:
- When a transfer is between a **parent UID that exists in balances** and an **orphan sub-account UID** (not in balances), treat as an internal move and exclude it from net transfers.

Implementation:
- `load_activities_v2.py` excludes these rows when aggregating transfers.
- `build_quantity_walk_v8.py` marks such rows with `__IGNORED_ORPHAN_SUBACCOUNT__` when standardizing raw transfers for transparency and to prevent one-sided counting.

# ⬥ Pricing methodology (daily vs intraday)

## Daily prices: `Pricing_Data` (required)

Source:
- Binance Vision historical klines
- 1d interval
- close price

Usage:
- Start-of-month valuation uses **prior day EOD** price (for start price only):
  - For month start date \(YYYY-MM-01\), the “Start_Price” is looked up using \(YYYY-MM-01 - 1\) day.
- End-of-month valuation uses the month-end date price.

Generated by:
- `build_price_table_binance.py`

File:
- `prices.csv` in the month folder.

Stablecoins:
- USDT, USDC, BUSD, FDUSD are treated as 1.00 by convention.

## Intraday prices: `Pricing_Data_BN` (optional, but supported)

Purpose:
- Apply Binance-provided event-time prices when available (more accurate than daily close).

Where it is used:
- In the workbook’s `Raw_Transaction_Records`, the `Price_USD` formula:
  - Uses `Pricing_Data_BN` if an **exact match** exists for (Asset, Rate_Time).
  - Otherwise falls back to daily `Pricing_Data`.

Critical requirement:
- `Pricing_Data_BN[rate_time]` must be a **real Excel datetime**, not a string.
- `Raw_Transaction_Records[Rate_Time]` is also an Excel datetime.
- This ensures `SUMIFS` matches correctly.

Audit columns:
- `Raw_Transaction_Records[Rate_Time_Str]` provides the human-readable string format `yyyy-mm-dd hh:mm:ss`.
- `Raw_Transaction_Records[Price_Source]` indicates whether the row used:
  - `STABLECOIN`
  - `Pricing_Data_BN`
  - `Pricing_Data`

Placeholder behavior:
- The workbook **always** includes a `Pricing_Data_BN` tab even if no intraday pricing was provided for the month (empty placeholder schema).

# ⬥ Excel workbook specification (tabs and intent)

## Output name and versioning

Workbook naming:
- `Binance_Quantity_Walk_YYYYMM_vN.xlsx`

Versioning rules:
- `vN` is user-controlled via `--out-version` / `-OutVersion`.
- Versions are published side-by-side (no overwrite unless you choose same version).

## Tab order (designed for audit navigation)

Expected tab ordering:
- `00_V8-to-V9_Updates` (change log / high-level notes)
- `Pricing_Data_BN` (intraday table or placeholder)
- `Condensed` (summary)
- `Full_Detail` (detail by account × asset × wallet)
- `PDF_PnL_Bridge` (Binance PDF tie scaffolding / imported values)
- `Raw_*` tabs (standardized raw exports, with standardization notes)
- `Pricing_Data` (daily prices)
- `Raw_Adjustments` (reclasses and residual tie items)

## Raw tab standardization notes (mandatory)

Each raw tab includes “Standardization notes” describing:
- Source file name(s)
- Column mapping / renames
- Filters applied (e.g., Transaction Records “PDF-flow”)
- Dedupe rules (Spot trades)
- Sign normalization
- Known limitations and why they exist (Excel row limits, missing exports, etc.)

# ⬥ Reconciliation logic (what “balanced” means)

## Core reconcile check

`reconcile_quantity_walk.py` loads:
- `balances.csv`
- `activities.csv`

It computes expected closing:
- `opening + total_activity`

Variance:
- `expected_closing - actual_closing`

Classification:
- Balanced (variance is 0 within tolerance)
- Mid-month starts (coverage gaps)
- Zero balances
- Variances requiring investigation

## Residual tie mechanism (last resort, but deterministic)

If, after loading all sources, some account/asset/wallet combos still do not tie:
- `load_activities_v2.py` applies **derived residuals** so the balance equation holds.

Principles:
- Always leaves an audit trail (explicit residual bucket).
- Used only when Binance exports do not provide a complete, reconstructable event ledger.
- Intended to keep reconciliation deterministic and reviewable.

# ⬥ Operator runbook: what to do each month (repeatable checklist)

## For a new month \(YYYY-MM\)

### 1) Confirm the month folder exists (or create it)

Example:
- `G:\...\Binance\PNL 2025\08. August\`

Month folder must contain:
- `Raw Files\` (monthly raw exports)
- `prices.csv` (daily prices)

### 2) Ensure raw exports are present in `Raw Files\`

Minimum required files:
- Statements:
  - `statement_spot.csv`
  - `statement_um_asset.csv`
  - `statement_um_position.csv`
  - `statement_cross_margin.csv`
- Activity:
  - `activity_trades_spot.csv`
  - `activity_trades_um.csv`
  - `activity_trades_cross_margin.csv`
  - `activity_transfers.csv`
  - `activity_deposits_crypto.csv`
  - `activity_withdrawals_crypto.csv`
  - `activity_funding_fees.csv`
- Transaction Records (recommended):
  - `activity_transaction_records_YYYY-MM.csv`

### 3) Build or refresh `prices.csv` (daily prices)

If missing or you want to regenerate:

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
python 'FinOps P&L\Binance\modular\modules\build_price_table_binance.py' --month 2025-08
```

### 4) (Optional) Add Binance intraday prices for the month

If Binance provides a pricing CSV:
- Place it where `load_pricing_data_bn()` expects (per the modular config / month folder conventions).
- Re-run the pipeline; the workbook will populate `Pricing_Data_BN` and `Price_Source` will show which rows used it.

### 5) Run the pipeline (recommended wrapper)

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
powershell -ExecutionPolicy Bypass -File 'FinOps P&L\Binance\modular\modules\run_qw.ps1' -Month '2025-08' -OutVersion 28
```

### 6) Verify outputs and key sanity checks

Required checks:
- `quantity_walk.csv` shows **0 variances** (or only known/approved categories like mid-month start, if applicable).
- Workbook opens cleanly in Excel.
- `Raw_Transaction_Records` row count is plausible for that month after filtering to PDF-flow.
- `Pricing_Data_BN` exists (even if empty).
- `Raw_Transaction_Records[Rate_Time]` displays as `yyyy-mm-dd hh:mm:ss` and matches `Pricing_Data_BN[rate_time]` formatting if present.
- On summary tabs, check formula “check cells” (near zero) if present.

## Troubleshooting quick reference

### Excel row limit error (\(>1,048,576\))

Mitigations already implemented:
- Spot trades aggregate for Excel if needed.
- Transaction Records are filtered to PDF-flow before writing.
- Activity loader reads Transaction Records in chunks.

If it still happens:
- Verify the filter logic for the offending raw tab.
- Confirm you are not writing “full history” files into a monthly raw tab.

### Net inflows looks wildly wrong

Check:
- Transaction Records pricing match is functioning:
  - `Price_Source` column
  - Rate_Time formatting
  - `Pricing_Data_BN` dedupe keys
- Withdrawal fee inclusion is correct.
- Transfers -60/-61 are not one-sided counted.

### USD-M Futures balances don’t align

Check:
- `statement_um_position.csv` exists for the month.
- Unrealized P&L is being subtracted to derive Wallet Balance for USDT.

# ⬥ Canonical implementation details (by module)

## `run_quantity_walk_pipeline.py` (orchestrator)

Order of operations:
1) Ensure Transaction Records month slice exists (optional auto-slice from master ZIP).
2) Build `balances.csv`
3) Build `activities.csv`
4) Load raw data frames and prices; write workbook
5) Reconcile

Key flags:
- `--month YYYY-MM`
- `--out-version N`
- `--force-tx-slice`
- `--rebuild-tx-slices-year YYYY`
- `--skip-reconcile`

## `load_statements.py` (balances.csv)

Responsibilities:
- Parse monthly statement exports.
- Apply USD-M wallet balance derivation for USDT.
- Output standardized balances table.

## `load_activities_v2.py` (activities.csv)

Responsibilities:
- Parse monthly activity exports.
- Deduplicate Spot trades.
- Integrate Transaction Records transfer backfill for USD-M Futures / Cross Margin.
- Apply internal move exclusion for -60/-61 (parent↔orphan sub-account).
- Apply deterministic residuals when necessary.

## `build_quantity_walk_v8.py` (Excel builder)

Responsibilities:
- Write a formulaic workbook with:
  - raw standardized tabs + notes
  - summary tabs (`Condensed`, `Full_Detail`)
  - pricing tabs (`Pricing_Data`, `Pricing_Data_BN`)
  - PDF tie scaffolding (`PDF_PnL_Bridge`)
  - adjustments (`Raw_Adjustments`)
- Enforce Excel scalability:
  - aggregate `Raw_Trades_Spot` if too large
  - filter Transaction Records to PDF-flow before writing
  - chunk-read Transaction Records to keep memory bounded
- Enforce timestamp typing:
  - `Pricing_Data_BN[rate_time]` written as Excel datetime
  - `Raw_Transaction_Records[Rate_Time]` is Excel datetime with consistent display format

## `build_price_table_binance.py` (prices.csv)

Responsibilities:
- Fetch daily close prices from Binance Vision klines.
- Ensure coverage includes the **prior-month EOD** day needed for Start Price.
- Cache results for speed and reproducibility.

# ⬥ Change control and versioning policy

## Report versioning

- Versions are immutable deliverables.
- If logic changes, publish a **new** `vN` rather than overwriting.

## Code changes

- Any change that affects numeric outputs must be documented.
- Keep “what changed and why” in:
  - `00_V8-to-V9_Updates` (in-workbook)
  - and in repo documentation changelog (this doc + modular README).

# ⬥ 2025 status (as of this document)

The pipeline has been executed for 2025 months through December using `v28`:
- `202503 v28`, `202504 v28`, `202505 v28`, `202506 v28`, `202507 v28`, `202508 v28`, `202509 v28`, `202510 v28`, `202511 v28`, `202512 v28`

(Earlier months may also exist depending on availability of raw exports and pricing coverage.)

# ⬥ Data contracts (schemas) — what each file must look like

## `balances.csv` (pipeline output, consumed by workbook + reconcile)

### Purpose

Canonical standardized balances table for one month.

### Grain

One row per:
- `Account_Name` × `Wallet_Type` × `Asset` × `Balance_Date`

### Required columns (minimum)

- **`Account_ID`**: Binance UID (string)
- **`Account_Name`**: friendly name from config mapping
- **`Wallet_Type`**: one of: `Spot`, `UM Futures`, `Cross Margin` (plus any statement-specific types)
- **`Asset`**: symbol (uppercase)
- **`Balance_Date`**: date (YYYY-MM-DD)
- **`Balance`**: numeric quantity

### Special rule (USDⓈ-M Futures USDT)

If `Wallet_Type = UM Futures` and `Asset = USDT`, the balance represents **Wallet Balance** (Margin Balance minus Unrealized PnL), not raw margin balance.

## `activities.csv` (pipeline output, consumed by workbook + reconcile)

### Purpose

Canonical standardized activity table for one month.

### Grain

One row per:
- `Account_Name` × `Wallet_Type` × `Asset`

### Column families

Trades:
- `Trades_In`
- `Trades_Out`
- `Trades_Fees`
- `Trades_Net`

Transfers:
- `Transfers_In`
- `Transfers_Out`
- `Transfers_Net`

Deposits / Withdrawals:
- `Deposits`
- `Withdrawals`
- `Withdrawal_Fees` (if present)

Funding:
- `Funding_In`
- `Funding_Out`
- `Funding_Net`

Totals:
- `Total_Activity`

### Sign conventions

- All outflows should be negative (or recorded as a positive column that is subtracted consistently).
- Fees are treated as outflows (negative economic impact).
- Withdrawals include withdrawal fee.

## `quantity_walk.csv` (reconcile output)

### Purpose

Machine-checkable reconciliation output used to validate that the month ties.

### Minimum required fields

- Key identifiers: `Account_Name`, `Wallet_Type`, `Asset`
- Opening balance, closing balance, total activity
- Variance and classification flags (balanced / mid-month / etc.)

# ⬥ Binance raw exports — operator UI checklist (what to pull each month)

## Source: Binance UI exports (monthly)

### Statement exports (balances)

You must export (monthly coverage):
- **Spot** account statement
- **USDⓈ-M Futures** account statement (asset)
- **USDⓈ-M Futures** position statement (for Unrealized PnL; required for wallet balance derivation)
- **Cross Margin** account statement

### Activity exports

You must export:
- Spot trading report
- USDⓈ-M Futures trading report
- Cross Margin trading report (if applicable)
- Transfers report (account-to-account transfers)
- Deposits export
- Withdrawals export
- Funding fee export

### Transaction Records export (strongly recommended)

Export:
- Assets History → **Transaction Records** (All accounts and sub-accounts selected)

Notes:
- Binance may deliver this as a ZIP containing multiple CSV parts.
- The pipeline can slice a month-stamped file automatically if the master ZIP is placed at:
  - `PNL 2025\Raw Files\*.zip`

## File placement rules (monthly folders)

For month `YYYY-MM`:
- Place the month’s CSV exports into:
  - `PNL 2025\[MM]. [Month]\Raw Files\`
- Ensure the file names match the pipeline’s expected names (see month folder examples).

# ⬥ Standardization rules (how raw files become standardized raw tabs)

## Core principle

Raw tabs are “standardized raw”.

They preserve the raw records but may include:
- renamed columns
- added helper columns
- sign normalization
- filters for Excel scalability
- deterministic deduplication (Spot trades only)

Each raw tab includes a “Standardization notes” block explaining exactly what was done.

## Transaction Records standardization (key audit point)

### Why it is not fully raw

Transaction Records can exceed Excel row limits.

Therefore, the workbook includes only “PDF-flow” operations:
- Deposit
- Withdraw
- Transfer / Asset - Transfer
- Distribution
- Airdrop Assets

### Added helper columns (formulaic in Excel)

The builder adds:
- `Date_Str`
- `Rate_Time` (Excel datetime)
- `Rate_Time_Str` (formatted string)
- `Price_USD`
- `Price_Source`
- `Change_USD`
- `Is_PDF_Flow`

These columns are designed to:
- keep the workbook auditable (formulas, not hard-coded USD)
- enable direct comparison to Binance PDF methodology
- show which pricing source was used per row

# ⬥ Environment + dependencies (reproducibility requirements)

## Runtime requirements

### Python

Python 3.x is required (tested in Windows environment).

### Packages

The modular pipeline uses:
- `pandas`
- `openpyxl`
- `numpy` (indirectly via pandas)
- standard library modules (`pathlib`, `datetime`, `zipfile`, `json`, `shutil`, etc.)

## Configuration

Primary config file:
- `FinOps P&L/Binance/modular/config/config.json`

Contains:
- `account_mapping` (UID → Account_Name)
- `stablecoins`
- path roots to the Google Drive folder(s)

Secrets:
- Any API keys or sensitive config must be stored in ignored files (never committed).


