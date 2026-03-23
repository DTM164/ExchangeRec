"""Find 4.304172 for Toshihon in January Trend BTC NAV package."""

import os, tempfile, zipfile, openpyxl

jan_zip = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan\20260131_XCOF Trend BTC.zip"
tmp_dir = os.path.join(tempfile.gettempdir(), 'nav_jan_trend_btc')
os.makedirs(tmp_dir, exist_ok=True)

with zipfile.ZipFile(jan_zip, 'r') as z:
    z.extractall(tmp_dir)
    print("Extracted files:")
    for f in z.namelist():
        print(f"  {f}")

# Find main xlsx
xlsx_files = []
for root, dirs, files in os.walk(tmp_dir):
    for f in files:
        if f.endswith('.XLSX') or f.endswith('.xlsx'):
            full = os.path.join(root, f)
            xlsx_files.append(full)
            print(f"\nXLSX: {f}")

# Check each xlsx for Toshihon and 4.304172
for xlsx_path in xlsx_files:
    fname = os.path.basename(xlsx_path)
    try:
        wb = openpyxl.load_workbook(xlsx_path)
    except Exception as e:
        print(f"  Could not open {fname}: {e}")
        continue
    
    print(f"\n{'='*70}")
    print(f"FILE: {fname}")
    print(f"SHEETS: {wb.sheetnames}")
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for r in range(1, ws.max_row + 1):
            for c in range(1, min(ws.max_column + 1, 45)):
                val = ws.cell(row=r, column=c).value
                if val is None:
                    continue
                s = str(val).lower()
                if 'toshihon' in s or '4.304172' in str(val) or '4.30417' in str(val):
                    print(f"  FOUND in [{sheet_name}] row={r}, col={c}: {val}")
                    # Print full row context
                    row_data = []
                    for cc in range(1, min(ws.max_column + 1, 45)):
                        cv = ws.cell(row=r, column=cc).value
                        if cv is not None:
                            row_data.append(f"col{cc}={cv}")
                    print(f"    Full row: {', '.join(row_data)}")
    wb.close()

# Also check Balance Sheet for Redemption Payable
print("\n" + "="*70)
print("CHECKING BALANCE SHEET FOR REDEMPTION PAYABLE")
for xlsx_path in xlsx_files:
    fname = os.path.basename(xlsx_path)
    if 'Capital' in fname or 'History' in fname:
        continue
    try:
        wb = openpyxl.load_workbook(xlsx_path)
    except:
        continue
    if 'Balance Sheet' in wb.sheetnames:
        bs = wb['Balance Sheet']
        print(f"\n  {fname} - Balance Sheet liabilities:")
        for r in range(1, 30):
            acct = str(bs.cell(row=r, column=3).value or '')
            val = bs.cell(row=r, column=4).value
            if 'Redemption' in acct or 'Subscription' in acct or 'Payable' in acct:
                print(f"    Row {r}: {acct} = {val}")
    if 'Detailed Equity Schedule' in wb.sheetnames:
        des = wb['Detailed Equity Schedule']
        print(f"\n  {fname} - DES (searching Toshihon):")
        for r in range(7, 40):
            name = des.cell(row=r, column=2).value
            if name and 'Toshihon' in str(name):
                row_data = []
                for c in range(1, 45):
                    h = des.cell(row=7, column=c).value
                    v = des.cell(row=r, column=c).value
                    if v is not None and h:
                        row_data.append(f"{h}={v}")
                print(f"    Row {r}: {', '.join(row_data)}")
    wb.close()
