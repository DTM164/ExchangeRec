# Reconciliation Toolkit (Deribit)

Minimal-touch instructions to regenerate the Deribit monthly, balance-based reconciliation workbook.

## What gets produced
- Excel with 4 tabs:
  1) `Raw Data` — the CSV, unchanged.
  2) `Price Data` — Coingecko daily prices (padded ±1 day) with `DateSerial` for LOOKUPs.
  3) `Normalized` — formulas that add Month, TypeLower, settlement/delivery flag, PriceUSD (LOOKUP), and USD conversions.
  4) `Monthly Summary` — token side + USD side; separate checks.
- Optional: `Values (for reference)` sheet (evaluated numbers). Safe to ignore; you may remove its creation if you don’t want it.
- Values-only CSV of the summary for quick diffing.

## One-shot command (example)
```bash
python recon/reconcile_deribit.py \
  --csv "/Users/DantheMan/Downloads/transaction_log_306909_BTC_1_1_2025,_5_00_00_AM_12_31_2025,_10_32 (2).csv" \
  --asset BTC \
  --opening-balance 0 \
  --tolerance 0.003 \
  --coingecko-id bitcoin \
  --quote-currency usd \
  --output-xlsx "/Users/DantheMan/Dans Projects/Deribit BTC Monthly Reconciliation.xlsx" \
  --output-csv "/Users/DantheMan/Dans Projects/deribit_monthly_reconciliation.csv"
```

## Tab details & key formulas
- Price padding: fetches min(raw Date)−1 day to max(raw Date)+1 day to cover month starts/ends.
- Normalized:
  - PriceUSD: `=LOOKUP(INT(VALUE(Date)),'Price Data'!$C:$C,'Price Data'!$B:$B)`
  - Settlement/Delivery flag: IF Type contains “settlement” or “delivery”, else 0.
  - USD columns = token columns * PriceUSD.
- Monthly Summary (token side):
  - Cash/Funding/Fees/Settlements: SUMIFS over Normalized.
  - Other = SUM(Change) − (Cash+Funding+Fees+Settlements).
  - Net Activity = Cash+Funding+Fees+Settlements+Other.
  - Total P&L (BTC) = Net – Cash.
  - Ending balances (Observed/Calculated) from token; CHECK (Token) uses tolerance.
- Monthly Summary (USD side):
  - Month-End Price: `LOOKUP(INT(EOMONTH(month,0)),'Price Data'!$C:$C,'Price Data'!$B:$B)`
  - Beginning Balance USD: prior month-end price * beginning tokens (first month = 0).
  - Cash/Funding/Fees/Settlements USD: SUMIFS over Normalized USD cols.
  - Other USD = SUM(Change USD) − (Cash+Funding+Fees+Settlements USD).
  - Total P&L USD = Net USD − Cash USD.
  - Ending balances USD = token ending (obs/calc) * month-end price.
  - USD diff = token diff * month-end price; CHECK (USD) uses tolerance scaled by month-end price.

## Parameters
- `--opening-balance`: starting balance for first observed month (default 0).
- `--tolerance`: pass threshold (default 0.003).
- `--asset`: label only.
- `--coingecko-id`: asset id (default `bitcoin`); use `--no-prices` to skip USD.
- `--quote-currency`: default `usd`.
- `--output-xlsx` / `--output-csv`: target paths.

## Agent prompt (copy/paste)
“Run `python recon/reconcile_deribit.py --csv <path> --asset <ASSET> --opening-balance 0 --tolerance 0.003 --coingecko-id bitcoin --quote-currency usd --output-xlsx <out>.xlsx --output-csv <out>.csv`. Verify token CHECK and USD CHECK on `Monthly Summary` are PASS. If any FAIL, report months/diffs and ensure `Price Data` covers the needed dates.”

## Extending / other exchanges
- Clone `reconcile_deribit.py`, adjust raw column mapping, and retain the Raw → Price → Normalized → Summary pattern with token/USD dual checks.

## Dependencies
- Python 3.9+ with `pandas`, `openpyxl`, `requests`:
  ```bash
  python -m pip install pandas openpyxl requests
  ```
