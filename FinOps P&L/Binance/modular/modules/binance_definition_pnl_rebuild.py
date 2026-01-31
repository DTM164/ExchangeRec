"""
Binance-definition PnL rebuild (separate from Quantity Walk)

Purpose
- Recompute Binance-style PnL from daily balance snapshots and net inflows/outflows.
- Write an audit-friendly workbook that compares:
  1) Exchange-reported PnL from the Binance PnL export (PDF/CSV-derived)
  2) Rebuilt PnL from statement snapshots + flows

Important
- This script does NOT modify or depend on the Quantity Walk workbook generation.
- Output is written as a separate file in the month folder.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd


STABLES = {"USDT", "USDC", "BUSD", "FDUSD"}


EXPLANATION_VERBATIM = """Yes, this explains the gap very clearly.

### What Binance is doing (per those links + their reply)
Binance’s **Profit and Loss (PnL)** is a **daily snapshot equity-change metric**, computed in UTC:

- **Spot PnL**:  
  **Daily PnL = End‑of‑day spot asset value − 00:00 spot asset value − net inflow**  
  Where **net inflow = transfers + deposits** (and withdrawals are treated as outflows in that net inflow concept).
- **USD‑Margined Tether (USDT) Futures**:  
  **PNL = ending futures wallet balance − beginning wallet balance − net inflow**  
  They explicitly note **wallet balance excludes unrealized** until positions are closed (different from margin balance).
- **Flow treatment** (per their message):  
  **Internal transfers are excluded from PnL**, and **deposits/withdrawals are excluded from PnL** (handled as net inflow / flows).

### What our quantity-walk “PnL” is doing
Our quantity-walk workbook is built to **tie balances deterministically** by asset/account/wallet for the month.
The “PnL” we show is a **month-end valued decomposition of activity** (including derived residuals reclassified into transfers), which is excellent for reconciliation.

It is a different metric than Binance’s PDF because:
- **Time basis**: Binance uses **daily 0:00/24:00 snapshots**; our bridge is **month-end valued**.
- **Flow basis**: Binance excludes internal transfers from PnL; our workbook tracks transfers because it needs them to reconcile asset balances and because residuals can be reclassified into transfers.
- **Pricing basis**: Binance uses their own “latest market price / mark price / index price” conventions depending on product; we use `prices.csv` pricing conventions.

### What this implies for the OTC discrepancy
For OTC, the account has **huge internal transfers and large asset conversions**.
Binance’s definition removes internal transfers from PnL and computes PnL from daily equity change after flows.
Our quantity-walk can show a large positive/negative “PnL” number depending on how those conversions and month-end marks net out, even when Binance’s daily PnL is negative.

### How to use this insight
- Treat the quantity-walk as the **audit-grade balance reconciliation**.
- Compute “Binance-style PnL” as a **separate daily-snapshot PnL** (which we started doing for OTC).
- Use the Binance PDF/CSV as the benchmark for “net PnL” until we reproduce it exactly from daily snapshots and flows.

If you want, I can now take these rules and produce a June “Binance-definition PnL rebuild” per account (starting with OTC, then rolling up)."""


INTERNAL_QW_METHODOLOGY = """# Internal context: conceptual differences

This workbook recreates Binance’s published Profit and Loss (PNL) math from exported raw files.
It is designed to be shareable with Binance because every number is formula-driven back to raw exports.

## What this rebuild is (Binance-definition PnL)
Binance describes PnL as a daily snapshot metric (UTC):
- PnL is driven by daily changes in account equity (valued balances).
- Non-trading flows (deposits, withdrawals, and internal transfers) are excluded from PnL via a net inflow adjustment.

In this workbook, we rebuild that definition:
- Daily Equity (USD/USDT) = sum of daily statement balances by asset × daily price.
- Daily Net Inflow (USD/USDT) = sum of deposits, withdrawals, and transfers valued on the same date.
- Daily PnL (USD/USDT) = Daily Equity change − Daily Net Inflow.

## How this differs from the Quantity Walk (internal note only)
The Quantity Walk is a balance-tie reconciliation engine:
- It ensures Opening Balance + Activity = Closing Balance by asset/account/wallet for the month.
- It may include derived residual reclasses when the raw activity exports are incomplete for certain flows.
- It is excellent for audit-grade balance reconciliation and completeness checks.

However, a month-end activity bridge can diverge from Binance’s PnL because:
- Binance uses daily snapshots and net inflow adjustments, not month-end valuation conventions.
- Binance excludes internal transfers from PnL by definition, while a balance reconciliation must track transfers to tie asset balances.
- Binance’s valuation marks (spot/index/mark) and timing can differ from any internal pricing convention.

