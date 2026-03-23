import zipfile, os, tempfile, openpyxl, shutil

zip_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_XCOF Trend BTC_NavPortalPackage.zip"
extract_dir = os.path.join(tempfile.gettempdir(), "trend_btc_feb")

if os.path.exists(extract_dir):
    shutil.rmtree(extract_dir)
os.makedirs(extract_dir)

with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(extract_dir)
    print("Extracted files:")
    for f in z.namelist():
        print(f"  {f}")

xlsx_files = []
for root, dirs, files in os.walk(extract_dir):
    for f in files:
        if f.endswith('.xlsx') or f.endswith('.XLSX'):
            xlsx_files.append(os.path.join(root, f))

print(f"\nFound {len(xlsx_files)} XLSX files:")
for xf in xlsx_files:
    print(f"  {os.path.basename(xf)}")

main_file = None
for xf in xlsx_files:
    bn = os.path.basename(xf).lower()
    if 'trend' in bn and 'btc' in bn and 'roll' not in bn and 'history' not in bn:
        main_file = xf
        break

if not main_file and xlsx_files:
    for xf in xlsx_files:
        bn = os.path.basename(xf).lower()
        if 'roll' not in bn and 'history' not in bn:
            main_file = xf
            break

if not main_file and xlsx_files:
    main_file = xlsx_files[0]

print(f"\nUsing main file: {os.path.basename(main_file)}")
wb = openpyxl.load_workbook(main_file, data_only=True)
print(f"Sheets: {wb.sheetnames}")

print("\n" + "="*80)
print("BALANCE SHEET")
print("="*80)
bs = wb['Balance Sheet']
for r in range(1, 60):
    a = bs.cell(row=r, column=1).value
    b = bs.cell(row=r, column=2).value
    c = bs.cell(row=r, column=3).value
    if a or b or c:
        print(f"  Row {r}: A={a} | B={b} | C={c}")

print("\n" + "="*80)
print("ACCOUNT STATEMENT")
print("="*80)
acct = wb['Account Statement']
for r in range(1, 40):
    a = acct.cell(row=r, column=1).value
    b = acct.cell(row=r, column=2).value
    c = acct.cell(row=r, column=3).value
    if a or b or c:
        print(f"  Row {r}: A={a} | B={b} | C={c}")

print("\n" + "="*80)
print("MANAGEMENT FEE")
print("="*80)
if 'Management Fee' in wb.sheetnames:
    mf = wb['Management Fee']
    for r in range(1, 40):
        vals = []
        for c in range(1, 10):
            v = mf.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {' | '.join(vals)}")

print("\n" + "="*80)
print("INCENTIVE FEE")
print("="*80)
for sn in ['Incentive Fee', 'Performance Fee']:
    if sn in wb.sheetnames:
        pf = wb[sn]
        print(f"  (Sheet: {sn})")
        for r in range(1, 40):
            vals = []
            for c in range(1, 10):
                v = pf.cell(row=r, column=c).value
                if v is not None:
                    vals.append(f"C{c}={v}")
            if vals:
                print(f"  Row {r}: {' | '.join(vals)}")
        break
else:
    print("  No Incentive Fee or Performance Fee sheet found")

if 'Operating Expense Schedule' in wb.sheetnames:
    print("\n" + "="*80)
    print("OPERATING EXPENSE SCHEDULE")
    print("="*80)
    oe = wb['Operating Expense Schedule']
    for r in range(1, 40):
        vals = []
        for c in range(1, 10):
            v = oe.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {' | '.join(vals)}")

print("\nDone.")
