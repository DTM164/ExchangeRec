"""
Bybit Canton (CC) Sales Analytics
Builds an Excel workbook with full traceability:
  1. Raw tabs   - unmodified CSV data per account (source of truth)
  2. Canton tabs - filtered Canton sells with formulas referencing raw tabs
  3. Summary     - consolidated view with formulas referencing Canton tabs
"""

import csv
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

DOWNLOADS = r"C:\Users\DanPeterson\Downloads"

ACCOUNTS = {
    "OTC (456009979)": {
        "files": [
            os.path.join(DOWNLOADS, "Bybit-Spot-OrderHistory-1756699200-1771995599 (1).csv"),
            os.path.join(DOWNLOADS, "Bybit-Spot-OrderHistory-1743480000-1756699199 (1).csv"),
        ],
        "raw_tab": "RAW_OTC_456009979",
        "canton_tab": "OTC_456009979",
    },
    "FIRM (541070648)": {
        "files": [
            os.path.join(DOWNLOADS, "Bybit-Spot-OrderHistory-1756699200-1771995599 (2).csv"),
            os.path.join(DOWNLOADS, "Bybit-Spot-OrderHistory-1743480000-1756699199 (2).csv"),
        ],
        "raw_tab": "RAW_FIRM_541070648",
        "canton_tab": "FIRM_541070648",
    },
}

# CSV columns in the order they appear in the Bybit export
CSV_HEADERS = [
    "Spot Pairs", "feeCoin", "ExecFeeV2", "feeInfo", "Order Type",
    "Direction", "Filled Value", "Avg. Filled Price", "Order Price",
    "Order Quantity", "Order Value", "Order Status", "Order No.",
    "Timestamp (UTC)",
]

# Column indices in the raw tab (1-based, after we write CSV columns)
RAW_COL = {h: i + 1 for i, h in enumerate(CSV_HEADERS)}

HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
RAW_HEADER_FILL = PatternFill(start_color="595959", end_color="595959", fill_type="solid")
SUBHEADER_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
TOTAL_FONT = Font(bold=True, size=11)
TOTAL_FILL = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
USD_FMT = '#,##0.00'
QTY_FMT = '#,##0'
PRICE_FMT = '#,##0.000000'


def parse_csv_files(file_paths):
    rows = []
    for fp in file_paths:
        with open(fp, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["_source_file"] = os.path.basename(fp)
                rows.append(row)
    return rows


def parse_timestamp(ts_str):
    ts_str = ts_str.strip()
    try:
        return datetime.strptime(ts_str, "%H:%M %Y-%m-%d")
    except ValueError:
        return None


def style_header_row(ws, row_num, max_col, fill=None):
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row_num, column=col)
        cell.font = HEADER_FONT
        cell.fill = fill or HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER


def auto_width(ws, min_width=10, max_width=30):
    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        lengths = []
        for cell in col_cells:
            if cell.value:
                lengths.append(len(str(cell.value)))
        if lengths:
            best = min(max(max(lengths) + 2, min_width), max_width)
            ws.column_dimensions[col_letter].width = best


def write_raw_tab(wb, tab_name, rows):
    """
    Write unmodified CSV data into a raw tab.
    Returns (sheet, total_data_rows, list_of_row_numbers sorted by timestamp).
    """
    ws = wb.create_sheet(title=tab_name)

    for c, h in enumerate(CSV_HEADERS, 1):
        ws.cell(row=1, column=c, value=h)
    style_header_row(ws, 1, len(CSV_HEADERS), fill=RAW_HEADER_FILL)

    sorted_rows = sorted(
        rows,
        key=lambda r: parse_timestamp(r.get("Timestamp (UTC)", "")) or datetime.min,
    )

    for i, row in enumerate(sorted_rows, 2):
        for c, h in enumerate(CSV_HEADERS, 1):
            raw_val = row.get(h, "")
            if h in ("Filled Value", "Avg. Filled Price", "Order Price",
                      "Order Quantity", "Order Value"):
                try:
                    raw_val = float(raw_val) if raw_val else 0.0
                except ValueError:
                    pass
            elif h == "ExecFeeV2":
                if raw_val and raw_val != "--":
                    try:
                        raw_val = float(raw_val)
                    except ValueError:
                        pass
                elif raw_val == "--":
                    raw_val = ""
            elif h == "Order No.":
                raw_val = str(raw_val).strip()

            cell = ws.cell(row=i, column=c, value=raw_val)
            cell.border = THIN_BORDER

            if h in ("Filled Value", "Order Value"):
                cell.number_format = USD_FMT
            elif h == "Order Quantity":
                cell.number_format = QTY_FMT
            elif h in ("Avg. Filled Price", "Order Price"):
                cell.number_format = PRICE_FMT
            elif h == "ExecFeeV2" and isinstance(raw_val, float):
                cell.number_format = USD_FMT

    auto_width(ws)
    return ws, len(sorted_rows), sorted_rows


