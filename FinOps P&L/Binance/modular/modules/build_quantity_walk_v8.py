"""
Quantity Walk v8 - FULLY FORMULAIC WITH SEPARATE COLUMNS
=========================================================
GOLDEN RULE: ALL cells in summary tabs must have formulas.
- Full_Detail: ALL values are SUMIFS/formulas referencing raw data tabs
- Condensed: SUMIFS referencing Full_Detail

SEPARATE COLUMNS (NO NETTING):
- Spot: Trade_Buys, Trade_Sells, Trade_Fees
- UM Futures: UM_Commission, Funding_Fees, Derived_PNL
- Cross Margin: Trade_Buys, Trade_Sells, Trade_Fees, Interest

Derived_PNL = Closing - Opening - (all other activities)
This back-calculates the Realized PNL we don't have direct data for.
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from datetime import datetime, timedelta
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter, column_index_from_string
import argparse
from collections import defaultdict
import zipfile

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
MASTER_RAW_ROOT = Path(config["paths"].get("gdrive_raw_files", ""))
STABLECOINS = set(config["stablecoins"])
ACCOUNT_MAPPING = config["account_mapping"]

# Quote assets for parsing trade symbols
QUOTE_ASSETS = ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'EUR', 'TRY', 'TUSD']

# Excel hard limit (including header row)
EXCEL_MAX_ROWS = 1_048_576

# --- Styling ---
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF")
CONDENSED_HEADER_FILL = PatternFill(start_color="2E7D32", end_color="2E7D32", fill_type="solid")
RAW_HEADER_FILL = PatternFill(start_color="E6F2FF", end_color="E6F2FF", fill_type="solid")
BORDER = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)


def add_raw_tab_standardization_notes(ws, df: pd.DataFrame, lines: list[str]) -> None:
    """
    Write a detailed "raw file → standardized workbook tab" notes block to the right of the table.

    Important: We never insert columns (doing so breaks formula references).
    """
    if df is None:
        return
    n_cols = int(getattr(df, "shape", (0, 0))[1] or 0)
    start_col = max(1, n_cols + 3)  # "a couple columns to the right"
    ws.cell(row=1, column=start_col, value="Standardization notes (source raw file → workbook Raw_* tab)")
    for i, line in enumerate(lines or [], start=2):
        ws.cell(row=i, column=start_col, value=line)
        ws.cell(row=i, column=start_col).alignment = Alignment(wrap_text=True, vertical="top")


def get_month_path(month_str):
    """Get the G: Drive path for a given month."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    
    if year == "2026":
        return GDRIVE_BASE.parent / "PNL 2026" / "2026 - PNL" / month_folder
    return GDRIVE_BASE / month_folder


def _find_first_csv(folder: Path):
    if not folder or not folder.exists():
        return None
    csvs = sorted([p for p in folder.glob("*.csv")])
    return csvs[0] if csvs else None


def _filter_df_to_month(df: pd.DataFrame, date_col: str, month_str: str):
    year, month = map(int, month_str.split("-"))
    start = datetime(year, month, 1)
    end = (start + pd.offsets.MonthEnd(1)).to_pydatetime()

    if date_col not in df.columns:
        return df.iloc[0:0].copy()

    tmp = df.copy()
    tmp[date_col] = pd.to_datetime(tmp[date_col], errors="coerce")
    tmp = tmp[tmp[date_col].notna()]
    return tmp[(tmp[date_col] >= start) & (tmp[date_col] <= end)]


def _load_master_cross_margin_trades(month_str: str):
    """
    Option B: If monthly Cross Margin trades export is missing, load the month slice
    from the unmodified master export and include it in Raw_Trades_CM.
    """
    folder = MASTER_RAW_ROOT / "Trading Reports" / "Trading_Report_Cross_Margin_20200101-20260120"
    csv_path = _find_first_csv(folder)
    if csv_path is None:
        return None
    df = pd.read_csv(csv_path)
    if len(df) == 0:
        return None
    df = _filter_df_to_month(df, "Insert Time", month_str)
    if len(df) == 0:
        return None
    return df


