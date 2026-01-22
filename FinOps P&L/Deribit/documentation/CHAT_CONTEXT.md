# Chat Context (condensed timeline)

This file summarizes the interactive session used to build the Deribit BTC monthly reconciliation workflow. Full chat transcripts aren’t stored here; this is a reconstruction of key steps and decisions for troubleshooting and repeatability.

## Key outcomes
- Built `recon/reconcile_deribit.py` to generate a 4-tab Excel (Raw Data, Price Data, Normalized, Monthly Summary) plus an optional values-only CSV.
- Added Coingecko daily price fetch (padded ±1 day) and Excel formulas that reference Price Data via date serials.
- Ensured Raw Data remains untouched; all transformations happen in Normalized and Monthly Summary.
- Split checks for token and USD; USD side uses month-end prices and scaled tolerance.
- Final output files (as of last run):
  - `/Users/DantheMan/Dans Projects/Deribit BTC Monthly Reconciliation.xlsx`
  - `/Users/DantheMan/Dans Projects/deribit_monthly_reconciliation.csv`

## Issue/Resolution highlights
- Circular references removed by separating token/US checks and avoiding self-referential nets.
- Price lookup errors (#N/A/#NAME) fixed by using DateSerial in Price Data and `LOOKUP(INT(VALUE(Date)), PriceDataSerial, PriceDataPrice)`.
- Month-end pricing fixed by lookup on/before EOMONTH; beginning USD uses prior month-end * beginning tokens.
- Raw Data tab kept pristine after earlier attempts appended columns.

## How to reproduce (see README for full detail)
- Run `python recon/reconcile_deribit.py --csv <file> --asset BTC --opening-balance 0 --tolerance 0.003 --coingecko-id bitcoin --quote-currency usd --output-xlsx <out>.xlsx --output-csv <out>.csv`
- Open Excel; verify Price Data populated, and both CHECK columns PASS on Monthly Summary.

## Notes
- Values (for reference) tab is a convenience, not used by other tabs; can be removed if desired.
- Extendable to other assets/exchanges by following the Raw → Price → Normalized → Summary pattern and maintaining token/USD checks.
