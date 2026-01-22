# Binance P&L Reconciliation Project

## Overview

This project processes monthly Binance P&L reports and generates audit-ready analysis files with **Economic P&L (Transfer-Date Valuation)** adjustments for pass-through accounts.

**Key Insight:** Binance's PDF P&L uses cost-basis accounting for transferred tokens, which can show large "losses" for pass-through accounts even when actual economic performance is positive. We correct this by recalculating P&L using market prices at transfer time.

---

## Folder Structure

```
FinOps P&L/Binance/
├── README.md                          # This file
├── config/
│   ├── account_mappings.json          # Account UIDs, names, and groupings
│   └── api_config.json                # CoinGecko API configuration
├── data/
│   └── raw/
│       ├── pnl_pdfs/                  # Monthly P&L PDFs (if stored locally)
│       ├── trading_reports/           # Raw trading CSVs from Binance
│       ├── account_statements/        # Account statement CSVs
│       ├── transfer_reports/          # Transfer report CSVs
│       ├── funding_fee_reports/       # Funding fee CSVs
│       └── transaction_records/       # Distribution, interest records
├── scripts/
│   ├── method_c_full_analysis_v2.py   # Main analysis script (generates monthly reports)
│   ├── create_spot_check_report.py    # Spot check script (June 2025 only)
│   └── [other helper scripts]
├── outputs/
│   ├── monthly/                       # Generated monthly Excel outputs
│   └── annual/                        # Annual summary files
└── documentation/
    ├── AGENT_PROMPT.md                # Processing instructions
    └── [other docs]
```

### Google Drive Structure (Final Output Location)

```
G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\
├── 01. January/
│   ├── 1. Jan.pdf                     # Original PDF from Binance
│   ├── 1. Binance_PNL_Jan2025.xlsx    # Transcribed PDF data
│   └── 1. Binance_PNL_Jan2025_Analysis.xlsx  # Analysis with Economic P&L
├── 02. February/
│   ├── 2. Feb.pdf
│   ├── 2. Binance_PNL_Feb2025.xlsx
│   └── 2. Binance_PNL_Feb2025_Analysis.xlsx
├── ... (repeat for all 12 months)
├── Raw Files/
│   ├── Trading Reports/
│   ├── Account Statements/
│   ├── Transfer Reports/
│   ├── Funding Fee Reports/
│   └── Deposit Reports/
└── 13. Binance_PNL_Annual_Summary_2025.xlsx  # Annual summary
```

---

## Account Classification

### Pass-Through Accounts (Require Economic P&L Adjustment)

These accounts receive tokens from external sources and sell them. Binance's cost-basis P&L is misleading because the "cost" is the original acquisition price, not the value at transfer time.

| Account | UID | Description |
|---------|-----|-------------|
| **OTC MARKETS 2 XBTOI** | 827604731 | Receives tokens from partners, sells on exchange |
| **Link Rewards** (Oracles) | 912184377 | Receives LINK rewards, sells on exchange |

### Trading Accounts (PDF P&L is Accurate)

These accounts trade directly on Binance. The PDF P&L accurately reflects their performance.

| Account | UID | Description |
|---------|-----|-------------|
| Main | 35343395 | Master account (receives rebates/rewards) |
| Strategy 1 | 1017364010 | Futures trading |
| HFT hedge Account | 907085415 | High-frequency futures trading |
| DMM | 840541820 | Designated market maker |
| Rust 2-7 | Various | Algorithmic trading bots |
| Galevan | 942106042 | Trading account |
| Fund Strategies Test Account | 969344527 | Test account |
| Dev Test | 1089182305 | Development testing |

### Account Groupings (for Performance Analysis)

| Group | Accounts |
|-------|----------|
| **EMM** | DMM, HFT hedge Account |
| **OTC** | OTC MARKETS 2 XBTOI |
| **DMM** | DMM |
| **Oracles** | Link Rewards |
| **AM** | Strategy 1, Rust 2-7 |
| **DEV** | Dev Test, Fund Strategies Test Account |

---

## Monthly Analysis File Structure

