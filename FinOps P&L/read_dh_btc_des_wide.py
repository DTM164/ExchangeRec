import os, tempfile, openpyxl

fpath = os.path.join(tempfile.gettempdir(), 'nav_package_dh_btc', '202602 XCOF Diamond.XLSX')
wb = openpyxl.load_workbook(fpath)
des = wb['Detailed Equity Schedule']

# Read header row to find all columns
print("=== DES Headers (row 7) ===")
for c in range(1, 25):
    v = des.cell(row=7, column=c).value
    if v:
        print(f"  C{c}: {v}")

# Read all data for rows with redemptions/additions
print("\n=== DES Full Data ===")
for r in range(8, 28):
    name = des.cell(row=r, column=2).value
    if not name:
        continue
    print(f"\nRow {r}: {name}")
    for c in range(1, 25):
        v = des.cell(row=r, column=c).value
        hdr = des.cell(row=7, column=c).value
        if v is not None and v != 0:
            print(f"  C{c} ({hdr}): {v}")

wb.close()
