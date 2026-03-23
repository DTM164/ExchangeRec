import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
base = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages"

months_to_check = [
    ("2025", "Oct"),
    ("2025", "Nov"),
    ("2025", "Dec"),
    ("2026", "Jan"),
    ("2026", "Feb"),
]

FUND_XLSX_PATTERNS = {
    "DH BTC": ["xcof diamond"],
    "Original": ["xbto.xlsx", "xcof original"],
    "Trend USD": ["xcof trend.xlsx", "xcoftrend.xlsx"],
    "Trend BTC": ["xcoftrend-btc", "xcof trend-btc"],
    "Trend ETH": ["xcoftrend-eth", "xcof trend-eth"],
    "Trend SOL": ["xcoftrend-sol", "xcof trend-sol"],
}

for year, month in months_to_check:
    nav_dir = os.path.join(base, year, month)
    if not os.path.exists(nav_dir):
        print(f"\n*** {year}/{month} - Directory not found ***")
        continue

    print(f"\n{'#'*100}")
    print(f"  {year} {month}")
    print(f"{'#'*100}")

    for f in sorted(os.listdir(nav_dir)):
        if not f.endswith('.zip'):
            continue

        fund_label = f.replace('.zip', '')
        extract_dir = os.path.join(tempfile.gettempdir(), f"ror_{fund_label.replace(' ', '_')}")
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
            print(f"  {fund_label}: ERROR extracting: {e}")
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

            ror_data = {}
            for r in range(1, min(acct_ws.max_row + 1, 50)):
                c1 = acct_ws.cell(row=r, column=1).value
                if c1 is None:
                    continue
                c1s = str(c1).strip()

                if 'NET ROR:' in c1s or 'NET ROR :' in c1s:
                    label = c1s
                    mtd = acct_ws.cell(row=r, column=3).value
                    ytd = acct_ws.cell(row=r, column=5).value
                    itd = acct_ws.cell(row=r, column=6).value
                    ror_data[label] = {"MTD": mtd, "YTD": ytd, "ITD": itd}

                if 'reporting currency' in c1s.lower():
                    ror_data['_currency'] = c1s

            print(f"\n  {fund_type} ({os.path.basename(fund_xlsx)}):")
            if '_currency' in ror_data:
                print(f"    {ror_data['_currency']}")
            for label, vals in ror_data.items():
                if label.startswith('_'):
                    continue
                mtd_pct = f"{vals['MTD']*100:.4f}%" if vals['MTD'] else "N/A"
                ytd_pct = f"{vals['YTD']*100:.4f}%" if vals['YTD'] else "N/A"
                itd_pct = f"{vals['ITD']*100:.4f}%" if vals['ITD'] else "N/A"
                print(f"    {label}")
                print(f"      MTD={mtd_pct}  YTD={ytd_pct}  ITD={itd_pct}")

            wb.close()
        except Exception as e:
            print(f"  {fund_type}: ERROR reading: {e}")

        shutil.rmtree(extract_dir, ignore_errors=True)

print("\n\nDone.")
