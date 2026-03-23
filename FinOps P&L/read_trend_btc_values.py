import zipfile, os, tempfile, openpyxl, shutil, glob

zip_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_XCOF Trend BTC_NavPortalPackage.zip"
extract_dir = os.path.join(tempfile.gettempdir(), "trend_btc_feb2")

if os.path.exists(extract_dir):
    shutil.rmtree(extract_dir)
os.makedirs(extract_dir)

with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(extract_dir)

xlsx_files = []
for root, dirs, files in os.walk(extract_dir):
    for f in files:
        if f.lower().endswith('.xlsx'):
            xlsx_files.append(os.path.join(root, f))

main_file = None
for xf in xlsx_files:
    bn = os.path.basename(xf).lower()
    if 'trend' in bn and 'btc' in bn and 'roll' not in bn and 'history' not in bn and 'notebook' not in bn:
        main_file = xf
        break

print(f"Main file: {os.path.basename(main_file)}")
wb = openpyxl.load_workbook(main_file, data_only=True)

print("\n=== BALANCE SHEET (all columns) ===")
bs = wb['Balance Sheet']
for r in range(1, 30):
    vals = []
    for c in range(1, 8):
        v = bs.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {' | '.join(vals)}")

print("\n=== KEY BALANCE SHEET VALUES ===")
for r in range(7, 24):
    label = bs.cell(row=r, column=3).value or bs.cell(row=r, column=1).value
    val = None
    for c in [4, 5, 6, 7]:
        v = bs.cell(row=r, column=c).value
        if v is not None and v != '' and v != ' ':
            val = v
            break
    if label:
        print(f"  {label}: {val}")

print("\n=== MANAGEMENT FEE TOTAL ===")
mf = wb['Management Fee']
for r in range(28, 32):
    c2 = mf.cell(row=r, column=2).value
    c7 = mf.cell(row=r, column=7).value
    if c2 and 'total' in str(c2).lower():
        print(f"  Total Management Fee: {c7}")

total_mf = 0
for r in range(8, 29):
    v = mf.cell(row=r, column=7).value
    if v and isinstance(v, (int, float)):
        total_mf += v
print(f"  Manual sum of Management Fee: {total_mf}")

print("\n=== INCENTIVE FEE TOTAL ===")
pf = wb['Incentive Fee']
for r in range(28, 32):
    c2 = pf.cell(row=r, column=2).value
    for cc in range(5, 12):
        v = pf.cell(row=r, column=cc).value
        if c2 and 'total' in str(c2).lower() and v is not None:
            hdr = pf.cell(row=7, column=cc).value
            print(f"  {hdr}: {v}")

incentive_col = None
for c in range(5, 15):
    hdr = pf.cell(row=7, column=c).value
    if hdr and 'incentive' in str(hdr).lower():
        incentive_col = c
        break

if incentive_col:
    total_if = 0
    for r in range(8, 29):
        v = pf.cell(row=r, column=incentive_col).value
        if v and isinstance(v, (int, float)):
            total_if += v
    print(f"  Total Incentive Fee (col {incentive_col}): {total_if}")
else:
    print("  No Incentive Fee column found, checking col 10:")
    total_if = 0
    for r in range(8, 29):
        v = pf.cell(row=r, column=10).value
        if v and isinstance(v, (int, float)):
            total_if += v
    print(f"  Sum col 10: {total_if}")

print("\n=== ACCOUNT STATEMENT KEY VALUES ===")
acct = wb['Account Statement']
for r in range(22, 30):
    a = acct.cell(row=r, column=1).value
    b = acct.cell(row=r, column=2).value
    if a:
        print(f"  {a}: {b}")

print("\n" + "="*80)
print("NOW READING CURRENT NOTEBOOK")
print("="*80)

nb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v6_Dan Edits.xlsx"
wb2 = openpyxl.load_workbook(nb_path, data_only=True)

print("\n=== FEES SUMMARY TAB (current state) ===")
fs = wb2['Fees Summary']
print("Headers:")
for c in range(1, 10):
    v = fs.cell(row=1, column=c).value
    if v:
        print(f"  Col {c}: {v}")

print("\nAll rows:")
for r in range(1, 12):
    vals = []
    for c in range(1, 10):
        v = fs.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {' | '.join(vals)}")

print("\n=== AUM SOURCES TAB (current state - Row 6 = Trend BTC) ===")
aum = wb2['AUM Sources']
print("Headers (row 2):")
for c in range(1, 22):
    v = aum.cell(row=2, column=c).value
    if v:
        print(f"  Col {c} ({chr(64+c)}): {v}")

print("\nRow 6 (Trend BTC):")
for c in range(1, 22):
    v = aum.cell(row=6, column=c).value
    hdr = aum.cell(row=2, column=c).value
    if v is not None or hdr:
        print(f"  Col {c} ({chr(64+c)}) [{hdr}]: {v}")

print("\nAll fund rows for reference:")
for r in range(3, 9):
    name = aum.cell(row=r, column=1).value
    e_val = aum.cell(row=r, column=5).value
    g_val = aum.cell(row=r, column=7).value
    print(f"  Row {r}: {name} | E(Nav)={e_val} | G(checker)={g_val}")

print("\nDone.")
