import openpyxl

nb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v6_Dan Edits.xlsx"
wb = openpyxl.load_workbook(nb_path)

print("=== AUM SOURCES - FORMULAS for Row 4 (DH BTC - known good) ===")
aum = wb['AUM Sources']
for c in range(1, 22):
    v = aum.cell(row=4, column=c).value
    hdr = aum.cell(row=2, column=c).value
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    print(f"  {col_letter} [{hdr}]: {v}")

print("\n=== AUM SOURCES - FORMULAS for Row 6 (Trend BTC - to populate) ===")
for c in range(1, 22):
    v = aum.cell(row=6, column=c).value
    hdr = aum.cell(row=2, column=c).value
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    print(f"  {col_letter} [{hdr}]: {v}")

print("\n=== AUM SOURCES - FORMULAS for Row 5 (Trend USD - for reference) ===")
for c in range(1, 22):
    v = aum.cell(row=5, column=c).value
    hdr = aum.cell(row=2, column=c).value
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    print(f"  {col_letter} [{hdr}]: {v}")

print("\n=== FEES SUMMARY - FORMULAS for all rows ===")
fs = wb['Fees Summary']
for r in range(1, 10):
    vals = []
    for c in range(1, 7):
        v = fs.cell(row=r, column=c).value
        col_letter = chr(64+c)
        vals.append(f"{col_letter}={v}")
    print(f"  Row {r}: {' | '.join(vals)}")

print("\nDone.")
