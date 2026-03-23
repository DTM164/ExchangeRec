"""
Build PYTH & LINK Audit Report – Comprehensive trace of all activity across
all Binance sub-accounts, Jan 2025 – Feb 2026.

Output: Excel workbook with:
  - Summary tab (FORMULAIC – every number is SUMIFS/COUNTIFS to source tabs)
  - Spot_Trades tab (raw spot fills for LINK/PYTH pairs)
  - UM_Trades tab (raw UM futures fills for LINK/PYTH pairs)
  - Transaction_Records tab (all tx-record rows where Coin = LINK or PYTH)
  - Deposits tab (crypto deposits of LINK or PYTH)
  - Transfers tab (internal transfers of LINK or PYTH)
  - Funding_Fees tab (funding fees on LINK/PYTH perps)
  - Pricing_Data tab (daily close prices for LINK and PYTH in USD)
  - Account_Mapping tab (UID → Account Name reference)
"""

import sys, io, os, json, glob, time, argparse
from pathlib import Path
from datetime import datetime, timedelta

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
from openpyxl.utils import get_column_letter

# ── paths ──────────────────────────────────────────────────────────────────
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"
API_CONFIG_PATH = SCRIPT_DIR.parent / "config" / "api_config.json"

BASE_2025 = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")
BASE_2026 = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL")
OUTPUT_DIR = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance")

MONTH_NAMES = {
    1: "01. January", 2: "02. February", 3: "03. March", 4: "04. April",
    5: "05. May", 6: "06. June", 7: "07. July", 8: "08. August",
    9: "09. September", 10: "10. October", 11: "11. November", 12: "12. December",
}

TOKENS = ["LINK", "PYTH"]
TOKEN_SYMBOLS_SPOT = [f"{t}USDT" for t in TOKENS] + [f"{t}BTC" for t in TOKENS] + [f"{t}USDC" for t in TOKENS] + [f"{t}FDUSD" for t in TOKENS]

# ── config ─────────────────────────────────────────────────────────────────
def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def load_account_mapping(cfg):
    return {str(k): v for k, v in cfg.get("account_mapping", {}).items()}

# ── month iteration ────────────────────────────────────────────────────────
def iter_months():
    months = []
    for m in range(1, 13):
        p = BASE_2025 / MONTH_NAMES[m]
        if p.is_dir():
            months.append((2025, m, p))
    for m in range(1, 13):
        p = BASE_2026 / MONTH_NAMES[m]
        if p.is_dir():
            months.append((2026, m, p))
    return months

# ── data extraction ────────────────────────────────────────────────────────
def _safe_read(path):
    try:
        return pd.read_csv(path, low_memory=False)
    except Exception as e:
        print(f"    [WARN] Could not read {path}: {e}")
        return pd.DataFrame()

def extract_spot_trades(raw_dir, year, month):
    path = raw_dir / "activity_trades_spot.csv"
    if not path.exists():
        return pd.DataFrame()
    df = _safe_read(path)
    if df.empty or "Symbol" not in df.columns:
        return pd.DataFrame()
    mask = pd.Series(False, index=df.index)
    for tok in TOKENS:
        mask |= df["Symbol"].astype(str).str.upper().str.contains(tok, na=False)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    return result

def extract_um_trades(raw_dir, year, month):
    path = raw_dir / "activity_trades_um.csv"
    if not path.exists():
        return pd.DataFrame()
    df = _safe_read(path)
    if df.empty or "Symbol" not in df.columns:
        return pd.DataFrame()
    mask = pd.Series(False, index=df.index)
    for tok in TOKENS:
        mask |= df["Symbol"].astype(str).str.upper().str.contains(tok, na=False)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    return result

def extract_transaction_records(raw_dir, year, month):
    candidates = list(raw_dir.glob("activity_transaction_records*.csv"))
    if not candidates:
        return pd.DataFrame()
    monthly = [c for c in candidates if f"{year}-{month:02d}" in c.name]
    path = monthly[0] if monthly else candidates[0]
    df = _safe_read(path)
    if df.empty or "Coin" not in df.columns:
        return pd.DataFrame()
    mask = df["Coin"].astype(str).str.upper().str.strip().isin(TOKENS)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    result["_source_file"] = path.name
    return result

def extract_deposits(raw_dir, year, month):
    path = raw_dir / "activity_deposits_crypto.csv"
    if not path.exists():
        return pd.DataFrame()
    df = _safe_read(path)
    if df.empty or "Asset" not in df.columns:
        return pd.DataFrame()
    mask = df["Asset"].astype(str).str.upper().str.strip().isin(TOKENS)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    return result

