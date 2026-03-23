"""Compare Account Statement fees vs Balance Sheet payables for January NAV packages
to understand which values the Fees Summary tab should use."""

import zipfile, os, tempfile, openpyxl

tmp = tempfile.gettempdir()
pwd = 'ab$rxoIfJq'

jan_packages = {
    'XCOF Original': {
        'zip': r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan\20260131_XCOF Original USD_NavPortalPackage.zip",
        'dir': 'jan_nav_og',
    },
    'XCOF Trend USD': {
        'zip': r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan\20260131_XCOF Trend USD_NavPortalPackage.zip",
        'dir': 'jan_nav_trend',
    },
    'XCOF Trend SOL': {
        'zip': r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan\20260131_XCOF Trend SOL_NavPortalPackage.zip",
        'dir': 'jan_nav_sol',
    },
}

for fund, info in jan_packages.items():
    out_dir = os.path.join(tmp, info['dir'])
    os.makedirs(out_dir, exist_ok=True)
    try:
        with zipfile.ZipFile(info['zip'], 'r') as zf:
            try:
                zf.extractall(out_dir)
            except RuntimeError:
                zf.extractall(out_dir, pwd=pwd.encode())
            xlsx_files = [f for f in zf.namelist() if f.endswith('.XLSX') or f.endswith('.xlsx')]
            print(f"\n{'='*70}")
            print(f"{fund} - Extracted: {xlsx_files}")
    except Exception as e:
        print(f"{fund}: ERROR extracting - {e}")
        continue

    # Find the main xlsx
    for fname in os.listdir(out_dir):
        if fname.endswith('.XLSX') or fname.endswith('.xlsx'):
            fpath = os.path.join(out_dir, fname)
            break
    else:
        print(f"  No XLSX found in {out_dir}")
        continue

    wb = openpyxl.load_workbook(fpath)

    # --- Account Statement ---
    if 'Account Statement' in wb.sheetnames:
        acct = wb['Account Statement']
        print(f"\n  ACCOUNT STATEMENT:")
        for r in range(1, 30):
            label = acct.cell(row=r, column=1).value
            val = acct.cell(row=r, column=2).value
            if label and ('fee' in str(label).lower() or 'management' in str(label).lower()
                         or 'incentive' in str(label).lower() or 'performance' in str(label).lower()):
                print(f"    Row {r}: {label} = {val}")

    # --- Balance Sheet ---
    if 'Balance Sheet' in wb.sheetnames:
        bs = wb['Balance Sheet']
        print(f"\n  BALANCE SHEET:")
        for r in range(1, 25):
            label = bs.cell(row=r, column=1).value
            c3 = bs.cell(row=r, column=3).value
            c4 = bs.cell(row=r, column=4).value
            if label and ('fee' in str(label).lower() or str(c3 or '').lower().find('fee') >= 0):
                print(f"    Row {r}: {label} | {c3} = {c4}")

    wb.close()

# Now compare side by side
print("\n" + "="*70)
print("SIDE-BY-SIDE COMPARISON: Account Statement fees vs BS Payables")
print("="*70)
print("(Account Statement = period P&L expense)")
print("(Balance Sheet = cumulative liability payable)")
print()
print("For JANUARY (first month of quarter):")
print("  - Mgmt Fee: paid monthly, so BS Payable should ~ Acct Stmt")
print("  - Perf Fee: paid quarterly, so BS Payable = just Jan accrual")
print()
print("For FEBRUARY (second month of quarter):")
print("  - Mgmt Fee: paid monthly, so BS Payable should ~ Feb month only")
print("  - Perf Fee: paid quarterly, so BS Payable = Jan + Feb cumulative")
