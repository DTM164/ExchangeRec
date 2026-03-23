import openpyxl

wb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v7_20260303_1229.xlsx"
wb = openpyxl.load_workbook(wb_path, data_only=True)

print("All sheets:", wb.sheetnames)

# Find the XBTO Portal tab
portal_tab = None
for sn in wb.sheetnames:
    if 'portal' in sn.lower():
        portal_tab = sn
        break

if not portal_tab:
    for sn in wb.sheetnames:
        if 'xbto' in sn.lower():
            portal_tab = sn
            break

print(f"\nTarget sheet: {portal_tab}")
ws = wb[portal_tab]
print(f"Max row: {ws.max_row}, Max col: {ws.max_column}")

# Print headers (first 3 rows to catch merged headers)
print("\n--- HEADERS (rows 1-5) ---")
for r in range(1, 6):
    vals = []
    for c in range(1, min(ws.max_column + 1, 20)):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {' | '.join(vals)}")

# Print all data rows to find the red-highlighted ones
print("\n--- ALL DATA ROWS ---")
for r in range(6, ws.max_row + 1):
    acct = ws.cell(row=r, column=1).value
    if acct and str(acct).strip():
        vals = []
        for c in range(1, min(ws.max_column + 1, 20)):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {' | '.join(vals)}")
