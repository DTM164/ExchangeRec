"""
Build OKX DMM Audit Report – Comprehensive trace of all DMM spot trade
activity (ALGO-USDT) with formulaic Summary tab.

Output: Excel workbook with:
  - Summary tab (FORMULAIC – every number is SUMIFS/COUNTIFS to source tabs)
  - All_Trades tab (spot trades only, one row per fill)
  - Transfers tab (transfer in/out activity)
  - Pricing_Data tab (daily close prices for ALGO in USD)
"""

import sys, io, os, json, time, argparse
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

OUTPUT_DIR = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\OKX\DMM Activity")

EXTRACT_DIR = Path(r"c:\Users\DanPeterson\Downloads\OKX_DMM_Extract")
SUBFOLDER = "NDY2NzY1ODI=~2025-01-01~2026-01-01~UTC+8~22f825e4dbd68d68ad30a81c0863ece8_UnifiedBillHistory"

SOURCE_FILES = [
    EXTRACT_DIR / SUBFOLDER / "OKX Trading History_2025-01-01~2026-01-01~UTC+8~22f825e4dbd68d68ad30a81c0863ece8.csv",
    EXTRACT_DIR / SUBFOLDER / "OKX Trading History_2025-01-01~2026-01-01~UTC+8~22f825e4dbd68d68ad30a81c0863ece8_2.csv",
]

SOURCE_ZIP = Path(
    r"c:\Users\DanPeterson\Downloads"
    r"\NDY2NzY1ODI=_OKX Trading History_2025-01-01~2026-01-01~UTC+8~22f825e4dbd68d68ad30a81c0863ece8.zip"
)

TOKENS = ["ALGO"]

# ── formatting ─────────────────────────────────────────────────────────────
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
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


