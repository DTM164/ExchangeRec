# Agent Prompt (Deribit Monthly Reconciliation)

Run the generator on the provided Deribit CSV and verify both token and USD checks pass.

```bash
python scripts/reconcile_deribit.py \
  --csv "data/raw/transaction_log-306909-BTC-1_1_2025_5_00_00_AM_1_14_2026_7_39_30_PM.csv" \
  --asset BTC \
  --opening-balance 0 \
  --tolerance 0.003 \
  --coingecko-id bitcoin \
  --quote-currency usd \
  --output-xlsx "outputs/excel/deribit_btc_monthly_reconciliation_2025-12-30.xlsx" \
  --output-csv "outputs/csv/deribit_monthly_reconciliation_2025-12-30.csv"
```

Then open the Excel and confirm:
- `Price Data` is populated for all needed dates (prices padded ±1 day).
- `Monthly Summary` shows CHECK (Token) = PASS and CHECK (USD) = PASS for every month.

If any FAIL:
- Report failing months and diffs.
- Confirm the price table covers those dates; re-run if needed.
