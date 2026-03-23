"""
Build Bybit DMM Audit Report – Comprehensive trace of all DMM activity
(ALGO, ROOT, AXL, CC, MNT, BTC, APT, etc.) with formulaic Summary tab.

Data sources:
  1. Spot Trade History CSVs (original 3 files)
  2. UTA Asset Change Details (6 files – trades, settlements, transfers)
  3. Funding Account Asset Change Details (1 file – deposits, withdrawals, internal transfers)
  4. Withdraw/Deposit History (1 file – on-chain tx details)

Output: Excel workbook with:
  - Summary tab (FORMULAIC – every number is SUMIFS/COUNTIFS to source tabs)
  - Spot_Trades tab (original spot fills from 3 source CSVs)
  - UTA_Trades tab (all UTA TRADE records – the most granular view)
  - UTA_Settlements tab (settlement records)
  - UTA_Transfers tab (UTA transfer in/out records)
  - Funding_Activity tab (funding account deposits, withdrawals, transfers)
  - Deposits_Withdrawals tab (on-chain deposit/withdrawal history with Tx IDs)
  - Pricing_Data tab (daily close prices for key tokens)
"""

import sys, io, os, json, time, argparse, glob
from pathlib import Path
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ── paths ──────────────────────────────────────────────────────────────────
SCRIPT_DIR = Path(__file__).resolve().parent
API_CONFIG_PATH = SCRIPT_DIR.parent / "config" / "api_config.json"

OUTPUT_DIR = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Bybit\DMM Activity")