def write_canton_tab(wb, tab_name, raw_tab_name, all_raw_rows):
    """
    Canton (CCUSDT) SELL fills with formulas pointing back to the raw tab.
    Returns (sheet, data_row_count).
    """
    canton_indices = []
    for i, row in enumerate(all_raw_rows):
        if (row.get("Spot Pairs", "").strip() == "CCUSDT"
                and row.get("Direction", "").strip() == "SELL"
                and row.get("Order Status", "").strip() == "FILLED"):
            canton_indices.append(i + 2)  # +2: 1-based, header is row 1

    ws = wb.create_sheet(title=tab_name)
    headers = [
        "Date", "Time", "Qty Sold (CC)", "Avg Fill Price (USDT)",
        "Filled Value (USDT)", "Fee (USDT)", "Net Proceeds (USDT)",
        "Order No.", "Raw Row Ref"
    ]
    for c, h in enumerate(headers, 1):
        ws.cell(row=1, column=c, value=h)
    style_header_row(ws, 1, len(headers))

    safe_raw = f"'{raw_tab_name}'"
    ts_col = get_column_letter(RAW_COL["Timestamp (UTC)"])
    qty_col = get_column_letter(RAW_COL["Order Quantity"])
    avg_col = get_column_letter(RAW_COL["Avg. Filled Price"])
    val_col = get_column_letter(RAW_COL["Filled Value"])
    fee_col = get_column_letter(RAW_COL["ExecFeeV2"])
    ord_col = get_column_letter(RAW_COL["Order No."])

    for out_row, raw_row in enumerate(canton_indices, 2):
        # Date: extract date portion from timestamp via LEFT/FIND
        ws.cell(row=out_row, column=1,
                value=f'=MID({safe_raw}!{ts_col}{raw_row},7,10)')

        # Time: extract time portion
        ws.cell(row=out_row, column=2,
                value=f'=LEFT({safe_raw}!{ts_col}{raw_row},5)')

        # Qty Sold
        ws.cell(row=out_row, column=3,
                value=f"={safe_raw}!{qty_col}{raw_row}")
        ws.cell(row=out_row, column=3).number_format = QTY_FMT

        # Avg Fill Price
        ws.cell(row=out_row, column=4,
                value=f"={safe_raw}!{avg_col}{raw_row}")
        ws.cell(row=out_row, column=4).number_format = PRICE_FMT

        # Filled Value
        ws.cell(row=out_row, column=5,
                value=f"={safe_raw}!{val_col}{raw_row}")
        ws.cell(row=out_row, column=5).number_format = USD_FMT

        # Fee
        ws.cell(row=out_row, column=6,
                value=f"={safe_raw}!{fee_col}{raw_row}")
        ws.cell(row=out_row, column=6).number_format = USD_FMT

        # Net Proceeds = Filled Value - Fee
        ws.cell(row=out_row, column=7,
                value=f"=E{out_row}-F{out_row}")
        ws.cell(row=out_row, column=7).number_format = USD_FMT

        # Order No.
        ws.cell(row=out_row, column=8,
                value=f"={safe_raw}!{ord_col}{raw_row}")

        # Raw Row Ref (for audit trail)
        ws.cell(row=out_row, column=9, value=f"Row {raw_row}")
        ws.cell(row=out_row, column=9).font = Font(color="808080", italic=True)

        for c in range(1, len(headers) + 1):
            ws.cell(row=out_row, column=c).border = THIN_BORDER

    data_rows = len(canton_indices)

    if data_rows > 0:
        total_row = data_rows + 2
        ws.cell(row=total_row, column=1, value="TOTAL")
        ws.cell(row=total_row, column=1).font = TOTAL_FONT
        ws.cell(row=total_row, column=3, value=f"=SUM(C2:C{data_rows+1})")
        ws.cell(row=total_row, column=3).number_format = QTY_FMT
        ws.cell(row=total_row, column=5, value=f"=SUM(E2:E{data_rows+1})")
        ws.cell(row=total_row, column=5).number_format = USD_FMT
        ws.cell(row=total_row, column=6, value=f"=SUM(F2:F{data_rows+1})")
        ws.cell(row=total_row, column=6).number_format = USD_FMT
        ws.cell(row=total_row, column=7, value=f"=SUM(G2:G{data_rows+1})")
        ws.cell(row=total_row, column=7).number_format = USD_FMT

        wavg_row = data_rows + 3
        ws.cell(row=wavg_row, column=1, value="Weighted Avg. Price")
        ws.cell(row=wavg_row, column=1).font = TOTAL_FONT
        ws.cell(row=wavg_row, column=4,
                value=f"=IF(C{total_row}=0,0,E{total_row}/C{total_row})")
        ws.cell(row=wavg_row, column=4).number_format = PRICE_FMT

        for c in range(1, len(headers) + 1):
            ws.cell(row=total_row, column=c).fill = TOTAL_FILL
            ws.cell(row=total_row, column=c).font = TOTAL_FONT
            ws.cell(row=total_row, column=c).border = THIN_BORDER
            ws.cell(row=wavg_row, column=c).fill = TOTAL_FILL
            ws.cell(row=wavg_row, column=c).border = THIN_BORDER

    auto_width(ws)
    return ws, data_rows


