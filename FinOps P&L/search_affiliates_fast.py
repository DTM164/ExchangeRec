"""Fast targeted search: just DH BTC Feb + Jan, then check other Feb funds for the same GL."""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
NAV_BASE = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026"

ZIPS = [
    ("Feb", "20260228_XCOF DH BTC_NavPortalPackage.zip"),
    ("Jan", "20260131_XCOF DH BTC_NavPortalPackage.zip"),
    ("Feb", "20260228_XCOF Trend USD_NavPortalPackage.zip"),
    ("Feb", "20260228_XCOF Trend BTC_NavPortalPackage.zip"),
    ("Feb", "20260228_XCOF Original USD_NavPortalPackage.zip"),
    ("Feb", "20260228_XCOF Trend ETH_NavPortalPackage.zip"),
    ("Feb", "20260228_XCOF Trend SOL_NavPortalPackage.zip"),
]

TARGET = 0.91855948

for month, zipname in ZIPS:
    zip_path = os.path.join(NAV_BASE, month, zipname)
    if not os.path.exists(zip_path):
        # try alternate Jan naming
        alt = zipname.replace("20260228", "20260131")
        zip_path = os.path.join(NAV_BASE, month, alt)
        if not os.path.exists(zip_path):
            print(f"\n  SKIP: {zipname} not found in {month}")
            continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"aff_{month}_{zipname[:20].replace(' ','_')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            try:
                z.extractall(extract_dir, pwd=pwd.encode())
            except RuntimeError:
                z.extractall(extract_dir)
    except Exception as e:
        print(f"  ERROR: {e}")
        continue

    print(f"\n{'='*80}")
    print(f"  {month} | {zipname}")
    print(f"{'='*80}")

    for root, dirs, files in os.walk(extract_dir):
        for f2 in files:
            if not f2.lower().endswith(('.xlsx', '.xlsm')) or f2.startswith('~$'):
                continue
            fp = os.path.join(root, f2)
            try:
                wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    ws = wb[sn]
                    max_row = 120
                    if 'capital roll' in sn.lower():
                        max_row = 200
                    for r in range(1, max_row):
                        row_vals = []
                        has_match = False
                        has_keyword = False
                        for c in range(1, 20):
                            v = ws.cell(row=r, column=c).value
                            if v is None:
                                continue
                            row_vals.append(f"C{c}={v}")
                            sv = str(v).lower()
                            if 'affiliate' in sv or 'due to' in sv or '22007' in sv or 'reimburs' in sv:
                                has_keyword = True
                            try:
                                fv = float(v)
                                if abs(abs(fv) - TARGET) < 0.005:
                                    has_match = True
                            except:
                                pass

                        if has_match or has_keyword:
                            tag = "*** VALUE ***" if has_match else "[keyword]"
                            if has_match and has_keyword:
                                tag = "*** KEYWORD + VALUE ***"
                            print(f"\n  {f2} | {sn} | Row {r} | {tag}")
                            print(f"    {row_vals}")
                wb.close()
            except Exception as e:
                print(f"  ERROR {f2}: {e}")

    shutil.rmtree(extract_dir, ignore_errors=True)

# Also check: is 0.919 close to any fee or expense calculation?
print("\n\n" + "="*80)
print("CHECKING: Could 0.91856 BTC be derived from fees or expenses?")
print("="*80)
# Management fee = 0.45795 BTC for Feb
# If annual rate is 1% on ~549 BTC: 549 * 0.01 / 12 = 0.4575 (close to 0.458)
# 0.91856 is roughly 2x management fee... or could be a different calc
print(f"  Management Fee (Feb): 0.45795 BTC")
print(f"  Due to Affiliates:    0.91856 BTC")
print(f"  Ratio:                {0.91856/0.45795:.4f}x mgmt fee")
print(f"  Sum of all expense payables (excl Due to Affiliates):")
mf = 0.45793835
pf = 0.00329887
admin = 0.0750366
legal = 0.1660671
prof = 0.3658544
total_exp = mf + pf + admin + legal + prof
print(f"    Mgmt Fee Payable:    {mf:.8f}")
print(f"    Perf Fee Payable:    {pf:.8f}")
print(f"    Admin Exp Payable:   {admin:.8f}")
print(f"    Legal Exp Payable:   {legal:.8f}")
print(f"    Prof Exp Payable:    {prof:.8f}")
print(f"    TOTAL:               {total_exp:.8f}")
print(f"    Due to Affiliates:   0.91855948")
print(f"    Difference:          {0.91855948 - total_exp:.8f}")

# Check operating expenses
op_exp = 0.00110589
reimb = 0.0050263
print(f"\n  Operating Expenses:    {op_exp:.8f}")
print(f"  Reimbursement ITD:     {reimb:.8f}")

# Check if it's the Jan DH BTC Due to Affiliates value
print(f"\n  Checking if Jan DH BTC had this line...")

print("\nDone.")
