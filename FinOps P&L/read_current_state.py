"""Read current state of ALL fund rows in AUM Sources and Fees Summary, plus all BS liabilities."""

import os, glob, tempfile, openpyxl

# --- Read current Crypto Notebook ---
nb_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"
files = glob.glob(os.path.join(nb_dir, "Crypto Notebook 2026 - Feb FINAL*.xlsx"))
files.sort(key=os.path.getmtime, reverse=True)
latest = files[0]
print(f"Latest file: {os.path.basename(latest)}\n")

wb = openpyxl.load_workbook(latest)

# AUM Sources - all rows
aum = wb['AUM Sources']
print("=" * 80)
print("AUM SOURCES - All fund rows (3-8)")
print("=" * 80)
# Headers
headers = {}
for c in range(1, 25):
    h = aum.cell(row=2, column=c).value
    if h:
        headers[c] = h

for r in range(3, 9):
    fund = aum.cell(row=1, column=r).value or aum.cell(row=r, column=1).value
    print(f"\nRow {r}: {fund}")
    for c in [1, 5, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21]:
        h = headers.get(c, f"Col{c}")
        v = aum.cell(row=r, column=c).value
        print(f"  {h} (col {c}): {v}")

# Fees Summary - all rows
fs = wb['Fees Summary']
print("\n" + "=" * 80)
print("FEES SUMMARY - All fund rows")
print("=" * 80)
for r in range(1, 10):
    vals = []
    for c in range(1, 8):
        v = fs.cell(row=r, column=c).value
        vals.append(str(v) if v is not None else "")
    print(f"  Row {r}: {' | '.join(vals)}")

wb.close()

# --- Read ALL BS liabilities from each NAV package ---
tmp = tempfile.gettempdir()
funds_nav = {
    'XCOF Original': os.path.join(tmp, 'nav_package', '202602 XBTO.XLSX'),
    'XCOF DH BTC': os.path.join(tmp, 'nav_package_dh_btc', '202602 XCOF Diamond.XLSX'),
    'XCOF Trend USD': os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX'),
    'XCOF Trend ETH': os.path.join(tmp, 'nav_package_trend_eth', '20260228 XCOFTrend-ETH.XLSX'),
    'XCOF Trend SOL': os.path.join(tmp, 'nav_package_trend_sol', '20260228 XCOFTrend-SOL.XLSX'),
}

print("\n" + "=" * 80)
print("BALANCE SHEET LIABILITIES - ALL FUNDS")
print("=" * 80)

for fund_name, path in funds_nav.items():
    if not os.path.exists(path):
        print(f"\n{fund_name}: FILE NOT FOUND")
        continue
    wb2 = openpyxl.load_workbook(path)
    bs = wb2['Balance Sheet']
    print(f"\n{fund_name}:")
    total_assets = None
    for r in range(6, 25):
        cat = bs.cell(row=r, column=1).value or ''
        gl = bs.cell(row=r, column=2).value or ''
        acct = bs.cell(row=r, column=3).value or ''
        val = bs.cell(row=r, column=4).value
        if val is not None or 'Total' in str(cat):
            print(f"  Row {r}: [{cat}] {acct} = {val}")
        if 'Total Assets' in str(cat):
            total_assets = val
    if total_assets:
        print(f"  ** Total Assets = {total_assets}")
    wb2.close()
