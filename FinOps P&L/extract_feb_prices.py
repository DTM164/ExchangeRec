import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

print("=" * 100)
print("PART 1: Settlement Prices from NAV Crypto Notebooks (PV By Exchange tab)")
print("=" * 100)

price_sources = {
    "BTC": {"pkg": "DH BTC", "lookup": "US Dollar", "base": "BTC", "invert": True},
    "ETH": {"pkg": "Trend USD", "lookup": "Ethereum", "base": "USD", "invert": False},
    "SOL": {"pkg": "Trend SOL", "lookup": None, "base": "SOL", "invert": True},
}

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue

    fund_label = f.replace('.zip', '')
    extract_dir = os.path.join(tempfile.gettempdir(), f"px_{fund_label.replace(' ', '_')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    zip_path = os.path.join(nav_dir, f)
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            try:
                z.extractall(extract_dir, pwd=pwd.encode())
            except RuntimeError:
                z.extractall(extract_dir)
    except:
        continue

    crypto_nb = None
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            bn = fn.lower()
            if bn.endswith(('.xlsx', '.xlsm')) and 'crypto' in bn and 'notebook' in bn:
                crypto_nb = os.path.join(root, fn)
                break

    if not crypto_nb:
        shutil.rmtree(extract_dir, ignore_errors=True)
        continue

    print(f"\n  Package: {f}")
    wb = openpyxl.load_workbook(crypto_nb, data_only=True, read_only=True)

    pve_sheet = None
    for sn in wb.sheetnames:
        if 'portfolio valuation by exchange' in sn.lower():
            pve_sheet = sn
            break

    if pve_sheet:
        ws = wb[pve_sheet]
        print(f"  Sheet: {pve_sheet}")
        print(f"  All rows with settlement prices:")
        for r in range(6, min(ws.max_row + 1, 40)):
            c1 = ws.cell(row=r, column=1).value
            c2 = ws.cell(row=r, column=2).value
            c3 = ws.cell(row=r, column=3).value
            c6 = ws.cell(row=r, column=6).value
            c7 = ws.cell(row=r, column=7).value
            c8 = ws.cell(row=r, column=8).value
            if c2 and c7:
                print(f"    Row {r}: {c1} | {c2} | {c3} | Pos={c6} | Price={c7} | MktVal={c8}")

    wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)


print(f"\n\n{'='*100}")
print("PART 2: Check Conversion Rates in your Feb rec file")
print("=" * 100)

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"
wb = openpyxl.load_workbook(rec_path, data_only=True)
ws = wb['XBTO Portal']

print("\nConversion Rate column (C10) for rows with BTC/ETH/SOL currency:")
for r in range(8, min(ws.max_row + 1, 200)):
    c9 = ws.cell(row=r, column=9).value
    c10 = ws.cell(row=r, column=10).value
    if c9 and str(c9).strip() in ('BTC', 'ETH', 'SOL'):
        c5 = ws.cell(row=r, column=5).value
        c8 = ws.cell(row=r, column=8).value
        c11 = ws.cell(row=r, column=11).value
        print(f"  Row {r}: {c5} | Bal={c8} | Ccy={c9} | ConvRate={c10} | BalUSD={c11}")

wb.close()


print(f"\n\n{'='*100}")
print("PART 3: Compare with Jan prices from track record")
print("=" * 100)

tr_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\03 Income Statement\XCOF Track Record 202512.xlsx"
wb3 = openpyxl.load_workbook(tr_path, data_only=True, read_only=True)
ws3 = wb3['Price']
print("\nAll prices in track record:")
for r in range(1, ws3.max_row + 1):
    c1 = ws3.cell(row=r, column=1).value
    c2 = ws3.cell(row=r, column=2).value
    c3 = ws3.cell(row=r, column=3).value
    c4 = ws3.cell(row=r, column=4).value
    if c1 is not None:
        print(f"  Row {r}: Date={c1} | {c2} | {c3} | Rate={c4}")
wb3.close()

print("\nDone.")
