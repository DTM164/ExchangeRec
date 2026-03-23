import openpyxl

paths = [
    r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\02 Balance Sheet\Asset\Fund\XCOF Track Record.xlsx",
    r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\03 Income Statement\XCOF Track Record 202512.xlsx",
]

for p in paths:
    print(f"\n{'='*80}")
    print(f"FILE: {p.split(chr(92))[-1]}")
    print(f"{'='*80}")
    try:
        wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
        print(f"Sheets: {wb.sheetnames}")
        
        for sn in wb.sheetnames:
            ws = wb[sn]
            print(f"\n--- Sheet: {sn} ---")
            print("Headers (rows 1-2):")
            for r in range(1, 3):
                vals = []
                for c in range(1, 25):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"  Row {r}: {vals}")
            
            print("Last populated rows:")
            max_r = min(ws.max_row, 60)
            for r in range(40, max_r + 1):
                a_val = ws.cell(row=r, column=1).value
                if a_val is not None:
                    vals = []
                    for c in range(1, 25):
                        v = ws.cell(row=r, column=c).value
                        if v is not None:
                            vals.append(f"C{c}={v}")
                    print(f"  Row {r}: {vals}")
        wb.close()
    except Exception as e:
        print(f"  ERROR: {e}")
