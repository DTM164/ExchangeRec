import openpyxl

dst = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v7_20260303_1229.xlsx"
wb = openpyxl.load_workbook(dst)

print("=== AUM Sources Row 6 - FORMULAS ===")
aum = wb['AUM Sources']
for c in range(1, 22):
    v = aum.cell(row=6, column=c).value
    hdr = aum.cell(row=2, column=c).value
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    print(f"  {col_letter}6 [{hdr}]: {v}")

print("\n=== AUM Sources Row 4 (DH BTC) - FORMULAS for comparison ===")
for c in [5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21]:
    v = aum.cell(row=4, column=c).value
    hdr = aum.cell(row=2, column=c).value
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    print(f"  {col_letter}4 [{hdr}]: {v}")

print("\n=== Fees Summary Row 5 - VALUES ===")
fs = wb['Fees Summary']
for c in range(1, 7):
    v = fs.cell(row=5, column=c).value
    col_letter = chr(64+c)
    print(f"  {col_letter}5: {v}")

print("\n=== Check all sheet names ===")
print(wb.sheetnames)
