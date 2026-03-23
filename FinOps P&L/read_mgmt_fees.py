import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202601 XCOF Management Fees.xlsx"

wb = openpyxl.load_workbook(path, data_only=True)
print(f"Sheets: {wb.sheetnames}")

for sn in wb.sheetnames:
    ws = wb[sn]
    print(f"\n{'='*100}")
    print(f"Sheet: {sn}  (rows={ws.max_row}, cols={ws.max_column})")
    print(f"{'='*100}")
    
    for r in range(1, ws.max_row + 1):
        vals = []
        for c in range(1, ws.max_column + 1):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {vals}")

wb.close()

print(f"\n\n{'='*100}")
print("Also reading Dec (quarterly) for comparison")
print(f"{'='*100}")

path2 = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202512 XCOF Management & Performance Fees.xlsx"
wb2 = openpyxl.load_workbook(path2, data_only=True)
print(f"Sheets: {wb2.sheetnames}")

for sn in wb2.sheetnames:
    ws2 = wb2[sn]
    print(f"\n--- Sheet: {sn} (rows={ws2.max_row}, cols={ws2.max_column}) ---")
    for r in range(1, min(ws2.max_row + 1, 50)):
        vals = []
        for c in range(1, ws2.max_column + 1):
            v = ws2.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {vals}")

wb2.close()
print("\nDone.")
