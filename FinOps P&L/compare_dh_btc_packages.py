import openpyxl, os, tempfile, zipfile

pwd = "ab$rxoIfJq"

# Find original DH BTC package on shared drive
orig_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
print("=== Looking for ORIGINAL DH BTC package ===")
if os.path.exists(orig_dir):
    for f in sorted(os.listdir(orig_dir)):
        if 'diamond' in f.lower() or 'dh' in f.lower():
            print(f"  Found: {f}")
else:
    print(f"  Directory not found: {orig_dir}")

# Extract original package
orig_zip = None
for f in os.listdir(orig_dir):
    if 'diamond' in f.lower() or ('dh' in f.lower() and 'btc' in f.lower()):
        orig_zip = os.path.join(orig_dir, f)
        break

if not orig_zip:
    for f in os.listdir(orig_dir):
        if f.endswith('.zip'):
            print(f"  Available zip: {f}")

print(f"\nOriginal zip: {orig_zip}")

# Extract original
orig_extract = os.path.join(tempfile.gettempdir(), "nav_dh_original")
if os.path.exists(orig_extract):
    import shutil
    shutil.rmtree(orig_extract)
os.makedirs(orig_extract)

if orig_zip:
    try:
        with zipfile.ZipFile(orig_zip, 'r') as z:
            z.extractall(orig_extract, pwd=pwd.encode())
            print("Original files:")
            for f in z.namelist():
                print(f"  {f}")
    except Exception as e:
        print(f"Error extracting: {e}")
        with zipfile.ZipFile(orig_zip, 'r') as z:
            z.extractall(orig_extract)
            for f in z.namelist():
                print(f"  {f}")

# Find xlsx files
orig_xlsx = None
all_xlsx = []
for root, dirs, files in os.walk(orig_extract):
    for f in files:
        if f.endswith(('.xlsx', '.XLSX')):
            all_xlsx.append(os.path.join(root, f))
            if 'consolidated' in f.lower():
                orig_xlsx = os.path.join(root, f)

print(f"\nAll xlsx in original package:")
for x in all_xlsx:
    print(f"  {os.path.basename(x)}")

if not orig_xlsx:
    for x in all_xlsx:
        bn = os.path.basename(x).lower()
        if 'xcof diamond' in bn and 'investor' not in bn and 'shareholder' not in bn:
            orig_xlsx = x
            break

if not orig_xlsx:
    for x in all_xlsx:
        bn = os.path.basename(x).lower()
        if 'xcof' in bn and 'diamond' in bn:
            orig_xlsx = x
            break

if not orig_xlsx and all_xlsx:
    orig_xlsx = all_xlsx[0]

print(f"\nOriginal xlsx: {orig_xlsx}")

# Load revised package
rev_xlsx = os.path.join(tempfile.gettempdir(), "nav_dh_updated", "Consolidated Financials_XCOF Diamond_20260228 (1).XLSX")
print(f"Revised xlsx: {rev_xlsx}")

def extract_bs(wb):
    bs = wb['Balance Sheet']
    data = {}
    for r in range(7, bs.max_row + 1):
        label = bs.cell(row=r, column=3).value or bs.cell(row=r, column=1).value
        val = bs.cell(row=r, column=4).value
        if label and val is not None:
            data[label.strip()] = val
    return data

def extract_acct_stmt(wb):
    ws = wb['Account Statement']
    data = {}
    for r in range(6, ws.max_row + 1):
        label = ws.cell(row=r, column=1).value
        ptd = ws.cell(row=r, column=2).value
        if label and label.strip():
            data[label.strip()] = ptd
    return data

def extract_fees(wb, sheet_name):
    ws = wb[sheet_name]
    total = 0
    for r in range(8, ws.max_row + 1):
        name = ws.cell(row=r, column=2).value
        if name and name.strip() == 'Total:':
            if sheet_name == 'Management Fee':
                total = ws.cell(row=r, column=7).value
            else:
                total = ws.cell(row=r, column=10).value
            break
    individual = {}
    for r in range(8, ws.max_row + 1):
        name = ws.cell(row=r, column=2).value
        if name and name.strip() != 'Total:' and name.strip():
            if sheet_name == 'Management Fee':
                individual[name.strip()] = ws.cell(row=r, column=7).value
            else:
                individual[name.strip()] = ws.cell(row=r, column=10).value
    return total, individual

