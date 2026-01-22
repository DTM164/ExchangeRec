# Binance P&L Reconciliation

## Overview

Monthly P&L reconciliation for Binance exchange across multiple accounts (1 Master + 16 Sub-accounts).

**Key Insight:** Binance P&L reports use **cost-basis accounting**. This creates apparent "losses" on pass-through accounts (OTC, Oracles) even when cash flow is positive. We apply **Economic P&L (Transfer-Date Valuation)** to these accounts to show true performance.

---

## THREE MAIN REPORTS

| Report | Script | Purpose | Output Location |
|--------|--------|---------|-----------------|
| **Monthly Analysis** | `generate_monthly_analysis.py` | Individual month P&L with Economic P&L adjustment | `PNL 2025/[MM]. [Month]/[M]. Binance_PNL_[Mon]2025_Analysis.xlsx` |
| **Annual Summary** | `rebuild_annual_summary.py` | Full year consolidation with Entendre reconciliation | `PNL 2025/13. Binance_PNL_2025_Annual_Summary.xlsx` |
| **Spot Check** | `create_spot_check_report.py` | Audit spot check for HFT/Strategy1/Main (June only) | `PNL 2025/06. June/Binance_Spot_Check_HFT_Strategy1_Main_June2025.xlsx` |

---

## 1. MONTHLY ANALYSIS REPORT

### Command
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python generate_monthly_analysis.py --month [1-12]
```

**Examples:**
- January: `python generate_monthly_analysis.py --month 1`
- June: `python generate_monthly_analysis.py --month 6`

### Prerequisites
1. **PDF transcription must exist**: `PNL 2025/[MM]. [Month]/[M]. Binance_PNL_[Mon]2025.xlsx`
2. **Spot Trading Report**: `Raw Files/Trading Reports/.../Trading_Report_Spot_Combined_20230313-20260113.csv`
3. **Transfer Report**: `Raw Files/Transfer Reports/.../5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv`

### Output Structure (11 Tabs)
| Tab | Description |
|-----|-------------|
| **Summary** | P&L by account with Binance PDF, Economic P&L, and Adjustment |
| **Report Info** | Report metadata (generated date, period, source file) |
| **Pivot Tables** | P&L BY ACCOUNT, P&L BY PRODUCT, P&L BY GROUP |
| **Full Detail** | Complete detail with link to source PDF |
| **Account Activity** | Transfer and trading activity per account |
| **OTC Deep Dive** | Economic P&L calculation detail for OTC |
| **Oracles Deep Dive** | Economic P&L calculation detail for Link Rewards |
| **Pricing** | Historical prices used with explanation |
| **Validation Summary** | All accounts with status (ADJUSTED/VALIDATED) |
| **Trading Activity** | Raw trading activity breakdown |
| **Methodology** | Audit documentation explaining Economic P&L |

### Color Coding
- **Yellow rows** - Pass-through accounts (OTC, Oracles)
- **Green cells** - Positive P&L values
- **Red cells** - Negative P&L values

---

## 2. ANNUAL SUMMARY REPORT

### Command
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python rebuild_annual_summary.py
```

### Prerequisites
- All 12 monthly analysis files must exist in Google Drive

### Output Structure (6 Tabs)
| Tab | Description |
|-----|-------------|
| **Annual Overview** | Year totals (PDF, Adjusted, Trading Only) and month-over-month |
| **Performance by Grouping** | P&L by group (AM, DMM, EMM, OTC, Oracles, DEV) |
| **Binance vs Entendre** | Reconciliation with Entendre income statement |
| **PNL by Account** | Annual + Monthly tables combined |
| **PNL by Product** | Annual + Monthly tables combined |
| **Full Detail** | Granular transaction data |

### P&L Views
- **PDF P&L** - As reported by Binance (includes cost-basis distortions)
- **Adjusted P&L** - With Economic P&L for pass-through accounts
- **Trading Only** - Excluding OTC and Link Rewards (pure trading performance)

### Updating Entendre Data
To update the Entendre comparison tab:
```bash
python update_entendre_tab.py
```
**Note:** Entendre data must be manually extracted from Entendre and hardcoded in the script.

---

## 3. SPOT CHECK REPORT (Audit)

### Command
```bash
cd "C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\scripts"
python create_spot_check_report.py
```

### Purpose
Full P&L reconstruction from raw trade data for audit purposes. Demonstrates that Binance PDF P&L can be verified from source data.

### Accounts Covered
| Account | Method | Result |
|---------|--------|--------|
| **HFT Hedge Account** | Funding + Fee Rebates | Reconciles within $5 |
| **Strategy 1** | FIFO Realized P&L + Funding + Fees | Reconciles within $33 |
| **Main** | Balance Analysis + Exchange Rebates | Reconciles (rebates attributed) |

### Output Location
`PNL 2025/06. June/Binance_Spot_Check_HFT_Strategy1_Main_June2025.xlsx`

### Key Finding
Binance USD-M Futures PDF P&L = **Funding Payments + Fee Rebates** (NOT unrealized P&L)

---

## Account Groupings

