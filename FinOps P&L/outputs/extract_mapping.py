"""Extract mapping from current v2: for each FPF row, find the left-side allocation row."""
import re
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter, column_index_from_string

NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'
BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'

wb = load_workbook(NEW, data_only=False)
ws_fpf = wb['Fees_Per_Fund']
ws_sup = wb['All Support']

wb_v = load_workbook(NEW, data_only=True)
ws_fpf_v = wb_v['Fees_Per_Fund']

CROSS = re.compile(r"='All Support'!([A-Z]+)(\d+)")
SIMPLE_REF = re.compile(r"^=([A-Z]+)(\d+)$")

print("# FPF row mapping: fpf_row -> left-side allocation details")
print("# Format: fpf_row, month, fund, currency, alloc_type, alloc_row, left_cols, price_info")
print()

for fpf_r in range(2, ws_fpf.max_row + 1):
    month = ws_fpf.cell(row=fpf_r, column=1).value
    if month is None:
        continue
    fee_type = ws_fpf.cell(row=fpf_r, column=2).value
    fund = ws_fpf.cell(row=fpf_r, column=3).value
    currency = ws_fpf.cell(row=fpf_r, column=4).value

    amt_raw = ws_fpf.cell(row=fpf_r, column=5).value
    usd_raw = ws_fpf.cell(row=fpf_r, column=6).value
    amt_val = ws_fpf_v.cell(row=fpf_r, column=5).value
    usd_val = ws_fpf_v.cell(row=fpf_r, column=6).value

    # Follow the Amount formula to find the right-side allocation row
    alloc_row = None
    right_amt_col = None
    right_usd_col = None

    if isinstance(amt_raw, str) and amt_raw.startswith('='):
        m = CROSS.match(amt_raw)
        if m:
            right_amt_col = m.group(1)
            right_row = int(m.group(2))

            # Now check what's at that right-side cell - does it reference left side?
            right_val = ws_sup.cell(row=right_row, column=column_index_from_string(right_amt_col)).value

            # The USD formula
            if isinstance(usd_raw, str) and usd_raw.startswith('='):
                m2 = CROSS.match(usd_raw)
                if m2:
                    right_usd_col = m2.group(1)
                    usd_cell_val = ws_sup.cell(row=right_row, column=column_index_from_string(right_usd_col)).value

                    # Follow the right-side USD formula to find left-side row
                    left_row = None
                    left_col = None
                    if isinstance(usd_cell_val, str) and usd_cell_val.startswith('='):
                        m3 = SIMPLE_REF.match(usd_cell_val)
                        if m3:
                            left_col = m3.group(1)
                            left_row = int(m3.group(2))

                    # Determine allocation type
                    if usd_cell_val == "NOT SENT" or usd_val == "NOT SENT":
                        alloc_type = "not_sent"
                    elif left_row and left_col:
                        # Check what the left-side cell contains
                        left_cell_val = ws_sup.cell(row=left_row, column=column_index_from_string(left_col)).value
                        if left_col == 'G':
                            alloc_type = "crypto_net"  # references Allocated Net
                        elif left_col == 'P' or left_col == 'N':
                            alloc_type = "usd_self"  # USD self-reference
                        else:
                            alloc_type = f"crypto_{left_col}"
                    elif isinstance(usd_cell_val, (int, float)):
                        alloc_type = "usd_hardcoded"
                    elif isinstance(usd_cell_val, str) and not usd_cell_val.startswith('='):
                        alloc_type = "not_sent" if "NOT" in str(usd_cell_val) else "text"
                    else:
                        alloc_type = f"formula:{usd_cell_val}"

                    # Find the actual left-side allocation row
                    # For crypto: left_row IS the allocation row (G column = Allocated Net)
                    # For USD: the right-side Amount cell might have the qty
                    alloc_row_display = left_row if left_row else right_row

                    # Look for price: scan upward from allocation row for BTC/ETH/SOL summary
                    # The summary row has "Avg Price" in column C
                    price_row = None
                    if currency in ('BTC', 'ETH', 'SOL') and alloc_type.startswith('crypto'):
                        # Look at the allocation formula to find the summary row
                        # E.g., E column formula: =D80*D69 → D69 is the summary gross
                        e_val = ws_sup.cell(row=left_row, column=5).value if left_row else None
                        if isinstance(e_val, str) and e_val.startswith('='):
                            # Parse: =D80*D69 → extract the second reference (summary)
                            refs = re.findall(r'([A-Z]+)(\d+)', e_val)
                            if len(refs) >= 2:
                                price_row = int(refs[1][1])  # second ref is usually summary row

                    print(f"FPF R{fpf_r}: {month} | {fund} | {currency} | type={alloc_type} | "
                          f"right_row={right_row} | left_row={left_row} | left_col={left_col} | "
                          f"price_row={price_row} | "
                          f"amt_val={amt_val} | usd_val={usd_val}")
    elif usd_raw == "NOT SENT":
        print(f"FPF R{fpf_r}: {month} | {fund} | {currency} | type=not_sent | amt_val={amt_val}")
    else:
        print(f"FPF R{fpf_r}: {month} | {fund} | {currency} | type=hardcoded | "
              f"amt_raw={amt_raw} | usd_raw={usd_raw}")