Each month's `[N]. Binance_PNL_[Mon]2025_Analysis.xlsx` contains:

### Tab 1: Report Info
- Report metadata (month, generation date, source PDF)
- Data sources used
- Methodology version

### Tab 2: Summary
- All accounts with P&L breakdown
- Shows both **Binance PDF P&L** and **Adjusted P&L** for pass-through accounts
- Columns:
  - Account Name
  - UID
  - Binance PDF P&L (USDT)
  - Economic P&L Adjustment
  - Adjusted P&L (USDT)
  - Account Type (Trading/Pass-Through)
  - Notes

### Tab 3: Pivot Tables
- **P&L by Account** - Summary by account
- **P&L by Product** - Summary by trading product (Spot, Futures, etc.)

### Tab 4: OTC Detail
- **Economic P&L (Transfer-Date Valuation)** breakdown for OTC account
- Shows:
  - Transfers IN (tokens received)
  - Market price at transfer date
  - Transfer value at market price
  - Sales proceeds
  - Economic P&L = Sales - Transfer Value
  - Comparison to Binance PDF P&L

### Tab 5: Oracles Detail
- Same structure as OTC Detail for Link Rewards account

### Tab 6: Full Detail
- Complete account-by-account detail from PDF
- Link to original PDF at bottom

### Tab 7: Pricing
- Historical prices used for Economic P&L calculations
- Source: CoinGecko API
- Explanation of why prices are for different dates (transfer dates, not sale dates)

### Tab 8: Methodology
- Complete explanation of Economic P&L (Transfer-Date Valuation) method
- Why Binance's cost-basis accounting is misleading for pass-throughs
- Formula: `Economic P&L = Sale Proceeds - (Quantity × Market Price at Transfer Date)`

### Tab 9: Validation Summary
- P&L validation for all accounts
- Shows if account was validated via raw data reconstruction
- Status: VALIDATED / ADJUSTED / RECONCILED

### Tab 10: Trading Activity
- Trading activity breakdown by account
- Shows which accounts have Spot, Futures, Margin activity

### Tab 11: Validation Methodology
- Explains the validation approach
- Data sources used for validation

---

## Processing Workflow

### Step 1: Verify Source Data

Before generating analysis, verify the PDF transcription file exists and is accurate:

```python
# Check PDF transcription file exists
pdf_file = f'G:\...\{month_num}. {month_name}\{month_num}. Binance_PNL_{month_abbr}2025.xlsx'

# Verify account names and UIDs match expected values
# Compare Total P&L row to PDF to catch transcription errors
```

### Step 2: Load Raw Data

```python
# Transfer Report - for Economic P&L calculations
transfer_path = r'G:\...\Raw Files\Transfer Reports\Transfer_Report_All_20200101-20260120\*.csv'

# Spot Trading Report - for sale transactions
spot_path = r'G:\...\Raw Files\Trading Reports\Trading_Report_Spot_20200101-20260120\*.csv'

# Filter data for the target month
```

### Step 3: Calculate Economic P&L for Pass-Through Accounts

For each pass-through account (OTC, Link Rewards):

```python
# 1. Get transfers INTO the account during the month
transfers_in = transfer_df[
    (transfer_df['To UID'] == account_uid) &
    (transfer_df['Tran Time'] >= month_start) &
    (transfer_df['Tran Time'] <= month_end)
]

# 2. Get historical prices at transfer dates (CoinGecko API)
for transfer in transfers_in:
    price = get_coingecko_price(token, transfer_date)
    transfer_value = quantity * price

# 3. Get sales during the month
sales = spot_df[
    (spot_df['User ID'] == account_uid) &
    (spot_df['Side'] == 'SELL') &
    (spot_df['Insert Time'] >= month_start) &
    (spot_df['Insert Time'] <= month_end)
]
sale_proceeds = sum(sales['Amount'])  # In quote currency (USDT)

# 4. Calculate Economic P&L
economic_pnl = sale_proceeds - total_transfer_value
adjustment = economic_pnl - binance_pdf_pnl
```

### Step 4: Generate Analysis Excel File