This tab is retained for internal context so we keep the definitions straight when discussing deltas with Binance."""


def month_folder(base_2025: Path, month: str) -> Path:
    # Base folder naming pattern: "06. June"
    start = pd.Timestamp(f"{month}-01")
    return base_2025 / start.strftime("%m. %B")


def load_account_map(mapping_path: Path) -> Dict[int, str]:
    import json

    data = json.loads(mapping_path.read_text(encoding="utf-8"))
    return {int(k): v for k, v in data.get("accounts", {}).items()}


def load_prices(month_folder_path: Path) -> pd.DataFrame:
    px = pd.read_csv(month_folder_path / "prices.csv")
    px["Date"] = px["Date"].astype(str)
    px["Asset"] = px["Asset"].astype(str)
    px["Price_USD"] = pd.to_numeric(px["Price_USD"], errors="coerce")
    return px


def px_lookup(px: pd.DataFrame) -> Dict[Tuple[str, str], float]:
    d = {(r["Date"], r["Asset"]): float(r["Price_USD"]) for _, r in px.iterrows() if pd.notna(r["Price_USD"])}
    for date in px["Date"].unique():
        for s in STABLES:
            d[(date, s)] = 1.0
    return d


def yyyymmdd_to_iso(x) -> str:
    s = str(int(x))
    return f"{s[0:4]}-{s[4:6]}-{s[6:8]}"


def load_statement_daily_values(raw_folder: Path, px_map: Dict[Tuple[str, str], float], uid_to_name: Dict[int, str]) -> pd.DataFrame:
    """
    Combine Spot + Cross Margin + UM Asset statements into one daily equity series per UID.
    Each statement is per-asset balance by date.
    """
    parts = []

    # Spot
    spot = pd.read_csv(raw_folder / "statement_spot.csv")
    spot["Date"] = spot["Date (UTC)"].map(yyyymmdd_to_iso)
    spot["User ID"] = pd.to_numeric(spot["User ID"], errors="coerce").astype("Int64")
    spot["Asset"] = spot["Asset"].astype(str)
    spot["Qty"] = pd.to_numeric(spot["Total"], errors="coerce").fillna(0.0)
    spot["Wallet"] = "Spot"
    parts.append(spot[["Date", "User ID", "Wallet", "Asset", "Qty"]])

    # Cross Margin
    cm = pd.read_csv(raw_folder / "statement_cross_margin.csv")
    cm["Date"] = cm["Date (UTC)"].map(yyyymmdd_to_iso)
    cm["User ID"] = pd.to_numeric(cm["User ID"], errors="coerce").astype("Int64")
    cm["Asset"] = cm["Asset"].astype(str)
    cm["Qty"] = pd.to_numeric(cm["Total"], errors="coerce").fillna(0.0)
    cm["Wallet"] = "Margin"
    parts.append(cm[["Date", "User ID", "Wallet", "Asset", "Qty"]])

    # UM Futures asset snapshot (margin balance by asset)
    um = pd.read_csv(raw_folder / "statement_um_asset.csv")
    um["Date"] = um["Date (UTC)"].map(yyyymmdd_to_iso)
    um["User ID"] = pd.to_numeric(um["User ID"], errors="coerce").astype("Int64")
    um["Asset"] = um["Asset"].astype(str)
    # UM asset file uses "Margin balance"
    if "Margin balance" in um.columns:
        um["Qty"] = pd.to_numeric(um["Margin balance"], errors="coerce").fillna(0.0)
    else:
        # fallback if schema changes
        um["Qty"] = pd.to_numeric(um.get("Total", 0.0), errors="coerce").fillna(0.0)
    um["Wallet"] = "UM Futures"
    parts.append(um[["Date", "User ID", "Wallet", "Asset", "Qty"]])

    df = pd.concat(parts, ignore_index=True)
    df["Account_Name"] = df["User ID"].map(lambda x: uid_to_name.get(int(x), None) if pd.notna(x) else None)
    df = df[df["Account_Name"].notna()].copy()
    df["Price_USD"] = df.apply(lambda r: float(px_map.get((r["Date"], r["Asset"]), 0.0)), axis=1)
    df["Value_USD"] = df["Qty"] * df["Price_USD"]
    return df


def load_daily_flows(raw_folder: Path, px_map: Dict[Tuple[str, str], float], uid_to_name: Dict[int, str]) -> pd.DataFrame:
    """
    Daily net inflow by UID, valued in USDT terms.

    - Deposits: positive (external inflow)
    - Withdrawals: negative (external outflow)
    - Transfers: net between accounts (to UID positive, from UID negative), treated as non-trading flow
      per Binance guidance that internal transfers are excluded from PnL.
    """
    rows = []

    # Deposits
    dep = pd.read_csv(raw_folder / "activity_deposits_crypto.csv")
    dep["User ID"] = pd.to_numeric(dep["User ID"], errors="coerce").astype("Int64")
    dep["Date"] = pd.to_datetime(dep["Trans Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    dep["Asset"] = dep["Asset"].astype(str)
    dep["Qty"] = pd.to_numeric(dep["Transfer Amount"], errors="coerce").fillna(0.0)
    # Prefer Amount(USDT) if present; else qty * px
    dep["USDT_Val"] = pd.to_numeric(dep.get("Amount(USDT)"), errors="coerce")
    dep["USDT_Val"] = dep["USDT_Val"].where(dep["USDT_Val"].notna(), dep["Qty"] * dep.apply(lambda r: float(px_map.get((r["Date"], r["Asset"]), 0.0)), axis=1))
    for _, r in dep.iterrows():
        uid = r["User ID"]
        if pd.isna(uid):
            continue
        rows.append(
            {
                "Date": r["Date"],
                "UID": int(uid),
                "Account_Name": uid_to_name.get(int(uid)),
                "Flow_Type": "Deposit",
                "Asset": r["Asset"],
                "Qty": float(r["Qty"]),
                "USDT_Val": float(r["USDT_Val"] or 0.0),
            }
        )

    # Withdrawals
    wd = pd.read_csv(raw_folder / "activity_withdrawals_crypto.csv")
    wd["User ID"] = pd.to_numeric(wd["User ID"], errors="coerce").astype("Int64")
    wd["Date"] = pd.to_datetime(wd["Trans Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    wd["Asset"] = wd["Asset"].astype(str)
    wd["Qty"] = pd.to_numeric(wd["Withdraw Amount"], errors="coerce").fillna(0.0)
    wd["USDT_Val"] = pd.to_numeric(wd.get("Amount(USDT)"), errors="coerce")
    wd["USDT_Val"] = wd["USDT_Val"].where(wd["USDT_Val"].notna(), wd["Qty"] * wd.apply(lambda r: float(px_map.get((r["Date"], r["Asset"]), 0.0)), axis=1))
    for _, r in wd.iterrows():
        uid = r["User ID"]
        if pd.isna(uid):
            continue
        rows.append(
            {
                "Date": r["Date"],
                "UID": int(uid),
                "Account_Name": uid_to_name.get(int(uid)),
                "Flow_Type": "Withdrawal",
                "Asset": r["Asset"],
                "Qty": -float(r["Qty"]),  # outflow
                "USDT_Val": -float(r["USDT_Val"] or 0.0),
            }
        )

    # Transfers between accounts
    tr = pd.read_csv(raw_folder / "activity_transfers.csv")
    tr["Status"] = tr["Status"].astype(str).str.upper()
    tr = tr[tr["Status"] == "SUCCESS"].copy()
    tr["Date"] = pd.to_datetime(tr["Tran Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    tr["Coin"] = tr["Coin"].astype(str)
    tr["Amount"] = pd.to_numeric(tr["Amount"], errors="coerce").fillna(0.0)
    tr["From"] = pd.to_numeric(tr["From"], errors="coerce").astype("Int64")
    tr["To"] = pd.to_numeric(tr["To"], errors="coerce").astype("Int64")

    for _, r in tr.iterrows():
        date = r["Date"]
        asset = r["Coin"]
        qty = float(r["Amount"])
        pxv = float(px_map.get((date, asset), 1.0 if asset in STABLES else 0.0))
        usdt_val = qty * pxv

        # inflow to To
        if pd.notna(r["To"]) and int(r["To"]) in uid_to_name:
            uid = int(r["To"])
            rows.append(
                {
                    "Date": date,
                    "UID": uid,
                    "Account_Name": uid_to_name.get(uid),
                    "Flow_Type": "Transfer_In",
                    "Asset": asset,
                    "Qty": qty,
                    "USDT_Val": usdt_val,
                }
            )
        # outflow from From
        if pd.notna(r["From"]) and int(r["From"]) in uid_to_name:
            uid = int(r["From"])
            rows.append(
                {
                    "Date": date,
                    "UID": uid,
                    "Account_Name": uid_to_name.get(uid),
                    "Flow_Type": "Transfer_Out",
                    "Asset": asset,
                    "Qty": -qty,
                    "USDT_Val": -usdt_val,
                }
            )

    flows = pd.DataFrame(rows)
    flows = flows[flows["Account_Name"].notna()].copy()
    return flows


def load_binance_pnl_export(month_folder_path: Path) -> pd.DataFrame:
    candidates = sorted(month_folder_path.glob("*. Binance_PNL_*.xlsx"))
    if not candidates:
        return pd.DataFrame()
    p = candidates[0]
    df = pd.read_excel(p, sheet_name="Full Detail")
    return df


def build_daily_pnl(equity_values: pd.DataFrame, flows: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    equity_values: Date, User ID, Account_Name, Wallet, Asset, Qty, Price_USD, Value_USD
    flows: Date, UID, Account_Name, Flow_Type, Asset, Qty, USDT_Val

    Build:
    - daily_equity_by_uid: per uid per day total equity (USD)
    - daily_pnl_by_uid: per uid per day PnL (USD) = delta equity - net inflow
    """
    eq = (
        equity_values.groupby(["Date", "User ID", "Account_Name"], as_index=False)["Value_USD"]
        .sum()
        .rename(columns={"User ID": "UID", "Value_USD": "Equity_USD"})
        .sort_values(["Account_Name", "UID", "Date"])
    )

    net_flow = flows.groupby(["Date", "UID", "Account_Name"], as_index=False)["USDT_Val"].sum().rename(columns={"USDT_Val": "Net_Inflow_USD"})

    df = pd.merge(eq, net_flow, on=["Date", "UID", "Account_Name"], how="left").fillna({"Net_Inflow_USD": 0.0})
    df = df.sort_values(["Account_Name", "UID", "Date"])
    df["Equity_Delta_USD"] = df.groupby(["UID"])["Equity_USD"].diff().fillna(0.0)
    df["Daily_PnL_USD"] = df["Equity_Delta_USD"] - df["Net_Inflow_USD"]

    # Monthly totals per account
    monthly = (
        df.groupby(["UID", "Account_Name"], as_index=False)[["Daily_PnL_USD", "Net_Inflow_USD", "Equity_Delta_USD"]]
        .sum()
        .rename(columns={"Daily_PnL_USD": "Rebuilt_PnL_USD", "Net_Inflow_USD": "Rebuilt_Net_Inflow_USD", "Equity_Delta_USD": "Equity_Change_USD"})
    )
    return df, monthly


