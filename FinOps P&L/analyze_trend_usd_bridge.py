"""Analyze Trend USD: Bridge from Unadjusted AUM to Net NAV."""

import os, tempfile, openpyxl

tmp = tempfile.gettempdir()
path = os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX')
wb = openpyxl.load_workbook(path)

# Full Balance Sheet
bs = wb['Balance Sheet']
print("=" * 70)
print("TREND USD - FULL BALANCE SHEET")
print("=" * 70)
for r in range(1, 30):
    vals = []
    for c in range(1, 6):
        v = bs.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"col{c}={v}")
    if vals:
        print(f"  Row {r}: {', '.join(vals)}")

# Account Statement
acct = wb['Account Statement']
print("\n" + "=" * 70)
print("TREND USD - FULL ACCOUNT STATEMENT")
print("=" * 70)
for r in range(1, 35):
    vals = []
    for c in range(1, 6):
        v = acct.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"col{c}={v}")
    if vals:
        print(f"  Row {r}: {', '.join(vals)}")

wb.close()

# Now also read the current Crypto Notebook to see what's in the AUM Sources row for Trend USD
print("\n" + "=" * 70)
print("CRYPTO NOTEBOOK - AUM SOURCES ROW 5 (Trend USD)")
print("=" * 70)

nb_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"
# Find latest version
import glob
files = glob.glob(os.path.join(nb_dir, "Crypto Notebook 2026 - Feb FINAL*.xlsx"))
files.sort(key=os.path.getmtime, reverse=True)
if files:
    latest = files[0]
    print(f"  File: {os.path.basename(latest)}")
    wb2 = openpyxl.load_workbook(latest)
    aum = wb2['AUM Sources']
    
    # Print headers (row 2) and row 5 (Trend USD)
    print("\n  Headers and Trend USD values:")
    for c in range(1, 25):
        header = aum.cell(row=2, column=c).value
        val = aum.cell(row=5, column=c).value
        if header or val:
            print(f"    Col {c} ({header}): {val}")
    
    # Also check what G5 formula/value is
    print(f"\n  G5 (checker): {aum.cell(row=5, column=7).value}")
    
    wb2.close()
