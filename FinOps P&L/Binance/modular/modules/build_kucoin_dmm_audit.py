"""
Build KuCoin DMM Audit Report – Comprehensive trace of all DMM spot trade
activity (ROOT-USDT, LMR-USDT) with formulaic Summary tab.

Output: Excel workbook with:
  - Summary tab (FORMULAIC – every number is SUMIFS/COUNTIFS to source tabs)
  - Spot_Fills tab (order-splitting level fills)
  - Spot_Orders tab (order-level aggregation)
  - Deposits tab
  - Withdrawals tab
  - Funding_Transfers tab
  - Pricing_Data tab (daily close prices for ROOT and LMR)
  - Asset_Snapshots tab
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

OUTPUT_DIR = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\KuCoin\DMM Activity")

EXTRACT_DIR = Path(r"c:\Users\DanPeterson\Downloads\KuCoin_DMM_Extract")

SOURCE_ZIP = Path(r"c:\Users\DanPeterson\Downloads\BillingHistory20260310_27429781.zip")

TOKENS = ["ROOT", "LMR"]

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
    parser = argparse.ArgumentParser(description="Build KuCoin DMM Audit Report")
    parser.add_argument("--output", default=None, help="Output file path")
    args = parser.parse_args()

    # ── load source CSVs ───────────────────────────────────────────────
    print("[Loading KuCoin CSVs] ...")

    # Spot fills (order-splitting granularity)
    fills_path = EXTRACT_DIR / "Spot Orders_Filled Orders (Show Order-Splitting).csv"
    df_fills = pd.read_csv(fills_path, encoding="utf-8-sig", low_memory=False,
                           dtype={"Order ID": str})
    print(f"  Spot Fills: {len(df_fills)} rows")

    # Spot orders (order-level)
    orders_path = EXTRACT_DIR / "Spot Orders_Filled Orders.csv"
    df_orders = pd.read_csv(orders_path, encoding="utf-8-sig", low_memory=False,
                            dtype={"Order ID": str})
    print(f"  Spot Orders: {len(df_orders)} rows")

    # Deposits
    dep_path = EXTRACT_DIR / "Deposit_Withdrawal History_Deposit History.csv"
    df_dep = pd.read_csv(dep_path, encoding="utf-8-sig", low_memory=False)
    print(f"  Deposits: {len(df_dep)} rows")

    # Withdrawals
    wd_path = EXTRACT_DIR / "Deposit_Withdrawal History_Withdrawal History.csv"
    df_wd = pd.read_csv(wd_path, encoding="utf-8-sig", low_memory=False)
    print(f"  Withdrawals: {len(df_wd)} rows")

    # Funding account transfers
    fund_path = EXTRACT_DIR / "Account History_Funding Account.csv"
    df_fund = pd.read_csv(fund_path, encoding="utf-8-sig", low_memory=False)
    print(f"  Funding Transfers: {len(df_fund)} rows")

    # Asset snapshots
    snap_path = EXTRACT_DIR / "Others_Asset Snapshots.csv"
    df_snap = pd.read_csv(snap_path, encoding="utf-8-sig", low_memory=False)
    print(f"  Asset Snapshots: {len(df_snap)} rows")

    # ── enrich spot fills ──────────────────────────────────────────────
    df_fills["Datetime"] = pd.to_datetime(df_fills["Filled Time(UTC)"], format="mixed", dayfirst=False)
    df_fills["Date"] = df_fills["Datetime"].dt.strftime("%Y-%m-%d")
    df_fills["Month"] = df_fills["Datetime"].dt.strftime("%Y-%m")
    df_fills["Token"] = df_fills["Symbol"].str.split("-").str[0]

    for col in ["Avg. Filled Price", "Filled Amount", "Filled Volume", "Filled Volume (USDT)", "Fee"]:
        df_fills[col] = pd.to_numeric(df_fills[col], errors="coerce").fillna(0)

    # Sort
    df_fills = df_fills.sort_values("Datetime").reset_index(drop=True)

    # Prepare output columns
    fills_out_cols = [
        "Token", "Month", "Date", "Filled Time(UTC)", "Symbol", "Side",
        "Order Type", "Avg. Filled Price", "Filled Amount",
        "Filled Volume", "Filled Volume (USDT)",
        "Fee", "Fee Currency", "Maker/Taker", "Order ID",
    ]
    df_fills_out = df_fills[fills_out_cols].copy()

    # Enrich spot orders similarly
    df_orders["Datetime"] = pd.to_datetime(df_orders["Filled Time(UTC)"], format="mixed", dayfirst=False)
    df_orders["Date"] = df_orders["Datetime"].dt.strftime("%Y-%m-%d")
    df_orders["Month"] = df_orders["Datetime"].dt.strftime("%Y-%m")
    df_orders["Token"] = df_orders["Symbol"].str.split("-").str[0]

    for col in ["Avg. Filled Price", "Filled Amount", "Filled Volume", "Filled Volume (USDT)", "Fee"]:
        df_orders[col] = pd.to_numeric(df_orders[col], errors="coerce").fillna(0)

    df_orders = df_orders.sort_values("Datetime").reset_index(drop=True)

    orders_out_cols = [
        "Token", "Month", "Date", "Order Time(UTC)", "Filled Time(UTC)", "Symbol", "Side",
        "Order Type", "Order Price", "Order Amount",
        "Avg. Filled Price", "Filled Amount",
        "Filled Volume", "Filled Volume (USDT)",
        "Fee", "Fee Currency", "Status", "Order ID",
    ]
    df_orders_out = df_orders[orders_out_cols].copy()

    print(f"\n=== KuCoin DMM Data ===")
    print(f"  Spot fills: {len(df_fills_out)}")
    for tok in TOKENS:
        sub = df_fills_out[df_fills_out["Token"] == tok]
        sells = sub[sub["Side"] == "SELL"]
        buys = sub[sub["Side"] == "BUY"]
        print(f"    {tok}: {len(sells)} sells, {len(buys)} buys")
    print(f"  Months: {sorted(df_fills_out['Month'].unique())}")

    # ── fetch pricing ──────────────────────────────────────────────────
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2025, 5, 31)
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
    output_path = args.output or str(OUTPUT_DIR / f"KuCoin_DMM_Audit_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print(f"\n[Writing Excel] {output_path}")

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Summary"

    # Spot_Fills tab
    ws_fills = wb.create_sheet("Spot_Fills")
    fills_hdr = 1
    fills_end = write_df_to_sheet(ws_fills, df_fills_out, start_row=fills_hdr, num_fmt_map={
        "Avg. Filled Price": NUM_FMT_PRICE,
        "Filled Amount": NUM_FMT_QTY,
        "Filled Volume": NUM_FMT_USD,
        "Filled Volume (USDT)": NUM_FMT_USD,
        "Fee": NUM_FMT_USD,
    })
    fills_last = fills_end - 1
    print(f"  Spot_Fills: {len(df_fills_out)} rows")

    # Spot_Orders tab
    ws_orders = wb.create_sheet("Spot_Orders")
    orders_hdr = 1
    orders_end = write_df_to_sheet(ws_orders, df_orders_out, start_row=orders_hdr, num_fmt_map={
        "Order Price": NUM_FMT_PRICE,
        "Order Amount": NUM_FMT_QTY,
        "Avg. Filled Price": NUM_FMT_PRICE,
        "Filled Amount": NUM_FMT_QTY,
        "Filled Volume": NUM_FMT_USD,
        "Filled Volume (USDT)": NUM_FMT_USD,
        "Fee": NUM_FMT_USD,
    })
    print(f"  Spot_Orders: {len(df_orders_out)} rows")

    # Deposits tab
    ws_dep = wb.create_sheet("Deposits")
    write_df_to_sheet(ws_dep, df_dep, num_fmt_map={"Amount": NUM_FMT_QTY, "Fee": NUM_FMT_USD})
    print(f"  Deposits: {len(df_dep)} rows")

    # Withdrawals tab
    ws_wd = wb.create_sheet("Withdrawals")
    write_df_to_sheet(ws_wd, df_wd, num_fmt_map={"Amount": NUM_FMT_QTY, "Fee": NUM_FMT_USD})
    print(f"  Withdrawals: {len(df_wd)} rows")

    # Funding_Transfers tab
    ws_fund = wb.create_sheet("Funding_Transfers")
    write_df_to_sheet(ws_fund, df_fund, num_fmt_map={"Amount": NUM_FMT_QTY, "Fee": NUM_FMT_USD})
    print(f"  Funding_Transfers: {len(df_fund)} rows")

    # Pricing tab
    ws_price = wb.create_sheet("Pricing_Data")
    if not df_prices.empty:
        write_df_to_sheet(ws_price, df_prices, num_fmt_map={
            "ROOT_USD": NUM_FMT_PRICE, "LMR_USD": NUM_FMT_PRICE,
        })
        print(f"  Pricing_Data: {len(df_prices)} rows")

    # Asset_Snapshots tab
    ws_snap = wb.create_sheet("Asset_Snapshots")
    write_df_to_sheet(ws_snap, df_snap, num_fmt_map={
        "Amount": NUM_FMT_QTY, "Amount(USDT)": NUM_FMT_USD,
    })
    print(f"  Asset_Snapshots: {len(df_snap)} rows")

    # ── Build formulaic Summary ────────────────────────────────────────
    print("  Building formulaic Summary tab ...")

    sf_tok = _col_letter(df_fills_out, "Token")
    sf_side = _col_letter(df_fills_out, "Side")
    sf_amt = _col_letter(df_fills_out, "Filled Amount")
    sf_vol = _col_letter(df_fills_out, "Filled Volume")
    sf_vol_usdt = _col_letter(df_fills_out, "Filled Volume (USDT)")
    sf_fee = _col_letter(df_fills_out, "Fee")
    sf_month = _col_letter(df_fills_out, "Month")
    sf_mt = _col_letter(df_fills_out, "Maker/Taker")

    sf_rng = lambda c: f"Spot_Fills!{c}${fills_hdr+1}:{c}${fills_last}"

    row = 1
    ws_sum.cell(row=row, column=1, value="KuCoin DMM Audit Report").font = Font(bold=True, size=14)
    row += 1
    ws_sum.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}").font = Font(size=10, italic=True)
    row += 1
    ws_sum.cell(row=row, column=1, value="UID: 27429781 (Main) / 196532132 (Sub - DMMAccount1)").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="Instruments: ROOT-USDT, LMR-USDT Spot").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="Period: Jan 2025 - May 2025").font = Font(size=10)
    row += 1
    ws_sum.cell(row=row, column=1, value="All numbers are FORMULAS referencing Spot_Fills tab").font = Font(size=10, italic=True, color="FF0000")
    row += 2

    # ── GRAND TOTALS ──────────────────────────────────────────────────
    ws_sum.cell(row=row, column=1, value="SPOT FILL TOTALS").font = Font(bold=True, size=13)
    row += 1

    headers = ["Token", "Side", "# Fills", "Total Filled Qty", "Total Volume (USDT)", "Total Fees (USDT)", "Avg Fill Price"]
    for ci, h in enumerate(headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    for tok in TOKENS:
        for side in ["SELL", "BUY"]:
            ws_sum.cell(row=row, column=1, value=tok)
            ws_sum.cell(row=row, column=2, value=side)
            ws_sum.cell(row=row, column=3).value = (
                f'=COUNTIFS({sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}")'
            )
            ws_sum.cell(row=row, column=4).value = (
                f'=SUMIFS({sf_rng(sf_amt)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}")'
            )
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}")'
            )
            ws_sum.cell(row=row, column=6).value = (
                f'=SUMIFS({sf_rng(sf_fee)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}")'
            )
            ws_sum.cell(row=row, column=7).value = (
                f'=IFERROR(SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}")'
                f'/SUMIFS({sf_rng(sf_amt)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_side)},"{side}"),0)'
            )
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=7).number_format = NUM_FMT_PRICE
            for ci in range(1, 8):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

        # Net row
        ws_sum.cell(row=row, column=1, value=tok)
        ws_sum.cell(row=row, column=2, value="Net (All)").font = Font(bold=True)
        ws_sum.cell(row=row, column=3).value = f'=COUNTIFS({sf_rng(sf_tok)},"{tok}")'
        ws_sum.cell(row=row, column=4).value = f'=SUMIFS({sf_rng(sf_amt)},{sf_rng(sf_tok)},"{tok}")'
        ws_sum.cell(row=row, column=5).value = f'=SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok}")'
        ws_sum.cell(row=row, column=6).value = f'=SUMIFS({sf_rng(sf_fee)},{sf_rng(sf_tok)},"{tok}")'
        ws_sum.cell(row=row, column=7).value = (
            f'=IFERROR(SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok}")'
            f'/SUMIFS({sf_rng(sf_amt)},{sf_rng(sf_tok)},"{tok}"),0)'
        )
        ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=7).number_format = NUM_FMT_PRICE
        for ci in range(1, 8):
            c = ws_sum.cell(row=row, column=ci)
            c.border = THIN_BORDER
            c.font = Font(bold=True)
        row += 1
        row += 1

    # ── MAKER/TAKER BREAKDOWN ─────────────────────────────────────────
    row += 1
    ws_sum.cell(row=row, column=1, value="MAKER / TAKER BREAKDOWN").font = Font(bold=True, size=13)
    row += 1

    mt_headers = ["Token", "Maker/Taker", "# Fills", "Total Volume (USDT)", "Total Fees (USDT)"]
    for ci, h in enumerate(mt_headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    for tok in TOKENS:
        for mt in ["MAKER", "TAKER"]:
            ws_sum.cell(row=row, column=1, value=tok)
            ws_sum.cell(row=row, column=2, value=mt)
            ws_sum.cell(row=row, column=3).value = (
                f'=COUNTIFS({sf_rng(sf_tok)},"{tok}",{sf_rng(sf_mt)},"{mt}")'
            )
            ws_sum.cell(row=row, column=4).value = (
                f'=SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_mt)},"{mt}")'
            )
            ws_sum.cell(row=row, column=5).value = (
                f'=SUMIFS({sf_rng(sf_fee)},{sf_rng(sf_tok)},"{tok}",{sf_rng(sf_mt)},"{mt}")'
            )
            ws_sum.cell(row=row, column=3).number_format = NUM_FMT_INT
            ws_sum.cell(row=row, column=4).number_format = NUM_FMT_USD
            ws_sum.cell(row=row, column=5).number_format = NUM_FMT_USD
            for ci in range(1, 6):
                ws_sum.cell(row=row, column=ci).border = THIN_BORDER
            row += 1
    row += 1

    # ── MONTHLY BREAKDOWN ─────────────────────────────────────────────
    row += 1
    ws_sum.cell(row=row, column=1, value="MONTHLY SPOT BREAKDOWN").font = Font(bold=True, size=13)
    row += 1

    mo_headers = ["Token", "Month", "Side", "# Fills", "Total Filled Qty", "Total Volume (USDT)", "Total Fees (USDT)"]
    for ci, h in enumerate(mo_headers, 1):
        c = ws_sum.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    combos = (
        df_fills_out.groupby(["Token", "Month", "Side"])
        .size().reset_index(name="_cnt")
        .sort_values(["Token", "Month", "Side"])
        .reset_index(drop=True)
    )

    for _, combo in combos.iterrows():
        tok_val = combo["Token"]
        mo_val = combo["Month"]
        side_val = combo["Side"]
        ws_sum.cell(row=row, column=1, value=tok_val)
        ws_sum.cell(row=row, column=2, value=mo_val)
        ws_sum.cell(row=row, column=3, value=side_val)
        ws_sum.cell(row=row, column=4).value = (
            f'=COUNTIFS({sf_rng(sf_tok)},"{tok_val}",'
            f'{sf_rng(sf_month)},"{mo_val}",'
            f'{sf_rng(sf_side)},"{side_val}")'
        )
        ws_sum.cell(row=row, column=5).value = (
            f'=SUMIFS({sf_rng(sf_amt)},{sf_rng(sf_tok)},"{tok_val}",'
            f'{sf_rng(sf_month)},"{mo_val}",'
            f'{sf_rng(sf_side)},"{side_val}")'
        )
        ws_sum.cell(row=row, column=6).value = (
            f'=SUMIFS({sf_rng(sf_vol_usdt)},{sf_rng(sf_tok)},"{tok_val}",'
            f'{sf_rng(sf_month)},"{mo_val}",'
            f'{sf_rng(sf_side)},"{side_val}")'
        )
        ws_sum.cell(row=row, column=7).value = (
            f'=SUMIFS({sf_rng(sf_fee)},{sf_rng(sf_tok)},"{tok_val}",'
            f'{sf_rng(sf_month)},"{mo_val}",'
            f'{sf_rng(sf_side)},"{side_val}")'
        )
        ws_sum.cell(row=row, column=4).number_format = NUM_FMT_INT
        ws_sum.cell(row=row, column=5).number_format = NUM_FMT_QTY
        ws_sum.cell(row=row, column=6).number_format = NUM_FMT_USD
        ws_sum.cell(row=row, column=7).number_format = NUM_FMT_USD
        for ci in range(1, 8):
            ws_sum.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

    # Column widths
    widths = {1: 10, 2: 14, 3: 14, 4: 14, 5: 22, 6: 22, 7: 18}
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
