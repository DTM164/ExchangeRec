# Agent Prompt (Deribit Monthly Reconciliation)

Run the generator on the provided Deribit CSV and verify both token and USD checks pass.

```bash
python recon/reconcile_deribit.py \
  --csv "<path-to-deribit-csv>" \
  --asset <ASSET> \
  --opening-balance 0 \
  --tolerance 0.003 \
  --coingecko-id bitcoin \
  --quote-currency usd \
  --output-xlsx "<out>.xlsx" \
  --output-csv "<out>.csv"
```

Then open the Excel and confirm:
- `Price Data` is populated for all needed dates (prices padded ±1 day).
- `Monthly Summary` shows CHECK (Token) = PASS and CHECK (USD) = PASS for every month.

If any FAIL:
- Report failing months and diffs.
- Confirm the price table covers those dates; re-run if needed.
