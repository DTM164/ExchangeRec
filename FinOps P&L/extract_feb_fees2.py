import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

print("=" * 100)
print("Extract Management Fee Payable from each fund XLSX Account Statement")
print("=" * 100)

FUND_XLSX_PATTERNS = {
    "XCOF Original": ["xbto.xlsx", "xcof original"],
    "XCOF DH BTC": ["xcof diamond"],
    "XCOF Trend USD": ["xcof trend.xlsx", "xcoftrend.xlsx"],
    "XCOF Trend BTC": ["xcoftrend-btc", "xcof trend-btc"],
    "XCOF Trend ETH": ["xcoftrend-eth", "xcof trend-eth"],
    "XCOF Trend SOL": ["xcoftrend-sol", "xcof trend-sol"],
}

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue

    fund_label = f.replace('.zip', '')
    extract_dir = os.path.join(tempfile.gettempdir(), f"fee_{fund_label.replace(' ', '_')}")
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

    print(f"\n  {fund_type} ({os.path.basename(fund_xlsx)})")
    wb = openpyxl.load_workbook(fund_xlsx, data_only=True, read_only=True)
    print(f"  Sheets: {wb.sheetnames}")

    acct_ws = None
    for sn in wb.sheetnames:
        if 'account statement' in sn.lower():
            acct_ws = wb[sn]
            break

    if acct_ws:
        print(f"  Account Statement - scanning for fees:")
        for r in range(1, min(acct_ws.max_row + 1, 50)):
            c1 = acct_ws.cell(row=r, column=1).value
            if c1 is None:
                continue
            c1s = str(c1).strip().lower()
            if 'fee' in c1s or 'management' in c1s or 'performance' in c1s or 'incentive' in c1s:
                vals = []
                for c in range(1, 8):
                    v = acct_ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"    Row {r}: {vals}")

    for sn in wb.sheetnames:
        if 'account statement' in sn.lower():
            continue
        ws = wb[sn]
        for r in range(1, min(ws.max_row + 1, 50)):
            c1 = ws.cell(row=r, column=1).value
            if c1 and 'fee' in str(c1).lower():
                vals = []
                for c in range(1, 8):
                    v = ws.cell(row=r, column=c).value
                    if v is not None:
                        vals.append(f"C{c}={v}")
                print(f"    Sheet [{sn}] Row {r}: {vals}")
                break

    wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)


print(f"\n\n{'='*100}")
print("Also check rec file AUM Sources tab for fee data")
print("=" * 100)

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"
wb = openpyxl.load_workbook(rec_path, data_only=True)

ws = wb['AUM Sources']
print("\nAUM Sources tab - all rows with data:")
for r in range(1, min(ws.max_row + 1, 20)):
    vals = []
    for c in range(1, 20):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {vals}")

ws2 = wb['Fees Summary']
print(f"\nFees Summary tab - all rows:")
for r in range(1, min(ws2.max_row + 1, 40)):
    vals = []
    for c in range(1, 20):
        v = ws2.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {vals}")

wb.close()
print("\nDone.")
