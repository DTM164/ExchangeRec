"""
Create an analysis copy of the Quantity Walk workbook with a Spot FIFO PnL tab.

This does NOT modify the original month workbook.
It embeds Spot FIFO realized PnL outputs produced by run_spot_fifo_pnl.py.

Usage:
  python make_spot_fifo_analysis_copy.py --month 2025-04
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font, PatternFill, Border, Side

from build_quantity_walk_v8 import get_month_path


def _style_header(cell):
    cell.fill = PatternFill(start_color="6A1B9A", end_color="6A1B9A", fill_type="solid")
    cell.font = Font(bold=True, color="FFFFFF")


def _border() -> Border:
    side = Side(style="thin")
    return Border(left=side, right=side, top=side, bottom=side)


def _write_df(ws, df: pd.DataFrame, start_row: int, title: str) -> int:
    b = _border()
    ws.cell(row=start_row - 1, column=1, value=title).font = Font(bold=True)
    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), start_row):
        for c_idx, val in enumerate(row, 1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.border = b
            if r_idx == start_row:
                _style_header(cell)
    return start_row + len(df) + 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Create Quantity Walk analysis copy with Spot FIFO PnL tab")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-04)")
    args = parser.parse_args()

    month = args.month
    month_folder = get_month_path(month)
    yyyymm = month.replace("-", "")

    src = month_folder / f"Binance_Quantity_Walk_{yyyymm}_v8.xlsx"
    if not src.exists():
        raise SystemExit(f"Source workbook not found: {src}")

    out = month_folder / f"Binance_Quantity_Walk_{yyyymm}_v8_WITH-Spot-FIFO-PnL.xlsx"

    spot_root = month_folder.parent / "SPOT PNL"
    summary_path = spot_root / f"spot_fifo_summary_{month}.csv"
    daily_path = spot_root / f"spot_fifo_daily_symbol_{month}.csv"
    if not summary_path.exists():
        raise SystemExit(f"Missing Spot FIFO summary: {summary_path}")

    summary = pd.read_csv(summary_path).sort_values("Realized_PnL_USD")
    daily = pd.read_csv(daily_path) if daily_path.exists() else pd.DataFrame()
    if len(daily) > 0:
        daily["Abs"] = daily["Realized_PnL_USD"].abs()
        daily = daily.sort_values("Abs", ascending=False).drop(columns=["Abs"]).head(50)

    wb = load_workbook(src, data_only=False)

    if "Spot_FIFO_PnL" in wb.sheetnames:
        del wb["Spot_FIFO_PnL"]
    ws = wb.create_sheet("Spot_FIFO_PnL")

    ws.cell(row=1, column=1, value="Spot FIFO Realized Profit and Loss (PnL)").font = Font(bold=True, size=14)
    ws.cell(row=3, column=1, value="Scope: Spot-only realized trading PnL computed with FIFO lots.")
    ws.cell(row=4, column=1, value="Pricing: daily close from prices.csv. External deposits: FMV basis on deposit day. Internal transfers: basis carries.")
    ws.cell(row=5, column=1, value=f"Audit artifacts folder: {spot_root}")
    ws.cell(row=6, column=1, value="This tab is embedded for review. The main Quantity Walk tabs remain unchanged.")

    r = 10
    r = _write_df(ws, summary, r, f"{month} account summary (Spot FIFO realized PnL)")

    # Formats for summary: Month, Account_Name, then USD metrics, then count
    for row in range(11, 11 + len(summary)):
        for col in (3, 4, 5, 6):
            ws.cell(row=row, column=col).number_format = '"$"#,##0.00'
        ws.cell(row=row, column=7).number_format = "#,##0"

    if len(daily) > 0:
        r += 2
        r = _write_df(ws, daily, r, "Top 50 day+symbol rows by absolute realized PnL (audit sample)")
        # Formats for daily: Month, Date, Account_Name, Symbol, then USD metrics, then count
        # Columns: Realized_PnL_USD, Proceeds_USD, Cost_Basis_USD, Fees_USD, Trade_Count
        # are typically cols 5-9 here.
        daily_start = r - (len(daily) + 1)
        for row in range(daily_start + 1, daily_start + 1 + len(daily)):
            for col in (5, 6, 7, 8):
                ws.cell(row=row, column=col).number_format = '"$"#,##0.00'
            ws.cell(row=row, column=9).number_format = "#,##0"

    # Basic widths
    ws.column_dimensions["A"].width = 30
    for col in "BCDEFGHIJK":
        ws.column_dimensions[col].width = 18

    # Keep Raw_Adjustments last (audit preference)
    if "Raw_Adjustments" in wb.sheetnames:
        raw_adj = wb["Raw_Adjustments"]
        wb._sheets = [s for s in wb._sheets if s.title != "Raw_Adjustments"] + [raw_adj]

    wb.save(out)
    print(f"[OUTPUT] Wrote analysis copy: {out}")


if __name__ == "__main__":
    main()