def write_summary_tab(wb, account_canton_info):
    """Consolidated summary referencing Canton tabs via Excel formulas."""
    ws = wb.create_sheet(title="Summary")
    wb.move_sheet("Summary", offset=-len(wb.sheetnames) + 1)

    ws.cell(row=1, column=1, value="Bybit Canton (CC) Sales Analytics")
    ws.cell(row=1, column=1).font = Font(bold=True, size=14, color="2F5496")
    ws.merge_cells("A1:G1")

    ws.cell(row=2, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    ws.cell(row=2, column=1).font = Font(italic=True, color="808080")

    row = 4
    headers = [
        "Account", "# Sell Orders", "Total CC Sold",
        "Total Filled Value (USDT)", "Total Fees (USDT)",
        "Net Proceeds (USDT)", "Weighted Avg. Price (USDT)"
    ]
    for c, h in enumerate(headers, 1):
        ws.cell(row=row, column=c, value=h)
    style_header_row(ws, row, len(headers))

    row += 1
    for acct_label, canton_tab, data_count in account_canton_info:
        safe_tab = f"'{canton_tab}'"
        total_r = data_count + 2

        ws.cell(row=row, column=1, value=acct_label)
        ws.cell(row=row, column=1).font = Font(bold=True)

        if data_count > 0:
            ws.cell(row=row, column=2, value=data_count)
            ws.cell(row=row, column=3, value=f"={safe_tab}!C{total_r}")
            ws.cell(row=row, column=3).number_format = QTY_FMT
            ws.cell(row=row, column=4, value=f"={safe_tab}!E{total_r}")
            ws.cell(row=row, column=4).number_format = USD_FMT
            ws.cell(row=row, column=5, value=f"={safe_tab}!F{total_r}")
            ws.cell(row=row, column=5).number_format = USD_FMT
            ws.cell(row=row, column=6, value=f"={safe_tab}!G{total_r}")
            ws.cell(row=row, column=6).number_format = USD_FMT
            wavg_r = data_count + 3
            ws.cell(row=row, column=7, value=f"={safe_tab}!D{wavg_r}")
            ws.cell(row=row, column=7).number_format = PRICE_FMT
        else:
            for c in range(2, 8):
                ws.cell(row=row, column=c, value=0)

        for c in range(1, len(headers) + 1):
            ws.cell(row=row, column=c).border = THIN_BORDER
            ws.cell(row=row, column=c).fill = SUBHEADER_FILL

        row += 1

    first_data = 5
    last_data = row - 1
    ws.cell(row=row, column=1, value="GRAND TOTAL")
    ws.cell(row=row, column=1).font = Font(bold=True, size=12)
    ws.cell(row=row, column=2, value=f"=SUM(B{first_data}:B{last_data})")
    ws.cell(row=row, column=3, value=f"=SUM(C{first_data}:C{last_data})")
    ws.cell(row=row, column=3).number_format = QTY_FMT
    ws.cell(row=row, column=4, value=f"=SUM(D{first_data}:D{last_data})")
    ws.cell(row=row, column=4).number_format = USD_FMT
    ws.cell(row=row, column=5, value=f"=SUM(E{first_data}:E{last_data})")
    ws.cell(row=row, column=5).number_format = USD_FMT
    ws.cell(row=row, column=6, value=f"=SUM(F{first_data}:F{last_data})")
    ws.cell(row=row, column=6).number_format = USD_FMT
    ws.cell(row=row, column=7, value=f"=IF(C{row}=0,0,D{row}/C{row})")
    ws.cell(row=row, column=7).number_format = PRICE_FMT

    for c in range(1, len(headers) + 1):
        ws.cell(row=row, column=c).fill = TOTAL_FILL
        ws.cell(row=row, column=c).font = TOTAL_FONT
        ws.cell(row=row, column=c).border = THIN_BORDER

    # --- Monthly Breakdown ---
    row += 3
    ws.cell(row=row, column=1, value="Monthly Breakdown (All Accounts)")
    ws.cell(row=row, column=1).font = Font(bold=True, size=12, color="2F5496")
    ws.merge_cells(f"A{row}:G{row}")

    row += 1
    month_headers = [
        "Month", "# Orders", "CC Sold", "Filled Value (USDT)",
        "Fees (USDT)", "Net Proceeds (USDT)", "Weighted Avg. Price"
    ]
    for c, h in enumerate(month_headers, 1):
        ws.cell(row=row, column=c, value=h)
    style_header_row(ws, row, len(month_headers))

    all_canton_trades = []
    for acct_label in ACCOUNTS:
        acct_rows = parse_csv_files(ACCOUNTS[acct_label]["files"])
        for r in acct_rows:
            if (r.get("Spot Pairs", "").strip() == "CCUSDT"
                    and r.get("Direction", "").strip() == "SELL"
                    and r.get("Order Status", "").strip() == "FILLED"):
                r["_account"] = acct_label
                all_canton_trades.append(r)

    monthly = {}
    for t in all_canton_trades:
        ts = parse_timestamp(t.get("Timestamp (UTC)", ""))
        if not ts:
            continue
        month_key = ts.strftime("%Y-%m")
        if month_key not in monthly:
            monthly[month_key] = {"orders": 0, "qty": 0.0, "value": 0.0, "fees": 0.0}
        monthly[month_key]["orders"] += 1
        monthly[month_key]["qty"] += float(t.get("Order Quantity", 0) or 0)
        monthly[month_key]["value"] += float(t.get("Filled Value", 0) or 0)
        fee_str = t.get("ExecFeeV2", "0")
        monthly[month_key]["fees"] += float(fee_str) if fee_str and fee_str != "--" else 0.0

    row += 1
    month_start = row
    for month_key in sorted(monthly.keys()):
        m = monthly[month_key]
        net = m["value"] - m["fees"]
        wavg = m["value"] / m["qty"] if m["qty"] > 0 else 0

        ws.cell(row=row, column=1, value=month_key)
        ws.cell(row=row, column=2, value=m["orders"])
        ws.cell(row=row, column=3, value=m["qty"]).number_format = QTY_FMT
        ws.cell(row=row, column=4, value=m["value"]).number_format = USD_FMT
        ws.cell(row=row, column=5, value=m["fees"]).number_format = USD_FMT
        ws.cell(row=row, column=6, value=net).number_format = USD_FMT
        ws.cell(row=row, column=7, value=wavg).number_format = PRICE_FMT

        for c in range(1, len(month_headers) + 1):
            ws.cell(row=row, column=c).border = THIN_BORDER

        row += 1

    month_end = row - 1
    if month_start <= month_end:
        ws.cell(row=row, column=1, value="TOTAL")
        ws.cell(row=row, column=1).font = TOTAL_FONT
        for c in [2, 3, 4, 5, 6]:
            col_l = get_column_letter(c)
            ws.cell(row=row, column=c,
                    value=f"=SUM({col_l}{month_start}:{col_l}{month_end})")
        ws.cell(row=row, column=3).number_format = QTY_FMT
        ws.cell(row=row, column=4).number_format = USD_FMT
        ws.cell(row=row, column=5).number_format = USD_FMT
        ws.cell(row=row, column=6).number_format = USD_FMT
        ws.cell(row=row, column=7, value=f"=IF(C{row}=0,0,D{row}/C{row})")
        ws.cell(row=row, column=7).number_format = PRICE_FMT

        for c in range(1, len(month_headers) + 1):
            ws.cell(row=row, column=c).fill = TOTAL_FILL
            ws.cell(row=row, column=c).font = TOTAL_FONT
            ws.cell(row=row, column=c).border = THIN_BORDER

    auto_width(ws)
    return ws


def main():
    wb = Workbook()
    wb.remove(wb.active)

    account_canton_info = []

    for acct_label, acct_cfg in ACCOUNTS.items():
        rows = parse_csv_files(acct_cfg["files"])

        # Sort once for consistent ordering across raw and canton tabs
        sorted_rows = sorted(
            rows,
            key=lambda r: parse_timestamp(r.get("Timestamp (UTC)", "")) or datetime.min,
        )

        raw_tab_name = acct_cfg["raw_tab"]
        write_raw_tab(wb, raw_tab_name, rows)

        canton_tab_name = acct_cfg["canton_tab"]
        _, data_count = write_canton_tab(wb, canton_tab_name, raw_tab_name, sorted_rows)

        account_canton_info.append((acct_label, canton_tab_name, data_count))
        print(f"{acct_label}: {len(rows)} total trades, {data_count} Canton sells")

    write_summary_tab(wb, account_canton_info)

    output_path = os.path.join(
        r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs",
        f"Bybit_Canton_Sales_Analytics_{datetime.now().strftime('%Y-%m-%d')}.xlsx",
    )
    wb.save(output_path)
    print(f"\nSaved: {output_path}")
    print(f"Tabs: {[ws.title for ws in wb.worksheets]}")


if __name__ == "__main__":
    main()