# ── main ───────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Build OKX DMM Audit Report")
    parser.add_argument("--output", default=None, help="Output file path")
    args = parser.parse_args()

    # ── load and combine all source CSVs ───────────────────────────────
    print("[Loading OKX CSVs] ...")
    all_dfs = []
    for f in SOURCE_FILES:
        if not f.exists():
            print(f"  [WARN] File not found: {f}")
            continue
        df = pd.read_csv(
            f, encoding="utf-8-sig", skiprows=1, low_memory=False,
            dtype={"id": str, "Order id": str},
        )
        # Clean BOM from id column name
        df.columns = [c.replace("\ufeff", "").strip() for c in df.columns]
        df["Source_File"] = f.name
        all_dfs.append(df)
        print(f"  {f.name}: {len(df)} rows")

    if not all_dfs:
        print("[ERROR] No source files found")
        return

    combined = pd.concat(all_dfs, ignore_index=True)
    print(f"  Combined: {len(combined)} rows")

    # ── parse and enrich ───────────────────────────────────────────────
    combined["Datetime"] = pd.to_datetime(combined["Time"], format="mixed", dayfirst=False)
    combined["Date"] = combined["Datetime"].dt.strftime("%Y-%m-%d")
    combined["Month"] = combined["Datetime"].dt.strftime("%Y-%m")

    # Extract token from Symbol (ALGO-USDT -> ALGO)
    combined["Token"] = combined["Symbol"].fillna("").str.split("-").str[0]
    combined.loc[combined["Token"] == "", "Token"] = combined.loc[combined["Token"] == "", "Balance Unit"]

    # Numeric conversions
    for col in ["Amount", "Filled Price", "Fee", "Balance Change", "Balance", "PnL"]:
        combined[col] = pd.to_numeric(combined[col], errors="coerce").fillna(0)

    # Compute USD value for spot trades:
    # For ALGO side (Balance Unit == ALGO): USD = Amount * Filled Price
    # For USDT side (Balance Unit == USDT): USD = abs(Balance Change)
    combined["USD_Value"] = 0.0
    algo_mask = (combined["Balance Unit"] == "ALGO") & (combined["Trade Type"] == "Spot")
    usdt_mask = (combined["Balance Unit"] == "USDT") & (combined["Trade Type"] == "Spot")
    combined.loc[algo_mask, "USD_Value"] = combined.loc[algo_mask, "Amount"] * combined.loc[algo_mask, "Filled Price"]
    combined.loc[usdt_mask, "USD_Value"] = combined.loc[usdt_mask, "Balance Change"].abs()

    # For transfers, USD value from Balance Change (USDT side) or Amount * price (ALGO side)
    xfer_usdt = (combined["Balance Unit"] == "USDT") & (combined["Trade Type"] == "Transfer")
    xfer_algo = (combined["Balance Unit"] == "ALGO") & (combined["Trade Type"] == "Transfer")
    combined.loc[xfer_usdt, "USD_Value"] = combined.loc[xfer_usdt, "Balance Change"].abs()

    # Fee in USD: if Fee Unit is USDT, fee is already USD; if ALGO, multiply by price
    combined["Fee_USD"] = 0.0
    fee_usdt = combined["Fee Unit"] == "USDT"
    fee_algo = combined["Fee Unit"] == "ALGO"
    combined.loc[fee_usdt, "Fee_USD"] = combined.loc[fee_usdt, "Fee"].abs()
    combined.loc[fee_algo, "Fee_USD"] = combined.loc[fee_algo, "Fee"].abs() * combined.loc[fee_algo, "Filled Price"]

    # Sort by datetime
    combined = combined.sort_values("Datetime").reset_index(drop=True)

    # ── Split into Spot Trades and Transfers ─────────────────────────
    spot_mask = combined["Trade Type"] == "Spot"
    xfer_mask = combined["Trade Type"] == "Transfer"

    df_spot = combined[spot_mask].copy()
    df_xfer = combined[xfer_mask].copy()

    # For the trades tab, we want one consolidated row per fill rather than
    # separate ALGO/USDT rows. Group by Order id + Time to merge the two sides.
    # The ALGO-side row has the ALGO quantity; the USDT-side row has the USDT amount.
    # We'll keep both sides as separate rows (auditors need full detail) but add
    # a "Side" column to make it clear.
    df_spot["Side"] = df_spot["Action"]  # Buy / Sell

    spot_out_cols = [
        "id", "Order id", "Month", "Date", "Time", "Symbol", "Side",
        "Amount", "Trading Unit", "Filled Price",
        "Balance Change", "Balance", "Balance Unit",
        "Fee", "Fee Unit", "Fee_USD", "USD_Value", "Source_File",
    ]
    df_spot_out = df_spot[spot_out_cols].copy()
    df_spot_out.rename(columns={"id": "Bill_ID", "Order id": "Order_ID"}, inplace=True)

    xfer_out_cols = [
        "id", "Order id", "Month", "Date", "Time", "Action",
        "Balance Change", "Balance", "Balance Unit", "USD_Value", "Source_File",
    ]
    df_xfer_out = df_xfer[xfer_out_cols].copy()
    df_xfer_out.rename(columns={"id": "Bill_ID", "Order id": "Order_ID"}, inplace=True)

    print(f"\n=== OKX DMM Data ===")
    print(f"  Total rows: {len(combined)}")
    print(f"  Spot trades: {len(df_spot_out)} rows")
    print(f"  Transfers: {len(df_xfer_out)} rows")
    for side in ["Buy", "Sell"]:
        cnt = len(df_spot_out[df_spot_out["Side"] == side])
        print(f"    {side}: {cnt}")
    print(f"  Months: {sorted(combined['Month'].unique())}")

    # ── fetch pricing ──────────────────────────────────────────────────
    start_date = datetime(2025, 6, 1)
    end_date = datetime(2025, 10, 31)
    price_data = fetch_daily_prices_binance(TOKENS, start_date, end_date)

    all_dates = pd.date_range(start_date, end_date, freq="D")
    pricing_rows = []
    for d in all_dates:
        ds = d.strftime("%Y-%m-%d")
        row_data = {"Date": ds}
        for tok in TOKENS:
            row_data[f"{tok}_USD"] = price_data.get(tok, {}).get(ds, None)
        pricing_rows.append(row_data)
    df_prices = pd.DataFrame(pricing_rows)

    # ── write Excel ────────────────────────────────────────────────────
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = args.output or str(OUTPUT_DIR / f"OKX_DMM_Audit_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print(f"\n[Writing Excel] {output_path}")

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Summary"

    # Write Spot_Trades tab
    ws_trades = wb.create_sheet("Spot_Trades")
    trades_hdr = 1
    trades_end = write_df_to_sheet(ws_trades, df_spot_out, start_row=trades_hdr, num_fmt_map={
        "Filled Price": NUM_FMT_PRICE,
        "Amount": NUM_FMT_QTY,
        "Balance Change": NUM_FMT_QTY,
        "Balance": NUM_FMT_QTY,
        "Fee": NUM_FMT_PRICE,
        "Fee_USD": NUM_FMT_USD,
        "USD_Value": NUM_FMT_USD,
    })
    trades_last = trades_end - 1
    print(f"  Spot_Trades: {len(df_spot_out)} rows")

    # Write Transfers tab
    ws_xfer = wb.create_sheet("Transfers")
    xfer_hdr = 1
    xfer_end = write_df_to_sheet(ws_xfer, df_xfer_out, start_row=xfer_hdr, num_fmt_map={
        "Balance Change": NUM_FMT_QTY,
        "Balance": NUM_FMT_QTY,
        "USD_Value": NUM_FMT_USD,
    })
    xfer_last = xfer_end - 1
    print(f"  Transfers: {len(df_xfer_out)} rows")

    # Pricing tab
    ws_price = wb.create_sheet("Pricing_Data")
    if not df_prices.empty:
        write_df_to_sheet(ws_price, df_prices, num_fmt_map={
            "ALGO_USD": NUM_FMT_PRICE,
        })
        print(f"  Pricing_Data: {len(df_prices)} rows")

    # ── Build formulaic Summary ────────────────────────────────────────
    print("  Building formulaic Summary tab ...")

    # Column letters for Spot_Trades
    st_side = _col_letter(df_spot_out, "Side")
    st_bu = _col_letter(df_spot_out, "Balance Unit")
    st_amt = _col_letter(df_spot_out, "Amount")
    st_bc = _col_letter(df_spot_out, "Balance Change")
    st_usd = _col_letter(df_spot_out, "USD_Value")
    st_fee = _col_letter(df_spot_out, "Fee_USD")
    st_month = _col_letter(df_spot_out, "Month")
    st_fp = _col_letter(df_spot_out, "Filled Price")

    sp_rng = lambda c: f"Spot_Trades!{c}${trades_hdr+1}:{c}${trades_last}"

    # Column letters for Transfers
    xf_action = _col_letter(df_xfer_out, "Action")
    xf_bu = _col_letter(df_xfer_out, "Balance Unit")
    xf_bc = _col_letter(df_xfer_out, "Balance Change")
    xf_usd = _col_letter(df_xfer_out, "USD_Value")
    xf_month = _col_letter(df_xfer_out, "Month")

    xf_rng = lambda c: f"Transfers!{c}${xfer_hdr+1}:{c}${xfer_last}"

    row = 1
    ws_sum.cell(row=row, column=1, value="OKX DMM Audit Report").font = Font(bold=True, size=14)
    row += 1
    ws_sum.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}").font = Font(size=10, italic=True)
    row += 1
    ws_sum.cell(row=row, column=1, value="UID: 511603865427317172 (Sub Account)").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="Instrument: ALGO-USDT Spot").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="Period: Jun 2025 - Oct 2025").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="All numbers are FORMULAS referencing Spot_Trades and Transfers tabs").font = Font(size=10, italic=True, color="FF0000")
    row += 2

    # ── GRAND TOTALS: SPOT TRADES ─────────────────────────────────────
    ws_sum.cell(row=row, column=1, value="SPOT TRADE TOTALS").font = Font(bold=True, size=13)
    row += 1

    headers = ["Side", "Balance Unit", "# Fills", "Total Amount", "Total USD Value", "Total Fees (USD)", "Avg Fill Price"]
    for ci, h in enumerate(headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    for side in ["Buy", "Sell"]:
        for bu in ["ALGO", "USDT"]:
            ws_sum.cell(row=row, column=1, value=side)
            ws_sum.cell(row=row, column=2, value=bu)
            ws_sum.cell(row=row, column=3).value = (
                f'=COUNTIFS({sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=4).value = (
                f'=SUMIFS({sp_rng(st_amt)},{sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({sp_rng(st_usd)},{sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=6).value = (
                f'=SUMIFS({sp_rng(st_fee)},{sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}")'
            )
            # Avg fill price = SUMIFS(USD_Value) / SUMIFS(Amount) where Amount > 0
            ws_sum.cell(row=row, column=7).value = (
                f'=IFERROR(SUMIFS({sp_rng(st_usd)},{sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}")'
                f'/SUMIFS({sp_rng(st_amt)},{sp_rng(st_side)},"{side}",{sp_rng(st_bu)},"{bu}"),0)'
            )
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=7).number_format = NUM_FMT_PRICE
            for ci in range(1, 8):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1
    row += 1

    # ── GRAND TOTALS: TRANSFERS ───────────────────────────────────────
    ws_sum.cell(row=row, column=1, value="TRANSFER TOTALS").font = Font(bold=True, size=13)
    row += 1

    xfer_headers = ["Action", "Balance Unit", "# Transfers", "Total Balance Change", "Total USD Value"]
    for ci, h in enumerate(xfer_headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    for action in ["Transfer in", "Transfer out"]:
        for bu in ["ALGO", "USDT"]:
            ws_sum.cell(row=row, column=1, value=action)
            ws_sum.cell(row=row, column=2, value=bu)
            ws_sum.cell(row=row, column=3).value = (
                f'=COUNTIFS({xf_rng(xf_action)},"{action}",{xf_rng(xf_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=4).value = (
                f'=SUMIFS({xf_rng(xf_bc)},{xf_rng(xf_action)},"{action}",{xf_rng(xf_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({xf_rng(xf_usd)},{xf_rng(xf_action)},"{action}",{xf_rng(xf_bu)},"{bu}")'
            )
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            for ci in range(1, 6):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1
    row += 2

    # ── MONTHLY SPOT BREAKDOWN ────────────────────────────────────────
    ws_sum.cell(row=row, column=1, value="MONTHLY SPOT BREAKDOWN").font = Font(bold=True, size=13)
    row += 1

    mo_headers = ["Month", "Side", "Balance Unit", "# Fills", "Total Amount", "Total USD Value", "Total Fees (USD)"]
    for ci, h in enumerate(mo_headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    combos = (
        df_spot_out.groupby(["Month", "Side", "Balance Unit"])
        .size().reset_index(name="_cnt")
        .sort_values(["Month", "Side", "Balance Unit"])
        .reset_index(drop=True)
    )

    for _, combo in combos.iterrows():
        mo_val = combo["Month"]
        side_val = combo["Side"]
        bu_val = combo["Balance Unit"]
        ws_sum.cell(row=row, column=1, value=mo_val)
        ws_sum.cell(row=row, column=2, value=side_val)
        ws_sum.cell(row=row, column=3, value=bu_val)
        ws_sum.cell(row=row, column=4).value = (
            f'=COUNTIFS({sp_rng(st_month)},"{mo_val}",'
            f'{sp_rng(st_side)},"{side_val}",'
            f'{sp_rng(st_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=5).value = (
            f'=SUMIFS({sp_rng(st_amt)},{sp_rng(st_month)},"{mo_val}",'
            f'{sp_rng(st_side)},"{side_val}",'
            f'{sp_rng(st_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=6).value = (
            f'=SUMIFS({sp_rng(st_usd)},{sp_rng(st_month)},"{mo_val}",'
            f'{sp_rng(st_side)},"{side_val}",'
            f'{sp_rng(st_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=7).value = (
            f'=SUMIFS({sp_rng(st_fee)},{sp_rng(st_month)},"{mo_val}",'
            f'{sp_rng(st_side)},"{side_val}",'
            f'{sp_rng(st_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
        for ci in range(1, 8):
            ws_sum.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

    row += 1

    # ── MONTHLY TRANSFER BREAKDOWN ────────────────────────────────────
    ws_sum.cell(row=row, column=1, value="MONTHLY TRANSFER BREAKDOWN").font = Font(bold=True, size=13)
    row += 1

    xf_mo_headers = ["Month", "Action", "Balance Unit", "# Transfers", "Total Balance Change", "Total USD Value"]
    for ci, h in enumerate(xf_mo_headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    xfer_combos = (
        df_xfer_out.groupby(["Month", "Action", "Balance Unit"])
        .size().reset_index(name="_cnt")
        .sort_values(["Month", "Action", "Balance Unit"])
        .reset_index(drop=True)
    )

    for _, combo in xfer_combos.iterrows():
        mo_val = combo["Month"]
        act_val = combo["Action"]
        bu_val = combo["Balance Unit"]
        ws_sum.cell(row=row, column=1, value=mo_val)
        ws_sum.cell(row=row, column=2, value=act_val)
        ws_sum.cell(row=row, column=3, value=bu_val)
        ws_sum.cell(row=row, column=4).value = (
            f'=COUNTIFS({xf_rng(xf_month)},"{mo_val}",'
            f'{xf_rng(xf_action)},"{act_val}",'
            f'{xf_rng(xf_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=5).value = (
            f'=SUMIFS({xf_rng(xf_bc)},{xf_rng(xf_month)},"{mo_val}",'
            f'{xf_rng(xf_action)},"{act_val}",'
            f'{xf_rng(xf_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=6).value = (
            f'=SUMIFS({xf_rng(xf_usd)},{xf_rng(xf_month)},"{mo_val}",'
            f'{xf_rng(xf_action)},"{act_val}",'
            f'{xf_rng(xf_bu)},"{bu_val}")'
        )
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7):
            ws_sum.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

    # Column widths
    widths = {1: 14, 2: 16, 3: 14, 4: 14, 5: 22, 6: 20, 7: 18}
    for ci, w in widths.items():
        ws_sum.column_dimensions[get_column_letter(ci)].width = w

    # Move Summary to first position
    wb.move_sheet("Summary", offset=-len(wb.sheetnames) + 1)

    wb.save(output_path)
    print(f"\n[DONE] Saved to: {output_path}")
    print(f"  Tabs: {[ws.title for ws in wb.worksheets]}")

    return output_path


if __name__ == "__main__":
    main()
