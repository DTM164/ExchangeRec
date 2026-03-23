import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
base = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages"

FUND_XLSX_PATTERNS = {
    "DH BTC": ["xcof diamond"],
    "DH ETH": ["xcof dh eth", "diamond hands eth"],
    "Original": ["xbto.xlsx", "xcof original"],
    "Trend USD": ["xcof trend.xlsx", "xcoftrend.xlsx"],
    "Trend BTC": ["xcoftrend-btc", "xcof trend-btc"],
    "Trend ETH": ["xcoftrend-eth", "xcof trend-eth"],
    "Trend SOL": ["xcoftrend-sol", "xcof trend-sol"],
}

months_to_check = [
    ("2025", "Dec"),
    ("2026", "Jan"),
    ("2026", "Feb"),
]

print("=" * 120)
print("PART 1: AUM (Ending Balance from Account Statement)")
print("=" * 120)

for year, month in months_to_check:
    nav_dir = os.path.join(base, year, month)
    if not os.path.exists(nav_dir):
        print(f"\n  {year}/{month} - not found")
        continue

    print(f"\n{'#'*100}")
    print(f"  {year} {month}")
    print(f"{'#'*100}")

    for f in sorted(os.listdir(nav_dir)):
        if not f.endswith('.zip'):
            continue

        fund_label = f.replace('.zip', '')
        extract_dir = os.path.join(tempfile.gettempdir(), f"aum_{fund_label.replace(' ', '_')}")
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
        except Exception as e:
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

        try:
            wb = openpyxl.load_workbook(fund_xlsx, data_only=True, read_only=True)
            acct_ws = None
            for sn in wb.sheetnames:
                if 'account statement' in sn.lower():
                    acct_ws = wb[sn]
                    break

            if acct_ws is None:
                wb.close()
                shutil.rmtree(extract_dir, ignore_errors=True)
                continue

            currency = ""
            ending_bal = None
            for r in range(1, min(acct_ws.max_row + 1, 50)):
                c1 = acct_ws.cell(row=r, column=1).value
                if c1 is None:
                    continue
                c1s = str(c1).strip()
                if 'reporting currency' in c1s.lower():
                    currency = c1s.split(':')[-1].strip()
                if 'ending balance' in c1s.lower():
                    ending_bal = acct_ws.cell(row=r, column=3).value

            print(f"  {fund_type:12s}  Ending Balance = {ending_bal}  {currency}")
            wb.close()
        except Exception as e:
            print(f"  {fund_type}: ERROR: {e}")

        shutil.rmtree(extract_dir, ignore_errors=True)


print(f"\n\n{'='*120}")
print("PART 2: PRICES from Crypto Notebook first tab (Reconciliation Summary)")
print("=" * 120)

for year, month in months_to_check:
    nav_dir = os.path.join(base, year, month)
    if not os.path.exists(nav_dir):
        continue

    print(f"\n{'#'*100}")
    print(f"  {year} {month}")
    print(f"{'#'*100}")

    prices_found = {}
    for f in sorted(os.listdir(nav_dir)):
        if not f.endswith('.zip'):
            continue

        fund_label = f.replace('.zip', '')
        if 'DH BTC' not in fund_label and 'Trend USD' not in fund_label and 'Original' not in fund_label:
            continue

        extract_dir = os.path.join(tempfile.gettempdir(), f"price_{fund_label.replace(' ', '_')}")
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
        except Exception as e:
            continue

        crypto_nb = None
        for root, dirs, files in os.walk(extract_dir):
            for fn in files:
                bn = fn.lower()
                if bn.endswith(('.xlsx', '.xlsm')) and 'crypto' in bn and 'notebook' in bn:
                    crypto_nb = os.path.join(root, fn)
                    break

        if crypto_nb:
            try:
                wb = openpyxl.load_workbook(crypto_nb, data_only=True, read_only=True)
                ws = wb[wb.sheetnames[0]]
                print(f"\n  Package: {f}")
                print(f"  Crypto Notebook Tab 1: {wb.sheetnames[0]}")

                for r in range(1, min(ws.max_row + 1, 30)):
                    vals = []
                    for c in range(1, 12):
                        v = ws.cell(row=r, column=c).value
                        if v is not None:
                            vals.append(f"C{c}={v}")
                    if vals:
                        row_str = str(vals)
                        if any(kw in row_str.lower() for kw in ['price', 'btc', 'eth', 'sol', 'bitcoin', 'ethereum', 'solana', 'rate', 'fx']):
                            print(f"    Row {r}: {vals}")

                for r in range(1, min(ws.max_row + 1, 15)):
                    vals = []
                    for c in range(1, 12):
                        v = ws.cell(row=r, column=c).value
                        if v is not None:
                            vals.append(f"C{c}={v}")
                    if vals:
                        print(f"    Row {r}: {vals}")

                wb.close()
            except Exception as e:
                print(f"  ERROR: {e}")

        shutil.rmtree(extract_dir, ignore_errors=True)


print(f"\n\n{'='*120}")
print("PART 3: PRICES from the big reconciliation Crypto Notebook (your file)")
print("=" * 120)

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"
if not os.path.exists(rec_path):
    rec_files = [f for f in os.listdir(os.path.dirname(rec_path)) if 'crypto notebook' in f.lower() and f.endswith('.xlsx')]
    if rec_files:
        rec_path = os.path.join(os.path.dirname(rec_path), sorted(rec_files)[-1])

print(f"  File: {os.path.basename(rec_path)}")
try:
    wb = openpyxl.load_workbook(rec_path, data_only=True, read_only=True)
    print(f"  Sheets: {wb.sheetnames}")
    ws = wb[wb.sheetnames[0]]
    print(f"\n  First tab: {wb.sheetnames[0]}")
    print(f"  Scanning for price rows...")
    for r in range(1, min(ws.max_row + 1, 30)):
        vals = []
        for c in range(1, 15):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"    Row {r}: {vals}")
    wb.close()
except Exception as e:
    print(f"  ERROR: {e}")

print("\nDone.")