def _write_sheet_text(wb, name: str, text: str):
    from openpyxl.utils import get_column_letter

    ws = wb.create_sheet(name)
    lines = text.splitlines()
    ws.cell(1, 1, "Text")
    for i, line in enumerate(lines, start=2):
        ws.cell(i, 1, line)
    ws.column_dimensions[get_column_letter(1)].width = 140
    ws.freeze_panes = "A2"
    return ws


def _write_df(wb, name: str, df: pd.DataFrame):
    from openpyxl.utils import get_column_letter

    ws = wb.create_sheet(name)
    for c, col in enumerate(df.columns, start=1):
        ws.cell(1, c, col)
    for r_idx, row in enumerate(df.itertuples(index=False), start=2):
        for c, v in enumerate(row, start=1):
            ws.cell(r_idx, c, v)
    # basic widths
    for c in range(1, min(len(df.columns), 12) + 1):
        ws.column_dimensions[get_column_letter(c)].width = 18
    ws.freeze_panes = "A2"
    return ws


def _add_tab_paragraph(ws, paragraph: str):
    """
    Add a short explanation paragraph to the right of the main table.
    Placed 2 columns after the last populated column.
    """
    from openpyxl.styles import Alignment, Font
    from openpyxl.utils import get_column_letter

    start_col = ws.max_column + 2
    ws.cell(1, start_col, "About this tab")
    ws.cell(1, start_col).font = Font(bold=True)
    ws.cell(2, start_col, paragraph)
    ws.cell(2, start_col).alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions[get_column_letter(start_col)].width = 60
    ws.row_dimensions[2].height = 120


