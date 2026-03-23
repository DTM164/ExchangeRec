"""Extract NET ROR from ALL six 20260228 NAV packages."""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

FUND_XLSX_PATTERNS = {
    "DH BTC": ["xcof diamond", "202602 xcof diamond"],
    "Trend USD": ["xcof trend.xlsx", "xcoftrend.xlsx", "202602 xcof trend"],
    "Trend BTC": ["xcoftrend-btc", "xcof trend-btc"],
    "Trend ETH": ["xcoftrend-eth", "xcof trend-eth"],
    "Trend SOL": ["xcoftrend-sol", "xcof trend-sol"],
    "Original": ["xcof original", "xbto.xlsx"],
}

print("All zips in Feb 2026 NAV dir:")
for f in sorted(os.listdir(nav_dir)):
    if f.endswith('.zip'):
        print(f"  {f}")

print("\n" + "=" * 100)

for fn in sorted(os.listdir(nav_dir)):
    if not fn.endswith('.zip'):
        continue

    fund_label = None
    fn_lower = fn.lower()
    if 'dh btc' in fn_lower or 'diamond' in fn_lower:
        fund_label = "DH BTC"
    elif 'trend btc' in fn_lower:
        fund_label = "Trend BTC"
    elif 'trend eth' in fn_lower:
        fund_label = "Trend ETH"
    elif 'trend sol' in fn_lower:
        fund_label = "Trend SOL"
    elif 'trend usd' in fn_lower:
        fund_label = "Trend USD"
    elif 'original' in fn_lower:
        fund_label = "Original"
    else:
        fund_label = fn.replace('.zip', '')

    print(f"\n{'='*80}")
    print(f"ZIP: {fn}")
    print(f"FUND: {fund_label}")
    print(f"{'='*80}")

    extract_dir = os.path.join(tempfile.gettempdir(), f"ror_feb_{fn.replace(' ', '_').replace('.zip','')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    zip_path = os.path.join(nav_dir, fn)
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            try:
                z.extractall(extract_dir, pwd=pwd.encode())
            except RuntimeError:
                z.extractall(extract_dir)
    except Exception as e:
        print(f"  ERROR extracting: {e}")
        continue

    xlsx_files = []
    for root, dirs, files in os.walk(extract_dir):
        for f2 in files:
            if f2.lower().endswith(('.xlsx', '.xlsm')) and not f2.startswith('~$'):
                xlsx_files.append(os.path.join(root, f2))
                print(f"  File: {f2}")

    for fp in xlsx_files:
        bn = os.path.basename(fp).lower()
        if 'investor' in bn or 'capital' in bn or 'shareholder' in bn:
            continue
        if 'crypto' in bn and 'notebook' in bn:
            continue

        try:
            wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
            for sn in wb.sheetnames:
                if 'account statement' in sn.lower():
                    ws = wb[sn]
                    print(f"\n  --- Account Statement in {os.path.basename(fp)} ---")
                    for r in range(1, 50):
                        c1 = ws.cell(row=r, column=1).value
                        if c1 is None:
                            continue
                        c1s = str(c1).strip()
                        if 'ROR' in c1s or 'ror' in c1s or 'Return' in c1s or 'return' in c1s or 'Reporting' in c1s.lower():
                            vals = []
                            for c in range(1, 8):
                                v = ws.cell(row=r, column=c).value
                                if v is not None:
                                    vals.append(f"C{c}={v}")
                            print(f"    Row {r}: {vals}")
                    break
            wb.close()
        except Exception as e:
            print(f"  ERROR reading {os.path.basename(fp)}: {e}")

    shutil.rmtree(extract_dir, ignore_errors=True)

print("\n\nDone.")
