# Binance P&L Reports - Agent Quick Reference

**CRITICAL: Read this document before generating any Binance report.**

---

## THREE REPORTS AVAILABLE

### 1. MONTHLY ANALYSIS REPORT
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python generate_monthly_analysis.py --month [1-12]
```
**Output:** `PNL 2025/[MM]. [Month]/[M]. Binance_PNL_[Mon]2025_Analysis.xlsx`

---

### 2. ANNUAL SUMMARY REPORT
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python rebuild_annual_summary.py
```
**Output:** `PNL 2025/13. Binance_PNL_2025_Annual_Summary.xlsx`

**To update Entendre comparison:**
```bash
python update_entendre_tab.py
```

---

### 3. SPOT CHECK REPORT (Audit)
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python create_spot_check_report.py
```
**Output:** `PNL 2025/06. June/Binance_Spot_Check_HFT_Strategy1_Main_June2025.xlsx`

---

## PREREQUISITES

### For Monthly Analysis:
1. **PDF transcription must exist**: `[M]. Binance_PNL_[Mon]2025.xlsx` in month folder
2. **Spot Trading Report**: `Trading_Report_Spot_Combined_20230313-20260113.csv`
3. **Transfer Report**: `5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv`

### For Annual Summary:
- All 12 monthly analysis files must exist

### For Spot Check:
- Funding Fee Reports, UM Futures Trading Reports, Account Statements

---

## PASS-THROUGH ACCOUNTS (Economic P&L Applied)

| Account | UID | Type |
|---------|-----|------|
| **OTC MARKETS 2 XBTOI** | 827604674 | OTC Pass-through |
| **Link Rewards** | 912184433 | Oracles Pass-through |

All other accounts use Binance PDF P&L directly (no adjustment).

---

## ACCOUNT GROUPINGS

| Group | Accounts |
|-------|----------|
| **AM** | Corimara XTS, Fund Strategies Test Account, Galevan, Strategy 1 |
| **DMM** | DMM |
| **EMM** | HFT hedge Account, Main, Rust 2-7, TCA Test |
| **OTC** | OTC MARKETS 2 XBTOI |
| **Oracles** | Link Rewards |
| **DEV** | Dev Test |

---

## COLOR CODING IN REPORTS

- **Yellow** = Pass-through accounts (Economic P&L adjusted)
- **Green** = Positive P&L
- **Red** = Negative P&L

---

## MONTHLY REPORT TABS (11 Tabs)

1. Summary (P&L by account)
2. Report Info (metadata)
3. Pivot Tables (by Account, Product, Group)
4. Full Detail (with PDF link)
5. Account Activity
6. OTC Deep Dive
7. Oracles Deep Dive
8. Pricing
9. Validation Summary
10. Trading Activity
11. Methodology

---

## ANNUAL REPORT TABS (6 Tabs)

1. Annual Overview (PDF, Adjusted, Trading Only)
2. Performance by Grouping
3. Binance vs Entendre
4. PNL by Account (Annual + Monthly combined)
5. PNL by Product (Annual + Monthly combined)
6. Full Detail

---

## FILE PATHS

### Google Drive Base:
```
G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\
```

### Scripts Location:
```
C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts\
```

---

## CRITICAL WARNINGS

1. **DO NOT hallucinate file names** - Always verify file exists before referencing
2. **DO NOT guess P&L numbers** - Always read from actual files
3. **DO NOT skip header rows** - Monthly Summary uses `header=3`
4. **DO NOT confuse account groups** - Verify with `check_groups.py` if unsure
5. **DO NOT modify June files** - June is the reference month, use for templates only

---

## RUN ALL MONTHS

```powershell
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
for ($i=1; $i -le 12; $i++) { python generate_monthly_analysis.py --month $i }
```

---

## ENTENDRE DATA FORMAT (For update_entendre_tab.py)

Entendre data is hardcoded in `update_entendre_tab.py` as:
```python
ENTENDRE_DATA = {
    'EMM': [Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec],
    'DMM': [...],
    'AM': [...],
    'OTC': [...],
}
```

**To update:** Extract monthly Net Income from Entendre by group, update the arrays.

---

## TROUBLESHOOTING

| Error | Fix |
|-------|-----|
| FileNotFoundError | Verify file path exists in Google Drive |
| KeyError: 'Account Name' | Add `header=3` when reading Summary sheet |
| API rate limit | Wait 60 seconds, retry |
| Token not found | Add to `COINGECKO_TOKEN_MAP` |

---

## FULL DOCUMENTATION

See `README.md` in this folder for complete methodology and details.