def write_output_formulaic(
    out_path: Path,
    explanation_text: str,
    month: str,
    uid_to_name: Dict[int, str],
    binance_export: pd.DataFrame,
    prices: pd.DataFrame,
    statement_spot: pd.DataFrame,
    statement_margin: pd.DataFrame,
    statement_um: pd.DataFrame,
    flows_normalized: pd.DataFrame,
):
    """
    Create a formula-driven workbook:
    - raw tabs: Binance export, Prices, Statements (Spot/Margin/UM), Flows
    - derived tabs: Daily_Equity, Daily_PnL, Compare vs Binance
    All derived numbers tie back via formulas to raw tabs.
    """
    from openpyxl import Workbook
    from openpyxl.utils import get_column_letter

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    # remove default
    wb.remove(wb.active)

    key_findings = "\n".join(
        [
            "Key findings (June 2025)",
            "",
            "- We rebuilt Binance-definition daily PnL as: Daily PnL = (Equity_end - Equity_start) - Net inflow, in UTC.",
            "- Equity is computed from daily statement snapshots (Spot, Margin, USDⓈ-M futures asset balances) valued using the provided daily prices.",
            "- Net inflow is computed from deposits, withdrawals, and internal transfers (to/from sub-accounts), valued using the same daily prices.",
            "- The rebuilt PnL still differs from Binance’s reported PnL for specific accounts (see Compare tab).",
            "",
            "Questions for Binance",
            "",
            "- Can you confirm the exact price source used for daily valuation in the Profit & Loss report (spot last, index, mark, or blended)?",
            "- For internal transfers, is valuation at transfer-time price, snapshot price, or end-of-day price?",
            "- Are there additional non-trading adjustments applied (earn/distributions, rebates, conversions, corporate actions) that are excluded from the export files?",
            "- Are there known exclusions/limitations in the CSV exports (e.g., incomplete transfer types, wallet-to-wallet moves, sub-account edge cases)?",
            "",
            "What we can share",
            "",
            "- A fully formula-driven workbook that reproduces our rebuild from the exported raw files, and shows the remaining deltas vs Binance.",
            "",
            "Internal note (do not send to Binance):",
            "- A separate Quantity Walk workbook exists for balance reconciliation and completeness checks.",
            "  This rebuild is focused only on matching Binance’s published PnL definition and reported numbers.",
        ]
    )
    ws_key = _write_sheet_text(wb, "00_Key_Findings_Questions", key_findings)
    _add_tab_paragraph(
        ws_key,
        "This tab summarizes the rebuild approach and provides a clear question list for Binance. "
        "It serves as the executive-ready cover page for the workbook.",
    )

    # Create Compare early so it appears at the front; we will populate it after the Daily PnL tab is created.
    ws_cmp = wb.create_sheet("01_Compare_vs_Binance")

    ws_method = _write_sheet_text(wb, "02_QW_Methodology", INTERNAL_QW_METHODOLOGY)
    _add_tab_paragraph(
        ws_method,
        "Internal context only. This tab explains the conceptual differences between a Binance-definition daily PnL rebuild and a balance-tie monthly reconciliation.",
    )

    if len(binance_export):
        ws_export = _write_df(wb, "03_Binance_PnL_Export", binance_export)
        _add_tab_paragraph(
            ws_export,
            "Binance’s exported PnL reference table for the month. "
            "The Compare tab uses this as the benchmark to match by UID.",
        )

    ws_prices = _write_df(wb, "04_Prices", prices)

    ws_spot = _write_df(wb, "05_Stmt_Spot", statement_spot)
    ws_mgn = _write_df(wb, "06_Stmt_Margin", statement_margin)
    ws_um = _write_df(wb, "07_Stmt_UM", statement_um)
    ws_flows = _write_df(wb, "08_Flows_Normalized", flows_normalized)

    # NOTE: We add the per-tab explanation paragraphs AFTER we append valuation columns.
    # Otherwise, adding paragraphs changes ws.max_column and can shift where valuation columns land.

    # Add valuation formulas to statements + flows
    # Prices sheet columns: Date, Asset, Price_USD (sheet name: 04_Prices)
    # Statements expected columns: Date, UID, Account_Name, Wallet, Asset, Qty
    # Append: Price_USD (formula), Value_USD (formula)
    def add_stmt_valuation(ws, n_rows: int):
        """
        Keep valuation columns in fixed positions so downstream formulas are stable.
        Base schema is 6 columns (A-F). We write:
          - G: Price_USD
          - H: Value_USD
        """
        ws.cell(1, 7, "Price_USD")
        ws.cell(1, 8, "Value_USD")
        date_col = "A"
        asset_col = "E"
        qty_col = "F"
        for r in range(2, n_rows + 1):
            # stable=1 fallback
            price_formula = (
                f'=IF(OR({asset_col}{r}="USDT",{asset_col}{r}="USDC",{asset_col}{r}="BUSD",{asset_col}{r}="FDUSD"),1,'
                f'IFERROR(SUMIFS(04_Prices!$C:$C,04_Prices!$A:$A,{date_col}{r},04_Prices!$B:$B,{asset_col}{r}),0))'
            )
            ws.cell(r, 7, price_formula)
            ws.cell(r, 8, f'={qty_col}{r}*G{r}')

    add_stmt_valuation(ws_spot, ws_spot.max_row)
    add_stmt_valuation(ws_mgn, ws_mgn.max_row)
    add_stmt_valuation(ws_um, ws_um.max_row)

    # Flows expected columns: Date, UID, Account_Name, Flow_Type, Asset, Qty
    # Append: Price_USD (formula), USDT_Val (formula)
    # Keep flow valuation columns fixed:
    # Base schema is 6 columns (A-F). We write:
    #   - G: Price_USD
    #   - H: USDT_Val
    ws_flows.cell(1, 7, "Price_USD")
    ws_flows.cell(1, 8, "USDT_Val")
    date_col = "A"
    asset_col = "E"
    qty_col = "F"
    for r in range(2, ws_flows.max_row + 1):
        price_formula = (
            f'=IF(OR({asset_col}{r}="USDT",{asset_col}{r}="USDC",{asset_col}{r}="BUSD",{asset_col}{r}="FDUSD"),1,'
            f'IFERROR(SUMIFS(04_Prices!$C:$C,04_Prices!$A:$A,{date_col}{r},04_Prices!$B:$B,{asset_col}{r}),0))'
        )
        ws_flows.cell(r, 7, price_formula)
        ws_flows.cell(r, 8, f'={qty_col}{r}*G{r}')

    # Now add per-tab explanation paragraphs (after valuation columns are set)
    _add_tab_paragraph(
        ws_prices,
        "Daily price table used to value statement snapshots and flow quantities. "
        "All valuations in this workbook reference these prices via formulas.",
    )
    _add_tab_paragraph(
        ws_spot,
        "Spot daily statement snapshots normalized to a consistent schema. "
        "A formula-based price lookup is applied per row and Value_USD is computed for equity rollups.",
    )
    _add_tab_paragraph(
        ws_mgn,
        "Margin daily statement snapshots normalized to the same schema and valued using the Prices tab. "
        "Included to align with Binance’s snapshot-based PnL methodology.",
    )
    _add_tab_paragraph(
        ws_um,
        "USDⓈ-M futures daily asset balance snapshots normalized and valued using Prices. "
        "Supports a futures wallet snapshot rebuild consistent with Binance’s published approach.",
    )
    _add_tab_paragraph(
        ws_flows,
        "Normalized flow ledger built from deposits, withdrawals, and internal transfers. "
        "Each flow is valued using Prices on the flow date. "
        "Daily net inflow is subtracted from equity change to compute daily PnL.",
    )

    # Build daily equity + pnl tables (formulaic)
    # Dates from month start/end
    start = pd.Timestamp(f"{month}-01")
    end = (start + pd.offsets.MonthEnd(0)).normalize()
    dates = pd.date_range(start, end, freq="D").strftime("%Y-%m-%d").tolist()
    uids = sorted(uid_to_name.keys())

    ws_daily = wb.create_sheet("09_Daily_PnL")
    headers = [
        "Date",
        "UID",
        "Account_Name",
        "Equity_Spot_USD",
        "Equity_Margin_USD",
        "Equity_UM_USD",
        "Equity_Total_USD",
        "Equity_Delta_USD",
        "Net_Inflow_USD",
        "Daily_PnL_USD",
    ]
    for c, h in enumerate(headers, start=1):
        ws_daily.cell(1, c, h)
    ws_daily.freeze_panes = "A2"

    # statement value cols: add_stmt_valuation appended Value_USD at last_col+2 => column H (depends on base columns)
    # Our statement sheets base columns are exactly 6 => Value_USD becomes column H.
    spot_value_col = "H"
    mgn_value_col = "H"
    um_value_col = "H"
    # flows USDT_Val becomes column H as well (base 6 +2)
    flow_val_col = "H"

    r = 2
    for uid in uids:
        acct = uid_to_name.get(uid, "")
        for d in dates:
            ws_daily.cell(r, 1, d)
            ws_daily.cell(r, 2, uid)
            ws_daily.cell(r, 3, acct)
            # Equity sums
            ws_daily.cell(r, 4, f'=IFERROR(SUMIFS(05_Stmt_Spot!${spot_value_col}:${spot_value_col},05_Stmt_Spot!$A:$A,$A{r},05_Stmt_Spot!$B:$B,$B{r}),0)')
            ws_daily.cell(r, 5, f'=IFERROR(SUMIFS(06_Stmt_Margin!${mgn_value_col}:${mgn_value_col},06_Stmt_Margin!$A:$A,$A{r},06_Stmt_Margin!$B:$B,$B{r}),0)')
            ws_daily.cell(r, 6, f'=IFERROR(SUMIFS(07_Stmt_UM!${um_value_col}:${um_value_col},07_Stmt_UM!$A:$A,$A{r},07_Stmt_UM!$B:$B,$B{r}),0)')
            ws_daily.cell(r, 7, f'=D{r}+E{r}+F{r}')
            # delta within UID block
            if d == dates[0]:
                ws_daily.cell(r, 8, 0.0)
            else:
                ws_daily.cell(r, 8, f'=G{r}-G{r-1}')
            # net inflow
            ws_daily.cell(r, 9, f'=IFERROR(SUMIFS(08_Flows_Normalized!${flow_val_col}:${flow_val_col},08_Flows_Normalized!$A:$A,$A{r},08_Flows_Normalized!$B:$B,$B{r}),0)')
            ws_daily.cell(r, 10, f'=H{r}-I{r}')
            r += 1

    cmp_headers = [
        "UID",
        "Account_Name",
        "Rebuilt_PnL_USD",
        "Rebuilt_Net_Inflow_USD",
        "Equity_Change_USD",
        "Binance_PDF_PnL_USDT",
        "Delta_Rebuilt_vs_Binance_USDT",
    ]
    for c, h in enumerate(cmp_headers, start=1):
        ws_cmp.cell(1, c, h)
    ws_cmp.freeze_panes = "A2"

    # Locate Binance export sheet columns if present
    if "03_Binance_PnL_Export" in wb.sheetnames:
        # Columns: Account Name, UID, Product, Total PNL (USDT)
        export_uid_col = "B"
        export_pnl_col = "D"
    else:
        export_uid_col = None
        export_pnl_col = None

    for i, uid in enumerate(uids, start=2):
        acct = uid_to_name.get(uid, "")
        ws_cmp.cell(i, 1, uid)
        ws_cmp.cell(i, 2, acct)
        # monthly sums from daily sheet
        ws_cmp.cell(i, 3, f'=SUMIFS(09_Daily_PnL!$J:$J,09_Daily_PnL!$B:$B,$A{i})')
        ws_cmp.cell(i, 4, f'=SUMIFS(09_Daily_PnL!$I:$I,09_Daily_PnL!$B:$B,$A{i})')
        # equity change = equity at month end - equity at month start (per UID)
        # Use explicit month start/end strings for compatibility across Excel/Sheets.
        som = start.strftime("%Y-%m-%d")
        eom = end.strftime("%Y-%m-%d")
        ws_cmp.cell(
            i,
            5,
            f'=SUMIFS(09_Daily_PnL!$G:$G,09_Daily_PnL!$B:$B,$A{i},09_Daily_PnL!$A:$A,"{eom}")'
            f'-SUMIFS(09_Daily_PnL!$G:$G,09_Daily_PnL!$B:$B,$A{i},09_Daily_PnL!$A:$A,"{som}")',
        )
        if export_uid_col and export_pnl_col:
            ws_cmp.cell(i, 6, f'=IFERROR(SUMIFS(03_Binance_PnL_Export!${export_pnl_col}:${export_pnl_col},03_Binance_PnL_Export!${export_uid_col}:${export_uid_col},$A{i}),0)')
        else:
            ws_cmp.cell(i, 6, 0.0)
        ws_cmp.cell(i, 7, f'=C{i}-F{i}')

    _add_tab_paragraph(
        ws_daily,
        "Daily PnL rebuild table. Equity is computed from statement snapshots (Spot + Margin + USDⓈ-M asset balances) valued using the Prices tab. "
        "Net inflow is computed from deposits, withdrawals, and internal transfers valued on the same date. "
        "Daily PnL follows Binance’s published formula: Equity change minus net inflow.",
    )

    _add_tab_paragraph(
        ws_cmp,
        "This tab compares our rebuilt monthly PnL to Binance’s exported PnL, by UID. "
        "All numbers are formula-driven and tie back to the Daily PnL tab and the Binance export tab.",
    )

    # Put OTC-focused quick view
    ws_otc = wb.create_sheet("10_OTC_Quick_View")
    ws_otc.cell(1, 1, "This tab highlights OTC MARKETS 2 XBTOI (UID 827604674).")
    ws_otc.cell(3, 1, "OTC compare row is pulled from 01_Compare_vs_Binance.")
    ws_otc.cell(5, 1, "UID")
    ws_otc.cell(5, 2, "Account_Name")
    ws_otc.cell(5, 3, "Rebuilt_PnL_USD")
    ws_otc.cell(5, 4, "Binance_PDF_PnL_USDT")
    ws_otc.cell(5, 5, "Delta")
    # Find OTC row in compare by UID
    ws_otc.cell(6, 1, 827604674)
    ws_otc.cell(6, 2, '=IFERROR(VLOOKUP(A6,01_Compare_vs_Binance!$A:$G,2,FALSE),"")')
    ws_otc.cell(6, 3, '=IFERROR(VLOOKUP(A6,01_Compare_vs_Binance!$A:$G,3,FALSE),0)')
    ws_otc.cell(6, 4, '=IFERROR(VLOOKUP(A6,01_Compare_vs_Binance!$A:$G,6,FALSE),0)')
    ws_otc.cell(6, 5, '=C6-D6')

    _add_tab_paragraph(
        ws_otc,
        "OTC-focused view pulling the key monthly numbers from the Compare tab. "
        "Use the Daily PnL and Flows tabs to drill into specific days and flow rows that drive the remaining delta.",
    )

    wb.save(out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--month", required=True, help="YYYY-MM (e.g., 2025-06)")
    ap.add_argument(
        "--base-2025",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025",
        help="Base folder containing monthly folders and Raw Files",
    )
    ap.add_argument(
        "--account-mapping",
        # .../FinOps P&L/Binance/modular/modules -> .../FinOps P&L/Binance/config/account_mappings.json
        default=str(Path(__file__).resolve().parents[2] / "config" / "account_mappings.json"),
        help="Path to account_mappings.json",
    )
    ap.add_argument("--version", default="v2", help="Output version suffix, e.g. v2")
    ap.add_argument("--out", default="", help="Optional output path.")
    args = ap.parse_args()

    base_2025 = Path(args.base_2025)
    mfolder = month_folder(base_2025, args.month)
    raw = mfolder / "Raw Files"
    if not raw.exists():
        raise FileNotFoundError(f"Raw Files folder not found: {raw}")

    uid_to_name = load_account_map(Path(args.account_mapping))
    prices = load_prices(mfolder)
    px_map = px_lookup(prices)

    binance_export = load_binance_pnl_export(mfolder)

    # Load raw statements (unvalued) for formula workbook
    spot = pd.read_csv(raw / "statement_spot.csv")
    spot = spot.rename(columns={"Date (UTC)": "Date", "User ID": "UID", "Total": "Qty"})
    spot["Date"] = spot["Date"].map(yyyymmdd_to_iso)
    spot["UID"] = pd.to_numeric(spot["UID"], errors="coerce").astype("Int64")
    spot["Account_Name"] = spot["UID"].map(lambda x: uid_to_name.get(int(x), "") if pd.notna(x) else "")
    spot["Wallet"] = "Spot"
    spot = spot[["Date", "UID", "Account_Name", "Wallet", "Asset", "Qty"]].copy()

    mgn = pd.read_csv(raw / "statement_cross_margin.csv")
    mgn = mgn.rename(columns={"Date (UTC)": "Date", "User ID": "UID", "Total": "Qty"})
    mgn["Date"] = mgn["Date"].map(yyyymmdd_to_iso)
    mgn["UID"] = pd.to_numeric(mgn["UID"], errors="coerce").astype("Int64")
    mgn["Account_Name"] = mgn["UID"].map(lambda x: uid_to_name.get(int(x), "") if pd.notna(x) else "")
    mgn["Wallet"] = "Margin"
    mgn = mgn[["Date", "UID", "Account_Name", "Wallet", "Asset", "Qty"]].copy()

    um = pd.read_csv(raw / "statement_um_asset.csv")
    um = um.rename(columns={"Date (UTC)": "Date", "User ID": "UID"})
    um["Date"] = um["Date"].map(yyyymmdd_to_iso)
    um["UID"] = pd.to_numeric(um["UID"], errors="coerce").astype("Int64")
    um["Account_Name"] = um["UID"].map(lambda x: uid_to_name.get(int(x), "") if pd.notna(x) else "")
    um["Wallet"] = "UM Futures"
    qty_col = "Margin balance" if "Margin balance" in um.columns else ("Total" if "Total" in um.columns else None)
    if not qty_col:
        raise ValueError("statement_um_asset.csv missing expected quantity column")
    um = um.rename(columns={qty_col: "Qty"})
    um["Qty"] = pd.to_numeric(um["Qty"], errors="coerce").fillna(0.0)
    um = um[["Date", "UID", "Account_Name", "Wallet", "Asset", "Qty"]].copy()

    # Normalized flows (values formula-driven in workbook)
    flows_norm_rows: List[dict] = []
    # Deposits
    dep = pd.read_csv(raw / "activity_deposits_crypto.csv")
    dep["UID"] = pd.to_numeric(dep["User ID"], errors="coerce").astype("Int64")
    dep["Date"] = pd.to_datetime(dep["Trans Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    dep["Account_Name"] = dep["UID"].map(lambda x: uid_to_name.get(int(x), "") if pd.notna(x) else "")
    dep["Asset"] = dep["Asset"].astype(str)
    dep["Qty"] = pd.to_numeric(dep["Transfer Amount"], errors="coerce").fillna(0.0)
    for _, r in dep.iterrows():
        if not r["Account_Name"]:
            continue
        flows_norm_rows.append(
            {"Date": r["Date"], "UID": int(r["UID"]), "Account_Name": r["Account_Name"], "Flow_Type": "Deposit", "Asset": r["Asset"], "Qty": float(r["Qty"])}
        )
    # Withdrawals (negative)
    wd = pd.read_csv(raw / "activity_withdrawals_crypto.csv")
    wd["UID"] = pd.to_numeric(wd["User ID"], errors="coerce").astype("Int64")
    wd["Date"] = pd.to_datetime(wd["Trans Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    wd["Account_Name"] = wd["UID"].map(lambda x: uid_to_name.get(int(x), "") if pd.notna(x) else "")
    wd["Asset"] = wd["Asset"].astype(str)
    wd["Qty"] = pd.to_numeric(wd["Withdraw Amount"], errors="coerce").fillna(0.0)
    for _, r in wd.iterrows():
        if not r["Account_Name"]:
            continue
        flows_norm_rows.append(
            {
                "Date": r["Date"],
                "UID": int(r["UID"]),
                "Account_Name": r["Account_Name"],
                "Flow_Type": "Withdrawal",
                "Asset": r["Asset"],
                "Qty": -float(r["Qty"]),
            }
        )
    # Transfers: create in/out rows
    tr = pd.read_csv(raw / "activity_transfers.csv")
    tr["Status"] = tr["Status"].astype(str).str.upper()
    tr = tr[tr["Status"] == "SUCCESS"].copy()
    tr["Date"] = pd.to_datetime(tr["Tran Time"], errors="coerce").dt.strftime("%Y-%m-%d")
    tr["Asset"] = tr["Coin"].astype(str)
    tr["Amount"] = pd.to_numeric(tr["Amount"], errors="coerce").fillna(0.0)
    tr["From"] = pd.to_numeric(tr["From"], errors="coerce").astype("Int64")
    tr["To"] = pd.to_numeric(tr["To"], errors="coerce").astype("Int64")
    for _, r in tr.iterrows():
        amt = float(r["Amount"])
        if pd.notna(r["To"]) and int(r["To"]) in uid_to_name:
            uid = int(r["To"])
            flows_norm_rows.append(
                {"Date": r["Date"], "UID": uid, "Account_Name": uid_to_name[uid], "Flow_Type": "Transfer_In", "Asset": r["Asset"], "Qty": amt}
            )
        if pd.notna(r["From"]) and int(r["From"]) in uid_to_name:
            uid = int(r["From"])
            flows_norm_rows.append(
                {"Date": r["Date"], "UID": uid, "Account_Name": uid_to_name[uid], "Flow_Type": "Transfer_Out", "Asset": r["Asset"], "Qty": -amt}
            )

    flows_norm = pd.DataFrame(flows_norm_rows, columns=["Date", "UID", "Account_Name", "Flow_Type", "Asset", "Qty"])

    if args.out:
        out_path = Path(args.out)
    else:
        yyyymm = args.month.replace("-", "")
        out_path = mfolder / f"Binance_Definition_PnL_Rebuild_{yyyymm}_{args.version}.xlsx"

    write_output_formulaic(
        out_path=out_path,
        explanation_text=EXPLANATION_VERBATIM,
        month=args.month,
        uid_to_name=uid_to_name,
        binance_export=binance_export,
        prices=prices[["Date", "Asset", "Price_USD"]].copy(),
        statement_spot=spot,
        statement_margin=mgn,
        statement_um=um,
        flows_normalized=flows_norm,
    )
    print(f"[OUTPUT] Wrote: {out_path}")


if __name__ == "__main__":
    main()