def extract_transfers(raw_dir, year, month):
    path = raw_dir / "activity_transfers.csv"
    if not path.exists():
        return pd.DataFrame()
    df = _safe_read(path)
    if df.empty or "Coin" not in df.columns:
        return pd.DataFrame()
    mask = df["Coin"].astype(str).str.upper().str.strip().isin(TOKENS)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    return result

def extract_funding_fees(raw_dir, year, month):
    path = raw_dir / "activity_funding_fees.csv"
    if not path.exists():
        return pd.DataFrame()
    df = _safe_read(path)
    if df.empty or "Symbol" not in df.columns:
        return pd.DataFrame()
    mask = pd.Series(False, index=df.index)
    for tok in TOKENS:
        mask |= df["Symbol"].astype(str).str.upper().str.contains(tok, na=False)
    result = df[mask].copy()
    result["_month"] = f"{year}-{month:02d}"
    return result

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

# ── Excel formatting helpers ───────────────────────────────────────────────
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
SECTION_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
SECTION_FONT = Font(bold=True, size=11, color="1F4E79")
TOKEN_FILL = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
TOKEN_FONT = Font(bold=True, size=12)
THIN_BORDER = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)
NUM_FMT_QTY = '#,##0.00000000'
NUM_FMT_USD = '#,##0.00'
NUM_FMT_PRICE = '#,##0.00000000'
NUM_FMT_INT = '#,##0'


def write_df_to_sheet(ws, df, start_row=1, num_fmt_map=None):
    """Write a DataFrame to a worksheet with formatting. Returns next empty row."""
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
    """Get Excel column letter for a DataFrame column name (1-indexed from A)."""
    idx = list(df.columns).index(col_name) + 1
    return get_column_letter(idx)


