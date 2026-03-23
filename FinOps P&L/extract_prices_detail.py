import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"

print("=" * 100)
print("PART 1: Prices from your Crypto Notebook (rows 1-6, all columns)")
print("=" * 100)

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"
wb = openpyxl.load_workbook(rec_path, data_only=True)
ws = wb['XBTO Portal']

print("\nRows 1-6 of XBTO Portal tab (all columns A-Q):")
for r in range(1, 7):
    for c in range(1, 18):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            print(f"  Row {r}, Col {c} ({ws.cell(row=1, column=c).value}): {v}")
    print()

print("\nSpecifically looking at the Rate column (C9):")
for r in range(1, 7):
    c8 = ws.cell(row=r, column=8).value
    c9 = ws.cell(row=r, column=9).value
    c10 = ws.cell(row=r, column=10).value
    print(f"  Row {r}: Col8={c8}, Col9={c9}, Col10={c10}")

wb.close()

jan_rec_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\01 Jan"
if os.path.exists(jan_rec_dir):
    jan_files = [f for f in os.listdir(jan_rec_dir) if 'crypto notebook' in f.lower() and f.endswith('.xlsx') and not f.startswith('~')]
    if jan_files:
        jan_path = os.path.join(jan_rec_dir, sorted(jan_files)[-1])
        print(f"\n\n{'='*100}")
        print(f"PART 1b: Jan Crypto Notebook prices")
        print(f"File: {os.path.basename(jan_path)}")
        print("=" * 100)
        wb2 = openpyxl.load_workbook(jan_path, data_only=True)
        for sn in wb2.sheetnames:
            if 'portal' in sn.lower():
                ws2 = wb2[sn]
                print(f"\n  Sheet: {sn}")
                for r in range(1, 7):
                    c8 = ws2.cell(row=r, column=8).value
                    c9 = ws2.cell(row=r, column=9).value
                    c10 = ws2.cell(row=r, column=10).value
                    print(f"    Row {r}: Col8={c8}, Col9={c9}, Col10={c10}")
                break
        wb2.close()


print(f"\n\n{'='*100}")
print("PART 2: Prices from NAV Crypto Notebook - Portfolio Valuation tab")
print("=" * 100)

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
check_pkgs = ["DH BTC", "Trend USD"]

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue
    if not any(pkg in f for pkg in check_pkgs):
        continue

    fund_label = f.replace('.zip', '')
    extract_dir = os.path.join(tempfile.gettempdir(), f"pv_{fund_label.replace(' ', '_')}")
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
    print(f"  Sheets: {wb.sheetnames}")

    for sn in wb.sheetnames:
        sn_lower = sn.lower()
        if 'portfolio valuation' in sn_lower or 'price' in sn_lower or 'fx' in sn_lower or 'rate' in sn_lower:
            ws = wb[sn]
            print(f"\n  --- Sheet: {sn} ---")
            print(f"  Headers and first rows:")
            for r in range(1, min(ws.max_row + 1, 15)):
                vals = []
                for c in range(1, 15):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                if vals:
                    print(f"    Row {r}: {vals}")

        if 'exchange rate' in sn_lower or 'fx' in sn_lower:
            ws = wb[sn]
            print(f"\n  --- Sheet: {sn} ---")
            for r in range(1, min(ws.max_row + 1, 30)):
                vals = []
                for c in range(1, 10):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                if vals:
                    print(f"    Row {r}: {vals}")

    all_sheets = wb.sheetnames
    for sn in all_sheets:
        sn_lower = sn.lower()
        if 'exchange' in sn_lower or 'rate' in sn_lower or 'price' in sn_lower or 'fx' in sn_lower:
            continue
        if 'reconciliation' in sn_lower or 'portfolio valuation' in sn_lower:
            continue
        ws = wb[sn]
        print(f"\n  --- Sheet: {sn} (checking for price data) ---")
        for r in range(1, min(ws.max_row + 1, 10)):
            vals = []
            for c in range(1, 15):
                v = ws.cell(row=r, column=c).value
                if v is not None:
                    vals.append(f"C{c}={v}")
            if vals:
                row_str = str(vals).lower()
                if any(kw in row_str for kw in ['price', 'rate', 'fx', 'exchange rate', 'btc', 'bitcoin']):
                    print(f"    Row {r}: {vals}")

    wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)


print(f"\n\n{'='*100}")
print("PART 3: Check all sheet names in one NAV Crypto Notebook")
print("=" * 100)

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip') or 'DH BTC' not in f:
        continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"sheets_{f.replace(' ', '_').replace('.zip','')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    zip_path = os.path.join(nav_dir, f)
    with zipfile.ZipFile(zip_path, 'r') as z:
        try:
            z.extractall(extract_dir, pwd=pwd.encode())
        except:
            z.extractall(extract_dir)

    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            bn = fn.lower()
            if bn.endswith(('.xlsx', '.xlsm')) and 'crypto' in bn and 'notebook' in bn:
                fp = os.path.join(root, fn)
                wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
                print(f"\n  {fn}")
                print(f"  All sheets: {wb.sheetnames}")
                for idx, sn in enumerate(wb.sheetnames):
                    ws = wb[sn]
                    print(f"\n  Sheet[{idx}]: {sn}")
                    for r in range(1, min(ws.max_row + 1, 8)):
                        vals = []
                        for c in range(1, 15):
                            v = ws.cell(row=r, column=c).value
                            if v is not None:
                                vals.append(f"C{c}={v}")
                        if vals:
                            print(f"    Row {r}: {vals}")
                wb.close()

    shutil.rmtree(extract_dir, ignore_errors=True)
    break

print("\nDone.")