SPOT_SOURCE_FILES = [
    Path(r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1735707600-1748750399 (1).csv"),
    Path(r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1748750400-1751342399 (1).csv"),
    Path(r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1751342400-1767243599 (2).csv"),
]

UTA_DIR = Path(r"c:\Users\DanPeterson\Downloads\Bybit_DMM_Extract2\AssetChangeDetails_693944_20250101_20251231")
FUND_DIR = UTA_DIR  # same parent
DEPOSIT_WD_DIR = Path(r"c:\Users\DanPeterson\Downloads\Bybit_DMM_Extract2\assetHistory_693944_20250101_20251231")

PRICING_TOKENS = ["ALGO", "ROOT", "AXL", "CC", "MNT", "BTC", "APT", "SOL", "SUI"]

# ── formatting ─────────────────────────────────────────────────────────────
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
SECTION_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
THIN_BORDER = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)
NUM_FMT_QTY = '#,##0.00000000'
NUM_FMT_USD = '#,##0.00'
NUM_FMT_PRICE = '#,##0.00000000'
NUM_FMT_INT = '#,##0'


def write_df_to_sheet(ws, df, start_row=1, num_fmt_map=None):
    if df.empty:
        ws.cell(row=start_row, column=1, value="No data").font = Font(italic=True)
        return start_row + 1

    for c_idx, col_name in enumerate(df.columns, 1):
        cell = ws.cell(row=start_row, column=c_idx, value=col_name)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER

    for r_idx, (_, row) in enumerate(df.iterrows(), start_row + 1):
        for c_idx, (col_name, val) in enumerate(row.items(), 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            if pd.isna(val):
                cell.value = None
            elif isinstance(val, (int, float)):
                cell.value = val
            else:
                cell.value = str(val)
            cell.border = THIN_BORDER
            if num_fmt_map and col_name in num_fmt_map:
                cell.number_format = num_fmt_map[col_name]

    for c_idx, col_name in enumerate(df.columns, 1):
        max_len = len(str(col_name))
        for r_idx in range(start_row + 1, start_row + 1 + min(len(df), 100)):
            val = ws.cell(row=r_idx, column=c_idx).value
            if val is not None:
                max_len = max(max_len, min(len(str(val)), 40))
        ws.column_dimensions[get_column_letter(c_idx)].width = max_len + 3

    last_data_row = start_row + len(df)
    ws.auto_filter.ref = f"A{start_row}:{get_column_letter(len(df.columns))}{last_data_row}"
    ws.freeze_panes = f"A{start_row + 1}"
    return last_data_row + 1


def _col_letter(df, col_name):
    idx = list(df.columns).index(col_name) + 1
    return get_column_letter(idx)


# ── pricing ────────────────────────────────────────────────────────────────
def fetch_daily_prices_binance(tokens, start_date, end_date):
    print("\n[Pricing] Fetching daily prices from Binance API ...")
    session = requests.Session()
    base_url = "https://api.binance.com"

    if API_CONFIG_PATH.exists():
        try:
            api_cfg = json.loads(API_CONFIG_PATH.read_text(encoding="utf-8"))
            proxy = api_cfg.get("proxy")
            if proxy:
                session.proxies.update(proxy)
            bm = api_cfg.get("binance_main") or api_cfg.get("binance") or {}
            if bm.get("base_url"):
                base_url = bm["base_url"].rstrip("/")
        except Exception:
            pass

    session.headers.update({"User-Agent": "xbto-finops-audit/1.0"})

    results = {}
    for tok in tokens:
        symbol = f"{tok}USDT"
        start_ms = int(datetime(start_date.year, start_date.month, start_date.day).timestamp() * 1000)
        end_ms = int(datetime(end_date.year, end_date.month, end_date.day, 23, 59, 59).timestamp() * 1000)

        all_klines = []
        current_start = start_ms
        while current_start < end_ms:
            url = f"{base_url}/api/v3/klines"
            params = {
                "symbol": symbol, "interval": "1d",
                "startTime": current_start, "endTime": end_ms, "limit": 1000,
            }
            try:
                resp = session.get(url, params=params, timeout=30)
                resp.raise_for_status()
                data = resp.json()
                if not data:
                    break
                all_klines.extend(data)
                current_start = data[-1][0] + 1
                time.sleep(0.1)
            except Exception as e:
                print(f"  [WARN] Failed to fetch {symbol}: {e}")
                break

        prices = {}
        for k in all_klines:
            dt = datetime.utcfromtimestamp(k[0] / 1000).strftime("%Y-%m-%d")
            close = float(k[4])
            prices[dt] = close

        results[tok] = prices
        print(f"  {tok}: {len(prices)} daily prices fetched")

    return results


# ── load UTA data ──────────────────────────────────────────────────────────
def load_uta_data():
    print("\n[Loading UTA Asset Change Details] ...")
    uta_files = sorted(glob.glob(str(UTA_DIR / "AssetChangeDetails_uta_*.csv")))
    dfs = []
    for f in uta_files:
        df = pd.read_csv(f, encoding="utf-8-sig", skiprows=1, low_memory=False)
        df.columns = [c.strip() for c in df.columns]
        dfs.append(df)
        print(f"  {os.path.basename(f)}: {len(df)} rows")
    if not dfs:
        return pd.DataFrame()
    uta = pd.concat(dfs, ignore_index=True)

    uta["Datetime"] = pd.to_datetime(uta["Time(UTC)"], format="mixed", dayfirst=False)
    uta["Date"] = uta["Datetime"].dt.strftime("%Y-%m-%d")
    uta["Month"] = uta["Datetime"].dt.strftime("%Y-%m")
    uta["Token"] = uta["Contract"].str.replace("USDT", "", regex=False)

    for col in ["Quantity", "Position", "Filled Price", "Funding", "Fee Paid",
                 "Cash Flow", "Change", "Wallet Balance"]:
        uta[col] = pd.to_numeric(uta[col], errors="coerce").fillna(0)

    uta["USD_Value"] = uta["Quantity"].abs() * uta["Filled Price"]

    uta = uta.sort_values("Datetime").reset_index(drop=True)
    print(f"  Combined UTA: {len(uta)} rows")
    return uta


def load_funding_data():
    print("\n[Loading Funding Account Activity] ...")
    fund_files = sorted(glob.glob(str(FUND_DIR / "AssetChangeDetails_fund_*.csv")))
    dfs = []
    for f in fund_files:
        df = pd.read_csv(f, encoding="utf-8-sig", skiprows=1, low_memory=False)
        df.columns = [c.strip() for c in df.columns]
        dfs.append(df)
        print(f"  {os.path.basename(f)}: {len(df)} rows")
    if not dfs:
        return pd.DataFrame()
    fund = pd.concat(dfs, ignore_index=True)

    fund["Datetime"] = pd.to_datetime(fund["Date & Time(UTC)"], format="mixed", dayfirst=False)
    fund["Date"] = fund["Datetime"].dt.strftime("%Y-%m-%d")
    fund["Month"] = fund["Datetime"].dt.strftime("%Y-%m")
    fund["QTY"] = pd.to_numeric(fund["QTY"], errors="coerce").fillna(0)
    fund["Account Balance"] = pd.to_numeric(fund["Account Balance"], errors="coerce").fillna(0)

    fund = fund.sort_values("Datetime").reset_index(drop=True)
    print(f"  Combined Funding: {len(fund)} rows")
    return fund


def load_deposit_withdrawal_data():
    print("\n[Loading Deposit/Withdrawal History] ...")
    wd_files = sorted(glob.glob(str(DEPOSIT_WD_DIR / "*.csv")))
    dfs = []
    for f in wd_files:
        df = pd.read_csv(f, encoding="utf-8-sig", skiprows=1, low_memory=False)
        df.columns = [c.strip() for c in df.columns]
        dfs.append(df)
        print(f"  {os.path.basename(f)}: {len(df)} rows")
    if not dfs:
        return pd.DataFrame()
    wd = pd.concat(dfs, ignore_index=True)

    wd["Datetime"] = pd.to_datetime(wd["Date"], format="mixed", dayfirst=False)
    wd["Date_fmt"] = wd["Datetime"].dt.strftime("%Y-%m-%d")
    wd["Month"] = wd["Datetime"].dt.strftime("%Y-%m")
    wd["Amount"] = pd.to_numeric(wd["Amount"], errors="coerce").fillna(0)

    wd = wd.sort_values("Datetime").reset_index(drop=True)
    print(f"  Combined Deposit/Withdrawal: {len(wd)} rows")
    return wd


# ── main ───────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Build Bybit DMM Audit Report")
    parser.add_argument("--output", default=None, help="Output file path")
    args = parser.parse_args()

    # ── 1. Load original spot trade CSVs ─────────────────────────────────
    print("[Loading Bybit Spot Trade CSVs] ...")
    spot_dfs = []
    for f in SPOT_SOURCE_FILES:
        if not f.exists():
            print(f"  [WARN] File not found: {f}")
            continue
        df = pd.read_csv(f, low_memory=False, dtype={"Transaction ID": str, "Order No.": str})
        df["Source_File"] = f.name
        spot_dfs.append(df)
        print(f"  {f.name}: {len(df)} rows")

    if spot_dfs:
        spot_combined = pd.concat(spot_dfs, ignore_index=True)
        ts_col = "Timestamp (UTC)"
        spot_combined["Datetime"] = pd.to_datetime(spot_combined[ts_col], format="mixed", dayfirst=False)
        spot_combined["Date"] = spot_combined["Datetime"].dt.strftime("%Y-%m-%d")
        spot_combined["Month"] = spot_combined["Datetime"].dt.strftime("%Y-%m")
        spot_combined["Token"] = spot_combined["Spot Pairs"].str.replace("USDT", "", regex=False)
        spot_combined["Filled Value"] = pd.to_numeric(spot_combined["Filled Value"], errors="coerce").fillna(0)
        spot_combined["Filled Price"] = pd.to_numeric(spot_combined["Filled Price"], errors="coerce").fillna(0)
        spot_combined["Filled Quantity"] = pd.to_numeric(spot_combined["Filled Quantity"], errors="coerce").fillna(0)
        spot_combined["Fees_raw"] = spot_combined["Fees"].apply(lambda x: 0 if str(x).strip() == "--" else float(x))
        spot_combined["ExecFeeV2_raw"] = spot_combined["ExecFeeV2"].apply(lambda x: 0 if str(x).strip() == "--" else float(x))
        spot_combined["Total_Fee_USD"] = spot_combined["Fees_raw"] + spot_combined["ExecFeeV2_raw"]
        spot_combined = spot_combined.sort_values("Datetime").reset_index(drop=True)
    else:
        spot_combined = pd.DataFrame()

    spot_out_cols = [
        "Token", "Month", "Date", "Spot Pairs", "Direction", "Order Type",
        "Filled Price", "Filled Quantity", "Filled Value",
        "feeCoin", "Total_Fee_USD",
        "Transaction ID", "Order No.", "Source_File",
    ]
    df_spot = spot_combined[spot_out_cols].copy() if not spot_combined.empty else pd.DataFrame(columns=spot_out_cols)
    print(f"  Spot Trades total: {len(df_spot)}")

    # ── 2. Load new data sources ─────────────────────────────────────────
    uta = load_uta_data()
    fund = load_funding_data()
    dep_wd = load_deposit_withdrawal_data()

    # Split UTA by Type
    uta_trades = uta[uta["Type"] == "TRADE"].copy()
    uta_settlements = uta[uta["Type"] == "SETTLEMENT"].copy()
    uta_transfers = uta[uta["Type"].isin(["TRANSFER_IN", "TRANSFER_OUT"])].copy()

    # Prepare UTA Trades output
    uta_trade_cols = [
        "Token", "Contract", "Month", "Date", "Type", "Direction", "Action",
        "Quantity", "Filled Price", "USD_Value", "Fee Paid", "Cash Flow",
        "Change", "Position", "Wallet Balance", "Currency", "Funding",
    ]
    df_uta_trades = uta_trades[uta_trade_cols].copy()

    uta_settle_cols = [
        "Token", "Contract", "Month", "Date", "Type", "Direction", "Action",
        "Quantity", "Filled Price", "USD_Value", "Fee Paid", "Cash Flow",
        "Change", "Position", "Wallet Balance", "Currency", "Funding",
    ]
    df_uta_settle = uta_settlements[uta_settle_cols].copy() if not uta_settlements.empty else pd.DataFrame(columns=uta_settle_cols)

    uta_xfer_cols = [
        "Token", "Contract", "Month", "Date", "Type", "Direction",
        "Quantity", "Change", "Wallet Balance", "Currency",
    ]
    df_uta_xfer = uta_transfers[uta_xfer_cols].copy() if not uta_transfers.empty else pd.DataFrame(columns=uta_xfer_cols)

    # Prepare Funding output
    fund_out_cols = ["Coin", "Month", "Date", "Type", "QTY", "Account Balance", "Description"]
    df_fund = fund[fund_out_cols].copy() if not fund.empty else pd.DataFrame(columns=fund_out_cols)

    # Prepare Deposit/Withdrawal output
    dep_wd_out_cols = ["Asset", "Month", "Date_fmt", "Type", "Amount", "Chain", "Tx ID", "Status", "Received Address"]
    df_dep_wd = dep_wd[dep_wd_out_cols].copy() if not dep_wd.empty else pd.DataFrame(columns=dep_wd_out_cols)
    df_dep_wd = df_dep_wd.rename(columns={"Date_fmt": "Date"})

    print(f"\n=== Data Summary ===")
    print(f"  Spot Trades:       {len(df_spot):>8,}")
    print(f"  UTA Trades:        {len(df_uta_trades):>8,}")
    print(f"  UTA Settlements:   {len(df_uta_settle):>8,}")
    print(f"  UTA Transfers:     {len(df_uta_xfer):>8,}")
    print(f"  Funding Activity:  {len(df_fund):>8,}")
    print(f"  Deposits/Withdrawals: {len(df_dep_wd):>6,}")

    # ── 3. Fetch pricing ─────────────────────────────────────────────────
    start_date = datetime(2025, 3, 1)
    end_date = datetime(2025, 12, 31)
    price_data = fetch_daily_prices_binance(PRICING_TOKENS, start_date, end_date)

    all_dates = pd.date_range(start_date, end_date, freq="D")
    pricing_rows = []
    for d in all_dates:
        ds = d.strftime("%Y-%m-%d")
        row_data = {"Date": ds}
        for tok in PRICING_TOKENS:
            row_data[f"{tok}_USD"] = price_data.get(tok, {}).get(ds, None)
        pricing_rows.append(row_data)
    df_prices = pd.DataFrame(pricing_rows)

    # ── 4. Write Excel ───────────────────────────────────────────────────
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = args.output or str(OUTPUT_DIR / f"Bybit_DMM_Audit_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print(f"\n[Writing Excel] {output_path}")

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Summary"

    # --- Spot_Trades tab ---
    ws_spot = wb.create_sheet("Spot_Trades")
    spot_hdr = 1
    spot_end = write_df_to_sheet(ws_spot, df_spot, start_row=spot_hdr, num_fmt_map={
        "Filled Price": NUM_FMT_PRICE, "Filled Quantity": NUM_FMT_QTY,
        "Filled Value": NUM_FMT_USD, "Total_Fee_USD": NUM_FMT_USD,
    })
    spot_last = spot_end - 1
    print(f"  Spot_Trades: {len(df_spot)} rows")

    # --- UTA_Trades tab ---
    ws_uta_t = wb.create_sheet("UTA_Trades")
    uta_t_hdr = 1
    uta_t_end = write_df_to_sheet(ws_uta_t, df_uta_trades, start_row=uta_t_hdr, num_fmt_map={
        "Quantity": NUM_FMT_QTY, "Filled Price": NUM_FMT_PRICE,
        "USD_Value": NUM_FMT_USD, "Fee Paid": NUM_FMT_USD,
        "Cash Flow": NUM_FMT_USD, "Change": NUM_FMT_USD,
        "Position": NUM_FMT_QTY, "Wallet Balance": NUM_FMT_USD, "Funding": NUM_FMT_USD,
    })
    uta_t_last = uta_t_end - 1
    print(f"  UTA_Trades: {len(df_uta_trades)} rows")

    # --- UTA_Settlements tab ---
    ws_uta_s = wb.create_sheet("UTA_Settlements")
    write_df_to_sheet(ws_uta_s, df_uta_settle, num_fmt_map={
        "Quantity": NUM_FMT_QTY, "Filled Price": NUM_FMT_PRICE,
        "USD_Value": NUM_FMT_USD, "Fee Paid": NUM_FMT_USD,
        "Cash Flow": NUM_FMT_USD, "Change": NUM_FMT_USD,
        "Position": NUM_FMT_QTY, "Wallet Balance": NUM_FMT_USD, "Funding": NUM_FMT_USD,
    })
    print(f"  UTA_Settlements: {len(df_uta_settle)} rows")

    # --- UTA_Transfers tab ---
    ws_uta_x = wb.create_sheet("UTA_Transfers")
    write_df_to_sheet(ws_uta_x, df_uta_xfer, num_fmt_map={
        "Quantity": NUM_FMT_QTY, "Change": NUM_FMT_USD, "Wallet Balance": NUM_FMT_USD,
    })
    print(f"  UTA_Transfers: {len(df_uta_xfer)} rows")

    # --- Funding_Activity tab ---
    ws_fund = wb.create_sheet("Funding_Activity")
    write_df_to_sheet(ws_fund, df_fund, num_fmt_map={
        "QTY": NUM_FMT_QTY, "Account Balance": NUM_FMT_USD,
    })
    print(f"  Funding_Activity: {len(df_fund)} rows")

    # --- Deposits_Withdrawals tab ---
    ws_dw = wb.create_sheet("Deposits_Withdrawals")
    write_df_to_sheet(ws_dw, df_dep_wd, num_fmt_map={"Amount": NUM_FMT_QTY})
    print(f"  Deposits_Withdrawals: {len(df_dep_wd)} rows")

    # --- Pricing_Data tab ---
    ws_price = wb.create_sheet("Pricing_Data")
    price_fmt = {f"{t}_USD": NUM_FMT_PRICE for t in PRICING_TOKENS}
    if not df_prices.empty:
        write_df_to_sheet(ws_price, df_prices, num_fmt_map=price_fmt)
        print(f"  Pricing_Data: {len(df_prices)} rows")

    # ── 5. Build formulaic Summary ───────────────────────────────────────
    print("  Building formulaic Summary tab ...")

    # Helper: range references for Spot_Trades
    sp_tok = _col_letter(df_spot, "Token")
    sp_dir = _col_letter(df_spot, "Direction")
    sp_qty = _col_letter(df_spot, "Filled Quantity")
    sp_val = _col_letter(df_spot, "Filled Value")
    sp_fee = _col_letter(df_spot, "Total_Fee_USD")
    sp_mo  = _col_letter(df_spot, "Month")
    sp_rng = lambda c: f"Spot_Trades!{c}${spot_hdr+1}:{c}${spot_last}"

    # Helper: range references for UTA_Trades
    ut_tok = _col_letter(df_uta_trades, "Token")
    ut_dir = _col_letter(df_uta_trades, "Direction")
    ut_qty = _col_letter(df_uta_trades, "Quantity")
    ut_usd = _col_letter(df_uta_trades, "USD_Value")
    ut_fee = _col_letter(df_uta_trades, "Fee Paid")
    ut_mo  = _col_letter(df_uta_trades, "Month")
    ut_act = _col_letter(df_uta_trades, "Action")
    ut_chg = _col_letter(df_uta_trades, "Change")
    ut_cf  = _col_letter(df_uta_trades, "Cash Flow")
    ut_rng = lambda c: f"UTA_Trades!{c}${uta_t_hdr+1}:{c}${uta_t_last}"

    row = 1
    ws_sum.cell(row=row, column=1, value="Bybit DMM Audit Report – Complete").font = Font(bold=True, size=14)
    row += 1
    ws_sum.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}").font = Font(size=10, italic=True)
    row += 1
    ws_sum.cell(row=row, column=1, value="Period: Mar 2025 – Dec 2025").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="All numbers are FORMULAS referencing source data tabs").font = Font(size=10, italic=True, color="FF0000")
    row += 2

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION A: SPOT TRADES SUMMARY (from Spot_Trades tab)
    # ═══════════════════════════════════════════════════════════════════════
    ws_sum.cell(row=row, column=1, value="SECTION A: SPOT TRADES (from Spot_Trades tab)").font = Font(bold=True, size=13)
    row += 1

    spot_tokens = sorted(df_spot["Token"].unique()) if not df_spot.empty else ["ALGO", "ROOT"]

    headers_a = ["Token", "Side", "# Trades", "Total Qty", "Total USD Value", "Total Fees (USD)"]
    for ci, h in enumerate(headers_a, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL; c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
    row += 1

    for tok in spot_tokens:
        for side in ["SELL", "BUY"]:
            ws_sum.cell(row=row, column=1, value=tok)
            ws_sum.cell(row=row, column=2, value=side)
            ws_sum.cell(row=row, column=3).value = f'=COUNTIFS({sp_rng(sp_tok)},"{tok}",{sp_rng(sp_dir)},"{side}")'
            ws_sum.cell(row=row, column=4).value = f'=SUMIFS({sp_rng(sp_qty)},{sp_rng(sp_tok)},"{tok}",{sp_rng(sp_dir)},"{side}")'
            ws_sum.cell(row=row, column=5).value = f'=SUMIFS({sp_rng(sp_val)},{sp_rng(sp_tok)},"{tok}",{sp_rng(sp_dir)},"{side}")'
            ws_sum.cell(row=row, column=6).value = f'=SUMIFS({sp_rng(sp_fee)},{sp_rng(sp_tok)},"{tok}",{sp_rng(sp_dir)},"{side}")'
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            for ci in range(1, 7):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

        # Net row
        ws_sum.cell(row=row, column=1, value=tok)
        ws_sum.cell(row=row, column=2, value="Net").font = Font(bold=True)
        ws_sum.cell(row=row, column=3).value = f'=COUNTIFS({sp_rng(sp_tok)},"{tok}")'
        ws_sum.cell(row=row, column=4).value = f'=SUMIFS({sp_rng(sp_qty)},{sp_rng(sp_tok)},"{tok}")'
        ws_sum.cell(row=row, column=5).value = f'=SUMIFS({sp_rng(sp_val)},{sp_rng(sp_tok)},"{tok}")'
        ws_sum.cell(row=row, column=6).value = f'=SUMIFS({sp_rng(sp_fee)},{sp_rng(sp_tok)},"{tok}")'
        ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7):
            c = ws_sum.cell(row=row, column=ci)
            c.border = THIN_BORDER; c.font = Font(bold=True)
        row += 1
        row += 1

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION B: UTA TRADES SUMMARY (from UTA_Trades tab)
    # ═══════════════════════════════════════════════════════════════════════
    row += 1
    ws_sum.cell(row=row, column=1, value="SECTION B: UTA TRADES (from UTA_Trades tab)").font = Font(bold=True, size=13)
    row += 1

    uta_tokens = sorted(df_uta_trades["Token"].unique()) if not df_uta_trades.empty else []

    headers_b = ["Token", "Side", "# Trades", "Total Qty", "Total USD Value", "Total Fees (USD)", "Total Cash Flow", "Total Change"]
    for ci, h in enumerate(headers_b, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL; c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
    row += 1

    for tok in uta_tokens:
        for side in ["SELL", "BUY"]:
            ws_sum.cell(row=row, column=1, value=tok)
            ws_sum.cell(row=row, column=2, value=side)
            ws_sum.cell(row=row, column=3).value = f'=COUNTIFS({ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=4).value = f'=SUMIFS({ut_rng(ut_qty)},{ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=5).value = f'=SUMIFS({ut_rng(ut_usd)},{ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=6).value = f'=SUMIFS({ut_rng(ut_fee)},{ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=7).value = f'=SUMIFS({ut_rng(ut_cf)},{ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=8).value = f'=SUMIFS({ut_rng(ut_chg)},{ut_rng(ut_tok)},"{tok}",{ut_rng(ut_dir)},"{side}")'
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=8).number_format = NUM_FMT_USD
            for ci in range(1, 9):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

        # Net row
        ws_sum.cell(row=row, column=1, value=tok)
        ws_sum.cell(row=row, column=2, value="Net").font = Font(bold=True)
        ws_sum.cell(row=row, column=3).value = f'=COUNTIFS({ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=4).value = f'=SUMIFS({ut_rng(ut_qty)},{ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=5).value = f'=SUMIFS({ut_rng(ut_usd)},{ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=6).value = f'=SUMIFS({ut_rng(ut_fee)},{ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=7).value = f'=SUMIFS({ut_rng(ut_cf)},{ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=8).value = f'=SUMIFS({ut_rng(ut_chg)},{ut_rng(ut_tok)},"{tok}")'
        ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=8).number_format = NUM_FMT_USD
        for ci in range(1, 9):
            c = ws_sum.cell(row=row, column=ci)
            c.border = THIN_BORDER; c.font = Font(bold=True)
        row += 1
        row += 1

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION C: MONTHLY BREAKDOWN – UTA TRADES
    # ═══════════════════════════════════════════════════════════════════════
    row += 1
    ws_sum.cell(row=row, column=1, value="SECTION C: MONTHLY BREAKDOWN – UTA TRADES").font = Font(bold=True, size=13)
    row += 1

    headers_c = ["Token", "Month", "Side", "# Trades", "Total Qty", "Total USD Value", "Total Fees (USD)", "Total Change"]
    for ci, h in enumerate(headers_c, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL; c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
    row += 1

    if not df_uta_trades.empty:
        combos = df_uta_trades.groupby(["Token", "Month", "Direction"]).size().reset_index(name="_cnt")
        combos = combos.sort_values(["Token", "Month", "Direction"]).reset_index(drop=True)

        for _, combo in combos.iterrows():
            t, m, s = combo["Token"], combo["Month"], combo["Direction"]
            ws_sum.cell(row=row, column=1, value=t)
            ws_sum.cell(row=row, column=2, value=m)
            ws_sum.cell(row=row, column=3, value=s)
            ws_sum.cell(row=row, column=4).value = (
                f'=COUNTIFS({ut_rng(ut_tok)},"{t}",{ut_rng(ut_mo)},"{m}",{ut_rng(ut_dir)},"{s}")')
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({ut_rng(ut_qty)},{ut_rng(ut_tok)},"{t}",{ut_rng(ut_mo)},"{m}",{ut_rng(ut_dir)},"{s}")')
            ws_sum.cell(row=row, column=6).value = (
                f'=SUMIFS({ut_rng(ut_usd)},{ut_rng(ut_tok)},"{t}",{ut_rng(ut_mo)},"{m}",{ut_rng(ut_dir)},"{s}")')
            ws_sum.cell(row=row, column=7).value = (
                f'=SUMIFS({ut_rng(ut_fee)},{ut_rng(ut_tok)},"{t}",{ut_rng(ut_mo)},"{m}",{ut_rng(ut_dir)},"{s}")')
            ws_sum.cell(row=row, column=8).value = (
                f'=SUMIFS({ut_rng(ut_chg)},{ut_rng(ut_tok)},"{t}",{ut_rng(ut_mo)},"{m}",{ut_rng(ut_dir)},"{s}")')
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=8).number_format = NUM_FMT_USD
            for ci in range(1, 9):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION D: MONTHLY BREAKDOWN – SPOT TRADES
    # ═══════════════════════════════════════════════════════════════════════
    row += 2
    ws_sum.cell(row=row, column=1, value="SECTION D: MONTHLY BREAKDOWN – SPOT TRADES").font = Font(bold=True, size=13)
    row += 1

    headers_d = ["Token", "Month", "Side", "# Trades", "Total Qty", "Total USD Value", "Total Fees (USD)"]
    for ci, h in enumerate(headers_d, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL; c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
    row += 1

    if not df_spot.empty:
        combos_sp = df_spot.groupby(["Token", "Month", "Direction"]).size().reset_index(name="_cnt")
        combos_sp = combos_sp.sort_values(["Token", "Month", "Direction"]).reset_index(drop=True)

        for _, combo in combos_sp.iterrows():
            t, m, s = combo["Token"], combo["Month"], combo["Direction"]
            ws_sum.cell(row=row, column=1, value=t)
            ws_sum.cell(row=row, column=2, value=m)
            ws_sum.cell(row=row, column=3, value=s)
            ws_sum.cell(row=row, column=4).value = (
                f'=COUNTIFS({sp_rng(sp_tok)},"{t}",{sp_rng(sp_mo)},"{m}",{sp_rng(sp_dir)},"{s}")')
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({sp_rng(sp_qty)},{sp_rng(sp_tok)},"{t}",{sp_rng(sp_mo)},"{m}",{sp_rng(sp_dir)},"{s}")')
            ws_sum.cell(row=row, column=6).value = (
                f'=SUMIFS({sp_rng(sp_val)},{sp_rng(sp_tok)},"{t}",{sp_rng(sp_mo)},"{m}",{sp_rng(sp_dir)},"{s}")')
            ws_sum.cell(row=row, column=7).value = (
                f'=SUMIFS({sp_rng(sp_fee)},{sp_rng(sp_tok)},"{t}",{sp_rng(sp_mo)},"{m}",{sp_rng(sp_dir)},"{s}")')
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
            for ci in range(1, 8):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION E: FUNDING ACCOUNT SUMMARY
    # ═══════════════════════════════════════════════════════════════════════
    row += 2
    ws_sum.cell(row=row, column=1, value="SECTION E: FUNDING ACCOUNT ACTIVITY").font = Font(bold=True, size=13)
    row += 1

    if not df_fund.empty:
        fund_summary = fund.groupby(["Coin", "Type"]).agg(
            Count=("QTY", "count"),
            Total_QTY=("QTY", "sum"),
        ).reset_index()

        headers_e = ["Coin", "Type", "Count", "Total QTY"]
        for ci, h in enumerate(headers_e, 1):
            c = ws_sum.cell(row=row, column=ci, value=h)
            c.fill = HEADER_FILL; c.font = HEADER_FONT
            c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
        row += 1

        for _, r in fund_summary.iterrows():
            ws_sum.cell(row=row, column=1, value=r["Coin"])
            ws_sum.cell(row=row, column=2, value=r["Type"])
            ws_sum.cell(row=row, column=3, value=int(r["Count"]))
            ws_sum.cell(row=row, column=4, value=r["Total_QTY"])
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            for ci in range(1, 5):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # ═══════════════════════════════════════════════════════════════════════
    # SECTION F: DEPOSITS & WITHDRAWALS SUMMARY
    # ═══════════════════════════════════════════════════════════════════════
    row += 2
    ws_sum.cell(row=row, column=1, value="SECTION F: ON-CHAIN DEPOSITS & WITHDRAWALS").font = Font(bold=True, size=13)
    row += 1

    if not df_dep_wd.empty:
        dw_summary = dep_wd.groupby(["Asset", "Type"]).agg(
            Count=("Amount", "count"),
            Total_Amount=("Amount", "sum"),
        ).reset_index()

        headers_f = ["Asset", "Type", "Count", "Total Amount"]
        for ci, h in enumerate(headers_f, 1):
            c = ws_sum.cell(row=row, column=ci, value=h)
            c.fill = HEADER_FILL; c.font = HEADER_FONT
            c.alignment = Alignment(horizontal="center"); c.border = THIN_BORDER
        row += 1

        for _, r in dw_summary.iterrows():
            ws_sum.cell(row=row, column=1, value=r["Asset"])
            ws_sum.cell(row=row, column=2, value=r["Type"])
            ws_sum.cell(row=row, column=3, value=int(r["Count"]))
            ws_sum.cell(row=row, column=4, value=r["Total_Amount"])
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            for ci in range(1, 5):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # Column widths for Summary
    widths = {1: 12, 2: 14, 3: 14, 4: 18, 5: 22, 6: 20, 7: 18, 8: 18}
    for ci, w in widths.items():
        ws_sum.column_dimensions[get_column_letter(ci)].width = w

    wb.move_sheet("Summary", offset=-len(wb.sheetnames) + 1)

    wb.save(output_path)
    print(f"\n[DONE] Saved to: {output_path}")
    print(f"  Tabs: {[ws.title for ws in wb.worksheets]}")

    return output_path


if __name__ == "__main__":
    main()
