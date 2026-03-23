import openpyxl, os, shutil
from datetime import datetime

src_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"

files = [f for f in os.listdir(src_dir) if f.startswith("Crypto Notebook 2026 - Feb FINAL") and f.endswith(".xlsx") and not f.startswith("~$")]
files.sort(key=lambda f: os.path.getmtime(os.path.join(src_dir, f)), reverse=True)
latest = files[0]
src_path = os.path.join(src_dir, latest)
print(f"Source: {latest}")

ts = datetime.now().strftime("%Y%m%d_%H%M")
out_name = f"Crypto Notebook 2026 - Feb FINAL_v4_{ts}.xlsx"
out_path = os.path.join(src_dir, out_name)
shutil.copy2(src_path, out_path)

wb = openpyxl.load_workbook(out_path)
fs = wb['Fees Summary']

nav_base = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

# Row 4: XCOF Trend USD
fs['E4'] = '202602 XCOF Trend.XLSX'
fs['F4'] = os.path.join(nav_base, '20260228_123013_XCOF Trend_NavPortalPackage.zip')

# Row 6: XCOF Trend ETH
fs['E6'] = '20260228 XCOFTrend-ETH.XLSX'
fs['F6'] = os.path.join(nav_base, '20260228_155534_XCOFTrend ETH_NavPortalPackage.zip')

# Row 7: XCOF Trend SOL
fs['E7'] = '20260228 XCOFTrend-SOL.XLSX'
fs['F7'] = os.path.join(nav_base, '20260228_161205_XCOFTrend SOL_NavPortalPackage.zip')

wb.save(out_path)
print(f"Saved: {out_name}")

# Verify
wb2 = openpyxl.load_workbook(out_path)
fs2 = wb2['Fees Summary']
for r in [4, 6, 7]:
    a = fs2.cell(row=r, column=1).value
    e = fs2.cell(row=r, column=5).value
    f = fs2.cell(row=r, column=6).value
    print(f"  Row {r} ({a}): E={e}, F={f}")
wb2.close()
