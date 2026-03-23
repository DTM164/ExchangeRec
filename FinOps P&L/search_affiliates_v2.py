"""Extract Jan DH BTC Trial Balance + Balance Sheet to compare, then analyze the number."""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"

# Just Jan DH BTC - extract locally first for speed
jan_zip = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan"

print("Looking for Jan DH BTC zip...")
jan_dhbtc = None
if os.path.exists(jan_zip):
    for f in sorted(os.listdir(jan_zip)):
        if 'dh btc' in f.lower() and f.endswith('.zip'):
            jan_dhbtc = os.path.join(jan_zip, f)
            print(f"  Found: {f}")
            break
        elif 'diamond' in f.lower() and f.endswith('.zip'):
            jan_dhbtc = os.path.join(jan_zip, f)
            print(f"  Found: {f}")
            break

if not jan_dhbtc:
    print("  Trying unzipped folders...")
    for item in os.listdir(jan_zip):
        item_path = os.path.join(jan_zip, item)
        if os.path.isdir(item_path) and ('dh btc' in item.lower() or 'diamond' in item.lower()):
            print(f"  Found unzipped: {item}")
            jan_dhbtc = item_path
            break

if not jan_dhbtc:
    print("  Not found, listing dir:")
    for f in sorted(os.listdir(jan_zip)):
        print(f"    {f}")
    sys.exit(1)

# Extract if zip
if jan_dhbtc.endswith('.zip'):
    local_dir = os.path.join(tempfile.gettempdir(), "jan_dhbtc_aff")
    if os.path.exists(local_dir):
        shutil.rmtree(local_dir)
    os.makedirs(local_dir)
    print(f"  Extracting to {local_dir}...")
    with zipfile.ZipFile(jan_dhbtc, 'r') as z:
        try:
            z.extractall(local_dir, pwd=pwd.encode())
        except RuntimeError:
            z.extractall(local_dir)
    search_dir = local_dir
else:
    search_dir = jan_dhbtc

print(f"\nFiles in Jan DH BTC package:")
xlsx_files = []
for root, dirs, files in os.walk(search_dir):
    for f in files:
        if f.lower().endswith(('.xlsx', '.xlsm')) and not f.startswith('~$'):
            xlsx_files.append(os.path.join(root, f))
            print(f"  {f}")

# Search for Due to Affiliates / 0.919 in Jan
print(f"\n{'='*80}")
print("SEARCHING JAN DH BTC FOR 'Due to Affiliates' / GL 22007 / 0.919")
print(f"{'='*80}")

for fp in xlsx_files:
    bn = os.path.basename(fp)
    if 'capital roll' in bn.lower() or 'investor' in bn.lower():
        continue  # skip capital roll - too many rows

    try:
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            if 'trial balance' in sn.lower() or 'balance sheet' in sn.lower() or 'operating' in sn.lower():
                print(f"\n  --- {bn} | {sn} (FULL SCAN) ---")
                for r in range(1, 100):
                    row_vals = []
                    for c in range(1, 15):
                        v = ws.cell(row=r, column=c).value
                        if v is not None:
                            row_vals.append(f"C{c}={v}")
                            sv = str(v).lower()
                            if 'affiliate' in sv or '22007' in sv or 'due to' in sv:
                                print(f"    ** Row {r}: {row_vals}")
                                row_vals = None
                                break
                            try:
                                fv = float(v)
                                if abs(abs(fv) - 0.91855948) < 0.005:
                                    print(f"    ** VALUE Row {r}: {row_vals}")
                                    row_vals = None
                                    break
                            except:
                                pass
            else:
                # Quick scan other sheets
                for r in range(1, 60):
                    for c in range(1, 15):
                        v = ws.cell(row=r, column=c).value
                        if v is None:
                            continue
                        sv = str(v).lower()
                        if 'affiliate' in sv or '22007' in sv:
                            row_vals = []
                            for cc in range(1, 15):
                                vv = ws.cell(row=r, column=cc).value
                                if vv is not None:
                                    row_vals.append(f"C{cc}={vv}")
                            print(f"  {bn} | {sn} | Row {r}: {row_vals}")
                        try:
                            fv = float(v)
                            if abs(abs(fv) - 0.91855948) < 0.005:
                                row_vals = []
                                for cc in range(1, 15):
                                    vv = ws.cell(row=r, column=cc).value
                                    if vv is not None:
                                        row_vals.append(f"C{cc}={vv}")
                                print(f"  {bn} | {sn} | Row {r} VALUE: {row_vals}")
                        except:
                            pass
        wb.close()
    except Exception as e:
        print(f"  ERROR {bn}: {e}")

# Now do the math analysis with Feb data we already have
print(f"\n\n{'='*80}")
print("ANALYSIS: What could 0.91855948 BTC be?")
print(f"{'='*80}")

# From Feb DH BTC DES totals (Row 27):
# Total Beginning Balance: 567.01715292
# Total Adjusted Begin Capital: 573.01715292
# Total Standard Allocation Base: 573.0420564
# The allocation base is slightly different from adjusted begin capital
alloc_base = 573.0420564
adj_begin = 573.01715292
diff_alloc = alloc_base - adj_begin
print(f"\n  DES Allocation Base:     {alloc_base:.8f}")
print(f"  DES Adj Begin Capital:   {adj_begin:.8f}")
print(f"  Difference:              {diff_alloc:.8f}")

# Management fee for Feb: 0.45795006
# Annual rate on beginning balance?
begin_bal = 567.01713861
mgmt_fee = 0.45795006
annual_rate_implied = mgmt_fee / begin_bal * 12
print(f"\n  Beginning Balance:       {begin_bal:.8f}")
print(f"  Mgmt Fee (Feb):          {mgmt_fee:.8f}")
print(f"  Implied annual rate:     {annual_rate_implied*100:.4f}%")
print(f"  2x Mgmt Fee:             {mgmt_fee*2:.8f}")
print(f"  Due to Affiliates:       0.91855948")
print(f"  Diff from 2x mgmt:      {0.91855948 - mgmt_fee*2:.8f}")

# Check if it's related to the sub received in advance
sub_advance = 1.00011197
print(f"\n  Sub Received in Advance: {sub_advance:.8f}")
print(f"  Due to Affiliates:       0.91855948")

# Check Operating Expense Schedule accruals
# From earlier data: Operating Expenses = 0.00110589
# Reimbursement to/from Affiliates ITD = 0.0050263
print(f"\n  Operating Expenses:      0.00110589")
print(f"  Reimbursement ITD:       0.0050263")

# Check if it's proportional to anything
print(f"\n  0.91856 / 549.585 (ending NAV) = {0.91856/549.585*100:.4f}%")
print(f"  0.91856 / 567.017 (begin NAV)  = {0.91856/567.017*100:.4f}%")
print(f"  0.91856 / 573.042 (alloc base) = {0.91856/573.042*100:.4f}%")

if search_dir.startswith(tempfile.gettempdir()):
    shutil.rmtree(search_dir, ignore_errors=True)

print("\nDone.")