| Group | Accounts | Purpose |
|-------|----------|---------|
| **EMM** | Main, HFT hedge, Rust 2-7, TCA Test | Electronic Market Making |
| **OTC*** | OTC MARKETS 2 XBTOI | Client asset trading (pass-through) |
| **DMM** | DMM | Designated Market Making |
| **Oracles*** | Link Rewards | Validator rewards conversion (pass-through) |
| **AM** | Galevan, Fund Strategies, Strategy 1, Corimara XTS | Asset Management |
| **DEV** | Dev Test | Development/Testing |

*\* Pass-through accounts - Economic P&L applied*

---

## Economic P&L Methodology

### Problem: Binance Cost-Basis Accounting
Binance calculates P&L using the **original acquisition cost** of tokens, even for pass-through accounts.

### Solution: Economic P&L (Transfer-Date Valuation)
For pass-through accounts (OTC, Oracles):

```
Economic P&L = Sale Proceeds - Transfer Value (at market price on transfer date)
```

**Key Logic:**
1. Only value transferred tokens that were **actually sold** in the same month
2. If token sold has no same-month transfer, assume cost ≈ sale price (quick flip)
3. If transfers but no sales, Economic P&L = $0

---

## Folder Structure

### Local Workspace (Scripts + Config)
```
C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\
├── scripts/
│   ├── generate_monthly_analysis.py    # MONTHLY REPORT
│   ├── rebuild_annual_summary.py       # ANNUAL REPORT
│   ├── update_entendre_tab.py          # Entendre comparison update
│   ├── create_spot_check_report.py     # SPOT CHECK REPORT
│   └── ...                             # Other utility scripts
├── config/
│   ├── account_mappings.json           # UID to account name mappings
│   └── api_config.json                 # CoinGecko API configuration
├── data/
│   ├── raw/                            # Local copies of raw data
│   └── price_cache/                    # Cached CoinGecko prices
├── documentation/
│   ├── README.md                       # This file
│   └── AGENT_PROMPT.md                 # Agent quick reference
└── outputs/                            # Local output copies
```

### Google Drive (Final Storage)
```
G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\
├── 01. January/ ... 12. December/      # Monthly folders
│   ├── [M]. Binance_PNL_[Mon]2025.xlsx         # PDF transcription
│   └── [M]. Binance_PNL_[Mon]2025_Analysis.xlsx # Generated analysis
├── Raw Files/
│   ├── Trading Reports/
│   ├── Transfer Reports/
│   ├── Account Statements/
│   ├── Funding Fee Reports/
│   └── ZIPs (Original)/
└── 13. Binance_PNL_2025_Annual_Summary.xlsx
```

---

## Scripts Reference

### Primary Scripts (Use These)
| Script | Purpose | Command |
|--------|---------|---------|
| `generate_monthly_analysis.py` | Generate monthly analysis | `python generate_monthly_analysis.py --month [1-12]` |
| `rebuild_annual_summary.py` | Rebuild annual summary | `python rebuild_annual_summary.py` |
| `update_entendre_tab.py` | Update Entendre comparison | `python update_entendre_tab.py` |
| `create_spot_check_report.py` | Generate spot check report | `python create_spot_check_report.py` |

### Utility Scripts (Reference)
| Script | Purpose |
|--------|---------|
| `check_groups.py` | Verify account-to-group mappings |
| `show_june_pnl.py` | Display June PDF P&L by account |
| `verify_trading_activity.py` | Check trading activity by account |
| `pre_execution_analysis.py` | Estimate processing time for large tasks |
| `scan_all_reports.py` | List all available raw reports |

### Legacy/Development Scripts (Do Not Use Directly)
- `method_c_analysis.py`, `method_c_full_analysis.py`, `method_c_full_analysis_v2.py`
- `hft_pnl_reconstruction.py`, `full_pnl_calculation.py`, `debug_position.py`
- `calc_strategy1_realized_pnl.py`, `spot_check_main_strategy1.py`

---

## Configuration Files

### `config/api_config.json`
```json
{
    "COINGECKO_API_KEY": "CG-3smeUDquFfyYC6Zw8aE9Sm9J",
    "COINGECKO_BASE_URL": "https://pro-api.coingecko.com/api/v3"
}
```

### `config/account_mappings.json`
Contains UID to account name mappings for all 17 accounts.

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| PDF transcription not found | Ensure `[M]. Binance_PNL_[Mon]2025.xlsx` exists in month folder |
| No price for token | Add token to `COINGECKO_TOKEN_MAP` in script |
| Transfer report not loaded | Check path in Google Drive |
| API rate limiting | Wait 60 seconds and retry |
| Column not found | Check header row offset (usually `header=3` for Summary tab) |
| Entendre variance wrong | Verify Entendre data in `update_entendre_tab.py` matches source |

---

## Version History

| Date | Version | Changes |
|------|---------|---------|
| 2025-01-22 | 3.0 | Consolidated documentation, added Entendre reconciliation |
| 2025-01-21 | 2.0 | Added Economic P&L, color coding, Product pivot |
| 2025-01-20 | 1.5 | Added spot check reports for HFT/Strategy1/Main |
| 2025-01-19 | 1.0 | Initial PDF transcription and analysis |

---

## Contact

For questions about this reconciliation process, contact the FinOps team.
