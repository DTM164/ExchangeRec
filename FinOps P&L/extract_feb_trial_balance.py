import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

FUND_XLSX_PATTERNS = {
    "XCOF Original": ["xbto.xlsx", "xcof original"],
    "XCOF DH BTC": ["xcof diamond"],
    "XCOF Trend USD": ["xcof trend.xlsx", "xcoftrend.xlsx"],
    "XCOF Trend BTC": ["xcoftrend-btc", "xcof trend-btc"],
    "XCOF Trend ETH": ["xcoftrend-eth", "xcof trend-eth"],
    "XCOF Trend SOL": ["xcoftrend-sol", "xcof trend-sol"],
}

print("=" * 120)
print("Feb 2026 Trial Balance - Management & Performance Fee Payable (full detail)")
print("=" * 120)

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue

    fund_label = f.replace('.zip', '')
    extract_dir = os.path.join(tempfile.gettempdir(), f"tb_{fund_label.replace(' ', '_')}")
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

    fund_xlsx = None
    fund_type = None
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if not fn.lower().endswith(('.xlsx', '.xlsm')):
                continue
            bn = fn.lower()
            if 'crypto' in bn and 'notebook' in bn:
                continue
            if 'investor' in bn or 'capital' in bn or 'shareholder' in bn:
                continue
            for ftype, patterns in FUND_XLSX_PATTERNS.items():
                for pat in patterns:
                    if pat in bn:
                        fund_xlsx = os.path.join(root, fn)
                        fund_type = ftype
                        break
                if fund_xlsx:
                    break
            if fund_xlsx:
                break

    if not fund_xlsx:
        shutil.rmtree(extract_dir, ignore_errors=True)
        continue

    print(f"\n{'='*80}")
    print(f"  {fund_type}")
    print(f"{'='*80}")

    wb = openpyxl.load_workbook(fund_xlsx, data_only=True, read_only=True)

    for sn in wb.sheetnames:
        if 'trial balance' not in sn.lower():
            continue
        ws = wb[sn]
        print(f"\n  Trial Balance - ALL fee payable rows:")
        headers_row = None
        for r in range(1, min(ws.max_row + 1, 60)):
            c1 = ws.cell(row=r, column=1).value
            if c1 is None:
                continue
            c1s = str(c1).strip()
            if 'account description' in c1s.lower() or c1s == 'Type':
                headers = []
                for c in range(1, 10):
                    v = ws.cell(row=r, column=c).value
                    if v:
                        headers.append(f"C{c}={v}")
                print(f"    Headers Row {r}: {headers}")
                headers_row = r
            if 'fee' in c1s.lower() and 'payable' in c1s.lower():
                continue
            if 'fee payable' in c1s.lower() or ('fee' in c1s.lower() and r > (headers_row or 0)):
                vals = []
                for c in range(1, 10):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"    Row {r}: {vals}")

        for r in range(1, min(ws.max_row + 1, 60)):
            c4 = ws.cell(row=r, column=4).value
            if c4 and 'fee' in str(c4).lower():
                vals = []
                for c in range(1, 10):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"    Row {r} (by C4): {vals}")

    for sn in wb.sheetnames:
        if 'balance sheet' not in sn.lower():
            continue
        ws = wb[sn]
        print(f"\n  Balance Sheet - ALL fee rows:")
        for r in range(1, min(ws.max_row + 1, 40)):
            c1 = ws.cell(row=r, column=1).value
            c3 = ws.cell(row=r, column=3).value
            if (c1 and 'fee' in str(c1).lower()) or (c3 and 'fee' in str(c3).lower()):
                vals = []
                for c in range(1, 8):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"    Row {r}: {vals}")

    wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)

print("\nDone.")
