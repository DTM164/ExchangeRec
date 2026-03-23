import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"

wb = openpyxl.load_workbook(rec_path, data_only=True)
ws = wb['XBTO Portal']

print("=" * 100)
print("Feb 2026 - Fee Payable rows from XBTO Portal tab")
print("=" * 100)

for r in range(9, ws.max_row + 1):
    c5 = ws.cell(row=r, column=5).value
    if c5 and 'fee' in str(c5).lower():
        c1 = ws.cell(row=r, column=1).value
        c4 = ws.cell(row=r, column=4).value
        c6 = ws.cell(row=r, column=6).value
        c8 = ws.cell(row=r, column=8).value
        c9 = ws.cell(row=r, column=9).value
        c12 = ws.cell(row=r, column=12).value
        c13 = ws.cell(row=r, column=13).value
        print(f"  Row {r}: AcctId={c4} | {c5} | Fund={c6} | Bal={c8} | Ccy={c9} | LCY={c12} | NAV={c13}")

wb.close()

print(f"\n\n{'='*100}")
print("Cross-check: Jan fee amounts from Jan file")
print("=" * 100)

jan_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202601 XCOF Management Fees.xlsx"
wb2 = openpyxl.load_workbook(jan_path, data_only=True)
ws2 = wb2['MIF payable']

print("\nJan Management Fee Payable balances:")
for r in range(2, 8):
    c4 = ws2.cell(row=r, column=4).value
    c5 = ws2.cell(row=r, column=5).value
    c6 = ws2.cell(row=r, column=6).value
    c8 = ws2.cell(row=r, column=8).value
    c9 = ws2.cell(row=r, column=9).value
    print(f"  AcctId={c4} | {c5} | Fund={c6} | Bal={c8} | Ccy={c9}")

print("\nJan Performance Fee Payable balances:")
for r in range(8, 14):
    c4 = ws2.cell(row=r, column=4).value
    c5 = ws2.cell(row=r, column=5).value
    c6 = ws2.cell(row=r, column=6).value
    c8 = ws2.cell(row=r, column=8).value
    c9 = ws2.cell(row=r, column=9).value
    print(f"  AcctId={c4} | {c5} | Fund={c6} | Bal={c8} | Ccy={c9}")

wb2.close()
print("\nDone.")