# ── build formulaic summary ────────────────────────────────────────────────
def build_summary_sheet(wb, ws, df_spot, df_um, df_tx, df_dep, df_xfer, df_fund,
                        spot_hdr, um_hdr, tx_hdr, dep_hdr, xfer_hdr, fund_hdr,
                        spot_last, um_last, tx_last, dep_last, xfer_last, fund_last,
                        months_list):
    """
    Build Summary tab where EVERY number is a SUMIFS/COUNTIFS formula
    referencing the raw data tabs.

    Layout:
      Section 1: Grand Totals per token (Spot Sells/Buys, UM Sells/Buys, Deposits, Transfers, Funding)
      Section 2: Monthly breakdown per token × account × side (Spot)
      Section 3: Monthly breakdown per token × account × side (UM Futures)
      Section 4: Monthly breakdown per token × account × operation (Transaction Records)
    """

    # Column references for each source tab (1-indexed, header row is row N, data starts N+1)
    # Spot_Trades columns: Token, Side, Quantity, USD_Value, Fee, Account_Name
    spot_token_col = _col_letter(df_spot, "Token") if not df_spot.empty else "A"
    spot_side_col = _col_letter(df_spot, "Side") if not df_spot.empty else "A"
    spot_qty_col = _col_letter(df_spot, "Quantity") if not df_spot.empty else "A"
    spot_usd_col = _col_letter(df_spot, "USD_Value") if not df_spot.empty else "A"
    spot_fee_col = _col_letter(df_spot, "Fee") if not df_spot.empty else "A"
    spot_acct_col = _col_letter(df_spot, "Account_Name") if not df_spot.empty else "A"
    spot_month_col = _col_letter(df_spot, "Month") if not df_spot.empty and "Month" in df_spot.columns else "A"

    um_token_col = _col_letter(df_um, "Token") if not df_um.empty else "A"
    um_side_col = _col_letter(df_um, "Side") if not df_um.empty else "A"
    um_qty_col = _col_letter(df_um, "Quantity") if not df_um.empty else "A"
    um_usd_col = _col_letter(df_um, "USD_Value") if not df_um.empty else "A"
    um_fee_col = _col_letter(df_um, "Fee") if not df_um.empty else "A"
    um_acct_col = _col_letter(df_um, "Account_Name") if not df_um.empty else "A"
    um_month_col = _col_letter(df_um, "Month") if not df_um.empty and "Month" in df_um.columns else "A"

    tx_token_col = _col_letter(df_tx, "Token") if not df_tx.empty else "A"
    tx_op_col = _col_letter(df_tx, "Operation") if not df_tx.empty and "Operation" in df_tx.columns else "A"
    tx_change_col = _col_letter(df_tx, "Change") if not df_tx.empty else "A"
    tx_acct_col = _col_letter(df_tx, "Account_Name") if not df_tx.empty else "A"
    tx_month_col = _col_letter(df_tx, "Month") if not df_tx.empty and "Month" in df_tx.columns else "A"

    dep_token_col = _col_letter(df_dep, "Token") if not df_dep.empty else "A"
    dep_qty_col = _col_letter(df_dep, "Transfer Amount") if not df_dep.empty and "Transfer Amount" in df_dep.columns else "A"
    dep_acct_col = _col_letter(df_dep, "Account_Name") if not df_dep.empty else "A"
    dep_month_col = _col_letter(df_dep, "Month") if not df_dep.empty and "Month" in df_dep.columns else "A"

    xfer_token_col = _col_letter(df_xfer, "Token") if not df_xfer.empty else "A"
    xfer_qty_col = _col_letter(df_xfer, "Amount") if not df_xfer.empty and "Amount" in df_xfer.columns else "A"
    xfer_acct_col = _col_letter(df_xfer, "Account_Name") if not df_xfer.empty else "A"
    xfer_month_col = _col_letter(df_xfer, "Month") if not df_xfer.empty and "Month" in df_xfer.columns else "A"

    fund_token_col = _col_letter(df_fund, "Token") if not df_fund.empty else "A"
    fund_fee_col = _col_letter(df_fund, "Funding Fee") if not df_fund.empty and "Funding Fee" in df_fund.columns else "A"
    fund_acct_col = _col_letter(df_fund, "Account_Name") if not df_fund.empty else "A"
    fund_month_col = _col_letter(df_fund, "Month") if not df_fund.empty and "Month" in df_fund.columns else "A"

    # Data ranges (e.g. "Spot_Trades!A2:A526")
    sp_rng = lambda c: f"Spot_Trades!{c}${spot_hdr+1}:{c}${spot_last}"
    um_rng = lambda c: f"UM_Trades!{c}${um_hdr+1}:{c}${um_last}"
    tx_rng = lambda c: f"Transaction_Records!{c}${tx_hdr+1}:{c}${tx_last}"
    dp_rng = lambda c: f"Deposits!{c}${dep_hdr+1}:{c}${dep_last}"
    xf_rng = lambda c: f"Transfers!{c}${xfer_hdr+1}:{c}${xfer_last}"
    ff_rng = lambda c: f"Funding_Fees!{c}${fund_hdr+1}:{c}${fund_last}"

    row = 1
    ws.cell(row=row, column=1, value="PYTH & LINK Audit Report – Binance").font = Font(bold=True, size=14)
    row += 1
    ws.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}").font = Font(size=10, italic=True)
    row += 1
    ws.cell(row=row, column=1, value=f"Period: Jan 2025 – Feb 2026 ({len(months_list)} months)").font = Font(size=10)
    row += 1
    ws.cell(row=row, column=1, value="All numbers are FORMULAS referencing source data tabs").font = Font(size=10, italic=True, color="FF0000")
    row += 2

    # ── SECTION 1: Grand Totals ────────────────────────────────────────
    ws.cell(row=row, column=1, value="GRAND TOTALS").font = Font(bold=True, size=13)
    row += 1

    # Headers: Token | Category | # Trades | Total Qty | Total USD | Total Fees
    headers = ["Token", "Category", "# Trades/Records", "Total Qty", "Total USD Value", "Total Fees (USD)"]
    for ci, h in enumerate(headers, 1):
        c = ws.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    grand_hdr_row = row
    row += 1

    for tok in TOKENS:
        # Spot Sells
        ws.cell(row=row, column=1, value=tok).font = Font(bold=True)
        ws.cell(row=row, column=2, value="Spot Sells")
        if not df_spot.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"SELL")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({sp_rng(spot_qty_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"SELL")'
            ws.cell(row=row, column=5).value = f'=SUMIFS({sp_rng(spot_usd_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"SELL")'
            ws.cell(row=row, column=6).value = f'=SUMIFS({sp_rng(spot_fee_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"SELL")'
        else:
            for ci in range(3, 7): ws.cell(row=row, column=ci, value=0)
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # Spot Buys
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="Spot Buys")
        if not df_spot.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"BUY")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({sp_rng(spot_qty_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"BUY")'
            ws.cell(row=row, column=5).value = f'=SUMIFS({sp_rng(spot_usd_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"BUY")'
            ws.cell(row=row, column=6).value = f'=SUMIFS({sp_rng(spot_fee_col)},{sp_rng(spot_token_col)},"{tok}",{sp_rng(spot_side_col)},"BUY")'
        else:
            for ci in range(3, 7): ws.cell(row=row, column=ci, value=0)
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # UM Sells
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="UM Futures Sells")
        if not df_um.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"SELL")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({um_rng(um_qty_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"SELL")'
            ws.cell(row=row, column=5).value = f'=SUMIFS({um_rng(um_usd_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"SELL")'
            ws.cell(row=row, column=6).value = f'=SUMIFS({um_rng(um_fee_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"SELL")'
        else:
            for ci in range(3, 7): ws.cell(row=row, column=ci, value=0)
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # UM Buys
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="UM Futures Buys")
        if not df_um.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"BUY")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({um_rng(um_qty_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"BUY")'
            ws.cell(row=row, column=5).value = f'=SUMIFS({um_rng(um_usd_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"BUY")'
            ws.cell(row=row, column=6).value = f'=SUMIFS({um_rng(um_fee_col)},{um_rng(um_token_col)},"{tok}",{um_rng(um_side_col)},"BUY")'
        else:
            for ci in range(3, 7): ws.cell(row=row, column=ci, value=0)
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        ws.cell(row=row, column=5).number_format = NUM_FMT_USD
        ws.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # Deposits
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="Deposits")
        if not df_dep.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({dp_rng(dep_token_col)},"{tok}")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({dp_rng(dep_qty_col)},{dp_rng(dep_token_col)},"{tok}")'
        else:
            ws.cell(row=row, column=3, value=0)
            ws.cell(row=row, column=4, value=0)
        ws.cell(row=row, column=5, value="")
        ws.cell(row=row, column=6, value="")
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # Transfers
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="Internal Transfers")
        if not df_xfer.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({xf_rng(xfer_token_col)},"{tok}")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({xf_rng(xfer_qty_col)},{xf_rng(xfer_token_col)},"{tok}")'
        else:
            ws.cell(row=row, column=3, value=0)
            ws.cell(row=row, column=4, value=0)
        ws.cell(row=row, column=5, value="")
        ws.cell(row=row, column=6, value="")
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # Funding Fees
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="Funding Fees")
        if not df_fund.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({ff_rng(fund_token_col)},"{tok}")'
            ws.cell(row=row, column=6).value = f'=SUMIFS({ff_rng(fund_fee_col)},{ff_rng(fund_token_col)},"{tok}")'
        else:
            ws.cell(row=row, column=3, value=0)
            ws.cell(row=row, column=6, value=0)
        ws.cell(row=row, column=4, value="")
        ws.cell(row=row, column=5, value="")
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=6).number_format = NUM_FMT_USD
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        # Transaction Records (total change)
        ws.cell(row=row, column=1, value=tok)
        ws.cell(row=row, column=2, value="Tx Records (net change)")
        if not df_tx.empty:
            ws.cell(row=row, column=3).value = f'=COUNTIFS({tx_rng(tx_token_col)},"{tok}")'
            ws.cell(row=row, column=4).value = f'=SUMIFS({tx_rng(tx_change_col)},{tx_rng(tx_token_col)},"{tok}")'
        else:
            ws.cell(row=row, column=3, value=0)
            ws.cell(row=row, column=4, value=0)
        ws.cell(row=row, column=5, value="")
        ws.cell(row=row, column=6, value="")
        ws.cell(row=row, column=3).number_format = NUM_FMT_INT
        ws.cell(row=row, column=4).number_format = NUM_FMT_QTY
        for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
        row += 1

        row += 1  # blank row between tokens

    # ── SECTION 2: Monthly Spot Breakdown ──────────────────────────────
    row += 1
    ws.cell(row=row, column=1, value="MONTHLY SPOT TRADE BREAKDOWN").font = Font(bold=True, size=13)
    row += 1
    headers2 = ["Token", "Month", "Account", "Side", "# Trades", "Total Qty", "Total USD", "Total Fees"]
    for ci, h in enumerate(headers2, 1):
        c = ws.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    monthly_spot_hdr = row
    row += 1

    if not df_spot.empty:
        combos = df_spot.groupby(["Token", "Month", "Account_Name", "Side"]).size().reset_index(name="_cnt")
        for _, combo in combos.iterrows():
            tok_val = combo["Token"]
            mo_val = combo["Month"]
            acct_val = combo["Account_Name"]
            side_val = combo["Side"]
            ws.cell(row=row, column=1, value=tok_val)
            ws.cell(row=row, column=2, value=mo_val)
            ws.cell(row=row, column=3, value=acct_val)
            ws.cell(row=row, column=4, value=side_val)
            ws.cell(row=row, column=5).value = (
                f'=COUNTIFS({sp_rng(spot_token_col)},"{tok_val}",'
                f'{sp_rng(spot_month_col)},"{mo_val}",'
                f'{sp_rng(spot_acct_col)},"{acct_val}",'
                f'{sp_rng(spot_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=6).value = (
                f'=SUMIFS({sp_rng(spot_qty_col)},{sp_rng(spot_token_col)},"{tok_val}",'
                f'{sp_rng(spot_month_col)},"{mo_val}",'
                f'{sp_rng(spot_acct_col)},"{acct_val}",'
                f'{sp_rng(spot_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=7).value = (
                f'=SUMIFS({sp_rng(spot_usd_col)},{sp_rng(spot_token_col)},"{tok_val}",'
                f'{sp_rng(spot_month_col)},"{mo_val}",'
                f'{sp_rng(spot_acct_col)},"{acct_val}",'
                f'{sp_rng(spot_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=8).value = (
                f'=SUMIFS({sp_rng(spot_fee_col)},{sp_rng(spot_token_col)},"{tok_val}",'
                f'{sp_rng(spot_month_col)},"{mo_val}",'
                f'{sp_rng(spot_acct_col)},"{acct_val}",'
                f'{sp_rng(spot_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=5).number_format = NUM_FMT_INT
            ws.cell(row=row, column=6).number_format = NUM_FMT_QTY
            ws.cell(row=row, column=7).number_format = NUM_FMT_USD
            ws.cell(row=row, column=8).number_format = NUM_FMT_USD
            for ci in range(1, 9): ws.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # ── SECTION 3: Monthly UM Breakdown ────────────────────────────────
    row += 1
    ws.cell(row=row, column=1, value="MONTHLY UM FUTURES BREAKDOWN").font = Font(bold=True, size=13)
    row += 1
    for ci, h in enumerate(headers2, 1):
        c = ws.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    if not df_um.empty:
        combos = df_um.groupby(["Token", "Month", "Account_Name", "Side"]).size().reset_index(name="_cnt")
        for _, combo in combos.iterrows():
            tok_val = combo["Token"]
            mo_val = combo["Month"]
            acct_val = combo["Account_Name"]
            side_val = combo["Side"]
            ws.cell(row=row, column=1, value=tok_val)
            ws.cell(row=row, column=2, value=mo_val)
            ws.cell(row=row, column=3, value=acct_val)
            ws.cell(row=row, column=4, value=side_val)
            ws.cell(row=row, column=5).value = (
                f'=COUNTIFS({um_rng(um_token_col)},"{tok_val}",'
                f'{um_rng(um_month_col)},"{mo_val}",'
                f'{um_rng(um_acct_col)},"{acct_val}",'
                f'{um_rng(um_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=6).value = (
                f'=SUMIFS({um_rng(um_qty_col)},{um_rng(um_token_col)},"{tok_val}",'
                f'{um_rng(um_month_col)},"{mo_val}",'
                f'{um_rng(um_acct_col)},"{acct_val}",'
                f'{um_rng(um_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=7).value = (
                f'=SUMIFS({um_rng(um_usd_col)},{um_rng(um_token_col)},"{tok_val}",'
                f'{um_rng(um_month_col)},"{mo_val}",'
                f'{um_rng(um_acct_col)},"{acct_val}",'
                f'{um_rng(um_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=8).value = (
                f'=SUMIFS({um_rng(um_fee_col)},{um_rng(um_token_col)},"{tok_val}",'
                f'{um_rng(um_month_col)},"{mo_val}",'
                f'{um_rng(um_acct_col)},"{acct_val}",'
                f'{um_rng(um_side_col)},"{side_val}")'
            )
            ws.cell(row=row, column=5).number_format = NUM_FMT_INT
            ws.cell(row=row, column=6).number_format = NUM_FMT_QTY
            ws.cell(row=row, column=7).number_format = NUM_FMT_USD
            ws.cell(row=row, column=8).number_format = NUM_FMT_USD
            for ci in range(1, 9): ws.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # ── SECTION 4: Monthly Tx Records Breakdown ────────────────────────
    row += 1
    ws.cell(row=row, column=1, value="MONTHLY TRANSACTION RECORDS BREAKDOWN").font = Font(bold=True, size=13)
    row += 1
    headers3 = ["Token", "Month", "Account", "Operation", "# Records", "Net Change (qty)"]
    for ci, h in enumerate(headers3, 1):
        c = ws.cell(row=row, column=ci, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(horizontal="center")
        c.border = THIN_BORDER
    row += 1

    if not df_tx.empty:
        combos = df_tx.groupby(["Token", "Month", "Account_Name", "Operation"]).size().reset_index(name="_cnt")
        for _, combo in combos.iterrows():
            tok_val = combo["Token"]
            mo_val = combo["Month"]
            acct_val = combo["Account_Name"]
            op_val = combo["Operation"]
            ws.cell(row=row, column=1, value=tok_val)
            ws.cell(row=row, column=2, value=mo_val)
            ws.cell(row=row, column=3, value=acct_val)
            ws.cell(row=row, column=4, value=op_val)
            ws.cell(row=row, column=5).value = (
                f'=COUNTIFS({tx_rng(tx_token_col)},"{tok_val}",'
                f'{tx_rng(tx_month_col)},"{mo_val}",'
                f'{tx_rng(tx_acct_col)},"{acct_val}",'
                f'{tx_rng(tx_op_col)},"{op_val}")'
            )
            ws.cell(row=row, column=6).value = (
                f'=SUMIFS({tx_rng(tx_change_col)},{tx_rng(tx_token_col)},"{tok_val}",'
                f'{tx_rng(tx_month_col)},"{mo_val}",'
                f'{tx_rng(tx_acct_col)},"{acct_val}",'
                f'{tx_rng(tx_op_col)},"{op_val}")'
            )
            ws.cell(row=row, column=5).number_format = NUM_FMT_INT
            ws.cell(row=row, column=6).number_format = NUM_FMT_QTY
            for ci in range(1, 7): ws.cell(row=row, column=ci).border = THIN_BORDER
            row += 1

    # Column widths
    widths = {1: 10, 2: 14, 3: 25, 4: 30, 5: 16, 6: 22, 7: 20, 8: 18}
    for ci, w in widths.items():
        ws.column_dimensions[get_column_letter(ci)].width = w


# ── main ───────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Build PYTH & LINK Audit Report")
    parser.add_argument("--output", default=None, help="Output file path")
    args = parser.parse_args()

    cfg = load_config()
    acct_map = load_account_mapping(cfg)

    months = iter_months()
    print(f"Found {len(months)} months of data")

    all_spot, all_um, all_tx, all_deposits, all_transfers, all_funding = [], [], [], [], [], []

    for year, month, path in months:
        key = f"{year}-{month:02d}"
        raw_dir = path / "Raw Files"
        if not raw_dir.is_dir():
            continue
        print(f"  {key}: extracting ...")

        spot = extract_spot_trades(raw_dir, year, month)
        if not spot.empty: all_spot.append(spot); print(f"    Spot trades: {len(spot)}")

        um = extract_um_trades(raw_dir, year, month)
        if not um.empty: all_um.append(um); print(f"    UM trades: {len(um)}")

        tx = extract_transaction_records(raw_dir, year, month)
        if not tx.empty: all_tx.append(tx); print(f"    Tx records: {len(tx)}")

        dep = extract_deposits(raw_dir, year, month)
        if not dep.empty: all_deposits.append(dep); print(f"    Deposits: {len(dep)}")

        xfer = extract_transfers(raw_dir, year, month)
        if not xfer.empty: all_transfers.append(xfer); print(f"    Transfers: {len(xfer)}")

        fund = extract_funding_fees(raw_dir, year, month)
        if not fund.empty: all_funding.append(fund); print(f"    Funding fees: {len(fund)}")

    df_spot = pd.concat(all_spot, ignore_index=True) if all_spot else pd.DataFrame()
    df_um = pd.concat(all_um, ignore_index=True) if all_um else pd.DataFrame()
    df_tx = pd.concat(all_tx, ignore_index=True) if all_tx else pd.DataFrame()
    df_dep = pd.concat(all_deposits, ignore_index=True) if all_deposits else pd.DataFrame()
    df_xfer = pd.concat(all_transfers, ignore_index=True) if all_transfers else pd.DataFrame()
    df_fund = pd.concat(all_funding, ignore_index=True) if all_funding else pd.DataFrame()

    print(f"\n=== Data Collected ===")
    print(f"  Spot trades:         {len(df_spot):>6}")
    print(f"  UM futures trades:   {len(df_um):>6}")
    print(f"  Transaction records: {len(df_tx):>6}")
    print(f"  Deposits:            {len(df_dep):>6}")
    print(f"  Transfers:           {len(df_xfer):>6}")
    print(f"  Funding fees:        {len(df_fund):>6}")

    # ── add account names ──────────────────────────────────────────────
    def add_account_name(df, uid_col="User ID"):
        if df.empty or uid_col not in df.columns:
            return df
        df["Account_Name"] = df[uid_col].astype(str).map(acct_map).fillna("Unknown")
        return df

    df_spot = add_account_name(df_spot, "User ID")
    df_um = add_account_name(df_um, "User ID")
    df_tx = add_account_name(df_tx, "User_ID")
    df_dep = add_account_name(df_dep, "User ID")
    df_xfer = add_account_name(df_xfer, "User ID")
    df_fund = add_account_name(df_fund, "User ID")

    # ── tag token ──────────────────────────────────────────────────────
    def tag_token(df, sym_col="Symbol"):
        if df.empty or sym_col not in df.columns:
            return df
        df["Token"] = "OTHER"
        for tok in TOKENS:
            mask = df[sym_col].astype(str).str.upper().str.contains(tok, na=False)
            df.loc[mask, "Token"] = tok
        return df

    df_spot = tag_token(df_spot)
    df_um = tag_token(df_um)
    df_fund = tag_token(df_fund, "Symbol")

    if not df_tx.empty and "Coin" in df_tx.columns:
        df_tx["Token"] = df_tx["Coin"].astype(str).str.upper().str.strip()
    if not df_dep.empty and "Asset" in df_dep.columns:
        df_dep["Token"] = df_dep["Asset"].astype(str).str.upper().str.strip()
    if not df_xfer.empty and "Coin" in df_xfer.columns:
        df_xfer["Token"] = df_xfer["Coin"].astype(str).str.upper().str.strip()

    # ── compute USD values ─────────────────────────────────────────────
    if not df_spot.empty:
        df_spot["Price"] = pd.to_numeric(df_spot["Price"], errors="coerce")
        df_spot["Quantity"] = pd.to_numeric(df_spot["Quantity"], errors="coerce")
        df_spot["Fee"] = pd.to_numeric(df_spot["Fee"], errors="coerce").fillna(0)
        df_spot["USD_Price"] = df_spot["Price"]
        df_spot["USD_Value"] = df_spot["Price"] * df_spot["Quantity"]

    if not df_um.empty:
        df_um["Price"] = pd.to_numeric(df_um["Price"], errors="coerce")
        df_um["Quantity"] = pd.to_numeric(df_um["Quantity"], errors="coerce")
        df_um["Fee"] = pd.to_numeric(df_um["Fee"], errors="coerce").fillna(0)
        df_um["USD_Price"] = df_um["Price"]
        df_um["USD_Value"] = df_um["Price"] * df_um["Quantity"]

    if not df_tx.empty and "Change" in df_tx.columns:
        df_tx["Change"] = pd.to_numeric(df_tx["Change"], errors="coerce").fillna(0)

    if not df_dep.empty and "Transfer Amount" in df_dep.columns:
        df_dep["Transfer Amount"] = pd.to_numeric(df_dep["Transfer Amount"], errors="coerce").fillna(0)

    if not df_xfer.empty and "Amount" in df_xfer.columns:
        df_xfer["Amount"] = pd.to_numeric(df_xfer["Amount"], errors="coerce").fillna(0)

    if not df_fund.empty and "Funding Fee" in df_fund.columns:
        df_fund["Funding Fee"] = pd.to_numeric(df_fund["Funding Fee"], errors="coerce").fillna(0)

    # ── rename _month to Month for formula references ──────────────────
    for df in [df_spot, df_um, df_tx, df_dep, df_xfer, df_fund]:
        if "_month" in df.columns:
            df.rename(columns={"_month": "Month"}, inplace=True)

    # ── fetch pricing data ─────────────────────────────────────────────
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2026, 2, 28)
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

    # ── prepare output columns (drop internal cols) ────────────────────
    def prep_output(df, drop_cols=None):
        if df.empty:
            return df
        drop = [c for c in (drop_cols or []) if c in df.columns]
        out = df.drop(columns=drop) if drop else df.copy()
        # Move Token, Account_Name, Month to front
        front = [c for c in ["Token", "Account_Name", "Month"] if c in out.columns]
        rest = [c for c in out.columns if c not in front]
        return out[front + rest]

    df_spot_out = prep_output(df_spot, ["_source_file"])
    df_um_out = prep_output(df_um, ["_source_file"])
    df_tx_out = prep_output(df_tx, ["_source_file"])
    df_dep_out = prep_output(df_dep, ["_source_file"])
    df_xfer_out = prep_output(df_xfer, ["_source_file"])
    df_fund_out = prep_output(df_fund, ["_source_file"])

    # ── write Excel ────────────────────────────────────────────────────
    output_path = args.output or str(OUTPUT_DIR / f"Binance_PYTH_LINK_Audit_{datetime.now().strftime('%Y%m%d')}.xlsx")
    print(f"\n[Writing Excel] {output_path}")

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Summary"

    # Write raw data tabs first (need row counts for formula ranges)
    ws_spot = wb.create_sheet("Spot_Trades")
    spot_hdr_row = 1
    if not df_spot_out.empty:
        spot_end = write_df_to_sheet(ws_spot, df_spot_out, start_row=spot_hdr_row, num_fmt_map={
            "Price": NUM_FMT_PRICE, "Quantity": NUM_FMT_QTY, "Fee": NUM_FMT_USD,
            "USD_Price": NUM_FMT_PRICE, "USD_Value": NUM_FMT_USD,
        })
        spot_last_row = spot_end - 1
        print(f"  Spot_Trades: {len(df_spot_out)} rows")
    else:
        ws_spot.cell(row=1, column=1, value="No LINK/PYTH spot trades found")
        spot_last_row = 1

    ws_um = wb.create_sheet("UM_Trades")
    um_hdr_row = 1
    if not df_um_out.empty:
        um_end = write_df_to_sheet(ws_um, df_um_out, start_row=um_hdr_row, num_fmt_map={
            "Price": NUM_FMT_PRICE, "Quantity": NUM_FMT_QTY, "Fee": NUM_FMT_USD,
            "USD_Price": NUM_FMT_PRICE, "USD_Value": NUM_FMT_USD,
        })
        um_last_row = um_end - 1
        print(f"  UM_Trades: {len(df_um_out)} rows")
    else:
        ws_um.cell(row=1, column=1, value="No LINK/PYTH UM trades found")
        um_last_row = 1

    ws_tx = wb.create_sheet("Transaction_Records")
    tx_hdr_row = 1
    if not df_tx_out.empty:
        tx_end = write_df_to_sheet(ws_tx, df_tx_out, start_row=tx_hdr_row, num_fmt_map={
            "Change": NUM_FMT_QTY,
        })
        tx_last_row = tx_end - 1
        print(f"  Transaction_Records: {len(df_tx_out)} rows")
    else:
        ws_tx.cell(row=1, column=1, value="No LINK/PYTH tx records found")
        tx_last_row = 1

    ws_dep = wb.create_sheet("Deposits")
    dep_hdr_row = 1
    if not df_dep_out.empty:
        dep_end = write_df_to_sheet(ws_dep, df_dep_out, start_row=dep_hdr_row, num_fmt_map={
            "Transfer Amount": NUM_FMT_QTY, "Amount(USDT)": NUM_FMT_USD,
        })
        dep_last_row = dep_end - 1
        print(f"  Deposits: {len(df_dep_out)} rows")
    else:
        ws_dep.cell(row=1, column=1, value="No LINK/PYTH deposits found")
        dep_last_row = 1

    ws_xfer = wb.create_sheet("Transfers")
    xfer_hdr_row = 1
    if not df_xfer_out.empty:
        xfer_end = write_df_to_sheet(ws_xfer, df_xfer_out, start_row=xfer_hdr_row, num_fmt_map={
            "Amount": NUM_FMT_QTY,
        })
        xfer_last_row = xfer_end - 1
        print(f"  Transfers: {len(df_xfer_out)} rows")
    else:
        ws_xfer.cell(row=1, column=1, value="No LINK/PYTH transfers found")
        xfer_last_row = 1

    ws_fund = wb.create_sheet("Funding_Fees")
    fund_hdr_row = 1
    if not df_fund_out.empty:
        fund_end = write_df_to_sheet(ws_fund, df_fund_out, start_row=fund_hdr_row, num_fmt_map={
            "Funding Fee": NUM_FMT_USD,
        })
        fund_last_row = fund_end - 1
        print(f"  Funding_Fees: {len(df_fund_out)} rows")
    else:
        ws_fund.cell(row=1, column=1, value="No LINK/PYTH funding fees found")
        fund_last_row = 1

    ws_price = wb.create_sheet("Pricing_Data")
    if not df_prices.empty:
        write_df_to_sheet(ws_price, df_prices, num_fmt_map={
            "LINK_USD": NUM_FMT_PRICE, "PYTH_USD": NUM_FMT_PRICE,
        })
        print(f"  Pricing_Data: {len(df_prices)} rows")

    ws_acct = wb.create_sheet("Account_Mapping")
    acct_df = pd.DataFrame([
        {"User_ID": k, "Account_Name": v} for k, v in sorted(acct_map.items(), key=lambda x: x[1])
    ])
    write_df_to_sheet(ws_acct, acct_df)

    # ── Now build the formulaic Summary tab ────────────────────────────
    print("  Building formulaic Summary tab ...")
    build_summary_sheet(
        wb, ws_sum,
        df_spot_out, df_um_out, df_tx_out, df_dep_out, df_xfer_out, df_fund_out,
        spot_hdr_row, um_hdr_row, tx_hdr_row, dep_hdr_row, xfer_hdr_row, fund_hdr_row,
        spot_last_row, um_last_row, tx_last_row, dep_last_row, xfer_last_row, fund_last_row,
        months,
    )

    # Move Summary to first position
    wb.move_sheet("Summary", offset=-len(wb.sheetnames) + 1)

    wb.save(output_path)
    print(f"\n[DONE] Saved to: {output_path}")
    print(f"  Tabs: {[ws.title for ws in wb.worksheets]}")

    return output_path


if __name__ == "__main__":
    main()