```python
# Create workbook with all required tabs
# Apply Economic P&L adjustments to pass-through accounts
# Keep Binance PDF P&L for all trading accounts (no adjustment)
# Save to: [month_folder]/[N]. Binance_PNL_[Mon]2025_Analysis.xlsx
```

---

## File Naming Conventions

### Monthly Files

| File Type | Format | Example |
|-----------|--------|---------|
| Original PDF | `[N]. [Mon].pdf` | `6. Jun.pdf` |
| PDF Transcription | `[N]. Binance_PNL_[Mon]2025.xlsx` | `6. Binance_PNL_Jun2025.xlsx` |
| Analysis File | `[N]. Binance_PNL_[Mon]2025_Analysis.xlsx` | `6. Binance_PNL_Jun2025_Analysis.xlsx` |
| Spot Check (if done) | `Binance_Spot_Check_*_[Mon]2025.xlsx` | `Binance_Spot_Check_HFT_Strategy1_Main_June2025.xlsx` |

### Annual Files

| File Type | Format |
|-----------|--------|
| Annual Summary | `13. Binance_PNL_Annual_Summary_2025.xlsx` |

---

## Data Sources

### Raw Data Files (in Google Drive `Raw Files/` folder)

| Report Type | File Pattern | Contents |
|-------------|--------------|----------|
| Transfer Report | `Transfer_Report_All_*.csv` | All internal/external transfers |
| Spot Trading | `Trading_Report_Spot_*.csv` | Spot trading activity |
| UM Futures Trading | `Trading_Report_UM_Futures_*.csv` | USD-M Futures trades |
| COIN-M Futures | `Trading_Report_COIN-M_Futures_*.csv` | Coin-M Futures trades |
| Cross Margin | `Trading_Report_Cross_Margin_*.csv` | Cross Margin trades |
| Funding Fees | `Funding_Fee_All_*.csv` | Perpetual futures funding |
| Account Statements | `statement_*.csv` | Daily balance snapshots |
| Distribution Records | `distribution/*.csv` | Airdrops, rewards |

### API

| API | Purpose | Config |
|-----|---------|--------|
| CoinGecko Pro | Historical token prices | `config/api_config.json` |

---

## Key Findings from Spot Check (June 2025)

### 1. Binance PDF P&L for USD-M Futures Does NOT Include Unrealized P&L

For accounts like HFT hedge Account:
- PDF P&L = Funding Payments + Fee Rebates
- Unrealized P&L is excluded from the monthly PDF

### 2. Trading Account P&L is Accurate

For accounts with actual trading activity:
- PDF P&L accurately reflects realized P&L + funding + fees
- No adjustment needed

### 3. Pass-Through Accounts Require Economic P&L

For OTC and Link Rewards:
- Binance's cost-basis accounting shows misleading losses
- Economic P&L using transfer-date valuation shows true performance

### Reconciliation Results (June 2025)

| Account | PDF P&L | Calculated P&L | Difference | Status |
|---------|---------|----------------|------------|--------|
| HFT hedge Account | -$824.36 | -$824.36 | $0.00 | ✅ RECONCILED |
| Strategy 1 | -$5,860.63 | -$5,827.87 | -$32.76 | ✅ RECONCILED |
| Main | +$7,821.96 | +$7,821.96 | $0.00 | ✅ RECONCILED* |

*Main reconciled with attribution (verified distributions + exchange rebates)

---

## Monthly Processing Checklist

For each month that needs processing:

- [ ] **Verify source PDF exists** in month folder
- [ ] **Verify PDF transcription** (`[N]. Binance_PNL_[Mon]2025.xlsx`) exists and is accurate
- [ ] **Check Total P&L** matches PDF (catch any transcription errors)
- [ ] **Run analysis script** to generate `[N]. Binance_PNL_[Mon]2025_Analysis.xlsx`
- [ ] **Verify Economic P&L** calculations for OTC and Link Rewards
- [ ] **Verify pricing data** is available for all transfer dates
- [ ] **Save analysis file** to Google Drive month folder
- [ ] **Update annual summary** after all months are complete