print("\n" + "="*80)
print("COMPARISON: ORIGINAL vs REVISED DH BTC PACKAGE")
print("="*80)

if orig_xlsx:
    wb_orig = openpyxl.load_workbook(orig_xlsx, data_only=True)
    wb_rev = openpyxl.load_workbook(rev_xlsx, data_only=True)

    # Balance Sheet comparison
    bs_orig = extract_bs(wb_orig)
    bs_rev = extract_bs(wb_rev)

    print("\n--- BALANCE SHEET ---")
    all_keys = sorted(set(list(bs_orig.keys()) + list(bs_rev.keys())))
    changes_found = False
    for k in all_keys:
        o = bs_orig.get(k)
        r = bs_rev.get(k)
        if o != r:
            changes_found = True
            print(f"  CHANGED: {k}")
            print(f"    Original: {o}")
            print(f"    Revised:  {r}")
        else:
            print(f"  Same:    {k} = {o}")
    if not changes_found:
        print("  NO CHANGES")

    # Account Statement comparison
    as_orig = extract_acct_stmt(wb_orig)
    as_rev = extract_acct_stmt(wb_rev)

    print("\n--- ACCOUNT STATEMENT ---")
    all_keys = sorted(set(list(as_orig.keys()) + list(as_rev.keys())))
    changes_found = False
    for k in all_keys:
        o = as_orig.get(k)
        r = as_rev.get(k)
        if o != r:
            changes_found = True
            print(f"  CHANGED: {k}")
            print(f"    Original: {o}")
            print(f"    Revised:  {r}")
        else:
            if o is not None:
                print(f"  Same:    {k} = {o}")
    if not changes_found:
        print("  NO CHANGES")

    # Management Fee comparison
    mf_orig_total, mf_orig_ind = extract_fees(wb_orig, 'Management Fee')
    mf_rev_total, mf_rev_ind = extract_fees(wb_rev, 'Management Fee')
    print(f"\n--- MANAGEMENT FEE ---")
    print(f"  Original total: {mf_orig_total}")
    print(f"  Revised total:  {mf_rev_total}")
    if mf_orig_total != mf_rev_total:
        print("  *** CHANGED ***")
    else:
        print("  Same")

    # Incentive Fee comparison
    if_orig_total, if_orig_ind = extract_fees(wb_orig, 'Incentive Fee')
    if_rev_total, if_rev_ind = extract_fees(wb_rev, 'Incentive Fee')
    print(f"\n--- INCENTIVE FEE ---")
    print(f"  Original total: {if_orig_total}")
    print(f"  Revised total:  {if_rev_total}")
    if if_orig_total != if_rev_total:
        print("  *** CHANGED ***")
    else:
        print("  Same")

    # NET ROR comparison
    print(f"\n--- NET RETURN ---")
    for k in ['NET ROR:', 'NET ROR: Pro-forma Investor - "Class B Shares"']:
        o = as_orig.get(k)
        r = as_rev.get(k)
        print(f"  {k}")
        print(f"    Original: {o}")
        print(f"    Revised:  {r}")
        if o != r:
            print(f"    *** CHANGED ***")

    # Additions, Redemptions, Net Income
    print(f"\n--- KEY FLOWS ---")
    for k in ['Additions', 'Additions ', 'Redemptions', 'Redemptions ', 'Net Income (Loss)', 'Net Income (Loss) ', 'Beginning Balance', 'Beginning Balance ', 'Ending Balance:', 'Ending Balance: ']:
        o = as_orig.get(k)
        r = as_rev.get(k)
        if o is not None or r is not None:
            print(f"  {k.strip()}: Orig={o}, Rev={r}", end="")
            if o != r:
                print(" *** CHANGED ***")
            else:
                print(" Same")

else:
    print("Could not find original package for comparison")
