@echo off
cd /d "%~dp0"
python scripts\reconcile_deribit.py --csv "data\raw\transaction_log-306909-BTC-1_1_2025_5_00_00_AM_1_14_2026_7_39_30_PM.csv" --asset BTC --opening-balance 0 --tolerance 0.003 --coingecko-id bitcoin --quote-currency usd --output-xlsx "outputs\excel\deribit_btc_monthly_reconciliation_2025-12-30.xlsx" --output-csv "outputs\csv\deribit_monthly_reconciliation_2025-12-30.csv"
pause

