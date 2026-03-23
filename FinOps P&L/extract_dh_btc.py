import zipfile, os, tempfile, openpyxl

zip_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_XCOF DH BTC_NavPortalPackage.zip"
out_dir = os.path.join(tempfile.gettempdir(), 'nav_package_dh_btc')
os.makedirs(out_dir, exist_ok=True)
pwd = 'ab$rxoIfJq'

with zipfile.ZipFile(zip_path, 'r') as zf:
    try:
        zf.extractall(out_dir)
        print("Extracted without password")
    except RuntimeError:
        zf.extractall(out_dir, pwd=pwd.encode())
        print("Extracted with password")
    for f in zf.namelist():
        print(f"  {f}")

# Find main xlsx
for fname in os.listdir(out_dir):
    if fname.endswith('.XLSX') or fname.endswith('.xlsx'):
        fpath = os.path.join(out_dir, fname)
        print(f"\nMain file: {fname}")
        break

wb = openpyxl.load_workbook(fpath)
print(f"Sheets: {wb.sheetnames}")

# Account Statement
acct = wb['Account Statement']
print("\n=== ACCOUNT STATEMENT ===")
for r in range(1, 30):
    label = acct.cell(row=r, column=1).value
    val = acct.cell(row=r, column=2).value
    if label:
        print(f"  Row {r}: {label} = {val}")

# Balance Sheet
bs = wb['Balance Sheet']
print("\n=== BALANCE SHEET ===")
for r in range(6, 25):
    cat = bs.cell(row=r, column=1).value
    gl = bs.cell(row=r, column=2).value
    acct_name = bs.cell(row=r, column=3).value
    amount = bs.cell(row=r, column=4).value
    if cat:
        print(f"  Row {r}: {cat} | {acct_name} = {amount}")

# Detailed Equity Schedule (for movement table)
if 'Detailed Equity Schedule' in wb.sheetnames:
    des = wb['Detailed Equity Schedule']
    print("\n=== DETAILED EQUITY SCHEDULE ===")
    for r in range(1, 30):
        row_data = []
        for c in range(1, 15):
            v = des.cell(row=r, column=c).value
            if v is not None:
                row_data.append(f"C{c}={v}")
        if row_data:
            print(f"  Row {r}: " + " | ".join(row_data))

wb.close()