---

## Current Status (as of January 2026)

| Month | PDF | Transcription | Analysis | Status |
|-------|-----|---------------|----------|--------|
| January | ✅ | ✅ | ✅ | **COMPLETE** |
| February | ✅ | ✅ | ✅ | **COMPLETE** |
| March | ✅ | ✅ | ✅ | **COMPLETE** |
| April | ✅ | ✅ | ✅ | **COMPLETE** |
| May | ✅ | ✅ | ✅ | **COMPLETE** |
| June | ✅ | ✅ | ✅ | **COMPLETE** (+ Spot Check) |
| July | ✅ | ✅ | ✅ | **COMPLETE** |
| August | ✅ | ✅ | ✅ | **COMPLETE** |
| September | ✅ | ✅ | ✅ | **COMPLETE** |
| October | ✅ | ✅ | ✅ | **COMPLETE** |
| November | ✅ | ✅ | ✅ | **COMPLETE** |
| December | ✅ | ✅ | ✅ | **COMPLETE** |
| Annual Summary | - | - | ✅ | **COMPLETE** |
| Spot Check (June) | - | - | ✅ | **COMPLETE** |

### ✅ Data Sources (Complete)

**Spot Trading Report:**
- File: `Trading_Report_Spot_Combined_20230313-20260113.csv`
- Date range: March 2023 - January 2026 (full coverage)
- Total records: 3.77 million trades
- Accounts: All accounts included

**Transfer Report:**
- Date range: 2020-2026 (full coverage)
- All accounts included

---

## Script Reference

### Main Analysis Script

**File:** `scripts/method_c_full_analysis_v2.py`

**Purpose:** Generate monthly analysis file with Economic P&L adjustments

**Usage:**
```python
# Modify MONTH and YEAR variables at top of script
MONTH = 'June'
MONTH_NUM = 6
YEAR = 2025

# Run script
python method_c_full_analysis_v2.py
```

**Output:** `[N]. Binance_PNL_[Mon]2025_Analysis.xlsx` in month folder

### Spot Check Script

**File:** `scripts/create_spot_check_report.py`

**Purpose:** Generate detailed P&L reconciliation for audit verification

**Usage:** Only needed for June 2025 (already complete)

---

## Assumptions

1. **Trading accounts are accurate per PDF** - We verified this via spot check and will not recalculate for other months
2. **Only OTC and Link Rewards need Economic P&L adjustment** - These are the only pass-through accounts
3. **CoinGecko prices are authoritative** - Used for transfer-date valuations
4. **Binance PDF excludes unrealized P&L** - Confirmed via spot check

---

## Troubleshooting

### Missing Pricing Data

If CoinGecko doesn't have historical price for a token:
1. Check token mapping in script (some tokens have different IDs)
2. Use alternative price source if available
3. Document any manual price entries in Pricing tab

### Large Variance in Pass-Through Account

If Economic P&L differs significantly from PDF P&L:
1. Verify all transfers are captured (check Transfer Report)
2. Verify all sales are captured (check Spot Trading Report)
3. Check for transfers from sub-accounts vs external sources
4. Review pricing data for accuracy

### Transcription Errors

If PDF transcription doesn't match PDF:
1. Re-check PDF manually
2. Update transcription file
3. Re-run analysis script

---

## Contact

For questions about this project, contact the FinOps team.

---

## Quick Reference

**For detailed instructions on running reports, see:** `documentation/README.md`

**Primary Scripts:**
| Script | Purpose | Command |
|--------|---------|---------|
| `generate_monthly_analysis.py` | Generate monthly analysis | `python generate_monthly_analysis.py --month [1-12]` |
| `rebuild_annual_summary.py` | Rebuild annual summary | `python rebuild_annual_summary.py` |
| `create_spot_check_report.py` | Generate spot check report | `python create_spot_check_report.py` |

**All scripts are in:** `FinOps P&L/Binance/scripts/`

---

**Last Updated:** January 22, 2026
**Version:** 2.0 - All 12 months complete, Annual Summary complete, Spot Check complete
