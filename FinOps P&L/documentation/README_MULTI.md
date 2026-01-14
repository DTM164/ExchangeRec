# Multi-Asset Reconciliation (Deribit)

Script for processing multiple Deribit transaction files (multiple assets/accounts) into a consolidated reconciliation workbook.

**Key Difference:** This script processes multiple files and combines them, while `reconcile_deribit.py` processes a single file.

---

## Filename Format

The script automatically extracts Account (UID) and Asset from filenames:

**Format:** `transaction_log-{UID}-{ASSET}-{dates}.csv`

**Example:** `transaction_log-306909-BTC-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv`
- **UID (Account):** 306909
- **Asset:** BTC
- **Exchange:** Deribit (inferred)

---

## Basic Usage

### Process Multiple Files

```bash
python scripts/reconcile_deribit_multi.py \
  --csv "data/raw/transaction_log-306909-BTC-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv" \
       "data/raw/transaction_log-306909-ETH-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv" \
  --tolerance 0.003 \
  --coingecko-id "BTC=bitcoin,ETH=ethereum" \
  --quote-currency usd \
  --output-xlsx "outputs/excel/deribit_multi_reconciliation.xlsx" \
  --output-csv "outputs/csv/deribit_multi_reconciliation.csv"
```

### With Opening Balances

```bash
python scripts/reconcile_deribit_multi.py \
  --csv "data/raw/transaction_log-306909-BTC-*.csv" \
       "data/raw/transaction_log-306909-ETH-*.csv" \
  --opening-balance "deribit:306909:BTC=0,deribit:306909:ETH=0" \
  --tolerance 0.003 \
  --coingecko-id "BTC=bitcoin,ETH=ethereum" \
  --output-xlsx "outputs/excel/deribit_multi_reconciliation.xlsx"
```

---

## Parameters

- `--csv` (required, multiple): Path(s) to Deribit transaction CSV file(s)
- `--tolerance` (default: 0.003): Pass threshold for reconciliation difference
- `--opening-balance` (optional): Opening balances as `Exchange:Account:Asset=balance` (comma-separated)
  - Example: `deribit:306909:BTC=0,deribit:306909:ETH=0`
- `--coingecko-id` (optional): Coingecko asset IDs as `Asset=id` (comma-separated)
  - Example: `BTC=bitcoin,ETH=ethereum`
- `--quote-currency` (default: usd): Quote currency for pricing
- `--no-prices`: Skip price fetch and USD conversions
- `--output-xlsx`: Path to output Excel file (default: `deribit_multi_reconciliation.xlsx`)
- `--output-csv`: Path to output CSV file (default: `deribit_multi_reconciliation.csv`)

---

## Workbook Structure

The consolidated workbook contains:

1. **Raw Data** - Original CSV columns only (unchanged for audit); metadata is kept separate
2. **Price Data** - Coingecko prices for all assets (if enabled)
3. **Normalized** - Formulas with Exchange/Account/Asset columns at the start (metadata added here, not in Raw)
4. **Summary by Asset** - Monthly summary per Exchange/Account/Asset combination

---

## Relationship to Single-Token Script

- **`reconcile_deribit.py`**: Processes single file, single asset (UNTOUCHED - working perfectly)
- **`reconcile_deribit_multi.py`**: Processes multiple files, multiple assets (NEW - imports from single-token script)

The multi script imports functions from the single-token script without modifying it, ensuring backward compatibility.

---

## Next Steps

1. Test with your existing BTC file + add an ETH file
2. Verify Normalized tab shows both assets with correct Exchange/Account/Asset columns
3. Verify Summary by Asset tab groups correctly
4. Add more assets/accounts as needed