def _month_period_key(month_str: str) -> str:
    """Return VIP P&L report period key like 20250201_20250228 for the given month."""
    year, month = map(int, month_str.split("-"))
    start = datetime(year, month, 1)
    end = (start + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    return f"{start.strftime('%Y%m%d')}_{end.strftime('%Y%m%d')}"


def _find_latest_matching(root: Path, pattern: str):
    """Find latest (by mtime) file under root matching glob pattern."""
    matches = list(root.glob(pattern))
    if not matches:
        return None
    matches = [p for p in matches if p.exists()]
    if not matches:
        return None
    return max(matches, key=lambda p: p.stat().st_mtime)


def _load_vip_um_pnl_totals(month_str: str):
    """
    Load VIP Portal Profit & Loss report (UM Futures) totals per User Id for the month.

    Expected ZIP in master raw folder:
      Profit & Loss Report_UM Futures_*/*.zip  (contains a CSV with columns Period, User Id, Total Pnl)

    Returns dict: { user_id_str: pnl_float } for Period matching the month.
    """
    period = _month_period_key(month_str)
    zp = _find_latest_matching(MASTER_RAW_ROOT, "Profit & Loss Report_UM Futures_*.zip")
    if zp is None:
        return {}

    try:
        with zipfile.ZipFile(zp, "r") as z:
            inner = [n for n in z.namelist() if n.lower().endswith(".csv")]
            if not inner:
                return {}
            with z.open(inner[0]) as f:
                df = pd.read_csv(f)
    except Exception:
        return {}

    if df.empty:
        return {}

    # Normalize column names we expect
    col_period = "Period"
    col_uid = "User Id" if "User Id" in df.columns else ("User ID" if "User ID" in df.columns else None)
    col_pnl = "Total Pnl" if "Total Pnl" in df.columns else ("Total PnL" if "Total PnL" in df.columns else None)
    if col_uid is None or col_pnl is None or col_period not in df.columns:
        return {}

    df = df[df[col_period].astype(str) == period].copy()
    if df.empty:
        return {}

    out = {}
    for _, r in df.iterrows():
        uid = str(r[col_uid])
        try:
            pnl = float(r[col_pnl])
        except Exception:
            pnl = 0.0
        out[uid] = out.get(uid, 0.0) + pnl
    return out


def _build_adjustments_table(month_str: str):
    """
    Build a small adjustment table that reclassifies residuals into:
    - PnL (only where we have a VIP Portal P&L source we are comfortable using)
    - Transfers In/Out for the remaining residual

    This keeps Full_Detail clean and fully formulaic, while preserving an audit note trail.
    """
    month_folder = get_month_path(month_str)
    activities_path = month_folder / "activities.csv"
    if not activities_path.exists():
        return pd.DataFrame()

    act = pd.read_csv(activities_path)
    if "Derived_Internal_Transfer" not in act.columns:
        return pd.DataFrame()

    act = act[act["Derived_Internal_Transfer"].abs() > 1e-9].copy()
    if act.empty:
        return pd.DataFrame()

    vip_um_pnl = _load_vip_um_pnl_totals(month_str)
    period = _month_period_key(month_str)
    vip_source = _find_latest_matching(MASTER_RAW_ROOT, "Profit & Loss Report_UM Futures_*.zip")
    vip_source_name = vip_source.name if vip_source else ""

    rows = []
    for _, r in act.iterrows():
        account_id = str(r.get("Account_ID", ""))
        account_name = str(r.get("Account_Name", ""))
        wallet = str(r.get("Wallet_Type", ""))
        asset = str(r.get("Asset", ""))
        residual = float(r.get("Derived_Internal_Transfer", 0.0))

        pnl_assumed = 0.0
        note_parts = []

        # Only classify as P&L where we have an explicit VIP Portal UM Futures P&L total.
        if wallet == "UM Futures" and asset.upper() == "USDT":
            if account_id in vip_um_pnl:
                pnl_assumed = float(vip_um_pnl.get(account_id, 0.0))
                note_parts.append(f'P&L sourced from VIP UM Futures report period {period}')
                if vip_source_name:
                    note_parts.append(f"Source file: {vip_source_name}")
            else:
                note_parts.append("No VIP UM Futures P&L row found for this UID; residual classified to transfers")
        else:
            note_parts.append("Residual classified to transfers (no reliable P&L source for this wallet/asset)")

        remainder = residual - pnl_assumed
        transfer_in = max(remainder, 0.0)
        transfer_out = max(-remainder, 0.0)

        # If remainder is effectively zero, keep it tidy
        if abs(transfer_in) < 1e-9:
            transfer_in = 0.0
        if abs(transfer_out) < 1e-9:
            transfer_out = 0.0
        if abs(pnl_assumed) < 1e-9:
            pnl_assumed = 0.0

        rows.append({
            "Account_ID": account_id,
            "Account_Name": account_name,
            "Wallet_Type": wallet,
            "Asset": asset,
            "Residual_Original": residual,
            "Derivatives_PnL": pnl_assumed,
            "Transfer_In_Reclass": transfer_in,
            "Transfer_Out_Reclass": transfer_out,
            "Note": " | ".join(note_parts),
        })

    # ---------------------------------------------------------------------
    # Statement coverage limitation reclasses:
    # If the statement export is missing true month-boundary rows (3/1 or 3/31),
    # balances.csv will show Opening_Date/Closing_Date inside the month.
    # For audit-readability in the summary tables, we model these as Transfers
    # in/out in Raw_Adjustments with a clear note.
    # ---------------------------------------------------------------------
    try:
        bal_path = month_folder / "balances.csv"
        if bal_path.exists():
            bal = pd.read_csv(bal_path)
            year, month = map(int, month_str.split("-"))
            som_date = datetime(year, month, 1)
            som = som_date.strftime("%Y%m%d")
            prev_som = (som_date - timedelta(days=1)).strftime("%Y%m%d")
            eom = ((som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)).strftime("%Y%m%d")

            for _, br in bal.iterrows():
                acct = str(br.get("Account_Name", "")).strip()
                wallet = str(br.get("Wallet_Type", "")).strip()
                asset = str(br.get("Asset", "")).strip()
                if not acct or not wallet or not asset:
                    continue

                opening_date = str(br.get("Opening_Date", "")).strip()
                closing_date = str(br.get("Closing_Date", "")).strip()

                opening_bal = float(br.get("Opening_Balance", 0.0) or 0.0)
                closing_bal = float(br.get("Closing_Balance", 0.0) or 0.0)

                transfer_in = 0.0
                transfer_out = 0.0
                note_parts = []

                # If missing true month-start statement row, model the first-seen balance as a transfer in
                # (Accept prior-day snapshot as valid month start.)
                if opening_date and opening_date not in (som, prev_som) and abs(opening_bal) > 1e-12:
                    transfer_in = opening_bal
                    note_parts.append(f"Statement limitation: month-start ({som}) row missing; first seen {opening_date}.")
                    note_parts.append("Modeled as Transfers_In (Raw_Adjustments) to reconcile summary tables.")

                # If missing true month-end statement row, model the last-seen balance as a transfer out
                if closing_date and closing_date != eom and abs(closing_bal) > 1e-12:
                    transfer_out = closing_bal
                    note_parts.append(f"Statement limitation: month-end ({eom}) row missing; last seen {closing_date}.")
                    note_parts.append("Modeled as Transfers_Out (Raw_Adjustments) to reconcile summary tables.")

                if abs(transfer_in) > 1e-12 or abs(transfer_out) > 1e-12:
                    rows.append({
                        "Account_ID": str(br.get("Account_ID", "")).strip(),
                        "Account_Name": acct,
                        "Wallet_Type": wallet,
                        "Asset": asset,
                        "Residual_Original": 0.0,
                        "Derivatives_PnL": 0.0,
                        "Transfer_In_Reclass": transfer_in,
                        "Transfer_Out_Reclass": transfer_out,
                        "Note": " | ".join(note_parts),
                    })
    except Exception:
        # Never fail workbook generation due to supplemental audit notes/reclasses.
        pass

    return pd.DataFrame(rows)


def parse_trade_symbol(symbol):
    """Parse a trade symbol into base and quote assets."""
    for qa in QUOTE_ASSETS:
        if symbol.endswith(qa):
            base = symbol[:-len(qa)]
            return base, qa
    return symbol, 'USDT'


def _aggregate_trades_for_excel(df: pd.DataFrame) -> pd.DataFrame:
    """
    Excel row limits make it impossible to embed extremely large trade exports.
    For auditability, we embed an aggregated raw tab that still supports SUMIFS
    formulas used in Full_Detail (Base/Quote legs + fees).
    """
    keep_cols = [
        "Account_Name",
        "Wallet_Type",
        "Base_Asset",
        "Quote_Asset",
        "Commission Asset",
        "Base_Buy_Qty",
        "Base_Sell_Qty",
        "Quote_Spent",
        "Quote_Received",
        "Fee_Qty",
    ]
    for c in keep_cols:
        if c not in df.columns:
            return df

    tmp = df[keep_cols].copy()
    grp_cols = ["Account_Name", "Wallet_Type", "Base_Asset", "Quote_Asset", "Commission Asset"]
    agg_cols = ["Base_Buy_Qty", "Base_Sell_Qty", "Quote_Spent", "Quote_Received", "Fee_Qty"]
    out = tmp.groupby(grp_cols, as_index=False)[agg_cols].sum()
    out["__Aggregated_From_Rows"] = len(df)
    return out


def load_raw_files(month_str):
    """Load all raw CSV files for the month."""
    raw_folder = get_month_path(month_str) / "Raw Files"
    raw_data = {}
    balances_accounts = set()  # Account IDs that appear in statement files (non-orphan)

    year, month = map(int, month_str.split("-"))
    som_date = datetime(year, month, 1)
    prev_date = som_date - timedelta(days=1)
    prev_date_str = prev_date.strftime("%Y%m%d")
    prev_month_str = prev_date.strftime("%Y-%m")
    prev_raw_folder = get_month_path(prev_month_str) / "Raw Files"
    prev_day_added = False

    def _append_prev_day(df, prev_path, wallet_type):
        nonlocal prev_day_added
        if df is None or prev_path is None or not prev_path.exists():
            return df
        if "Date (UTC)" in df.columns and prev_date_str:
            date_strs = df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
            if prev_date_str in set(date_strs.unique().tolist()):
                return df
        try:
            prev_df = pd.read_csv(prev_path, encoding="utf-8-sig")
        except Exception:
            return df
        if "Date (UTC)" not in prev_df.columns:
            return df
        prev_df["__Date_Str"] = prev_df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
        prev_df = prev_df[prev_df["__Date_Str"] == prev_date_str].copy()
        prev_df = prev_df.drop(columns=["__Date_Str"])
        if len(prev_df) == 0:
            return df
        balances_accounts.update(prev_df["User ID"].astype(str).unique().tolist())
        prev_df["Account_Name"] = prev_df["User ID"].astype(str).map(ACCOUNT_MAPPING)
        prev_df["Wallet_Type"] = wallet_type
        prev_day_added = True
        return pd.concat([df, prev_df], ignore_index=True)
    
    # --- STATEMENT FILES ---
    spot_stmt_path = raw_folder / "statement_spot.csv"
    if spot_stmt_path.exists():
        df = pd.read_csv(spot_stmt_path)
        balances_accounts.update(df['User ID'].astype(str).unique().tolist())
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        df = _append_prev_day(df, prev_raw_folder / "statement_spot.csv", "Spot")
        raw_data['statements_spot'] = df
        print(f"  [OK] Statements Spot: {len(df)} rows")
    
    um_stmt_path = raw_folder / "statement_um_asset.csv"
    if um_stmt_path.exists():
        df = pd.read_csv(um_stmt_path, encoding='utf-8-sig')
        balances_accounts.update(df['User ID'].astype(str).unique().tolist())
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        df = _append_prev_day(df, prev_raw_folder / "statement_um_asset.csv", "UM Futures")
        raw_data['statements_um'] = df
        print(f"  [OK] Statements UM: {len(df)} rows")

    # UM Futures Position statement (Unrealized PnL by symbol) - required for Wallet Balance derivation
    um_pos_path = raw_folder / "statement_um_position.csv"
    if um_pos_path.exists():
        df = pd.read_csv(um_pos_path, encoding='utf-8-sig')
        balances_accounts.update(df['User ID'].astype(str).unique().tolist())
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        df = _append_prev_day(df, prev_raw_folder / "statement_um_position.csv", "UM Futures")
        # normalize numeric (after any prev-day append)
        if 'Unrealized PNL' in df.columns:
            df['Unrealized PNL'] = pd.to_numeric(df['Unrealized PNL'], errors='coerce').fillna(0.0)
        raw_data['statements_um_position'] = df
        print(f"  [OK] Statements UM Position: {len(df)} rows")
    
    cm_stmt_path = raw_folder / "statement_cross_margin.csv"
    if cm_stmt_path.exists():
        df = pd.read_csv(cm_stmt_path, encoding='utf-8-sig')
        balances_accounts.update(df['User ID'].astype(str).unique().tolist())
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        df = _append_prev_day(df, prev_raw_folder / "statement_cross_margin.csv", "Cross Margin")
        raw_data['statements_cross_margin'] = df
        print(f"  [OK] Statements Cross Margin: {len(df)} rows")

    funding_stmt_path = raw_folder / "statement_funding.csv"
    if funding_stmt_path.exists():
        df = pd.read_csv(funding_stmt_path, encoding='utf-8-sig')
        balances_accounts.update(df['User ID'].astype(str).unique().tolist())
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Funding'
        df = _append_prev_day(df, prev_raw_folder / "statement_funding.csv", "Funding")
        raw_data['statements_funding'] = df
        print(f"  [OK] Statements Funding: {len(df)} rows")

    if prev_day_added:
        raw_data["prev_date_str"] = prev_date_str
    
    # --- ACTIVITY FILES ---
    
    # Spot Trades - separate buy/sell columns
    spot_trades_path = raw_folder / "activity_trades_spot.csv"
    if spot_trades_path.exists():
        df = pd.read_csv(spot_trades_path)
        # Binance feedback: some spot exports can contain duplicated trade rows due to parsing/copy issues.
        # Deduplicate strictly so we do not double-count quantities/fees in formulas.
        dedupe_cols = [
            "User ID",
            "Trade ID",
            "Order ID",
            "Insert Time",
            "Symbol",
            "Side",
            "Price",
            "Quantity",
            "Fee",
            "Commission Asset",
        ]
        present = [c for c in dedupe_cols if c in df.columns]
        if len(present) >= 6:
            df = df.drop_duplicates(subset=present, keep="first").copy()
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        # Separate columns for buy/sell
        df['Base_Buy_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Base_Sell_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'SELL' else 0, axis=1)
        df['Quote_Spent'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Quote_Received'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'SELL' else 0, axis=1)
        # Fee is in Commission Asset - need to know if fee is in base or quote
        df['Fee_Qty'] = df['Fee'].abs()  # Make positive for SUMIFS
        if len(df) >= (EXCEL_MAX_ROWS - 1):
            df_agg = _aggregate_trades_for_excel(df)
            raw_data['trades_spot'] = df_agg
            print(f"  [OK] Trades Spot: {len(df)} rows (aggregated to {len(df_agg)} rows for Excel row limits)")
        else:
            raw_data['trades_spot'] = df
            print(f"  [OK] Trades Spot: {len(df)} rows")
    
    # Cross Margin Trades
    cm_trades_path = raw_folder / "activity_trades_cross_margin.csv"
    if cm_trades_path.exists():
        df = pd.read_csv(cm_trades_path)
        df['__Source'] = 'MONTHLY'
    else:
        # Option B fallback: pull month slice from master export
        print("  [INFO] Cross Margin trades monthly export missing. Using master export slice...")
        df = _load_master_cross_margin_trades(month_str)
        if df is not None:
            df['__Source'] = 'MASTER'

    if df is not None and len(df) > 0:
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        df['Base_Buy_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Base_Sell_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'SELL' else 0, axis=1)
        df['Quote_Spent'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Quote_Received'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'SELL' else 0, axis=1)
        df['Fee_Qty'] = df['Fee'].abs()
        raw_data['trades_cross_margin'] = df
        print(f"  [OK] Trades Cross Margin: {len(df)} rows")
    
    # UM Futures Trades (for commission)
    um_trades_path = raw_folder / "activity_trades_um.csv"
    if um_trades_path.exists():
        df = pd.read_csv(um_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        df['Fee_Qty'] = df['Fee'].abs()  # Make positive
        raw_data['trades_um'] = df
        print(f"  [OK] Trades UM: {len(df)} rows")
    
    # Transfers
    transfers_path = raw_folder / "activity_transfers.csv"
    if transfers_path.exists():
        df = pd.read_csv(transfers_path)
        # Only include successful transfers.
        # The export includes FAILURE rows which should not impact balances.
        if 'Status' in df.columns:
            df = df[df['Status'].astype(str).str.upper() == 'SUCCESS']
        df['From_Account_Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['To_Account_Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['User_Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)

        # Wallet attribution for transfers:
        # - Default Spot
        # - Only attribute Tran Type = -60 to Cross Margin when BOTH endpoints are orphan sub-accounts
        #   and the parent User ID is present in statement balances (consolidated Cross Margin).
        #   This matches the reconciliation logic and prevents mis-attribution of -60 rows that
        #   should not impact Cross Margin balances.
        df['Wallet_Type'] = 'Spot'

        # Guardrail: flag any transfer endpoints outside our known UID set.
        # In that scenario, the row may represent something external-like and should be reviewed.
        known_uids = set(ACCOUNT_MAPPING.keys())
        from_uids = set(df['From'].astype(str).unique().tolist())
        to_uids = set(df['To'].astype(str).unique().tolist())
        outside = sorted((from_uids | to_uids) - known_uids)
        if outside:
            print(f"  [WARN] Transfers contain From/To IDs outside known UID set: {outside[:10]}")

        # ---------------------------------------------------------------------
        # Effective transfer routing for Tran Type = -60 (sub-account transfers)
        #
        # In the raw export, From/To can be "orphan" sub-account IDs that do not
        # appear in the statement files. However, the parent User ID *does*
        # appear in statements (consolidated wallet). For reconciliation, we
        # attribute these transfers to the parent User ID (Account_Name) and
        # treat them as Transfers_In to the parent wallet.
        #
        # This prevents large apparent "variances" on the parent (e.g., Galevan).
        # ---------------------------------------------------------------------
        df['Effective_To_Account_Name'] = df['To_Account_Name']
        df['Effective_From_Account_Name'] = df['From_Account_Name']

        if balances_accounts:
            from_ids = df['From'].astype(str)
            to_ids = df['To'].astype(str)
            user_ids = df['User ID'].astype(str)

            is_type_subacct = df['Tran Type'].isin([-60, -61])
            from_is_orphan = ~from_ids.isin(balances_accounts)
            to_is_orphan = ~to_ids.isin(balances_accounts)
            user_has_balance = user_ids.isin(balances_accounts)

            # If the transfer is between the parent UID and an orphan sub-account UID, treat as an
            # internal move within the same parent account and ignore for net transfers (prevents
            # counting only one side in Spot for -60/-61).
            mask_internal_parent_orphan = is_type_subacct & user_has_balance & (
                ((from_ids == user_ids) & to_is_orphan) | ((to_ids == user_ids) & from_is_orphan)
            )
            df.loc[mask_internal_parent_orphan, 'Effective_To_Account_Name'] = '__IGNORED_ORPHAN_SUBACCOUNT__'
            df.loc[mask_internal_parent_orphan, 'Effective_From_Account_Name'] = '__IGNORED_ORPHAN_SUBACCOUNT__'

            mask_parent_in_only = is_type_subacct & from_is_orphan & to_is_orphan & user_has_balance & (~mask_internal_parent_orphan)

            # Attribute to parent User ID as Transfers_In only:
            df.loc[mask_parent_in_only, 'Effective_To_Account_Name'] = df.loc[mask_parent_in_only, 'User_Account_Name']
            df.loc[mask_parent_in_only, 'Effective_From_Account_Name'] = '__IGNORED_ORPHAN_SUBACCOUNT__'
            df.loc[mask_parent_in_only, 'Wallet_Type'] = 'Cross Margin'

        raw_data['transfers'] = df
        print(f"  [OK] Transfers: {len(df)} rows")

    # Transaction Records (Assets History export) - used to backfill FUTURES-wallet transfers
    tx_path = raw_folder / f"activity_transaction_records_{month_str}.csv"
    if not tx_path.exists():
        tx_path = raw_folder / "activity_transaction_records.csv"
    if tx_path.exists():
        # Transaction Records can be multi-million rows for some months.
        # Read in chunks and keep only PnL-relevant operations (keeps memory bounded).
        wanted_lower = {
            "user_id",
            "user id",
            "utc_time",
            "account",
            "operation",
            "coin",
            "change",
            "remark",
        }

        def _usecols(col: str) -> bool:
            return str(col).strip().lower() in wanted_lower

        def _canonicalize_cols(chunk: pd.DataFrame) -> pd.DataFrame:
            rename = {}
            for c in chunk.columns:
                cl = str(c).strip().lower()
                if cl in ("user_id", "user id"):
                    rename[c] = "User_ID"
                elif cl == "utc_time":
                    rename[c] = "UTC_Time"
                elif cl == "account":
                    rename[c] = "Account"
                elif cl == "operation":
                    rename[c] = "Operation"
                elif cl == "coin":
                    rename[c] = "Coin"
                elif cl == "change":
                    rename[c] = "Change"
                elif cl == "remark":
                    rename[c] = "Remark"
            out = chunk.rename(columns=rename)
            # Ensure required columns exist
            for req in ["User_ID", "UTC_Time", "Account", "Operation", "Coin", "Change"]:
                if req not in out.columns:
                    out[req] = None
            return out

        kept_parts = []
        try:
            for chunk in pd.read_csv(tx_path, usecols=_usecols, chunksize=200_000, low_memory=False):
                chunk = _canonicalize_cols(chunk)
                op = chunk["Operation"].astype(str)
                is_pdf_flow = (
                    (op == "Deposit")
                    | (op == "Withdraw")
                    | (op.str.contains("Transfer", case=False, na=False))
                    | (op == "Distribution")
                    | (op == "Airdrop Assets")
                )
                # Include DMM fee rows so PDF PnL tie captures them.
                acct_name = chunk["User_ID"].astype(str).map(ACCOUNT_MAPPING)
                dmm_fee = (acct_name == "DMM") & (op.isin(["Fee", "Transaction Fee"]))
                is_pdf_flow = is_pdf_flow | dmm_fee
                chunk = chunk[is_pdf_flow]
                if len(chunk) > 0:
                    kept_parts.append(chunk)
        except Exception:
            # Fallback to non-chunked read (should be rare)
            df = pd.read_csv(tx_path, low_memory=False)
            kept_parts = [df]

        df = pd.concat(kept_parts, ignore_index=True) if kept_parts else pd.DataFrame(
            columns=["User_ID", "UTC_Time", "Account", "Operation", "Coin", "Change", "Remark"]
        )

        # Standardize / enrich
        df["User ID"] = df["User_ID"]
        df["Account_Name"] = df["User_ID"].astype(str).map(ACCOUNT_MAPPING)
        df["Asset"] = df.get("Coin")
        df["Change"] = pd.to_numeric(df.get("Change"), errors="coerce").fillna(0.0)
        acct_map = {"Spot": "Spot", "USD-M Futures": "UM Futures", "Cross Margin": "Cross Margin"}
        df["Wallet_Type"] = df.get("Account").map(acct_map)

        op = df.get("Operation").astype(str)
        df["Is_Internal_Transfer"] = op.str.contains("Transfer", case=False, na=False) | (op.str.strip() == "Asset - Transfer")
        df["Is_CM_Transfer"] = op.str.contains("Futures and Margin Account", case=False, na=False)

        df["Change_Pos"] = df["Change"].clip(lower=0.0)
        df["Change_Neg"] = (-df["Change"].clip(upper=0.0))
        # Helper columns used for Binance PDF PnL bridge (filled formulaically in Excel)
        df["Date_Str"] = None
        df["Rate_Time"] = None
        df["Rate_Time_Str"] = None
        df["Price_USD"] = None
        df["Price_Source"] = None
        df["Change_USD"] = None
        df["Is_PDF_Flow"] = None
        raw_data["transaction_records"] = df
        print(f"  [OK] Transaction Records: {len(df)} rows")
    
    # Deposits
    deposits_path = raw_folder / "activity_deposits_crypto.csv"
    if deposits_path.exists():
        df = pd.read_csv(deposits_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['deposits'] = df
        print(f"  [OK] Deposits: {len(df)} rows")
    
    # Withdrawals
    withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
    if withdrawals_path.exists():
        df = pd.read_csv(withdrawals_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['withdrawals'] = df
        print(f"  [OK] Withdrawals: {len(df)} rows")
    
    # Funding Fees
    funding_path = raw_folder / "activity_funding_fees.csv"
    if funding_path.exists():
        df = pd.read_csv(funding_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        raw_data['funding_fees'] = df
        print(f"  [OK] Funding Fees: {len(df)} rows")
    
    return raw_data


def load_prices(month_str):
    """Load prices.csv for the month."""
    path = get_month_path(month_str) / "prices.csv"
    if not path.exists():
        print(f"[WARN] Prices not found: {path}")
        return pd.DataFrame()
    
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def load_pricing_data_bn(month_str: str) -> pd.DataFrame:
    """
    Load transfer-time pricing provided by Binance (Pricing_Data_BN).

    Expected file (month folder root):
      - pricing_data_bn.csv
    """
    path = get_month_path(month_str) / "pricing_data_bn.csv"
    if not path.exists():
        return pd.DataFrame()
    df = pd.read_csv(path)
    if "rate_time" in df.columns:
        df["rate_time"] = pd.to_datetime(df["rate_time"], errors="coerce")
    # Binance can provide a combined table that includes duplicated (base_asset, quote_asset, rate_time) rows.
    # The exchange_rate is identical across duplicates, but Excel SUMIFS would double-count unless we de-dupe.
    key = [c for c in ["base_asset", "quote_asset", "rate_time"] if c in df.columns]
    if len(key) == 3:
        df["base_asset"] = df["base_asset"].astype(str).str.strip().str.upper()
        df["quote_asset"] = df["quote_asset"].astype(str).str.strip().str.upper()
        df = df.drop_duplicates(subset=key, keep="first")
    return df


def load_pricing_data_tx_time(month_str: str) -> pd.DataFrame:
    """
    Load transaction-time pricing derived from Binance Spot Application Programming Interface (API) 1-second klines.

    Expected file (month Raw Files folder):
      - Raw Files/Transaction-Time-Pricing/pricing_transaction_time_binance_spot_1s_latest.csv

    Note:
    - This is NOT Binance-provided "Pricing_Data_BN". It is our transaction-time pricing dataset.
    - We normalize the schema to align with the workbook's SUMIFS lookups:
        base_asset, quote_asset(=USDT), exchange_rate(=USD price), rate_time, dt
    """
    path = (
        get_month_path(month_str)
        / "Raw Files"
        / "Transaction-Time-Pricing"
        / "pricing_transaction_time_binance_spot_1s_latest.csv"
    )
    if not path.exists():
        return pd.DataFrame()

    df = pd.read_csv(path)
    if len(df) == 0:
        return df

    # Source schema: base_asset, quote_asset(USD), rate_time(str), rate(float), ...
    df["base_asset"] = df["base_asset"].astype(str).str.strip().str.upper()
    # Keep both datetime and a canonical string key for robust Excel matching.
    # Excel datetime equality can be fragile due to float serial rounding, so we match on string.
    df["rate_time_str"] = df["rate_time"].astype(str).str.strip().str.slice(0, 19)
    df["rate_time"] = pd.to_datetime(df["rate_time_str"], errors="coerce")
    df["exchange_rate"] = pd.to_numeric(df.get("rate"), errors="coerce")
    df["quote_asset"] = "USDT"
    df["dt"] = pd.to_datetime(df["rate_time"], errors="coerce").dt.date

    out = df[["base_asset", "quote_asset", "exchange_rate", "rate_time", "rate_time_str", "dt"]].copy()
    out = out.dropna(subset=["base_asset", "rate_time"])
    out = out.drop_duplicates(subset=["base_asset", "quote_asset", "rate_time"], keep="first")
    return out


def load_pricing_data_main_account(month_str: str) -> pd.DataFrame:
    """
    Load intraday pricing for the Main account (Binance-provided).

    Expected file (month folder root):
      - pricing_data_main_account.csv
    """
    path = get_month_path(month_str) / "pricing_data_main_account.csv"
    if not path.exists():
        return pd.DataFrame()
    df = pd.read_csv(path)
    if "rate_time" in df.columns:
        df["rate_time"] = pd.to_datetime(df["rate_time"], errors="coerce")
    return df


def get_unique_rows(raw_data, month_str):
    """
    Get the FULL universe of Account × Asset × Wallet combinations.

    Critical: We must include "activity-only" assets (opening=0 and closing=0) so the
    audit PnL bridge doesn't look like assets were sold with nothing received.
    Example: BTC sold to USDC, then USDC transferred out within the month.

    Rule:
    - Start with statement assets (opening/closing dates)
    - Union in any assets that appear in-month in activity sources (trades base/quote/fee,
      transfers coins, deposits/withdrawals assets, funding assets, and activities.csv keys)
    """
    year, month = map(int, month_str.split('-'))
    first_day = datetime(year, month, 1)
    last_day = (first_day + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    first_day_str = first_day.strftime('%Y%m%d')
    last_day_str = last_day.strftime('%Y%m%d')
    
    all_rows = set()
    known_accounts = set(ACCOUNT_MAPPING.values())
    statement_accounts_by_wallet: dict[str, set[str]] = {}
    # Track which assets are actually present in statements by (wallet, account).
    # Prevents polluting UM Futures with position-like assets (e.g., ETH) that do not exist as wallet balances.
    statement_assets_by_wallet_account: dict[str, dict[str, set[str]]] = {}

    def _is_known_account_name(name) -> bool:
        if not isinstance(name, str):
            return False
        n = name.strip()
        if not n:
            return False
        if n.startswith("Unknown"):
            return False
        return n in known_accounts

    def _is_in_statement_wallet(acct: str, wallet: str) -> bool:
        acct = (acct or "").strip()
        wallet = (wallet or "").strip()
        return acct in statement_accounts_by_wallet.get(wallet, set())

    def _allow_activity_only_asset(acct: str, wallet: str, asset: str) -> bool:
        """
        Guardrail: do not introduce activity-only assets for UM Futures unless the asset is present in statements.

        UM Futures statements represent wallet balances (typically USDT). Position-side assets (e.g., ETH transfers/converts)
        should not create new Quantity Walk rows, otherwise the workbook will show false variances.
        """
        acct = (acct or "").strip()
        wallet = (wallet or "").strip()
        asset = (asset or "").strip()
        if wallet != "UM Futures":
            return True
        return asset in statement_assets_by_wallet_account.get(wallet, {}).get(acct, set())
    
    for stmt_key in ['statements_spot', 'statements_um', 'statements_cross_margin']:
        if stmt_key not in raw_data:
            continue
        
        df = raw_data[stmt_key]
        date_col = [c for c in df.columns if 'date' in c.lower()][0]
        df['Date_Str'] = df[date_col].astype(str).str.replace('-', '')

        # Build statement asset universe (all dates, not just endpoints).
        for _, row in df.iterrows():
            account = row.get('Account_Name')
            asset = row.get('Asset')
            wallet = row.get('Wallet_Type')
            if pd.notna(account) and pd.notna(asset) and pd.notna(wallet) and _is_known_account_name(str(account)):
                statement_assets_by_wallet_account.setdefault(str(wallet), {}).setdefault(str(account), set()).add(str(asset))
        
        period_df = df[(df['Date_Str'] == first_day_str) | (df['Date_Str'] == last_day_str)]
        
        for _, row in period_df.iterrows():
            account = row.get('Account_Name')
            asset = row.get('Asset')
            wallet = row.get('Wallet_Type')
            if pd.notna(account) and pd.notna(asset) and _is_known_account_name(str(account)):
                statement_accounts_by_wallet.setdefault(str(wallet), set()).add(str(account))
                all_rows.add((account, asset, wallet))

    # ---------------------------------------------------------------------
    # Union in activity-only assets (so proceeds legs are included in summaries)
    # ---------------------------------------------------------------------

    # Trades (Spot)
    if 'trades_spot' in raw_data and len(raw_data['trades_spot']) > 0:
        df = raw_data['trades_spot']
        for _, r in df.iterrows():
            acct = r.get('Account_Name')
            wallet = r.get('Wallet_Type') or 'Spot'
            for a in [r.get('Base_Asset'), r.get('Quote_Asset'), r.get('Commission Asset')]:
                if pd.notna(acct) and pd.notna(a) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(a)):
                    all_rows.add((acct, a, wallet))

    # Trades (Cross Margin)
    if 'trades_cross_margin' in raw_data and len(raw_data['trades_cross_margin']) > 0:
        df = raw_data['trades_cross_margin']
        for _, r in df.iterrows():
            acct = r.get('Account_Name')
            wallet = r.get('Wallet_Type') or 'Cross Margin'
            for a in [r.get('Base_Asset'), r.get('Quote_Asset'), r.get('Commission Asset')]:
                if pd.notna(acct) and pd.notna(a) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(a)):
                    all_rows.add((acct, a, wallet))

    # Trades (UM Futures) - include fee asset (commission is summed by Commission Asset)
    if 'trades_um' in raw_data and len(raw_data['trades_um']) > 0:
        df = raw_data['trades_um']
        for _, r in df.iterrows():
            acct = r.get('Account_Name')
            wallet = r.get('Wallet_Type') or 'UM Futures'
            a = r.get('Commission Asset')
            if pd.notna(acct) and pd.notna(a) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(a)):
                all_rows.add((acct, a, wallet))

    # Transfers - include both effective endpoints (skip ignored orphan placeholder)
    if 'transfers' in raw_data and len(raw_data['transfers']) > 0:
        df = raw_data['transfers']
        coin_col = 'Coin'
        for _, r in df.iterrows():
            wallet = r.get('Wallet_Type') or 'Spot'
            coin = r.get(coin_col)
            to_acct = r.get('Effective_To_Account_Name') or r.get('To_Account_Name')
            from_acct = r.get('Effective_From_Account_Name') or r.get('From_Account_Name')
            if pd.notna(to_acct) and pd.notna(coin) and str(to_acct) != '__IGNORED_ORPHAN_SUBACCOUNT__' and _is_known_account_name(str(to_acct)) and _is_in_statement_wallet(str(to_acct), str(wallet)) and _allow_activity_only_asset(str(to_acct), str(wallet), str(coin)):
                all_rows.add((to_acct, coin, wallet))
            if pd.notna(from_acct) and pd.notna(coin) and str(from_acct) != '__IGNORED_ORPHAN_SUBACCOUNT__' and _is_known_account_name(str(from_acct)) and _is_in_statement_wallet(str(from_acct), str(wallet)) and _allow_activity_only_asset(str(from_acct), str(wallet), str(coin)):
                all_rows.add((from_acct, coin, wallet))

    # Deposits / Withdrawals (Spot)
    for k in ['deposits', 'withdrawals']:
        if k in raw_data and len(raw_data[k]) > 0:
            df = raw_data[k]
            for _, r in df.iterrows():
                acct = r.get('Account_Name')
                wallet = r.get('Wallet_Type') or 'Spot'
                asset = r.get('Asset')
                if pd.notna(acct) and pd.notna(asset) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(asset)):
                    all_rows.add((acct, asset, wallet))

    # Funding (UM Futures)
    if 'funding_fees' in raw_data and len(raw_data['funding_fees']) > 0:
        df = raw_data['funding_fees']
        for _, r in df.iterrows():
            acct = r.get('Account_Name')
            wallet = r.get('Wallet_Type') or 'UM Futures'
            asset = r.get('Asset')
            if pd.notna(acct) and pd.notna(asset) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(asset)):
                all_rows.add((acct, asset, wallet))

    # activities.csv (authoritative month aggregation). This catches any remaining
    # activity-only keys even if a raw tab is missing.
    try:
        act_path = get_month_path(month_str) / "activities.csv"
        if act_path.exists():
            act = pd.read_csv(act_path)
            for _, r in act.iterrows():
                acct = r.get('Account_Name')
                wallet = r.get('Wallet_Type')
                asset = r.get('Asset')
                if pd.notna(acct) and pd.notna(wallet) and pd.notna(asset) and _is_known_account_name(str(acct)) and _is_in_statement_wallet(str(acct), str(wallet)) and _allow_activity_only_asset(str(acct), str(wallet), str(asset)):
                    all_rows.add((acct, asset, wallet))
    except Exception:
        # Never fail workbook generation due to a supplemental universe load.
        pass
    
    return sorted(all_rows, key=lambda x: (x[0], x[1], x[2]))


def get_daily_snapshot_rows(raw_data, month_str):
    """
    Build the daily snapshot grid (Account × Wallet × Asset × Date) using the prototype logic:
    include assets if they have an opening balance, ending balance, or any in-month activity.
    """
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    start_date = som_date - timedelta(days=1) if raw_data.get("prev_date_str") else som_date
    date_strs = [d.strftime('%Y%m%d') for d in pd.date_range(start_date, eom_date, freq='D')]

    known_accounts = set(ACCOUNT_MAPPING.values())
    assets_by_key: dict[tuple[str, str], set[str]] = {}

    def _add_asset(acct, wallet, asset):
        if pd.isna(acct) or pd.isna(wallet) or pd.isna(asset):
            return
        acct = str(acct).strip()
        wallet = str(wallet).strip()
        asset = str(asset).strip().upper()
        if not acct or not wallet or not asset:
            return
        if acct not in known_accounts:
            return
        assets_by_key.setdefault((acct, wallet), set()).add(asset)

    def _add_from_two_col(df, wallet, asset_col):
        if df is None or len(df) == 0 or asset_col not in df.columns:
            return
        cols = [c for c in ["Account_Name", asset_col] if c in df.columns]
        if len(cols) != 2:
            return
        tmp = df[cols].dropna().drop_duplicates()
        for acct, asset in tmp.itertuples(index=False):
            _add_asset(acct, wallet, asset)

    def _add_stmt_open_close(df, wallet, balance_col):
        if df is None or len(df) == 0:
            return
        if "Date (UTC)" not in df.columns or balance_col not in df.columns:
            return
        d = df.copy()
        d["Date_Str"] = d["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
        d = d[d["Date_Str"].str.len() == 8]
        if len(d) == 0:
            return
        first = d["Date_Str"].min()
        last = d["Date_Str"].max()
        for date_key in [first, last]:
            sub = d[d["Date_Str"] == date_key].copy()
            sub[balance_col] = pd.to_numeric(sub[balance_col], errors="coerce").fillna(0.0)
            sub = sub[sub[balance_col] != 0]
            if len(sub) == 0:
                continue
            tmp = sub[["Account_Name", "Asset"]].dropna().drop_duplicates()
            for acct, asset in tmp.itertuples(index=False):
                _add_asset(acct, wallet, asset)

    # Statements: include opening/closing non-zero assets
    _add_stmt_open_close(raw_data.get("statements_spot"), "Spot", "Total")
    _add_stmt_open_close(raw_data.get("statements_um"), "UM Futures", "Margin balance")
    _add_stmt_open_close(raw_data.get("statements_cross_margin"), "Cross Margin", "Total")
    _add_stmt_open_close(raw_data.get("statements_funding"), "Funding", "Total")

    # Transaction Records
    if "transaction_records" in raw_data and len(raw_data["transaction_records"]) > 0:
        df = raw_data["transaction_records"]
        cols = [c for c in ["Account_Name", "Wallet_Type", "Asset"] if c in df.columns]
        if len(cols) == 3:
            tmp = df[cols].dropna().drop_duplicates()
            for acct, wallet, asset in tmp.itertuples(index=False):
                _add_asset(acct, wallet, asset)

    # Spot trades (base, quote, commission)
    if "trades_spot" in raw_data and len(raw_data["trades_spot"]) > 0:
        df = raw_data["trades_spot"]
        for col in ["Base_Asset", "Quote_Asset", "Commission Asset"]:
            _add_from_two_col(df, "Spot", col)

    # Cross Margin trades
    if "trades_cross_margin" in raw_data and len(raw_data["trades_cross_margin"]) > 0:
        df = raw_data["trades_cross_margin"]
        for col in ["Base_Asset", "Quote_Asset", "Commission Asset"]:
            _add_from_two_col(df, "Cross Margin", col)

    # UM trades (commission asset)
    if "trades_um" in raw_data and len(raw_data["trades_um"]) > 0:
        df = raw_data["trades_um"]
        _add_from_two_col(df, "UM Futures", "Commission Asset")

    # Funding fees
    if "funding_fees" in raw_data and len(raw_data["funding_fees"]) > 0:
        df = raw_data["funding_fees"]
        _add_from_two_col(df, "UM Futures", "Asset")

    # Deposits/Withdrawals (Spot)
    for k in ["deposits", "withdrawals"]:
        if k in raw_data and len(raw_data[k]) > 0:
            df = raw_data[k]
            if "Coin" in df.columns:
                _add_from_two_col(df, "Spot", "Coin")
            else:
                _add_from_two_col(df, "Spot", "Asset")

    # Transfers
    if "transfers" in raw_data and len(raw_data["transfers"]) > 0:
        df = raw_data["transfers"]
        coin_col = "Coin" if "Coin" in df.columns else "Asset"
        if coin_col in df.columns:
            tmp = df[[coin_col, "Effective_To_Account_Name", "Effective_From_Account_Name"]].copy()
            for _, r in tmp.iterrows():
                coin = r.get(coin_col)
                to_acct = r.get("Effective_To_Account_Name")
                from_acct = r.get("Effective_From_Account_Name")
                if pd.notna(to_acct) and str(to_acct) != "__IGNORED_ORPHAN_SUBACCOUNT__":
                    _add_asset(to_acct, "Spot", coin)
                if pd.notna(from_acct) and str(from_acct) != "__IGNORED_ORPHAN_SUBACCOUNT__":
                    _add_asset(from_acct, "Spot", coin)

    rows = []
    for (acct, wallet), assets in sorted(assets_by_key.items(), key=lambda x: (x[0][0], x[0][1])):
        for asset in sorted(assets):
            for d in date_strs:
                rows.append((acct, wallet, asset, int(d)))

    if len(rows) >= EXCEL_MAX_ROWS:
        raise RuntimeError(f"Daily snapshot grid too large for Excel: {len(rows)} rows")

    return rows


def style_raw_tab(ws, df):
    """Apply light styling to raw data tabs."""
    for col_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = RAW_HEADER_FILL
        cell.font = Font(bold=True)
        cell.border = BORDER
    
    for col_idx in range(1, len(df.columns) + 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = 15


def write_excel(
    month_str,
    raw_data,
    prices_df,
    output_path,
    pricing_bn_df: pd.DataFrame | None = None,
    pricing_tx_df: pd.DataFrame | None = None,
    pricing_main_df: pd.DataFrame | None = None,
):
    """Write comprehensive Excel workbook with ALL FORMULAS."""
    print(f"[WRITE] Creating Excel workbook with formulas...")
    
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    som_str = som_date.strftime('%Y%m%d')
    eom_str = eom_date.strftime('%Y%m%d')
    eom_str_hyphen = eom_date.strftime('%Y-%m-%d')
    start_equity_str = raw_data.get("prev_date_str", som_str)
    start_equity_date = datetime.strptime(start_equity_str, "%Y%m%d")
    
    wb = Workbook()
    # Force full recalculation on open so formula outputs are fresh in Excel.
    wb.calculation.calcMode = "auto"
    wb.calculation.fullCalcOnLoad = True
    col_maps = {}
    raw_tab_rows = {}

    # NOTE: keep Transaction Records helper columns formulaic in Excel so the workbook is fully auditable.
    # (We make the formulas resilient to Google Sheets by using string-key lookups + numeric flags.)

    # Remove default empty sheet so we fully control tab ordering
    if wb.active and wb.active.title == "Sheet":
        wb.remove(wb.active)

    # =========================================================================
    # FRONT TAB: v8 → v9 change log (for external review)
    # =========================================================================
    ws_updates = wb.create_sheet("00_V8-to-V9_Updates")
    ws_updates.freeze_panes = "A2"
    ws_updates.column_dimensions["A"].width = 140

    updates_lines = [
        "**Binance Quantity Walk (June 2025) v8 → v9 change log**",
        "",
        "# ❯ Summary",
        "This workbook version (v9) implements Binance feedback for USDⓈ-Margined Futures (USD-M) wallet balances, withdrawal fee treatment, Spot trade deduplication, and a new futures-transfer backfill source.",
        "The v8 workbook remains unchanged.",
        "",
        "# ❯ New inputs added (June)",
        "- **Transaction Records export added**: `Raw Files/activity_transaction_records.csv`",
        "  - Source: Assets History → Export Transaction Records (main account export with all sub-accounts selected)",
        "  - Columns used: `User_ID, UTC_Time, Account, Operation, Coin, Change, Remark`",
        "",
        "# ❯ Change 1: USD-M Futures wallet balance for opening/closing (USDT)",
        "- **Reason**: Binance PnL uses wallet balance, and wallet balance excludes Unrealized Profit and Loss (PnL).",
        "- **Definition confirmed by Binance**: Wallet balance = Margin balance − Σ(Unrealized PnL) across all symbols for that UID on that date.",
        "- **Implementation**:",
        "  - Added raw tab `Raw_Stmt_UM_Position` sourced from `statement_um_position.csv` (Unrealized PnL by symbol).",
        "  - Updated `Full_Detail` Opening_Bal and Closing_Bal formulas for `Wallet_Type = UM Futures` and `Asset = USDT` to subtract summed Unrealized PnL from Margin balance using `SUMIFS`.",
        "",
        "# ❯ Change 2: Withdrawal fee included in outflow",
        "- **Reason**: Binance confirmed withdrawal fees must be included in outflow when deducted from the source account.",
        "- **Implementation**:",
        "  - Updated `Full_Detail → Withdrawals` to sum `Withdraw Amount + Transaction Fee` (in the withdrawal asset) and display as a negative outflow.",
        "",
        "# ❯ Change 3: Spot trade deduplication",
        "- **Reason**: Binance identified duplicated Spot trade rows in the June export (example: same-side duplicate record).",
        "- **Implementation**:",
        "  - Added strict deduplication for Spot trades using a deterministic key:",
        "    - `User ID, Trade ID, Order ID, Insert Time, Symbol, Side, Price, Quantity, Fee, Commission Asset`",
        "  - Applied during activity loading and workbook raw-tab loading to prevent double counting in formulas.",
        "",
        "# ❯ Change 4: Futures transfer backfill using Transaction Records",
        "- **Reason**: Binance noted standard transfer exports can miss futures internal transfers; Transaction Records provides cross-wallet, per-asset changes.",
        "- **Implementation**:",
        "  - Added raw tab `Raw_Transaction_Records` sourced from `activity_transaction_records.csv`.",
        "  - Added `SUMIFS` components into `Full_Detail → Transfers_In` and `Transfers_Out` for `UM Futures` and `Cross Margin` wallets.",
        "  - Classifier: `Operation` contains “Transfer” (plus “Asset - Transfer”).",
        "",
        "# ❯ Change 5: Versioning and publishing discipline",
        "- v8 preserved: `Binance_Quantity_Walk_202506_v8.xlsx` unchanged.",
        "- v9 published separately: `Binance_Quantity_Walk_202506_v9.xlsx`.",
        "",
        "# ❯ Reconciliation status",
        "- The June reconciliation check ties to zero variances across all wallet types using `balances.csv` and `activities.csv`.",
        "",
        "*End of change log.*",
    ]

    # =========================================================================
    # Pricing_Data_BN: transfer-time pricing (Binance-provided)
    # =========================================================================
    #
    # Binance only provided special transfer-time pricing for June 2025.
    # For all other months, we intentionally omit the `Pricing_Data_BN` tab and rely on:
    # - `Pricing_Data_TxTime` (1-second klines, exact-second joins)
    # - daily `Pricing_Data` (fallback)
    include_bn_pricing = month_str == "2025-06"
    pricing_bn_df = pricing_bn_df if pricing_bn_df is not None else pd.DataFrame()
    if include_bn_pricing:
        ws_bn = wb.create_sheet("Pricing_Data_BN")
        pricing_bn_export = pricing_bn_df.copy()
        if len(pricing_bn_export) == 0:
            # Minimal schema required by formulas (avoid bloating the workbook).
            pricing_bn_export = pd.DataFrame(
                columns=[
                    "base_asset",
                    "quote_asset",
                    "Lookup_Key",
                    "exchange_rate",
                    "rate_time",
                    "rate_time_str",
                    "dt",
                ]
            )
        if len(pricing_bn_export) >= 0:
            # IMPORTANT: Write `rate_time` as a real Excel datetime (not a string) so SUMIFS can match it
            # to `Raw_Transaction_Records[Rate_Time]`, which is an Excel datetime serial number.
            if "rate_time" in pricing_bn_export.columns:
                pricing_bn_export["rate_time"] = pd.to_datetime(
                    pricing_bn_export["rate_time"], errors="coerce"
                ).dt.to_pydatetime()
                # Keep a text copy for string-key matching (Sheets-safe)
                pricing_bn_export["rate_time_str"] = pd.to_datetime(
                    pricing_bn_export["rate_time"], errors="coerce"
                ).dt.strftime("%Y-%m-%d %H:%M:%S")
            if "dt" in pricing_bn_export.columns:
                pricing_bn_export["dt"] = pd.to_datetime(pricing_bn_export["dt"], errors="coerce").dt.date

            # Lookup key for exact-second match: BASE|USDT|YYYY-MM-DD HH:MM:SS
            try:
                pricing_bn_export["Lookup_Key"] = (
                    pricing_bn_export["base_asset"].astype(str).str.strip()
                    + "|USDT|"
                    + pricing_bn_export["rate_time_str"].astype(str).str.slice(0, 19)
                )
            except Exception:
                pass

            for r_idx, row in enumerate(dataframe_to_rows(pricing_bn_export, index=False, header=True), 1):
                for c_idx, value in enumerate(row, 1):
                    ws_bn.cell(row=r_idx, column=c_idx, value=value)
            style_raw_tab(ws_bn, pricing_bn_export)
            # Ensure date/time columns are formatted as dates (keeps display consistent and avoids text coercion)
            if "rate_time" in pricing_bn_export.columns:
                rt_idx = list(pricing_bn_export.columns).index("rate_time") + 1
                for r in range(2, len(pricing_bn_export) + 2):
                    ws_bn.cell(row=r, column=rt_idx).number_format = "yyyy-mm-dd hh:mm:ss"
            if "rate_time_str" in pricing_bn_export.columns:
                rts_idx = list(pricing_bn_export.columns).index("rate_time_str") + 1
                for r in range(2, len(pricing_bn_export) + 2):
                    ws_bn.cell(row=r, column=rts_idx).number_format = "@"
            if "dt" in pricing_bn_export.columns:
                dt_idx = list(pricing_bn_export.columns).index("dt") + 1
                for r in range(2, len(pricing_bn_export) + 2):
                    ws_bn.cell(row=r, column=dt_idx).number_format = "yyyy-mm-dd"
            add_raw_tab_standardization_notes(
                ws_bn,
                pricing_bn_export,
                [
                    "Source: `pricing_data_bn.csv` in the month folder root (exported from Binance-added `Pricing_Data_BN` tab).",
                    "This table provides transfer-time exchange rates at second-level granularity for a limited set of (timestamp, asset) points.",
                    "Used by `Raw_Transaction_Records` to value internal transfers at transfer-time price (per Binance guidance).",
                    "Added `Lookup_Key` and `rate_time_str` to support Sheets-safe string-key VLOOKUP joins (BASE|USDT|YYYY-MM-DD HH:MM:SS).",
                ],
            )
            raw_tab_rows["Pricing_Data_BN"] = len(pricing_bn_export) + 1
            col_maps["Pricing_Data_BN"] = {col: get_column_letter(i + 1) for i, col in enumerate(pricing_bn_export.columns)}

    # =========================================================================
    # Pricing_Data_TxTime: transaction-time pricing (Binance Spot API 1-second klines)
    # =========================================================================
    pricing_tx_df = pricing_tx_df if pricing_tx_df is not None else pd.DataFrame()
    ws_tx = wb.create_sheet("Pricing_Data_TxTime")
    pricing_tx_export = pricing_tx_df.copy()
    if len(pricing_tx_export) == 0:
        pricing_tx_export = pd.DataFrame(
            columns=[
                "base_asset",
                "quote_asset",
                "Lookup_Key",
                "exchange_rate",
                "rate_time",
                "rate_time_str",
                "dt",
            ]
        )
    # If the TxTime pricing dataset is too large for Excel, downselect to only
    # the exact-second keys present in Transaction Records for this month.
    # This preserves pricing integrity for all transfer-time valuations while
    # keeping the workbook within Excel's row limit.
    if len(pricing_tx_export) >= EXCEL_MAX_ROWS and "transaction_records" in raw_data:
        tx_df = raw_data["transaction_records"]
        if "Coin" in tx_df.columns and "UTC_Time" in tx_df.columns:
            tx_keys = (
                tx_df[["Coin", "UTC_Time"]]
                .dropna()
                .astype(str)
                .assign(
                    base_asset=lambda d: d["Coin"].str.strip().str.upper(),
                    rate_time_str=lambda d: d["UTC_Time"].str.strip().str.slice(0, 19),
                )
            )
            tx_keys["Lookup_Key"] = tx_keys["base_asset"] + "|USDT|" + tx_keys["rate_time_str"]
            key_set = set(tx_keys["Lookup_Key"].tolist())
            if "base_asset" in pricing_tx_export.columns and "rate_time_str" in pricing_tx_export.columns:
                pricing_tx_export["Lookup_Key"] = (
                    pricing_tx_export["base_asset"].astype(str).str.strip()
                    + "|USDT|"
                    + pricing_tx_export["rate_time_str"].astype(str).str.slice(0, 19)
                )
                pricing_tx_export = pricing_tx_export[pricing_tx_export["Lookup_Key"].isin(key_set)].copy()
                # Drop the helper if it wasn't part of the original schema.
                if "Lookup_Key" not in pricing_tx_df.columns:
                    pricing_tx_export = pricing_tx_export.drop(columns=["Lookup_Key"], errors="ignore")
    # Lookup key for exact-second match: BASE|USDT|rate_time_str
    try:
        if "base_asset" in pricing_tx_export.columns and "rate_time_str" in pricing_tx_export.columns:
            pricing_tx_export["Lookup_Key"] = (
                pricing_tx_export["base_asset"].astype(str).str.strip()
                + "|USDT|"
                + pricing_tx_export["rate_time_str"].astype(str).str.slice(0, 19)
            )
    except Exception:
        pass
    if "rate_time" in pricing_tx_export.columns:
        pricing_tx_export["rate_time"] = pd.to_datetime(pricing_tx_export["rate_time"], errors="coerce").dt.to_pydatetime()
    if "dt" in pricing_tx_export.columns:
        pricing_tx_export["dt"] = pd.to_datetime(pricing_tx_export["dt"], errors="coerce").dt.date
    for r_idx, row in enumerate(dataframe_to_rows(pricing_tx_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_tx.cell(row=r_idx, column=c_idx, value=value)
    style_raw_tab(ws_tx, pricing_tx_export)
    if "rate_time" in pricing_tx_export.columns:
        rt_idx = list(pricing_tx_export.columns).index("rate_time") + 1
        for r in range(2, len(pricing_tx_export) + 2):
            ws_tx.cell(row=r, column=rt_idx).number_format = "yyyy-mm-dd hh:mm:ss"
    if "rate_time_str" in pricing_tx_export.columns:
        rts_idx = list(pricing_tx_export.columns).index("rate_time_str") + 1
        for r in range(2, len(pricing_tx_export) + 2):
            ws_tx.cell(row=r, column=rts_idx).number_format = "@"
    if "dt" in pricing_tx_export.columns:
        dt_idx = list(pricing_tx_export.columns).index("dt") + 1
        for r in range(2, len(pricing_tx_export) + 2):
            ws_tx.cell(row=r, column=dt_idx).number_format = "yyyy-mm-dd"
    add_raw_tab_standardization_notes(
        ws_tx,
        pricing_tx_export,
        [
            "Source: month-local `Raw Files/Transaction-Time-Pricing/pricing_transaction_time_binance_spot_1s_latest.csv` (derived from Binance Spot Application Programming Interface (API) 1-second klines).",
            "This is the transaction-time pricing dataset used to value Transaction Records at exact-second timestamps.",
            "Schema is normalized to align with SUMIFS lookups: (base_asset, quote_asset=USDT, rate_time_str) -> exchange_rate.",
            "`rate_time_str` is used for Excel joins to avoid datetime serial rounding mismatch.",
            "This is NOT Binance-provided special pricing. Binance-provided transfer-time rates (when supplied) are stored separately in `Pricing_Data_BN`.",
            "If the 1-second dataset exceeds Excel row limits, it is filtered to the exact-second keys present in `Raw_Transaction_Records` for the month.",
        ],
    )
    raw_tab_rows["Pricing_Data_TxTime"] = len(pricing_tx_export) + 1
    col_maps["Pricing_Data_TxTime"] = {col: get_column_letter(i + 1) for i, col in enumerate(pricing_tx_export.columns)}

    # =========================================================================
    for i, line in enumerate(updates_lines, start=1):
        ws_updates.cell(row=i, column=1, value=line)

    # =========================================================================
    # Raw PDF PnL import (Binance-provided workbook)
    # =========================================================================
    # If a Binance PnL workbook exists in the month folder (e.g., "6. Binance_PNL_Jun2025.xlsx"),
    # load its Summary table into a raw tab so downstream comparisons are formulaic.
    raw_pnl_df = None
    pdf_accounts: list[str] = []
    try:
        month_folder = get_month_path(month_str)
        candidates = sorted(
            [
                p
                for p in month_folder.glob("*Binance_PNL*.xlsx")
                if p.is_file() and ("analysis" not in p.name.lower())
            ],
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if candidates:
            src = candidates[0]
            xls = pd.ExcelFile(src)
            if "Summary" in xls.sheet_names:
                # The Summary sheet often has a title row above the header.
                # Find the header row by scanning for "Account Name" and then read from there.
                preview = pd.read_excel(src, sheet_name="Summary", header=None, nrows=50)
                header_row = None
                for i in range(len(preview)):
                    row_vals = [str(x).strip() for x in preview.iloc[i].tolist() if pd.notna(x)]
                    if "Account Name" in row_vals and any("PNL" in v.upper() for v in row_vals):
                        header_row = i
                        break
                if header_row is None:
                    raw_pnl_df = pd.read_excel(src, sheet_name="Summary")
                else:
                    raw_pnl_df = pd.read_excel(src, sheet_name="Summary", header=header_row)
                raw_pnl_df.columns = [str(c).strip() for c in raw_pnl_df.columns]
    except Exception:
        raw_pnl_df = None

    if raw_pnl_df is not None and len(raw_pnl_df) > 0:
        if "Account Name" in raw_pnl_df.columns:
            pdf_accounts = [str(x) for x in raw_pnl_df["Account Name"].dropna().unique().tolist()]
            # Exclude summary rows that sometimes appear in the PDF workbook.
            pdf_accounts = [a for a in pdf_accounts if a.strip().upper() not in {"TOTAL", "TOTALS"}]
        ws_pdf = wb.create_sheet("Raw_PDF_PnL")
        df = raw_pnl_df.copy()
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws_pdf.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws_pdf, df)
        add_raw_tab_standardization_notes(
            ws_pdf,
            df,
            [
                "Source: the most recently modified `*Binance_PNL*.xlsx` file in the month folder (excluding *Analysis* workbooks).",
                "Input sheet: `Summary` (header row is detected by scanning for a row containing `Account Name` and a `PNL`-like column).",
                "Rows/columns are copied as-is into this tab (no transformation), so downstream comparisons are formulaic and reproducible.",
            ],
        )
        raw_tab_rows["Raw_PDF_PnL"] = len(df) + 1
        col_maps["Raw_PDF_PnL"] = {col: get_column_letter(i + 1) for i, col in enumerate(df.columns)}

    # Build optional adjustments (reclass residuals into P&L vs Transfers with an audit note trail)
    adjustments_df = _build_adjustments_table(month_str)
    
    # =========================================================================
    # RAW DATA TABS FIRST
    # =========================================================================
    
    # --- Raw_Stmt_Spot ---
    if 'statements_spot' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_Spot")
        df = raw_data['statements_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/statement_spot.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json` (UID → friendly account name).",
                "Added column `Wallet_Type` = `Spot` (constant for this statement).",
                "No rows are removed in this step; this tab is the statement export with lightweight standardization for consistent SUMIFS joins.",
            ],
        )
        raw_tab_rows['Raw_Stmt_Spot'] = len(df) + 1
        col_maps['Raw_Stmt_Spot'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Stmt_UM ---
    if 'statements_um' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_UM")
        df = raw_data['statements_um']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/statement_um_asset.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `UM Futures` (constant for this statement).",
                "Important: the summary tabs use this statement plus `Raw_Stmt_UM_Position` to derive UM wallet balance (Margin Balance - Unrealized PnL).",
            ],
        )
        raw_tab_rows['Raw_Stmt_UM'] = len(df) + 1
        col_maps['Raw_Stmt_UM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}

    # --- Raw_Stmt_UM_Position ---
    if 'statements_um_position' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_UM_Position")
        df = raw_data['statements_um_position']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/statement_um_position.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `UM Futures` (constant).",
                "Casted `Unrealized PNL` to numeric (non-numeric values coerced to 0) so formulas can subtract it from Margin Balance to get Wallet Balance.",
            ],
        )
        raw_tab_rows['Raw_Stmt_UM_Position'] = len(df) + 1
        col_maps['Raw_Stmt_UM_Position'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Stmt_CM ---
    if 'statements_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_CM")
        df = raw_data['statements_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/statement_cross_margin.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Cross Margin` (constant).",
                "No rows are removed in this step; this tab is the statement export with lightweight standardization for consistent joins.",
            ],
        )
        raw_tab_rows['Raw_Stmt_CM'] = len(df) + 1
        col_maps['Raw_Stmt_CM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}

    # --- Raw_Stmt_Funding ---
    if 'statements_funding' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_Funding")
        df = raw_data['statements_funding']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/statement_funding.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Funding` (constant for this statement).",
                "No rows are removed in this step; this tab is the statement export with lightweight standardization for consistent SUMIFS joins.",
            ],
        )
        raw_tab_rows['Raw_Stmt_Funding'] = len(df) + 1
        col_maps['Raw_Stmt_Funding'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Trades_Spot ---
    if 'trades_spot' in raw_data:
        ws = wb.create_sheet("Raw_Trades_Spot")
        df = raw_data['trades_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_trades_spot.csv` for the month folder.",
                "Deduped rows on (User ID, Trade ID, Order ID, Insert Time, Symbol, Side, Price, Quantity, Fee, Commission Asset), keeping first occurrence.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Spot` (constant).",
                "Parsed `Symbol` into `Base_Asset` and `Quote_Asset` using a deterministic quote-asset suffix list.",
                "Added derived columns used by SUMIFS: `Base_Buy_Qty`, `Base_Sell_Qty`, `Quote_Spent`, `Quote_Received`, and `Fee_Qty` (=ABS(Fee)).",
                "If the raw export exceeds Excel row limits, this tab is written as an aggregated view (grouped and summed) to preserve formulaic traceability without breaking Excel.",
            ],
        )
        raw_tab_rows['Raw_Trades_Spot'] = len(df) + 1
        col_maps['Raw_Trades_Spot'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Trades_CM ---
    if 'trades_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Trades_CM")
        df = raw_data['trades_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_trades_cross_margin.csv` if present; otherwise a month-slice from the unmodified master export (Option B).",
                "Added `__Source` = `MONTHLY` or `MASTER` so auditors can see provenance.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Cross Margin` (constant).",
                "Parsed `Symbol` into `Base_Asset` and `Quote_Asset` and added the same SUMIFS-supporting derived columns as Spot trades.",
            ],
        )
        raw_tab_rows['Raw_Trades_CM'] = len(df) + 1
        col_maps['Raw_Trades_CM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Trades_UM ---
    if 'trades_um' in raw_data:
        ws = wb.create_sheet("Raw_Trades_UM")
        df = raw_data['trades_um']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_trades_um.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `UM Futures` (constant).",
                "Added `Fee_Qty` (=ABS(Fee)) so UM commission can be summed formulaically in summary tabs.",
                "Note: this tab does not compute realized futures PnL; it supports fee/commission attribution only.",
            ],
        )
        raw_tab_rows['Raw_Trades_UM'] = len(df) + 1
        col_maps['Raw_Trades_UM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Transfers ---
    if 'transfers' in raw_data:
        ws = wb.create_sheet("Raw_Transfers")
        df = raw_data['transfers']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_transfers.csv` for the month folder.",
                "Filtered to `Status` = `SUCCESS` (case-insensitive) when the Status column is present (failed transfers do not impact balances).",
                "Added `From_Account_Name` and `To_Account_Name` by mapping `From`/`To` UID values via `config.json`.",
                "Added `User_Account_Name` by mapping `User ID` via `config.json` (parent UID).",
                "Set default `Wallet_Type` = `Spot` for transfers (routing is refined below for special cases).",
                "Added `Effective_To_Account_Name` and `Effective_From_Account_Name` for Tran Type = -60 orphan sub-account routing (prevents parent-account variances).",
                "For Tran Type = -60 where both endpoints are orphan sub-accounts AND the parent UID is in statement balances, attribute as a consolidated Cross Margin transfer-in to the parent and ignore the orphan-from side (`__IGNORED_ORPHAN_SUBACCOUNT__`).",
            ],
        )
        raw_tab_rows['Raw_Transfers'] = len(df) + 1
        col_maps['Raw_Transfers'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}

    # --- Raw_Transaction_Records ---
    if 'transaction_records' in raw_data:
        ws = wb.create_sheet("Raw_Transaction_Records")
        df = raw_data['transaction_records']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                f"Source: `Raw Files/activity_transaction_records_{month_str}.csv` if present; otherwise legacy `activity_transaction_records.csv`.",
                "Month filtering happens when creating the month-slice file (this tab loads the already-sliced month file).",
                "Rows are copied into this tab without deduplication (we trust the exchange export for this report).",
                "Added `User ID` as an alias of `User_ID` for consistency with other raw exports.",
                "Added `Account_Name` by mapping `User ID` via `config.json`.",
                "Added `Asset` = `Coin` and cast `Change` to numeric (non-numeric coerced to 0).",
                "Added `Wallet_Type` by mapping `Account` (Spot / USD-M Futures / Cross Margin → Spot / UM Futures / Cross Margin).",
                "Added `Is_Internal_Transfer` flag and `Change_Pos`/`Change_Neg` helper columns for formulaic transfer backfills.",
                "Added helper columns (`Date_Str`, `Rate_Time`, `Rate_Time_Str`, `Price_USD`, `Price_Source`, `Change_USD`, `Is_PDF_Flow`).",
                "`Price_USD` / `Price_Source` / `Change_USD` / `Is_PDF_Flow` are populated by Excel formulas for auditability.",
                "To make the workbook robust in Google Sheets, pricing lookups use string keys (no datetime serial matching) and `Is_PDF_Flow` is a numeric 1/0 flag for SUMIFS criteria.",
            ],
        )
        raw_tab_rows['Raw_Transaction_Records'] = len(df) + 1
        col_maps['Raw_Transaction_Records'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}

        # Populate helper columns formulaically for PDF PnL bridge.
        cm_tx = col_maps['Raw_Transaction_Records']
        n_tx_rows = raw_tab_rows['Raw_Transaction_Records']
        utc_col = cm_tx.get("UTC_Time")
        coin_col = cm_tx.get("Coin")
        op_col = cm_tx.get("Operation")
        acc_col = cm_tx.get("Account_Name")
        chg_col = cm_tx.get("Change")
        date_col = cm_tx.get("Date_Str")
        rt_col = cm_tx.get("Rate_Time")
        rts_col = cm_tx.get("Rate_Time_Str")
        px_col = cm_tx.get("Price_USD")
        src_col = cm_tx.get("Price_Source")
        usd_col = cm_tx.get("Change_USD")
        flow_col = cm_tx.get("Is_PDF_Flow")

        if utc_col and coin_col and chg_col and date_col and rt_col and rts_col and px_col and src_col and usd_col and op_col and flow_col and acc_col:
            date_idx = column_index_from_string(date_col)
            rt_idx = column_index_from_string(rt_col)
            rts_idx = column_index_from_string(rts_col)
            px_idx = column_index_from_string(px_col)
            src_idx = column_index_from_string(src_col)
            usd_idx = column_index_from_string(usd_col)
            flow_idx = column_index_from_string(flow_col)

            # Build lookup column letters for INDEX/MATCH keys.
            bn_key_col = bn_rate_col = None
            if "Pricing_Data_BN" in col_maps:
                cm_bn = col_maps["Pricing_Data_BN"]
                bn_key_col = cm_bn.get("Lookup_Key")
                bn_rate_col = cm_bn.get("exchange_rate")

            tx_key_col = tx_rate_col = None
            if "Pricing_Data_TxTime" in col_maps:
                cm_t = col_maps["Pricing_Data_TxTime"]
                tx_key_col = cm_t.get("Lookup_Key")
                tx_rate_col = cm_t.get("exchange_rate")

            d_key_col = d_px_col = None
            if "Pricing_Data" in col_maps:
                cm_d = col_maps["Pricing_Data"]
                d_key_col = cm_d.get("Lookup_Key")
                d_px_col = cm_d.get("Price_USD")

            # If key columns are missing (older workbooks), fall back to 0.
            for r in range(2, n_tx_rows + 1):
                # Date_Str: YYYY-MM-DD from UTC_Time
                ws.cell(row=r, column=date_idx, value=f'=LEFT({utc_col}{r},10)')
                # Rate_Time: Excel datetime from UTC_Time (display only; do not use for joins)
                ws.cell(
                    row=r,
                    column=rt_idx,
                    value=f'=IFERROR(DATEVALUE(LEFT({utc_col}{r},10))+TIMEVALUE(MID({utc_col}{r},12,8)),"")',
                )
                ws.cell(row=r, column=rt_idx).number_format = "yyyy-mm-dd hh:mm:ss"
                # Rate_Time_Str: canonical timestamp key (text)
                ws.cell(row=r, column=rts_idx, value=f'=LEFT({utc_col}{r},19)')

                # Keys
                # WBTC should price off BTC (wrapped, illiquid pair sometimes diverges)
                key_tx = f'(IF({coin_col}{r}=\"WBTC\",\"BTC\",{coin_col}{r})&\"|USDT|\"&{rts_col}{r})'

                # Price_USD (stablecoins hardcoded)
                stable = f'OR({coin_col}{r}=\"USDT\",{coin_col}{r}=\"USDC\",{coin_col}{r}=\"BUSD\",{coin_col}{r}=\"FDUSD\",{coin_col}{r}=\"TUSD\",{coin_col}{r}=\"USDP\",{coin_col}{r}=\"DAI\")'
                # INDEX/MATCH (exact match) so we don't need columns reordered.
                bn_lookup = (
                    f'IFERROR(INDEX(Pricing_Data_BN!${bn_rate_col}:${bn_rate_col},MATCH({key_tx},Pricing_Data_BN!${bn_key_col}:${bn_key_col},0)),\"\")'
                    if (bn_key_col and bn_rate_col)
                    else '\"\"'
                )
                tx_lookup = (
                    f'IFERROR(INDEX(Pricing_Data_TxTime!${tx_rate_col}:${tx_rate_col},MATCH({key_tx},Pricing_Data_TxTime!${tx_key_col}:${tx_key_col},0)),\"\")'
                    if (tx_key_col and tx_rate_col)
                    else '\"\"'
                )
                # Daily fallback uses the original SUMIFS (Pricing_Data: Date=A, Asset=B, Price_USD=C).
                d_lookup = (
                    f'IFERROR(SUMIFS(Pricing_Data!$C:$C,Pricing_Data!$A:$A,{date_col}{r},Pricing_Data!$B:$B,{coin_col}{r}),0)'
                )
                ws.cell(
                    row=r,
                    column=px_idx,
                    value=f'=IF({stable},1,IF({bn_lookup}<>\"\",{bn_lookup},IF({tx_lookup}<>\"\",{tx_lookup},{d_lookup})))',
                )

                # Price_Source (string)
                ws.cell(
                    row=r,
                    column=src_idx,
                    value=f'=IF({stable},\"STABLECOIN\",IF({bn_lookup}<>\"\",\"Pricing_Data_BN\",IF({tx_lookup}<>\"\",\"Pricing_Data_TxTime\",\"Pricing_Data\")))',
                )

                # Change_USD
                ws.cell(row=r, column=usd_idx, value=f'={chg_col}{r}*{px_col}{r}')

                # Is_PDF_Flow as numeric 1/0 (Sheets-friendly SUMIFS criteria)
                ws.cell(
                    row=r,
                    column=flow_idx,
                    value=(
                        f'=IF(AND('
                        f'{acc_col}{r}=\"OTC MARKETS 2 XBTOI\",'
                        f'ISNUMBER(SEARCH(\"Transfer Between Main Account and Sub-Account\",{op_col}{r}))'
                        f'),0,'
                        f'IF(OR('
                        f'{op_col}{r}=\"Deposit\",'
                        f'{op_col}{r}=\"Withdraw\",'
                        f'AND(ISNUMBER(SEARCH(\"Transfer\",{op_col}{r})),'
                        f'NOT(ISNUMBER(SEARCH(\"Portfolio Margin Bankruptcy Loan\",{op_col}{r})))),'
                        f'{op_col}{r}=\"Distribution\",'
                        f'{op_col}{r}=\"Airdrop Assets\",'
                        f'AND({acc_col}{r}=\"DMM\",OR({op_col}{r}=\"Fee\",{op_col}{r}=\"Transaction Fee\"))'
                        f'),1,0))'
                    ),
                )
    
    # --- Raw_Deposits ---
    if 'deposits' in raw_data:
        ws = wb.create_sheet("Raw_Deposits")
        df = raw_data['deposits']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_deposits_crypto.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Spot` (deposit export is Spot wallet oriented).",
                "No rows are removed; this tab is the deposit export with lightweight standardization for consistent SUMIFS joins.",
            ],
        )
        raw_tab_rows['Raw_Deposits'] = len(df) + 1
        col_maps['Raw_Deposits'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Withdrawals ---
    if 'withdrawals' in raw_data:
        ws = wb.create_sheet("Raw_Withdrawals")
        df = raw_data['withdrawals']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_withdrawals_crypto.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `Spot` (withdrawal export is Spot wallet oriented).",
                "Note: summary tabs include both `Withdraw Amount` and `Transaction Fee` (fee treated as additional outflow in the same asset).",
            ],
        )
        raw_tab_rows['Raw_Withdrawals'] = len(df) + 1
        col_maps['Raw_Withdrawals'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Raw_Funding ---
    if 'funding_fees' in raw_data:
        ws = wb.create_sheet("Raw_Funding")
        df = raw_data['funding_fees']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        add_raw_tab_standardization_notes(
            ws,
            df,
            [
                "Source: `Raw Files/activity_funding_fees.csv` for the month folder.",
                "Added column `Account_Name` by mapping `User ID` via `config.json`.",
                "Added column `Wallet_Type` = `UM Futures` (funding fees apply to UM Futures positions).",
                "No rows are removed; this tab is the funding export with lightweight standardization for consistent SUMIFS joins.",
            ],
        )
        raw_tab_rows['Raw_Funding'] = len(df) + 1
        col_maps['Raw_Funding'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
    
    # --- Pricing_Data ---
    ws_price = wb.create_sheet("Pricing_Data")
    prices_export = prices_df.copy()
    prices_export['Date'] = prices_export['Date'].dt.strftime('%Y-%m-%d')
    # Add a deterministic string lookup key (text):
    # Lookup_Key = ASSET|DATE
    try:
        prices_export["Lookup_Key"] = (
            prices_export["Asset"].astype(str).str.strip() + "|" + prices_export["Date"].astype(str).str.strip()
        )
    except Exception:
        pass
    for r_idx, row in enumerate(dataframe_to_rows(prices_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_price.cell(row=r_idx, column=c_idx, value=value)
    style_raw_tab(ws_price, prices_export)
    add_raw_tab_standardization_notes(
        ws_price,
        prices_export,
        [
            "Source: `prices.csv` in the month folder (generated from Binance daily klines close prices via `build_price_table_binance.py`).",
            "Dates are normalized to `YYYY-MM-DD` for consistent lookups.",
            "Added `Lookup_Key` = `Asset|Date` (text) so Google Sheets can use exact-match VLOOKUP without datetime serial issues.",
            "No other transformation; this tab is used as the daily price source for USD equivalent tables and Transaction Records fallback pricing.",
        ],
    )
    n_price = len(prices_export) + 1
    col_maps['Pricing_Data'] = {col: get_column_letter(i+1) for i, col in enumerate(prices_export.columns)}

    # --- Daily_Snap_Proto (prototype daily snapshot grid used for PDF PnL tie) ---
    daily_rows = get_daily_snapshot_rows(raw_data, month_str)
    if daily_rows:
        if "Daily_Snap_Proto" in wb.sheetnames:
            del wb["Daily_Snap_Proto"]
        ws_snap = wb.create_sheet("Daily_Snap_Proto")
        headers = [
            "Account_Name",
            "Wallet_Type",
            "Asset",
            "Date_Int",
            "Date_Text",
            "Balance",
            "Price_USD",
            "Price_Source",
            "USD_Value",
        ]
        ws_snap.append(headers)

        def _col(cm, *names):
            for name in names:
                if name in cm:
                    return cm[name]
            return None

        cm_spot = col_maps.get("Raw_Stmt_Spot", {})
        cm_um = col_maps.get("Raw_Stmt_UM", {})
        cm_um_pos = col_maps.get("Raw_Stmt_UM_Position", {})
        cm_cm = col_maps.get("Raw_Stmt_CM", {})
        cm_funding = col_maps.get("Raw_Stmt_Funding", {})
        cm_pxt = col_maps.get("Pricing_Data_TxTime", {})
        cm_pd = col_maps.get("Pricing_Data", {})

        n_spot = raw_tab_rows.get("Raw_Stmt_Spot", 1)
        n_um = raw_tab_rows.get("Raw_Stmt_UM", 1)
        n_um_pos = raw_tab_rows.get("Raw_Stmt_UM_Position", 1)
        n_cm = raw_tab_rows.get("Raw_Stmt_CM", 1)
        n_funding = raw_tab_rows.get("Raw_Stmt_Funding", 1)

        stable_list = sorted(set(STABLECOINS) | {"USDP", "DAI"})
        dq = '"'

        for idx, (acct, wallet, asset, date_int) in enumerate(daily_rows, start=2):
            ws_snap.cell(row=idx, column=1, value=acct)
            ws_snap.cell(row=idx, column=2, value=wallet)
            ws_snap.cell(row=idx, column=3, value=asset)
            ws_snap.cell(row=idx, column=4, value=date_int)
            ws_snap.cell(
                row=idx,
                column=5,
                value=f'=LEFT(TEXT(D{idx},"00000000"),4)&"-"&MID(TEXT(D{idx},"00000000"),5,2)&"-"&RIGHT(TEXT(D{idx},"00000000"),2)',
            )

            # Balance formulas by wallet
            unreal_for_usd = None
            if wallet == "Spot" and cm_spot:
                bal_col = _col(cm_spot, "Total")
                acct_col = _col(cm_spot, "Account_Name")
                asset_col = _col(cm_spot, "Asset")
                date_col = _col(cm_spot, "Date (UTC)")
                bal = (
                    f'=IFERROR(SUMIFS(Raw_Stmt_Spot!${bal_col}$2:${bal_col}${n_spot},'
                    f'Raw_Stmt_Spot!${acct_col}$2:${acct_col}${n_spot},A{idx},'
                    f'Raw_Stmt_Spot!${asset_col}$2:${asset_col}${n_spot},C{idx},'
                    f'Raw_Stmt_Spot!${date_col}$2:${date_col}${n_spot},D{idx}),0)'
                )
            elif wallet == "UM Futures" and cm_um:
                bal_col = _col(cm_um, "Margin balance")
                acct_col = _col(cm_um, "Account_Name")
                asset_col = _col(cm_um, "Asset")
                date_col = _col(cm_um, "Date (UTC)")
                base_margin = (
                    f'IFERROR(SUMIFS(Raw_Stmt_UM!${bal_col}$2:${bal_col}${n_um},'
                    f'Raw_Stmt_UM!${acct_col}$2:${acct_col}${n_um},A{idx},'
                    f'Raw_Stmt_UM!${asset_col}$2:${asset_col}${n_um},C{idx},'
                    f'Raw_Stmt_UM!${date_col}$2:${date_col}${n_um},D{idx}),0)'
                )
                unr_col = _col(cm_um_pos, "Unrealized PNL", "Unrealized PnL")
                if unr_col:
                    unr_acct = _col(cm_um_pos, "Account_Name")
                    unr_date = _col(cm_um_pos, "Date (UTC)")
                    unreal = (
                        f'IFERROR(SUMIFS(Raw_Stmt_UM_Position!${unr_col}$2:${unr_col}${n_um_pos},'
                        f'Raw_Stmt_UM_Position!${unr_acct}$2:${unr_acct}${n_um_pos},A{idx},'
                        f'Raw_Stmt_UM_Position!${unr_date}$2:${unr_date}${n_um_pos},D{idx}),0)'
                    )
                    unreal_for_usd = unreal
                else:
                    unreal = "0"
                bal = f'=IF(C{idx}="USDT",({base_margin})-({unreal}),{base_margin})'
            elif wallet == "Cross Margin" and cm_cm:
                bal_col = _col(cm_cm, "Total")
                acct_col = _col(cm_cm, "Account_Name")
                asset_col = _col(cm_cm, "Asset")
                date_col = _col(cm_cm, "Date (UTC)")
                bal = (
                    f'=IFERROR(SUMIFS(Raw_Stmt_CM!${bal_col}$2:${bal_col}${n_cm},'
                    f'Raw_Stmt_CM!${acct_col}$2:${acct_col}${n_cm},A{idx},'
                    f'Raw_Stmt_CM!${asset_col}$2:${asset_col}${n_cm},C{idx},'
                    f'Raw_Stmt_CM!${date_col}$2:${date_col}${n_cm},D{idx}),0)'
                )
            elif wallet == "Funding" and cm_funding:
                bal_col = _col(cm_funding, "Total")
                acct_col = _col(cm_funding, "Account_Name")
                asset_col = _col(cm_funding, "Asset")
                date_col = _col(cm_funding, "Date (UTC)")
                bal = (
                    f'=IFERROR(SUMIFS(Raw_Stmt_Funding!${bal_col}$2:${bal_col}${n_funding},'
                    f'Raw_Stmt_Funding!${acct_col}$2:${acct_col}${n_funding},A{idx},'
                    f'Raw_Stmt_Funding!${asset_col}$2:${asset_col}${n_funding},C{idx},'
                    f'Raw_Stmt_Funding!${date_col}$2:${date_col}${n_funding},D{idx}),0)'
                )
            else:
                bal = "=0"
            ws_snap.cell(row=idx, column=6, value=bal)

            stable_cond = "OR(" + ",".join([f'C{idx}={dq}{s}{dq}' for s in stable_list]) + ")"
            if cm_pxt:
                tx_rate_col = _col(cm_pxt, "exchange_rate")
                tx_key_col = _col(cm_pxt, "Lookup_Key")
                key_tx = f'(C{idx}&{dq}|USDT|{dq}&E{idx}&{dq} 00:00:00{dq})'
                tx_lookup = f'IFERROR(INDEX(Pricing_Data_TxTime!${tx_rate_col}:${tx_rate_col},MATCH({key_tx},Pricing_Data_TxTime!${tx_key_col}:${tx_key_col},0)),{dq}{dq})'
            else:
                tx_lookup = f'{dq}{dq}'

            d_price_col = _col(cm_pd, "Price_USD")
            d_date_col = _col(cm_pd, "Date")
            d_asset_col = _col(cm_pd, "Asset")
            d_lookup = f'IFERROR(SUMIFS(Pricing_Data!${d_price_col}:${d_price_col},Pricing_Data!${d_date_col}:${d_date_col},E{idx},Pricing_Data!${d_asset_col}:${d_asset_col},C{idx}),0)'

            ws_snap.cell(
                row=idx,
                column=7,
                value=f'=IF({stable_cond},1,IF({tx_lookup}<>{dq}{dq},{tx_lookup},{d_lookup}))',
            )
            ws_snap.cell(
                row=idx,
                column=8,
                value=f'=IF({stable_cond},{dq}STABLECOIN{dq},IF({tx_lookup}<>{dq}{dq},{dq}Pricing_Data_TxTime{dq},{dq}Pricing_Data{dq}))',
            )
            usd_stmt_inner = None
            if wallet == "Spot" and cm_spot:
                amt_col = _col(cm_spot, "Amount_BUSD")
                if amt_col:
                    usd_stmt_inner = (
                        f'IFERROR(SUMIFS(Raw_Stmt_Spot!${amt_col}$2:${amt_col}${n_spot},'
                        f'Raw_Stmt_Spot!${acct_col}$2:${acct_col}${n_spot},A{idx},'
                        f'Raw_Stmt_Spot!${asset_col}$2:${asset_col}${n_spot},C{idx},'
                        f'Raw_Stmt_Spot!${date_col}$2:${date_col}${n_spot},D{idx}),{dq}{dq})'
                    )
            elif wallet == "Funding" and cm_funding:
                amt_col = _col(cm_funding, "Amount_BUSD")
                if amt_col:
                    usd_stmt_inner = (
                        f'IFERROR(SUMIFS(Raw_Stmt_Funding!${amt_col}$2:${amt_col}${n_funding},'
                        f'Raw_Stmt_Funding!${acct_col}$2:${acct_col}${n_funding},A{idx},'
                        f'Raw_Stmt_Funding!${asset_col}$2:${asset_col}${n_funding},C{idx},'
                        f'Raw_Stmt_Funding!${date_col}$2:${date_col}${n_funding},D{idx}),{dq}{dq})'
                    )
            elif wallet == "UM Futures" and cm_um:
                usd_col = _col(cm_um, "Margin_Balance_BUSD", "Margin balance BUSD", "Margin_Balance_BUSD")
                if usd_col:
                    base_usd = (
                        f'IFERROR(SUMIFS(Raw_Stmt_UM!${usd_col}$2:${usd_col}${n_um},'
                        f'Raw_Stmt_UM!${acct_col}$2:${acct_col}${n_um},A{idx},'
                        f'Raw_Stmt_UM!${asset_col}$2:${asset_col}${n_um},C{idx},'
                        f'Raw_Stmt_UM!${date_col}$2:${date_col}${n_um},D{idx}),{dq}{dq})'
                    )
                    if unreal_for_usd:
                        usd_stmt_inner = f'IF(C{idx}="USDT",({base_usd})-({unreal_for_usd}),{base_usd})'
                    else:
                        usd_stmt_inner = base_usd

            if usd_stmt_inner:
                usd_formula = f'=IF({usd_stmt_inner}="",F{idx}*G{idx},{usd_stmt_inner})'
            else:
                usd_formula = f'=F{idx}*G{idx}'
            ws_snap.cell(row=idx, column=9, value=usd_formula)

    # --- Raw_Adjustments (at end) ---
    if adjustments_df is not None and len(adjustments_df) > 0:
        ws_adj = wb.create_sheet("Raw_Adjustments")
        # Add a short note at top for auditors
        ws_adj.cell(row=1, column=1, value="Assumptions / reclasses used for this month (formula sources for Full_Detail)")
        ws_adj.cell(row=2, column=1, value="This table reclassifies residual balance-tie amounts into P&L (when sourced) and Transfers In/Out (remainder).")
        ws_adj.cell(row=3, column=1, value="Summary tabs remain formulaic; see Note column per row for sourcing details.")

        start_row = 5
        for r_idx, row in enumerate(dataframe_to_rows(adjustments_df, index=False, header=True), start_row):
            for c_idx, value in enumerate(row, 1):
                ws_adj.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws_adj, adjustments_df)
        raw_tab_rows['Raw_Adjustments'] = len(adjustments_df) + start_row
        col_maps['Raw_Adjustments'] = {col: get_column_letter(i+1) for i, col in enumerate(adjustments_df.columns)}
    
    # =========================================================================
    # Get row counts
    # =========================================================================
    n_spot = raw_tab_rows.get('Raw_Stmt_Spot', 2)
    n_um = raw_tab_rows.get('Raw_Stmt_UM', 2)
    n_um_pos = raw_tab_rows.get('Raw_Stmt_UM_Position', 2)
    n_cm = raw_tab_rows.get('Raw_Stmt_CM', 2)
    n_tx = raw_tab_rows.get('Raw_Transaction_Records', 2)
    n_trades_spot = raw_tab_rows.get('Raw_Trades_Spot', 2)
    n_trades_cm = raw_tab_rows.get('Raw_Trades_CM', 2)
    n_trades_um = raw_tab_rows.get('Raw_Trades_UM', 2)
    n_transfers = raw_tab_rows.get('Raw_Transfers', 2)
    n_deposits = raw_tab_rows.get('Raw_Deposits', 2)
    n_withdrawals = raw_tab_rows.get('Raw_Withdrawals', 2)
    n_funding = raw_tab_rows.get('Raw_Funding', 2)
    n_adj = raw_tab_rows.get('Raw_Adjustments', 5)  # default header area
    
    # =========================================================================
    # FULL_DETAIL TAB - SEPARATE COLUMNS (NO NETTING)
    # =========================================================================
    
    ws_detail = wb.create_sheet("Full_Detail")
    
    # Headers with SEPARATE columns for each activity type
    detail_headers = [
        'Account_Name', 'Asset', 'Wallet_Type',       # A, B, C
        'Opening_Bal',                                 # D
        'Trade_Buys', 'Trade_Sells', 'Trade_Fees',    # E, F, G (Spot/CM only)
        'UM_Commission', 'Funding_Fees', 'Derivatives_PnL',  # H, I, J (reclassed P&L only)
        'Deposits', 'Withdrawals',                     # K, L
        'Transfers_In', 'Transfers_Out',              # M, N
        'Total_Activity', 'Expected_Qty',              # O, P
        'Closing_Bal', 'Variance_Qty',                 # Q, R
        'Closing_Price', 'Variance_USD'                # S, T
    ]
    
    for c_idx, header in enumerate(detail_headers, 1):
        cell = ws_detail.cell(row=1, column=c_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER
    
    unique_rows = get_unique_rows(raw_data, month_str)
    print(f"  Unique Account×Asset×Wallet combinations: {len(unique_rows)}")
    
    for r_idx, (account, asset, wallet) in enumerate(unique_rows, 2):
        row_num = r_idx
        
        # A: Account_Name
        ws_detail.cell(row=row_num, column=1, value=account)
        # B: Asset
        ws_detail.cell(row=row_num, column=2, value=asset)
        # C: Wallet_Type
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_Bal - IFERROR wrapper for robustness
        if wallet == 'Spot' and 'Raw_Stmt_Spot' in col_maps:
            cm = col_maps['Raw_Stmt_Spot']
            opening_formula = f'=IFERROR(SUMIFS(Raw_Stmt_Spot!${cm["Total"]}$2:${cm["Total"]}${n_spot},Raw_Stmt_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_spot},A{row_num},Raw_Stmt_Spot!${cm["Asset"]}$2:${cm["Asset"]}${n_spot},B{row_num},Raw_Stmt_Spot!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_spot},{start_equity_str}),0)'
        elif wallet == 'UM Futures' and 'Raw_Stmt_UM' in col_maps:
            cm = col_maps['Raw_Stmt_UM']
            base_margin = f'IFERROR(SUMIFS(Raw_Stmt_UM!${cm["Margin balance"]}$2:${cm["Margin balance"]}${n_um},Raw_Stmt_UM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_um},A{row_num},Raw_Stmt_UM!${cm["Asset"]}$2:${cm["Asset"]}${n_um},B{row_num},Raw_Stmt_UM!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_um},{start_equity_str}),0)'
            if 'Raw_Stmt_UM_Position' in col_maps:
                cm_pos = col_maps['Raw_Stmt_UM_Position']
                unreal = f'IFERROR(SUMIFS(Raw_Stmt_UM_Position!${cm_pos["Unrealized PNL"]}$2:${cm_pos["Unrealized PNL"]}${n_um_pos},Raw_Stmt_UM_Position!${cm_pos["Account_Name"]}$2:${cm_pos["Account_Name"]}${n_um_pos},A{row_num},Raw_Stmt_UM_Position!${cm_pos["Date (UTC)"]}$2:${cm_pos["Date (UTC)"]}${n_um_pos},{start_equity_str}),0)'
                # Binance definition: wallet balance = margin balance - sum(unrealized pnl) across symbols (USDT only)
                opening_formula = f'=IF(B{row_num}="USDT",({base_margin})-({unreal}),{base_margin})'
            else:
                opening_formula = f'={base_margin}'
        elif wallet == 'Cross Margin' and 'Raw_Stmt_CM' in col_maps:
            cm = col_maps['Raw_Stmt_CM']
            opening_formula = f'=IFERROR(SUMIFS(Raw_Stmt_CM!${cm["Total"]}$2:${cm["Total"]}${n_cm},Raw_Stmt_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_cm},A{row_num},Raw_Stmt_CM!${cm["Asset"]}$2:${cm["Asset"]}${n_cm},B{row_num},Raw_Stmt_CM!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_cm},{start_equity_str}),0)'
        else:
            opening_formula = '=0'
        ws_detail.cell(row=row_num, column=4, value=opening_formula)
        
        # E: Trade_Buys (Spot/CM: bought qty of base asset, or quote received from sells)
        if wallet == 'Spot' and 'Raw_Trades_Spot' in col_maps:
            cm = col_maps['Raw_Trades_Spot']
            buys_formula = (
                f'=IFERROR(SUMIFS(Raw_Trades_Spot!${cm["Base_Buy_Qty"]}$2:${cm["Base_Buy_Qty"]}${n_trades_spot},Raw_Trades_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_spot},A{row_num},Raw_Trades_Spot!${cm["Base_Asset"]}$2:${cm["Base_Asset"]}${n_trades_spot},B{row_num}),0)'
                f'+IFERROR(SUMIFS(Raw_Trades_Spot!${cm["Quote_Received"]}$2:${cm["Quote_Received"]}${n_trades_spot},Raw_Trades_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_spot},A{row_num},Raw_Trades_Spot!${cm["Quote_Asset"]}$2:${cm["Quote_Asset"]}${n_trades_spot},B{row_num}),0)'
            )
        elif wallet == 'Cross Margin' and 'Raw_Trades_CM' in col_maps:
            cm = col_maps['Raw_Trades_CM']
            buys_formula = (
                f'=IFERROR(SUMIFS(Raw_Trades_CM!${cm["Base_Buy_Qty"]}$2:${cm["Base_Buy_Qty"]}${n_trades_cm},Raw_Trades_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_cm},A{row_num},Raw_Trades_CM!${cm["Base_Asset"]}$2:${cm["Base_Asset"]}${n_trades_cm},B{row_num}),0)'
                f'+IFERROR(SUMIFS(Raw_Trades_CM!${cm["Quote_Received"]}$2:${cm["Quote_Received"]}${n_trades_cm},Raw_Trades_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_cm},A{row_num},Raw_Trades_CM!${cm["Quote_Asset"]}$2:${cm["Quote_Asset"]}${n_trades_cm},B{row_num}),0)'
            )
        else:
            buys_formula = '=0'
        ws_detail.cell(row=row_num, column=5, value=buys_formula)
        
        # F: Trade_Sells (Spot/CM: sold qty of base asset, or quote spent on buys)
        if wallet == 'Spot' and 'Raw_Trades_Spot' in col_maps:
            cm = col_maps['Raw_Trades_Spot']
            # Negative for visual netting: Buys + Sells = Net trade impact
            sells_formula = (
                f'=-(IFERROR(SUMIFS(Raw_Trades_Spot!${cm["Base_Sell_Qty"]}$2:${cm["Base_Sell_Qty"]}${n_trades_spot},Raw_Trades_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_spot},A{row_num},Raw_Trades_Spot!${cm["Base_Asset"]}$2:${cm["Base_Asset"]}${n_trades_spot},B{row_num}),0)'
                f'+IFERROR(SUMIFS(Raw_Trades_Spot!${cm["Quote_Spent"]}$2:${cm["Quote_Spent"]}${n_trades_spot},Raw_Trades_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_spot},A{row_num},Raw_Trades_Spot!${cm["Quote_Asset"]}$2:${cm["Quote_Asset"]}${n_trades_spot},B{row_num}),0))'
            )
        elif wallet == 'Cross Margin' and 'Raw_Trades_CM' in col_maps:
            cm = col_maps['Raw_Trades_CM']
            # Negative for visual netting: Buys + Sells = Net trade impact
            sells_formula = (
                f'=-(IFERROR(SUMIFS(Raw_Trades_CM!${cm["Base_Sell_Qty"]}$2:${cm["Base_Sell_Qty"]}${n_trades_cm},Raw_Trades_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_cm},A{row_num},Raw_Trades_CM!${cm["Base_Asset"]}$2:${cm["Base_Asset"]}${n_trades_cm},B{row_num}),0)'
                f'+IFERROR(SUMIFS(Raw_Trades_CM!${cm["Quote_Spent"]}$2:${cm["Quote_Spent"]}${n_trades_cm},Raw_Trades_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_cm},A{row_num},Raw_Trades_CM!${cm["Quote_Asset"]}$2:${cm["Quote_Asset"]}${n_trades_cm},B{row_num}),0))'
            )
        else:
            sells_formula = '=0'
        ws_detail.cell(row=row_num, column=6, value=sells_formula)
        
        # G: Trade_Fees (Spot/CM: fees paid in this asset)
        if wallet == 'Spot' and 'Raw_Trades_Spot' in col_maps:
            cm = col_maps['Raw_Trades_Spot']
            # Spot export reports fee as a positive absolute amount; store as NEGATIVE outflow for directional summing.
            fees_formula = f'=-IFERROR(SUMIFS(Raw_Trades_Spot!${cm["Fee_Qty"]}$2:${cm["Fee_Qty"]}${n_trades_spot},Raw_Trades_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_spot},A{row_num},Raw_Trades_Spot!${cm["Commission Asset"]}$2:${cm["Commission Asset"]}${n_trades_spot},B{row_num}),0)'
        elif wallet == 'Cross Margin' and 'Raw_Trades_CM' in col_maps:
            cm = col_maps['Raw_Trades_CM']
            # Cross Margin export reports fee as a positive absolute amount; store as NEGATIVE outflow.
            fees_formula = f'=-IFERROR(SUMIFS(Raw_Trades_CM!${cm["Fee_Qty"]}$2:${cm["Fee_Qty"]}${n_trades_cm},Raw_Trades_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_cm},A{row_num},Raw_Trades_CM!${cm["Commission Asset"]}$2:${cm["Commission Asset"]}${n_trades_cm},B{row_num}),0)'
        else:
            fees_formula = '=0'
        ws_detail.cell(row=row_num, column=7, value=fees_formula)
        
        # H: UM_Commission (UM only: commission from futures trades)
        if wallet == 'UM Futures' and 'Raw_Trades_UM' in col_maps:
            cm = col_maps['Raw_Trades_UM']
            # UM export often reports commission as a negative value already.
            # Enforce NEGATIVE outflow sign consistently in the summary tables.
            um_comm_formula = f'=-IFERROR(SUMIFS(Raw_Trades_UM!${cm["Fee"]}$2:${cm["Fee"]}${n_trades_um},Raw_Trades_UM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_trades_um},A{row_num},Raw_Trades_UM!${cm["Commission Asset"]}$2:${cm["Commission Asset"]}${n_trades_um},B{row_num}),0)'
        else:
            um_comm_formula = '=0'
        ws_detail.cell(row=row_num, column=8, value=um_comm_formula)
        
        # I: Funding_Fees (UM only)
        if wallet == 'UM Futures' and 'Raw_Funding' in col_maps:
            cm = col_maps['Raw_Funding']
            funding_formula = f'=IFERROR(SUMIFS(Raw_Funding!${cm["Funding Fee"]}$2:${cm["Funding Fee"]}${n_funding},Raw_Funding!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_funding},A{row_num},Raw_Funding!${cm["Asset"]}$2:${cm["Asset"]}${n_funding},B{row_num}),0)'
        else:
            funding_formula = '=0'
        ws_detail.cell(row=row_num, column=9, value=funding_formula)
        
        # J: Derived_PNL
        # For audit friendliness, this column is sourced from Raw_Adjustments (PnL_Assumed),
        # not back-calculated directly. The remainder of any residual is reclassified into Transfers.
        if 'Raw_Adjustments' in col_maps:
            cm_adj = col_maps['Raw_Adjustments']
            pnl_col = cm_adj['Derivatives_PnL']
            acc_col = cm_adj['Account_Name']
            asset_col = cm_adj['Asset']
            wallet_col = cm_adj['Wallet_Type']
            derived_pnl_formula = (
                f'=IFERROR(SUMIFS(Raw_Adjustments!${pnl_col}$5:${pnl_col}${n_adj},'
                f'Raw_Adjustments!${acc_col}$5:${acc_col}${n_adj},A{row_num},'
                f'Raw_Adjustments!${asset_col}$5:${asset_col}${n_adj},B{row_num},'
                f'Raw_Adjustments!${wallet_col}$5:${wallet_col}${n_adj},C{row_num}),0)'
            )
        else:
            derived_pnl_formula = '=0'
        ws_detail.cell(row=row_num, column=10, value=derived_pnl_formula)
        
        # K: Deposits (Spot only)
        if wallet == 'Spot' and 'Raw_Deposits' in col_maps:
            cm = col_maps['Raw_Deposits']
            deposits_formula = f'=IFERROR(SUMIFS(Raw_Deposits!${cm["Transfer Amount"]}$2:${cm["Transfer Amount"]}${n_deposits},Raw_Deposits!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_deposits},A{row_num},Raw_Deposits!${cm["Asset"]}$2:${cm["Asset"]}${n_deposits},B{row_num}),0)'
        else:
            deposits_formula = '=0'
        ws_detail.cell(row=row_num, column=11, value=deposits_formula)
        
        # L: Withdrawals (Spot only)
        if wallet == 'Spot' and 'Raw_Withdrawals' in col_maps:
            cm = col_maps['Raw_Withdrawals']
            # Display withdrawals as negative for directional clarity.
            # Binance feedback: withdrawal fees must be included as outflow if deducted from source.
            wd_amt = f'IFERROR(SUMIFS(Raw_Withdrawals!${cm["Withdraw Amount"]}$2:${cm["Withdraw Amount"]}${n_withdrawals},Raw_Withdrawals!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_withdrawals},A{row_num},Raw_Withdrawals!${cm["Asset"]}$2:${cm["Asset"]}${n_withdrawals},B{row_num}),0)'
            if "Transaction Fee" in cm:
                wd_fee = f'IFERROR(SUMIFS(Raw_Withdrawals!${cm["Transaction Fee"]}$2:${cm["Transaction Fee"]}${n_withdrawals},Raw_Withdrawals!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_withdrawals},A{row_num},Raw_Withdrawals!${cm["Asset"]}$2:${cm["Asset"]}${n_withdrawals},B{row_num}),0)'
                withdrawals_formula = f"=-({wd_amt}+{wd_fee})"
            else:
                withdrawals_formula = f"=-({wd_amt})"
        else:
            withdrawals_formula = '=0'
        ws_detail.cell(row=row_num, column=12, value=withdrawals_formula)
        
        # M: Transfers_In
        if 'Raw_Transfers' in col_maps:
            cm = col_maps['Raw_Transfers']
            to_col = cm.get("Effective_To_Account_Name", cm["To_Account_Name"])
            transfers_in_formula = f'=IFERROR(SUMIFS(Raw_Transfers!${cm["Amount"]}$2:${cm["Amount"]}${n_transfers},Raw_Transfers!${to_col}$2:${to_col}${n_transfers},A{row_num},Raw_Transfers!${cm["Coin"]}$2:${cm["Coin"]}${n_transfers},B{row_num},Raw_Transfers!${cm["Wallet_Type"]}$2:${cm["Wallet_Type"]}${n_transfers},C{row_num}),0)'
        else:
            transfers_in_formula = '=0'

        # Add transfer reclasses from Raw_Adjustments (if present)
        if 'Raw_Adjustments' in col_maps:
            cm_adj = col_maps['Raw_Adjustments']
            tin_col = cm_adj['Transfer_In_Reclass']
            acc_col = cm_adj['Account_Name']
            asset_col = cm_adj['Asset']
            wallet_col = cm_adj['Wallet_Type']
            base_expr = transfers_in_formula.lstrip('=')
            transfers_in_formula = (
                f'=({base_expr})'
                f'+IFERROR(SUMIFS(Raw_Adjustments!${tin_col}$5:${tin_col}${n_adj},'
                f'Raw_Adjustments!${acc_col}$5:${acc_col}${n_adj},A{row_num},'
                f'Raw_Adjustments!${asset_col}$5:${asset_col}${n_adj},B{row_num},'
                f'Raw_Adjustments!${wallet_col}$5:${wallet_col}${n_adj},C{row_num}),0)'
            )

        # Add SPOT-side margin transfer backfill from Raw_Transaction_Records (if present)
        if wallet == 'Spot' and 'Raw_Transaction_Records' in col_maps:
            cm_tx = col_maps['Raw_Transaction_Records']
            if "Is_CM_Transfer" in cm_tx:
                base_expr = transfers_in_formula.lstrip('=')
                transfers_in_formula = (
                    f'=({base_expr})'
                    f'+IFERROR(SUMIFS(Raw_Transaction_Records!${cm_tx["Change_Pos"]}$2:${cm_tx["Change_Pos"]}${n_tx},'
                    f'Raw_Transaction_Records!${cm_tx["Account_Name"]}$2:${cm_tx["Account_Name"]}${n_tx},A{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Asset"]}$2:${cm_tx["Asset"]}${n_tx},B{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Wallet_Type"]}$2:${cm_tx["Wallet_Type"]}${n_tx},C{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Is_CM_Transfer"]}$2:${cm_tx["Is_CM_Transfer"]}${n_tx},TRUE),0)'
                )

        # Add FUTURES-wallet transfer backfill from Raw_Transaction_Records (if present)
        if wallet in ('UM Futures', 'Cross Margin') and 'Raw_Transaction_Records' in col_maps:
            cm_tx = col_maps['Raw_Transaction_Records']
            base_expr = transfers_in_formula.lstrip('=')
            transfers_in_formula = (
                f'=({base_expr})'
                f'+IFERROR(SUMIFS(Raw_Transaction_Records!${cm_tx["Change_Pos"]}$2:${cm_tx["Change_Pos"]}${n_tx},'
                f'Raw_Transaction_Records!${cm_tx["Account_Name"]}$2:${cm_tx["Account_Name"]}${n_tx},A{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Asset"]}$2:${cm_tx["Asset"]}${n_tx},B{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Wallet_Type"]}$2:${cm_tx["Wallet_Type"]}${n_tx},C{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Is_Internal_Transfer"]}$2:${cm_tx["Is_Internal_Transfer"]}${n_tx},TRUE),0)'
            )
        ws_detail.cell(row=row_num, column=13, value=transfers_in_formula)
        
        # N: Transfers_Out
        if 'Raw_Transfers' in col_maps:
            cm = col_maps['Raw_Transfers']
            from_col = cm.get("Effective_From_Account_Name", cm["From_Account_Name"])
            transfers_out_formula = f'=IFERROR(SUMIFS(Raw_Transfers!${cm["Amount"]}$2:${cm["Amount"]}${n_transfers},Raw_Transfers!${from_col}$2:${from_col}${n_transfers},A{row_num},Raw_Transfers!${cm["Coin"]}$2:${cm["Coin"]}${n_transfers},B{row_num},Raw_Transfers!${cm["Wallet_Type"]}$2:${cm["Wallet_Type"]}${n_transfers},C{row_num}),0)'
        else:
            transfers_out_formula = '=0'

        # Add transfer reclasses from Raw_Adjustments (if present)
        if 'Raw_Adjustments' in col_maps:
            cm_adj = col_maps['Raw_Adjustments']
            tout_col = cm_adj['Transfer_Out_Reclass']
            acc_col = cm_adj['Account_Name']
            asset_col = cm_adj['Asset']
            wallet_col = cm_adj['Wallet_Type']
            base_expr = transfers_out_formula.lstrip('=')
            transfers_out_formula = (
                f'=({base_expr})'
                f'+IFERROR(SUMIFS(Raw_Adjustments!${tout_col}$5:${tout_col}${n_adj},'
                f'Raw_Adjustments!${acc_col}$5:${acc_col}${n_adj},A{row_num},'
                f'Raw_Adjustments!${asset_col}$5:${asset_col}${n_adj},B{row_num},'
                f'Raw_Adjustments!${wallet_col}$5:${wallet_col}${n_adj},C{row_num}),0)'
            )

        # Add SPOT-side margin transfer backfill from Raw_Transaction_Records (if present)
        if wallet == 'Spot' and 'Raw_Transaction_Records' in col_maps:
            cm_tx = col_maps['Raw_Transaction_Records']
            if "Is_CM_Transfer" in cm_tx:
                base_expr = transfers_out_formula.lstrip('=')
                transfers_out_formula = (
                    f'=({base_expr})'
                    f'+IFERROR(SUMIFS(Raw_Transaction_Records!${cm_tx["Change_Neg"]}$2:${cm_tx["Change_Neg"]}${n_tx},'
                    f'Raw_Transaction_Records!${cm_tx["Account_Name"]}$2:${cm_tx["Account_Name"]}${n_tx},A{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Asset"]}$2:${cm_tx["Asset"]}${n_tx},B{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Wallet_Type"]}$2:${cm_tx["Wallet_Type"]}${n_tx},C{row_num},'
                    f'Raw_Transaction_Records!${cm_tx["Is_CM_Transfer"]}$2:${cm_tx["Is_CM_Transfer"]}${n_tx},TRUE),0)'
                )

        # Add FUTURES-wallet transfer backfill from Raw_Transaction_Records (if present)
        if wallet in ('UM Futures', 'Cross Margin') and 'Raw_Transaction_Records' in col_maps:
            cm_tx = col_maps['Raw_Transaction_Records']
            base_expr = transfers_out_formula.lstrip('=')
            transfers_out_formula = (
                f'=({base_expr})'
                f'+IFERROR(SUMIFS(Raw_Transaction_Records!${cm_tx["Change_Neg"]}$2:${cm_tx["Change_Neg"]}${n_tx},'
                f'Raw_Transaction_Records!${cm_tx["Account_Name"]}$2:${cm_tx["Account_Name"]}${n_tx},A{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Asset"]}$2:${cm_tx["Asset"]}${n_tx},B{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Wallet_Type"]}$2:${cm_tx["Wallet_Type"]}${n_tx},C{row_num},'
                f'Raw_Transaction_Records!${cm_tx["Is_Internal_Transfer"]}$2:${cm_tx["Is_Internal_Transfer"]}${n_tx},TRUE),0)'
            )

        # Display Transfers_Out as negative for easier summing (like Trade_Sells)
        out_expr = transfers_out_formula.lstrip('=')
        transfers_out_formula = f'=-({out_expr})'
        ws_detail.cell(row=row_num, column=14, value=transfers_out_formula)
        
        # O: Total_Activity
        # Spot/CM: Buys - Sells - Fees + Deposits - Withdrawals + Transfers_In - Transfers_Out
        # UM: UM_Commission + Funding + Derived_PNL + Transfers_In - Transfers_Out
        if wallet == 'UM Futures':
            # Transfers_Out is negative, so we add it
            total_activity_formula = f'=H{row_num}+I{row_num}+J{row_num}+M{row_num}+N{row_num}'
        else:
            # Trade_Sells is already negative, so it nets by addition (Buys + Sells)
            # Transfers_Out is negative, so we add it
            # Withdrawals is negative, so we add it
            # Trade_Fees is negative, so it nets by addition.
            total_activity_formula = f'=E{row_num}+F{row_num}+G{row_num}+K{row_num}+L{row_num}+M{row_num}+N{row_num}+J{row_num}'
        ws_detail.cell(row=row_num, column=15, value=total_activity_formula)
        
        # P: Expected_Qty = Opening + Total_Activity
        expected_formula = f'=D{row_num}+O{row_num}'
        ws_detail.cell(row=row_num, column=16, value=expected_formula)
        
        # Q: Closing_Bal
        if wallet == 'Spot' and 'Raw_Stmt_Spot' in col_maps:
            cm = col_maps['Raw_Stmt_Spot']
            closing_formula = f'=IFERROR(SUMIFS(Raw_Stmt_Spot!${cm["Total"]}$2:${cm["Total"]}${n_spot},Raw_Stmt_Spot!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_spot},A{row_num},Raw_Stmt_Spot!${cm["Asset"]}$2:${cm["Asset"]}${n_spot},B{row_num},Raw_Stmt_Spot!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_spot},{eom_str}),0)'
        elif wallet == 'UM Futures' and 'Raw_Stmt_UM' in col_maps:
            cm = col_maps['Raw_Stmt_UM']
            base_margin = f'IFERROR(SUMIFS(Raw_Stmt_UM!${cm["Margin balance"]}$2:${cm["Margin balance"]}${n_um},Raw_Stmt_UM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_um},A{row_num},Raw_Stmt_UM!${cm["Asset"]}$2:${cm["Asset"]}${n_um},B{row_num},Raw_Stmt_UM!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_um},{eom_str}),0)'
            if 'Raw_Stmt_UM_Position' in col_maps:
                cm_pos = col_maps['Raw_Stmt_UM_Position']
                unreal = f'IFERROR(SUMIFS(Raw_Stmt_UM_Position!${cm_pos["Unrealized PNL"]}$2:${cm_pos["Unrealized PNL"]}${n_um_pos},Raw_Stmt_UM_Position!${cm_pos["Account_Name"]}$2:${cm_pos["Account_Name"]}${n_um_pos},A{row_num},Raw_Stmt_UM_Position!${cm_pos["Date (UTC)"]}$2:${cm_pos["Date (UTC)"]}${n_um_pos},{eom_str}),0)'
                closing_formula = f'=IF(B{row_num}="USDT",({base_margin})-({unreal}),{base_margin})'
            else:
                closing_formula = f'={base_margin}'
        elif wallet == 'Cross Margin' and 'Raw_Stmt_CM' in col_maps:
            cm = col_maps['Raw_Stmt_CM']
            closing_formula = f'=IFERROR(SUMIFS(Raw_Stmt_CM!${cm["Total"]}$2:${cm["Total"]}${n_cm},Raw_Stmt_CM!${cm["Account_Name"]}$2:${cm["Account_Name"]}${n_cm},A{row_num},Raw_Stmt_CM!${cm["Asset"]}$2:${cm["Asset"]}${n_cm},B{row_num},Raw_Stmt_CM!${cm["Date (UTC)"]}$2:${cm["Date (UTC)"]}${n_cm},{eom_str}),0)'
        else:
            closing_formula = '=0'
        ws_detail.cell(row=row_num, column=17, value=closing_formula)
        
        # R: Variance_Qty = Closing - Expected
        variance_formula = f'=Q{row_num}-P{row_num}'
        ws_detail.cell(row=row_num, column=18, value=variance_formula)
        
        # S: Closing_Price
        price_formula = f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))'
        ws_detail.cell(row=row_num, column=19, value=price_formula)
        
        # T: Variance_USD
        variance_usd_formula = f'=R{row_num}*S{row_num}'
        ws_detail.cell(row=row_num, column=20, value=variance_usd_formula)
    
    n_detail = len(unique_rows) + 1
    
    # Format Full_Detail
    for row_idx in range(2, n_detail + 1):
        for col_idx in range(1, len(detail_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            if col_idx >= 4:
                if col_idx == 19:  # Price
                    cell.number_format = '#,##0.00'
                elif col_idx == 20:  # Variance USD
                    cell.number_format = '"$"#,##0.00'
                else:
                    cell.number_format = '#,##0.000000'
    
    for col_idx in range(1, len(detail_headers) + 1):
        ws_detail.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_detail.column_dimensions['A'].width = 30

    # =========================================================================
    # FULL_DETAIL USD EQUIVALENT TABLE (below quantities)
    # =========================================================================
    usd_start_row = n_detail + 3
    ws_detail.cell(row=usd_start_row - 1, column=1, value="USD Equivalent (formulaic)")

    # Reuse month start/end strings
    # Start_Price aligns to the opening equity date (prev day if available).
    start_price_date = start_equity_date
    som_str_hyphen = start_price_date.strftime('%Y-%m-%d')

    usd_headers = [
        'Account_Name', 'Asset', 'Wallet_Type',
        'Opening_USD',
        'Trade_Buys_USD', 'Trade_Sells_USD', 'Trade_Fees_USD',
        'UM_Commission_USD', 'Funding_Fees_USD', 'Derivatives_PnL_USD',
        'Deposits_USD', 'Withdrawals_USD',
        'Transfers_In_USD', 'Transfers_Out_USD',
        'Total_Activity_USD', 'Expected_USD', 'Closing_USD', 'Variance_USD',
        'Start_Price', 'End_Price', 'MTM_USD'
    ]

    for c_idx, header in enumerate(usd_headers, 1):
        cell = ws_detail.cell(row=usd_start_row, column=c_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER

    # Column indices for convenience
    USD_COL = {h: i + 1 for i, h in enumerate(usd_headers)}

    for i, _ in enumerate(unique_rows):
        qty_row = 2 + i
        usd_row = usd_start_row + 1 + i

        # Reference the quantity table identifiers
        ws_detail.cell(row=usd_row, column=USD_COL['Account_Name'], value=f'=A{qty_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Asset'], value=f'=B{qty_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Wallet_Type'], value=f'=C{qty_row}')

        # Start / End prices from Pricing_Data
        start_price_formula = (
            f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},'
            f'Pricing_Data!$A$2:$A${n_price},"{som_str_hyphen}",'
            f'Pricing_Data!$B$2:$B${n_price},B{usd_row}),'
            f'IF(OR(B{usd_row}="USDT",B{usd_row}="USDC",B{usd_row}="BUSD",B{usd_row}="FDUSD"),1,0))'
        )
        end_price_formula = (
            f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},'
            f'Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",'
            f'Pricing_Data!$B$2:$B${n_price},B{usd_row}),'
            f'IF(OR(B{usd_row}="USDT",B{usd_row}="USDC",B{usd_row}="BUSD",B{usd_row}="FDUSD"),1,0))'
        )
        ws_detail.cell(row=usd_row, column=USD_COL['Start_Price'], value=start_price_formula)
        ws_detail.cell(row=usd_row, column=USD_COL['End_Price'], value=end_price_formula)

        # USD equivalents (priced at Start for opening, End for activity/closing)
        ws_detail.cell(row=usd_row, column=USD_COL['Opening_USD'],
                       value=f'=D{qty_row}*{get_column_letter(USD_COL["Start_Price"])}{usd_row}')

        ws_detail.cell(row=usd_row, column=USD_COL['Trade_Buys_USD'],
                       value=f'=E{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Trade_Sells_USD'],
                       value=f'=F{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Trade_Fees_USD'],
                       value=f'=G{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')

        ws_detail.cell(row=usd_row, column=USD_COL['UM_Commission_USD'],
                       value=f'=H{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Funding_Fees_USD'],
                       value=f'=I{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Derivatives_PnL_USD'],
                       value=f'=J{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')

        ws_detail.cell(row=usd_row, column=USD_COL['Deposits_USD'],
                       value=f'=K{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        # Withdrawals is negative in the quantity table; USD will also be negative
        ws_detail.cell(row=usd_row, column=USD_COL['Withdrawals_USD'],
                       value=f'=L{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')

        ws_detail.cell(row=usd_row, column=USD_COL['Transfers_In_USD'],
                       value=f'=M{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        # Transfers_Out is negative in the quantity table; USD will also be negative
        ws_detail.cell(row=usd_row, column=USD_COL['Transfers_Out_USD'],
                       value=f'=N{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')

        # Total activity USD uses the same sign logic as the quantity table:
        # - For Spot/CM: E + F + G + K + L + M + N (fees/outflows are negative in-table)
        # - For UM: H + I + J + M + N (commission outflow is negative; transfers out is negative)
        wallet_ref = f'C{qty_row}'
        total_activity_usd = (
            f'=IF({wallet_ref}="UM Futures",'
            f'{get_column_letter(USD_COL["UM_Commission_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Funding_Fees_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Derivatives_PnL_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Transfers_In_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Transfers_Out_USD"])}{usd_row},'
            f'{get_column_letter(USD_COL["Trade_Buys_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Trade_Sells_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Trade_Fees_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Deposits_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Withdrawals_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Transfers_In_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Transfers_Out_USD"])}{usd_row}'
            f'+{get_column_letter(USD_COL["Derivatives_PnL_USD"])}{usd_row})'
        )
        ws_detail.cell(row=usd_row, column=USD_COL['Total_Activity_USD'], value=total_activity_usd)

        ws_detail.cell(row=usd_row, column=USD_COL['Expected_USD'],
                       value=f'=P{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Closing_USD'],
                       value=f'=Q{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')
        ws_detail.cell(row=usd_row, column=USD_COL['Variance_USD'],
                       value=f'=R{qty_row}*{get_column_letter(USD_COL["End_Price"])}{usd_row}')

        # MTM = Opening Qty * (End Price - Start Price)
        ws_detail.cell(row=usd_row, column=USD_COL['MTM_USD'],
                       value=f'=D{qty_row}*({get_column_letter(USD_COL["End_Price"])}{usd_row}-{get_column_letter(USD_COL["Start_Price"])}{usd_row})')

        # Formatting
        for col_idx in range(4, len(usd_headers) + 1):
            cell = ws_detail.cell(row=usd_row, column=col_idx)
            cell.border = BORDER
            cell.number_format = '"$"#,##0.00'
        for col_idx in range(1, 4):
            ws_detail.cell(row=usd_row, column=col_idx).border = BORDER

    # Realized PnL (USD) = sum of USD columns E through J in this USD table.
    # Fees/commission are stored as negative outflows, so a straight sum is correct.
    realized_row = usd_start_row + 1 + len(unique_rows) + 2
    ws_detail.cell(row=realized_row, column=1, value="Realized Profit and Loss (PnL) (USD)")
    first_usd_row = usd_start_row + 1
    last_usd_row = usd_start_row + len(unique_rows)
    e_col = get_column_letter(USD_COL['Trade_Buys_USD'])
    j_col = get_column_letter(USD_COL['Derivatives_PnL_USD'])
    ws_detail.cell(row=realized_row, column=USD_COL['Trade_Buys_USD'],
                   value=f'=SUM({e_col}{first_usd_row}:{j_col}{last_usd_row})')
    ws_detail.cell(row=realized_row, column=USD_COL['Trade_Buys_USD']).number_format = '"$"#,##0.00'
    ws_detail.cell(row=realized_row, column=1).font = Font(bold=True)
    
    # =========================================================================
    # CONDENSED TAB - mirror Full_Detail columns (no Wallet_Type)
    # =========================================================================

    ws_cond = wb.create_sheet("Condensed")

    cond_headers = [
        'Account_Name', 'Asset',
        'Opening_Bal',
        'Trade_Buys', 'Trade_Sells', 'Trade_Fees',
        'UM_Commission', 'Funding_Fees', 'Derivatives_PnL',
        'Deposits', 'Withdrawals',
        'Transfers_In', 'Transfers_Out',
        'Total_Activity', 'Expected_Qty',
        'Closing_Bal', 'Variance_Qty',
        'Closing_Price', 'Variance_USD'
    ]

    for c_idx, header in enumerate(cond_headers, 1):
        cell = ws_cond.cell(row=1, column=c_idx, value=header)
        cell.fill = CONDENSED_HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER

    condensed_keys = list(set((r[0], r[1]) for r in unique_rows))
    condensed_keys.sort(key=lambda x: (x[0], x[1]))

    # Full_Detail column letters (fixed by design)
    FD = {
        "Opening_Bal": "D",
        "Trade_Buys": "E",
        "Trade_Sells": "F",
        "Trade_Fees": "G",
        "UM_Commission": "H",
        "Funding_Fees": "I",
        "Derivatives_PnL": "J",
        "Deposits": "K",
        "Withdrawals": "L",
        "Transfers_In": "M",
        "Transfers_Out": "N",
        "Total_Activity": "O",
        "Closing_Bal": "Q",
    }

    for r_idx, (account, asset) in enumerate(condensed_keys, 2):
        row_num = r_idx
        ws_cond.cell(row=row_num, column=1, value=account)
        ws_cond.cell(row=row_num, column=2, value=asset)

        # Sum across all wallet types by Account+Asset
        def sumifs(fd_col_letter):
            return f'=IFERROR(SUMIFS(Full_Detail!${fd_col_letter}$2:${fd_col_letter}${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num}),0)'

        ws_cond.cell(row=row_num, column=3, value=sumifs(FD["Opening_Bal"]))
        ws_cond.cell(row=row_num, column=4, value=sumifs(FD["Trade_Buys"]))
        ws_cond.cell(row=row_num, column=5, value=sumifs(FD["Trade_Sells"]))
        ws_cond.cell(row=row_num, column=6, value=sumifs(FD["Trade_Fees"]))
        ws_cond.cell(row=row_num, column=7, value=sumifs(FD["UM_Commission"]))
        ws_cond.cell(row=row_num, column=8, value=sumifs(FD["Funding_Fees"]))
        ws_cond.cell(row=row_num, column=9, value=sumifs(FD["Derivatives_PnL"]))
        ws_cond.cell(row=row_num, column=10, value=sumifs(FD["Deposits"]))
        ws_cond.cell(row=row_num, column=11, value=sumifs(FD["Withdrawals"]))
        ws_cond.cell(row=row_num, column=12, value=sumifs(FD["Transfers_In"]))
        ws_cond.cell(row=row_num, column=13, value=sumifs(FD["Transfers_Out"]))

        # Total activity mirrors Full_Detail directional summing:
        # Fees/commission/outflows are negative in-table, so a straight sum is correct.
        ws_cond.cell(
            row=row_num,
            column=14,
            value=f'=D{row_num}+E{row_num}+F{row_num}+G{row_num}+H{row_num}+I{row_num}+J{row_num}+K{row_num}+L{row_num}+M{row_num}'
        )
        ws_cond.cell(row=row_num, column=15, value=f'=C{row_num}+N{row_num}')
        ws_cond.cell(row=row_num, column=16, value=sumifs(FD["Closing_Bal"]))
        ws_cond.cell(row=row_num, column=17, value=f'=P{row_num}-O{row_num}')
        ws_cond.cell(row=row_num, column=18,
                    value=f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},\"{eom_str_hyphen}\",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}=\"USDT\",B{row_num}=\"USDC\",B{row_num}=\"BUSD\",B{row_num}=\"FDUSD\"),1,0))')
        ws_cond.cell(row=row_num, column=19, value=f'=Q{row_num}*R{row_num}')

    n_cond = len(condensed_keys) + 1

    for row_idx in range(2, n_cond + 1):
        for col_idx in range(1, len(cond_headers) + 1):
            cell = ws_cond.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            if col_idx >= 3 and col_idx != 18 and col_idx != 19:
                cell.number_format = '#,##0.000000'
            if col_idx == 18:
                cell.number_format = '#,##0.00'
            if col_idx == 19:
                cell.number_format = '"$"#,##0.00'

    for col_idx in range(1, len(cond_headers) + 1):
        ws_cond.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_cond.column_dimensions['A'].width = 30

    # =========================================================================
    # CONDENSED USD EQUIVALENT TABLE (below condensed quantities)
    # =========================================================================
    cond_usd_start_row = n_cond + 3
    ws_cond.cell(row=cond_usd_start_row - 1, column=1, value="USD Equivalent (formulaic)")

    cond_usd_headers = [
        'Account_Name', 'Asset',
        'Opening_USD',
        'Trade_Buys_USD', 'Trade_Sells_USD', 'Trade_Fees_USD',
        'UM_Commission_USD', 'Funding_Fees_USD', 'Derivatives_PnL_USD',
        'Deposits_USD', 'Withdrawals_USD',
        'Transfers_In_USD', 'Transfers_Out_USD',
        'Total_Activity_USD', 'Expected_USD', 'Closing_USD', 'Variance_USD',
        'Start_Price', 'End_Price', 'MTM_USD'
    ]

    for c_idx, header in enumerate(cond_usd_headers, 1):
        cell = ws_cond.cell(row=cond_usd_start_row, column=c_idx, value=header)
        cell.fill = CONDENSED_HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER

    CUSD = {h: i + 1 for i, h in enumerate(cond_usd_headers)}

    for i, _ in enumerate(condensed_keys):
        qty_row = 2 + i
        usd_row = cond_usd_start_row + 1 + i

        ws_cond.cell(row=usd_row, column=CUSD['Account_Name'], value=f'=A{qty_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Asset'], value=f'=B{qty_row}')

        # Prices
        start_price_formula = (
            f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},'
            f'Pricing_Data!$A$2:$A${n_price},\"{som_str_hyphen}\",'
            f'Pricing_Data!$B$2:$B${n_price},B{usd_row}),'
            f'IF(OR(B{usd_row}=\"USDT\",B{usd_row}=\"USDC\",B{usd_row}=\"BUSD\",B{usd_row}=\"FDUSD\"),1,0))'
        )
        end_price_formula = (
            f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},'
            f'Pricing_Data!$A$2:$A${n_price},\"{eom_str_hyphen}\",'
            f'Pricing_Data!$B$2:$B${n_price},B{usd_row}),'
            f'IF(OR(B{usd_row}=\"USDT\",B{usd_row}=\"USDC\",B{usd_row}=\"BUSD\",B{usd_row}=\"FDUSD\"),1,0))'
        )
        ws_cond.cell(row=usd_row, column=CUSD['Start_Price'], value=start_price_formula)
        ws_cond.cell(row=usd_row, column=CUSD['End_Price'], value=end_price_formula)

        # USD conversions (Opening at start price, all else at end price)
        ws_cond.cell(row=usd_row, column=CUSD['Opening_USD'], value=f'=C{qty_row}*{get_column_letter(CUSD["Start_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Trade_Buys_USD'], value=f'=D{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Trade_Sells_USD'], value=f'=E{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Trade_Fees_USD'], value=f'=F{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['UM_Commission_USD'], value=f'=G{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Funding_Fees_USD'], value=f'=H{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Derivatives_PnL_USD'], value=f'=I{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Deposits_USD'], value=f'=J{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Withdrawals_USD'], value=f'=K{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Transfers_In_USD'], value=f'=L{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Transfers_Out_USD'], value=f'=M{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')

        # Total activity USD mirrors quantity layout (directional summing):
        ws_cond.cell(
            row=usd_row,
            column=CUSD['Total_Activity_USD'],
            value=f'=D{usd_row}+E{usd_row}+F{usd_row}+G{usd_row}+H{usd_row}+I{usd_row}+J{usd_row}+K{usd_row}+L{usd_row}+M{usd_row}'
        )
        ws_cond.cell(row=usd_row, column=CUSD['Expected_USD'], value=f'=O{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Closing_USD'], value=f'=P{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['Variance_USD'], value=f'=Q{qty_row}*{get_column_letter(CUSD["End_Price"])}{usd_row}')
        ws_cond.cell(row=usd_row, column=CUSD['MTM_USD'],
                    value=f'=C{qty_row}*({get_column_letter(CUSD["End_Price"])}{usd_row}-{get_column_letter(CUSD["Start_Price"])}{usd_row})')

        for col_idx in range(3, len(cond_usd_headers) + 1):
            cell = ws_cond.cell(row=usd_row, column=col_idx)
            cell.border = BORDER
            cell.number_format = '"$"#,##0.00'
        ws_cond.cell(row=usd_row, column=1).border = BORDER
        ws_cond.cell(row=usd_row, column=2).border = BORDER

    # Realized PnL (USD) = sum of USD columns E through J in this condensed USD table.
    # Fees/commission are stored as negative outflows, so a straight sum is correct.
    realized_row_c = cond_usd_start_row + 1 + len(condensed_keys) + 2
    ws_cond.cell(row=realized_row_c, column=1, value="Realized Profit and Loss (PnL) (USD)")
    first_cusd_row = cond_usd_start_row + 1
    last_cusd_row = cond_usd_start_row + len(condensed_keys)
    e_col_c = get_column_letter(CUSD['Trade_Buys_USD'])
    j_col_c = get_column_letter(CUSD['Derivatives_PnL_USD'])
    ws_cond.cell(row=realized_row_c, column=CUSD['Trade_Buys_USD'],
                value=f'=SUM({e_col_c}{first_cusd_row}:{j_col_c}{last_cusd_row})')
    ws_cond.cell(row=realized_row_c, column=CUSD['Trade_Buys_USD']).number_format = '"$"#,##0.00'
    ws_cond.cell(row=realized_row_c, column=1).font = Font(bold=True)

    # Formula check (USD): Delta equity vs components
    # Check = (Ending - Beginning) - (Realized PnL + Net Non-PnL Flows + MTM)
    check_start = realized_row_c + 2
    ws_cond.cell(row=check_start, column=1, value="Formula check (USD)")
    ws_cond.cell(row=check_start + 1, column=1, value="Beginning balance (USD)")
    ws_cond.cell(row=check_start + 2, column=1, value="Ending balance (USD)")
    ws_cond.cell(row=check_start + 3, column=1, value="Realized Profit and Loss (PnL) (USD)")
    ws_cond.cell(row=check_start + 4, column=1, value="Net non-PnL flows (USD)")
    ws_cond.cell(row=check_start + 5, column=1, value="Mark to market (MTM) (USD)")
    ws_cond.cell(row=check_start + 6, column=1, value="Check (should be near zero)")

    beg_col = get_column_letter(CUSD['Opening_USD'])
    end_col = get_column_letter(CUSD['Closing_USD'])
    dep_col = get_column_letter(CUSD['Deposits_USD'])
    wth_col = get_column_letter(CUSD['Withdrawals_USD'])
    tin_col = get_column_letter(CUSD['Transfers_In_USD'])
    tout_col = get_column_letter(CUSD['Transfers_Out_USD'])
    mtm_col = get_column_letter(CUSD['MTM_USD'])

    ws_cond.cell(row=check_start + 1, column=2,
                value=f'=SUM({beg_col}{first_cusd_row}:{beg_col}{last_cusd_row})')
    ws_cond.cell(row=check_start + 2, column=2,
                value=f'=SUM({end_col}{first_cusd_row}:{end_col}{last_cusd_row})')
    # Realized PnL cell is the value we just wrote in the table (Trade_Buys_USD column on realized_row_c)
    realized_cell = f'{get_column_letter(CUSD["Trade_Buys_USD"])}{realized_row_c}'
    ws_cond.cell(row=check_start + 3, column=2, value=f'={realized_cell}')
    # Net non-PnL flows (USD): Deposits + Withdrawals + Transfers_In + Transfers_Out
    # (Withdrawals and Transfers_Out are negative)
    ws_cond.cell(row=check_start + 4, column=2,
                value=f'=SUM({dep_col}{first_cusd_row}:{dep_col}{last_cusd_row})'
                      f'+SUM({wth_col}{first_cusd_row}:{wth_col}{last_cusd_row})'
                      f'+SUM({tin_col}{first_cusd_row}:{tin_col}{last_cusd_row})'
                      f'+SUM({tout_col}{first_cusd_row}:{tout_col}{last_cusd_row})')
    ws_cond.cell(row=check_start + 5, column=2,
                value=f'=SUM({mtm_col}{first_cusd_row}:{mtm_col}{last_cusd_row})')
    ws_cond.cell(row=check_start + 6, column=2,
                value=f'=(B{check_start+2}-B{check_start+1})-(B{check_start+3}+B{check_start+4}+B{check_start+5})')

    for r in range(check_start + 1, check_start + 7):
        ws_cond.cell(row=r, column=1).font = Font(bold=True)
        ws_cond.cell(row=r, column=2).number_format = '"$"#,##0.00'

    # =========================================================================
    # PDF PnL tie block (account-level) + detailed bridge tab
    # =========================================================================
    if pdf_accounts and 'Raw_PDF_PnL' in col_maps and 'Raw_Transaction_Records' in col_maps:
        # Bridge tab (detailed mechanics, still compact)
        ws_bridge = wb.create_sheet("PDF_PnL_Bridge")
        ws_bridge.freeze_panes = "A2"

        bridge_headers = [
            "Account_Name",
            "Start_Equity_USD",
            "End_Equity_USD",
            "Net_Inflows_USD",
            "PDF_PnL_Calc_USD",
            "PDF_PnL_Reported_USDT",
            "PDF_Diff_USD",
        ]
        for c_idx, h in enumerate(bridge_headers, 1):
            cell = ws_bridge.cell(row=1, column=c_idx, value=h)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.border = BORDER
        ws_bridge.column_dimensions["A"].width = 30
        for col in range(2, len(bridge_headers) + 1):
            ws_bridge.column_dimensions[get_column_letter(col)].width = 18

        cm_pdf = col_maps["Raw_PDF_PnL"]
        pdf_acc_col = cm_pdf.get("Account Name", "A")
        pdf_pnl_col = cm_pdf.get("Total PNL (USDT)", "C")
        n_pdf = raw_tab_rows.get("Raw_PDF_PnL", 2)

        cm_tx = col_maps["Raw_Transaction_Records"]
        tx_usd_col = cm_tx.get("Change_USD")
        tx_flow_col = cm_tx.get("Is_PDF_Flow")
        tx_acc_col = cm_tx.get("Account_Name")
        n_txr = raw_tab_rows.get("Raw_Transaction_Records", 2)

        # Condensed USD table columns/ranges for equity
        acc_c = get_column_letter(CUSD["Account_Name"])
        open_c = get_column_letter(CUSD["Opening_USD"])
        close_c = get_column_letter(CUSD["Closing_USD"])
        fee_c = get_column_letter(CUSD["Trade_Fees_USD"])
        comm_c = get_column_letter(CUSD["UM_Commission_USD"])
        fund_c = get_column_letter(CUSD["Funding_Fees_USD"])
        mtm_c = get_column_letter(CUSD["MTM_USD"])

        def _write_block(ws, top_row: int, left_col: int):
            def _acct_group(account_name: str) -> str:
                # Mapping column shown in the screenshot; group names drive the subtables below.
                # Default to "Unmapped" for any new accounts.
                mapping = {
                    "Main": "EMM",
                    "Rust 2": "EMM",
                    "Rust 3": "EMM",
                    "Rust 4": "EMM",
                    "Rust 5": "EMM",
                    "Rust 6": "EMM",
                    "Rust 7": "EMM",
                    "HFT hedge Account": "EMM",
                    "Strategy 1": "AM",
                    "Galevan": "AM",
                    "Fund Strategies Test Account": "AM",
                    "TCA Test": "AM",
                    "Corimara XTS": "AM",
                    "Dev Test": "DEV",
                    "OTC MARKETS 2 XBTOI": "OTC",
                    "DMM": "DMM",
                    "Link Rewards": "Oracles",
                    # XCOF accounts
                    "Zephyr": "EMM",
                    "Main account XCOF Original": "XCOF Funds",
                    "XCOF Original USD": "XCOF Funds",
                    "XCOF Original Galevan": "XCOF Funds",
                }
                return mapping.get((account_name or "").strip(), "Unmapped")

            # Title
            ws.cell(row=top_row, column=left_col, value="PDF PnL tie (Binance methodology)")
            ws.cell(row=top_row, column=left_col).font = Font(bold=True)
            # Breakout title (to the right, with a spacer column like the screenshot)
            breakout_left = left_col + 7
            breakout_right = left_col + 13
            ws.merge_cells(
                start_row=top_row,
                start_column=breakout_left,
                end_row=top_row,
                end_column=breakout_right,
            )
            bcell = ws.cell(row=top_row, column=breakout_left, value="Col AA Breakout")
            bcell.font = Font(bold=True)
            bcell.alignment = Alignment(horizontal="center", vertical="center")
            # Headers
            hdrs = [
                "Mapping",
                "Account",
                "Start equity",
                "End equity",
                "Net inflows",
                "PnL calc",
                "PnL (PDF)",
                "Diff",
                "",  # spacer
                "Fees",
                "Commission",
                "Funding",
                "Mark to market (MTM)",
                "Trading PnL (residual)",
                "Total",
            ]
            for j, h in enumerate(hdrs):
                c = ws.cell(row=top_row + 1, column=left_col + j, value=h)
                if h != "":
                    c.fill = CONDENSED_HEADER_FILL
                    c.font = HEADER_FONT
                c.border = BORDER
                ws.column_dimensions[get_column_letter(left_col + j)].width = 16 if j else 12
            ws.column_dimensions[get_column_letter(left_col + 1)].width = 28  # Account

            # Row writer (shared by full table + per-group subtables)
            def _write_rows(start_row: int, accounts: list[str], include_titles: bool) -> int:
                for i, acct in enumerate(accounts):
                    r = start_row + i
                    # Mapping + Account
                    ws.cell(row=r, column=left_col, value=_acct_group(acct)).border = BORDER
                    ws.cell(row=r, column=left_col + 1, value=acct).border = BORDER

                    acct_cell = f'${get_column_letter(left_col + 1)}{r}'

                    # Start/End equity from Daily_Snap_Proto (daily snapshot method)
                    # Start equity: use prev-day snapshot unless first-day differs by < $500,
                    # then use first-day to avoid backfill noise.
                    ws.cell(
                        row=r,
                        column=left_col + 2,
                        value=(
                            f'=IF('
                            f'ABS('
                            f'IFERROR(SUMIFS(Daily_Snap_Proto!$I:$I,Daily_Snap_Proto!$A:$A,{acct_cell},Daily_Snap_Proto!$D:$D,{som_str}),0)'
                            f'-IFERROR(SUMIFS(Daily_Snap_Proto!$I:$I,Daily_Snap_Proto!$A:$A,{acct_cell},Daily_Snap_Proto!$D:$D,{start_equity_str}),0)'
                            f')<500,'
                            f'IFERROR(SUMIFS(Daily_Snap_Proto!$I:$I,Daily_Snap_Proto!$A:$A,{acct_cell},Daily_Snap_Proto!$D:$D,{som_str}),0),'
                            f'IFERROR(SUMIFS(Daily_Snap_Proto!$I:$I,Daily_Snap_Proto!$A:$A,{acct_cell},Daily_Snap_Proto!$D:$D,{start_equity_str}),0)'
                            f')'
                        ),
                    ).number_format = '"$"#,##0.00'
                    ws.cell(
                        row=r,
                        column=left_col + 3,
                        value=f'=IFERROR(SUMIFS(Daily_Snap_Proto!$I:$I,Daily_Snap_Proto!$A:$A,{acct_cell},Daily_Snap_Proto!$D:$D,{eom_str}),0)',
                    ).number_format = '"$"#,##0.00'

                    # Net inflows from Transaction Records (flow classification) - numeric 1/0 flag
                    if tx_usd_col and tx_flow_col and tx_acc_col:
                        ws.cell(
                            row=r,
                            column=left_col + 4,
                            value=(
                                f'=IFERROR(SUMIFS(Raw_Transaction_Records!${tx_usd_col}$2:${tx_usd_col}${n_txr},'
                                f'Raw_Transaction_Records!${tx_acc_col}$2:${tx_acc_col}${n_txr},{acct_cell},'
                                f'Raw_Transaction_Records!${tx_flow_col}$2:${tx_flow_col}${n_txr},1),0)'
                            ),
                        ).number_format = '"$"#,##0.00'
                    else:
                        ws.cell(row=r, column=left_col + 4, value="=0").number_format = '"$"#,##0.00'

                    # PnL calc
                    ws.cell(
                        row=r,
                        column=left_col + 5,
                        value=f'=({get_column_letter(left_col+3)}{r}-{get_column_letter(left_col+2)}{r})-{get_column_letter(left_col+4)}{r}',
                    ).number_format = '"$"#,##0.00'

                    # PDF reported PnL (USDT) from Raw_PDF_PnL Summary
                    # Use SUMIFS (not INDEX/MATCH) to capture accounts with multiple product rows
                    # (e.g., same account has Margin + UM Futures PNL lines).
                    ws.cell(
                        row=r,
                        column=left_col + 6,
                        value=f'=IFERROR(SUMIFS(Raw_PDF_PnL!${pdf_pnl_col}$2:${pdf_pnl_col}${n_pdf},Raw_PDF_PnL!${pdf_acc_col}$2:${pdf_acc_col}${n_pdf},{acct_cell}),0)',
                    ).number_format = '"$"#,##0.00'

                    # Diff
                    ws.cell(
                        row=r,
                        column=left_col + 7,
                        value=f'={get_column_letter(left_col+5)}{r}-{get_column_letter(left_col+6)}{r}',
                    ).number_format = '"$"#,##0.00'

                    # Spacer column
                    ws.cell(row=r, column=left_col + 8, value="").border = BORDER

                    # Fees/Commission/Funding/MTM
                    ws.cell(
                        row=r,
                        column=left_col + 9,
                        value=f'=IFERROR(SUMIFS(Condensed!${fee_c}${first_cusd_row}:${fee_c}${last_cusd_row},Condensed!${acc_c}${first_cusd_row}:${acc_c}${last_cusd_row},{acct_cell}),0)',
                    ).number_format = '"$"#,##0.00'
                    ws.cell(
                        row=r,
                        column=left_col + 10,
                        value=f'=IFERROR(SUMIFS(Condensed!${comm_c}${first_cusd_row}:${comm_c}${last_cusd_row},Condensed!${acc_c}${first_cusd_row}:${acc_c}${last_cusd_row},{acct_cell}),0)',
                    ).number_format = '"$"#,##0.00'
                    ws.cell(
                        row=r,
                        column=left_col + 11,
                        value=f'=IFERROR(SUMIFS(Condensed!${fund_c}${first_cusd_row}:${fund_c}${last_cusd_row},Condensed!${acc_c}${first_cusd_row}:${acc_c}${last_cusd_row},{acct_cell}),0)',
                    ).number_format = '"$"#,##0.00'
                    ws.cell(
                        row=r,
                        column=left_col + 12,
                        value=f'=IFERROR(SUMIFS(Condensed!${mtm_c}${first_cusd_row}:${mtm_c}${last_cusd_row},Condensed!${acc_c}${first_cusd_row}:${acc_c}${last_cusd_row},{acct_cell}),0)',
                    ).number_format = '"$"#,##0.00'

                    # Trading PnL residual = PnL calc - (fees + commission + funding + MTM)
                    ws.cell(
                        row=r,
                        column=left_col + 13,
                        value=(
                            f'={get_column_letter(left_col+5)}{r}-('
                            f'{get_column_letter(left_col+9)}{r}'
                            f'+{get_column_letter(left_col+10)}{r}'
                            f'+{get_column_letter(left_col+11)}{r}'
                            f'+{get_column_letter(left_col+12)}{r})'
                        ),
                    ).number_format = '"$"#,##0.00'

                    # Total (matches screenshot): equals PnL calc
                    ws.cell(row=r, column=left_col + 14, value=f'={get_column_letter(left_col+5)}{r}').number_format = '"$"#,##0.00'

                    for j in range(0, 15):
                        ws.cell(row=r, column=left_col + j).border = BORDER

            # Totals row
                total_row = start_row + len(accounts)
                # Mapping col blank; Account col shows TOTAL
                ws.cell(row=total_row, column=left_col, value="").border = BORDER
                ws.cell(row=total_row, column=left_col + 1, value="TOTAL").font = Font(bold=True)
                ws.cell(row=total_row, column=left_col + 1).border = BORDER
                first_r = start_row
                last_r = total_row - 1
                # Sum all numeric columns (Start equity through Total), plus spacer column (kept blank)
                for j in range(2, 15):
                    col_letter = get_column_letter(left_col + j)
                    if j == 8:  # spacer
                        ws.cell(row=total_row, column=left_col + j, value="").border = BORDER
                        continue
                    cell = ws.cell(
                        row=total_row,
                        column=left_col + j,
                        value=f"=SUM({col_letter}{first_r}:{col_letter}{last_r})",
                    )
                    cell.number_format = '"$"#,##0.00'
                    cell.font = Font(bold=True)
                    cell.border = BORDER
                return total_row + 2  # leave one blank row after totals

            # Full table (top)
            start_data_row = top_row + 2
            next_row = _write_rows(start_data_row, pdf_accounts, include_titles=True)

            # Subtables by Mapping, one after another (matches screenshot)
            group_order = ["EMM", "AM", "DEV", "OTC", "DMM", "Oracles", "Unmapped"]
            grouped = {g: [] for g in group_order}
            for acct in pdf_accounts:
                grouped.setdefault(_acct_group(acct), []).append(acct)
            for g in group_order:
                accts = grouped.get(g, [])
                if not accts:
                    continue
                # Write header row (green) for the subtable
                hdr_row = next_row + 1
                for j, h in enumerate(hdrs):
                    c = ws.cell(row=hdr_row, column=left_col + j, value=h)
                    if h != "":
                        c.fill = CONDENSED_HEADER_FILL
                        c.font = HEADER_FONT
                    c.border = BORDER
                next_row = _write_rows(hdr_row + 1, accts, include_titles=False)

        # Place right-side blocks
        _write_block(ws_cond, top_row=1, left_col=23)      # Column W
        _write_block(ws_detail, top_row=1, left_col=23)    # Column W

        # Populate bridge tab with the same computed fields (keeps a dedicated place for review)
        for i, acct in enumerate(pdf_accounts):
            r = 2 + i
            ws_bridge.cell(row=r, column=1, value=acct)
            ws_bridge.cell(row=r, column=2, value=f'=Condensed!{get_column_letter(23+1)}{1+2+i}')
            ws_bridge.cell(row=r, column=3, value=f'=Condensed!{get_column_letter(23+2)}{1+2+i}')
            ws_bridge.cell(row=r, column=4, value=f'=Condensed!{get_column_letter(23+3)}{1+2+i}')
            ws_bridge.cell(row=r, column=5, value=f'=Condensed!{get_column_letter(23+4)}{1+2+i}')
            ws_bridge.cell(row=r, column=6, value=f'=Condensed!{get_column_letter(23+5)}{1+2+i}')
            ws_bridge.cell(row=r, column=7, value=f'=Condensed!{get_column_letter(23+6)}{1+2+i}')
            for c in range(2, 8):
                ws_bridge.cell(row=r, column=c).number_format = '"$"#,##0.00'
                ws_bridge.cell(row=r, column=c).border = BORDER
            ws_bridge.cell(row=r, column=1).border = BORDER
    
    # =========================================================================
    # Reorder tabs
    # =========================================================================
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    if "00_V8-to-V9_Updates" in wb.sheetnames:
        del wb["00_V8-to-V9_Updates"]

    tab_order = []
    if "Pricing_Data_BN" in wb.sheetnames:
        tab_order.append("Pricing_Data_BN")
    if "Pricing_Data_TxTime" in wb.sheetnames:
        tab_order.append("Pricing_Data_TxTime")
    if "Daily_Snap_Proto" in wb.sheetnames:
        tab_order.append("Daily_Snap_Proto")
    tab_order.extend(["Condensed", "Full_Detail"])
    if "PDF_PnL_Bridge" in wb.sheetnames:
        tab_order.append("PDF_PnL_Bridge")

    raw_tabs = [s for s in wb.sheetnames if s.startswith('Raw_')]
    # Keep Raw_Adjustments last per audit preference
    raw_tabs_sorted = sorted([t for t in raw_tabs if t != 'Raw_Adjustments'])
    tab_order.extend(raw_tabs_sorted)
    tab_order.append('Pricing_Data')
    if 'Raw_Adjustments' in wb.sheetnames:
        tab_order.append('Raw_Adjustments')
    
    final_order = [wb[t] for t in tab_order if t in wb.sheetnames]
    wb._sheets = final_order
    
    wb.save(output_path)
    print(f"[OUTPUT] Saved: {output_path}")
    
    return n_detail, n_cond


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v8 - Separate Columns")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    parser.add_argument("--out-version", type=int, default=8, help="Output workbook version suffix (default: 8)")
    args = parser.parse_args()
    
    month_str = args.month
    out_version = int(args.out_version)
    
    print("=" * 80)
    print(f"  QUANTITY WALK v8 (output v{out_version}): {month_str}")
    print(f"  SEPARATE COLUMNS - NO NETTING")
    print(f"  Trade_Buys, Trade_Sells, Trade_Fees, UM_Commission, Funding, Derived_PNL")
    print("=" * 80)
    
    print("\n[LOAD] Loading raw files...")
    raw_data = load_raw_files(month_str)
    
    prices_df = load_prices(month_str)
    print(f"  Prices: {len(prices_df)} rows")
    pricing_bn_df = load_pricing_data_bn(month_str)
    if len(pricing_bn_df) > 0:
        print(f"  Pricing_Data_BN: {len(pricing_bn_df)} rows")
    
    output_path = get_month_path(month_str) / f"Binance_Quantity_Walk_{month_str.replace('-','')}_v{out_version}.xlsx"
    write_excel(month_str, raw_data, prices_df, output_path, pricing_bn_df=pricing_bn_df)
    
    print("\n" + "=" * 80)
    print("  COLUMN GUIDE:")
    print("  - D: Opening_Bal (from statements)")
    print("  - E: Trade_Buys (Spot/CM: quantity bought)")
    print("  - F: Trade_Sells (Spot/CM: quantity sold)")
    print("  - G: Trade_Fees (Spot/CM: fees in this asset)")
    print("  - H: UM_Commission (UM: trading fees)")
    print("  - I: Funding_Fees (UM: funding payments)")
    print("  - J: Derived_PNL (UM: back-calc = Close - Open - other)")
    print("  - K: Deposits, L: Withdrawals")
    print("  - M: Transfers_In, N: Transfers_Out")
    print("  - O: Total_Activity, P: Expected_Qty")
    print("  - Q: Closing_Bal, R: Variance_Qty")
    print("=" * 80)
    print("\n[DONE] Open in Excel/Google Sheets to see calculated values.")


if __name__ == "__main__":
    main()
