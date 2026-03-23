---
Type: DOCUMENTATION
Purpose: Run record for Binance Quantity Walk December 2025 (XBTOI included)
Date: 2026-02-09
Status: Complete
---

**Binance Quantity Walk — December 2025 (XBTOI included)**

# Run summary

**Month:** 2025-12 (December 2025)  
**Pipeline:** Modular Quantity Walk (`run_quantity_walk_pipeline.py`)  
**Output version:** v29  
**Account scope:** All accounts, including **OTC MARKETS 2 XBTOI** (UID 827604674).

# Command used

```powershell
Set-Location "c:\Users\DanPeterson\xbto-ai-workspace"
python "FinOps P&L\Binance\modular\modules\run_quantity_walk_pipeline.py" --month 2025-12 --out-version 29
```

# Output locations (G: drive)

All files written to the December 2025 month folder:

| File | Path |
|------|------|
| balances.csv | `G:\...\Quantity Walk\Binance\PNL 2025\12. December\balances.csv` |
| activities.csv | `G:\...\Quantity Walk\Binance\PNL 2025\12. December\activities.csv` |
| quantity_walk.csv | `G:\...\Quantity Walk\Binance\PNL 2025\12. December\quantity_walk.csv` |
| **Workbook** | `G:\...\Quantity Walk\Binance\PNL 2025\12. December\Binance_Quantity_Walk_202512_v29.xlsx` |

Full base path:  
`G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\12. December\`

# XBTOI in the walk

**OTC MARKETS 2 XBTOI** appears in the Quantity Walk with Spot wallet activity (e.g. ARB, AXL, BNB, DAI, ENA, EPIC, GLMR, KAVA, PYTH, REZ, USDT, WBTC). The activity loader applied small balance-tie residuals for OTC MARKETS 2 XBTOI Spot DAI and USDT (documented in pipeline log). The workbook **Condensed** and **Full_Detail** tabs include this account.

# Reconciliation

- Statement loader: 102 balance rows, 17 accounts, 4 wallet types.  
- Activity loader: 67 activity rows; 33 rows used balance-tie residuals (including OTC MARKETS 2 XBTOI).  
- Reconcile step: 102 rows; all treated as mid-month start (asset present 30 Nov–31 Dec). Variance count 0.

# References

- Technical spec and runbook: `documentation/Binance_Quantity_Walk_Modular_Technical-Spec-and-Runbook_2026-01-30.md`  
- Modular README: `modular/README_Modular_Quantity_Walk.md`  
- Cursor rule (reconciliation): `PROMPT_binance-quantity-walk-reconciliation.mdc`
