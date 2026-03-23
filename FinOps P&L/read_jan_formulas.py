import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202601 XCOF Management Fees.xlsx"

wb = openpyxl.load_workbook(path, data_only=False)
ws = wb['MIF payable']

print("Jan file - formulas (not data_only)")
print("=" * 100)

for r in range(1, ws.max_row + 1):
    vals = []
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {vals}")

print(f"\n\nColumn widths:")
for col_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V']:
    w = ws.column_dimensions[col_letter].width
    if w:
        print(f"  {col_letter}: {w}")

print(f"\nMerged cells: {ws.merged_cells.ranges}")

wb.close()
print("\nDone.")
