# FinOps P&L — Exchange Reconciliation Engine

Custom-built financial operations and reconciliation platform covering multiple centralized exchanges and digital asset venues. Produces audit-ready quantity walks, P&L reconstruction, NAV reconciliation, and fee reporting.

## Quick Start

```bash
git clone https://github.com/DTM164/ExchangeRec.git
cd ExchangeRec
pip install -r requirements.txt
```

Open in Cursor or VS Code. Workspace rules in `.cursor/rules/` will load automatically in Cursor.

## Exchange Coverage

| Exchange | Pipeline | Key Scripts |
|----------|----------|-------------|
| **Binance** | Modular quantity walk, pricing, statements, activities, reconciliation | `FinOps P&L/Binance/modular/modules/run_quantity_walk_pipeline.py` |
| **BitMEX** | Balance reconciliation, versioned manual reconcile | `FinOps P&L/Bitmex/reconcile_bitmex.py` |
| **Coinbase** | Quantity walk | `FinOps P&L/Coinbase/coinbase_quantity_walk.py` |
| **Deribit** | Quantity walk, multi-asset reconciliation | `FinOps P&L/Deribit/scripts/build_deribit_quantity_walk.py` |
| **MEXC** | Sub-account audit, data pulls | `FinOps P&L/build_mexc_audit_v2.py` |

**Satellite venues** (DMM audits, OTC): Bybit, OKX, KuCoin, Gate.io, Pyth — scripts under `FinOps P&L/Binance/modular/modules/`.

## Folder Structure

```
FinOps P&L/
├── Binance/
│   ├── modular/                    # Current production pipeline
│   │   ├── modules/                # Core Python modules
│   │   │   ├── run_quantity_walk_pipeline.py   # Orchestrator (canonical entrypoint)
│   │   │   ├── run_qw.ps1                     # PowerShell wrapper
│   │   │   ├── load_statements.py              # Builds balances.csv
│   │   │   ├── load_activities_v2.py           # Builds activities.csv
│   │   │   ├── build_quantity_walk_v8.py       # Formulaic Excel workbook
│   │   │   ├── reconcile_quantity_walk.py      # Opening + Activity = Closing check
│   │   │   ├── build_price_table_binance.py    # Binance Vision 1d close prices
│   │   │   ├── build_bybit_dmm_audit.py        # Bybit DMM audit
│   │   │   ├── build_okx_dmm_audit.py          # OKX DMM audit
│   │   │   └── build_kucoin_dmm_audit.py       # KuCoin DMM audit
│   │   └── config/
│   │       └── config.json                      # Account mappings, paths
│   ├── documentation/              # Technical specs and runbooks
│   └── scripts/                    # Standalone analysis scripts
├── Bitmex/
│   ├── reconcile_bitmex.py
│   └── Raw File Inputs/            # Monthly raw files
├── Coinbase/
│   ├── coinbase_quantity_walk.py
│   └── Raw Files/
├── Deribit/
│   ├── scripts/                    # Reconciliation and prep scripts
│   └── data/                       # Price cache, raw data
├── MEXC/                           # MEXC sub-account audit
├── XCOF Month end Processing/      # XCOF month-end workflows
├── outputs/                        # Generated Excel/CSV deliverables
└── [root scripts]                  # NAV, fees, fund reporting, OTC, Canton
```

## Running the Binance Quantity Walk (Primary Pipeline)

The Binance modular pipeline is the most comprehensive. Single command to rebuild a full month:

### PowerShell (recommended)

```powershell
Set-Location 'C:\Users\DanPeterson\xbto-ai-workspace'
powershell -ExecutionPolicy Bypass -File 'FinOps P&L\Binance\modular\modules\run_qw.ps1' -Month '2025-06' -OutVersion 28 -ForceTxSlice
```

### Python (direct)

```bash
cd "FinOps P&L/Binance/modular/modules"
python run_quantity_walk_pipeline.py --month 2025-06 --out-version 28 --force-tx-slice
```

### What it does

1. Builds `balances.csv` from statement exports (includes USD-M wallet-balance logic)
2. Builds `activities.csv` from activity exports (spot trade dedupe, futures-transfer backfill)
3. Builds the formulaic Excel workbook (`Binance_Quantity_Walk_YYYYMM_vN.xlsx`)
4. Runs the reconcile check: **Opening + Activity = Closing** (variances near zero)

### Required inputs per month

Place these in the month's `Raw Files/` directory:

**Statements:** `statement_spot.csv`, `statement_um_asset.csv`, `statement_um_position.csv`, `statement_cross_margin.csv`

**Activity:** `activity_trades_spot.csv`, `activity_trades_um.csv`, `activity_transfers.csv`, `activity_deposits_crypto.csv`, `activity_withdrawals_crypto.csv`, `activity_funding_fees.csv`

**Optional:** `activity_transaction_records_YYYY-MM.csv` (auto-sliced from master ZIP when available)

**Prices:** `prices.csv`

## Other Key Pipelines

### BitMEX
```bash
cd "FinOps P&L/Bitmex"
python reconcile_bitmex.py
```

### Deribit
```bash
cd "FinOps P&L/Deribit/scripts"
python build_deribit_quantity_walk.py
```

### Coinbase
```bash
cd "FinOps P&L/Coinbase"
python coinbase_quantity_walk.py
```

## Root-Level Scripts (NAV, Fees, Fund Reporting)

Scripts at `FinOps P&L/` root handle cross-exchange operations:

- **NAV reconciliation:** `reconcile_nav_vs_portal.py`, `extract_all_nav.py`, `calc_nav_data.py`
- **Fee reporting:** `update_fees_liabilities_v6.py`, `create_feb_fees.py`, `extract_feb_fees.py`
- **Fund operations:** `populate_feb_nav.py`, `read_fund_xlsx.py`, `read_track_record.py`
- **OTC/Gate.io:** `build_rock_otc_workbook.py`, `analyze_rock_otc.py`
- **Canton rewards:** `canton_scan_rewards.py`, `canton_bybit_sales_analytics.py`

## Dependencies

All Python dependencies are in `requirements.txt`:

```
numpy
openpyxl
pandas
python-dotenv
requests
slack-sdk
xlsxwriter
```

Install with: `pip install -r requirements.txt`

## Documentation

- **Binance technical spec:** `FinOps P&L/Binance/documentation/Binance_Quantity_Walk_Modular_Technical-Spec-and-Runbook_2026-01-30.md`
- **Binance modular README:** `FinOps P&L/Binance/modular/README_Modular_Quantity_Walk.md`
- **Binance P&L workflows:** `FinOps P&L/Binance/documentation/README.md`

## Notes

- `.gitignore` excludes API keys, generated outputs (xlsx/csv artifacts), and the XBTO AI/System knowledge base folders
- Config files with API tokens (`api_config.json`) are excluded from the repo — create locally as needed
- Generated workbooks (`Binance_Quantity_Walk_*_v*.xlsx`, `balances.csv`, `activities.csv`, `quantity_walk.csv`) are excluded — regenerate with the pipeline
- Raw exchange files should be placed in each exchange's `Raw Files/` directory
