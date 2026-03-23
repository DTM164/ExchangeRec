import openpyxl, os, shutil
from datetime import datetime

src_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"
src_path = os.path.join(src_dir, "Crypto Notebook 2026 - Feb FINAL_v3_20260302_1747.xlsx")
print(f"Source: v3 (with BS payable fee fixes)")

# Verify v3 has the correct fee values before copying
wb_check = openpyxl.load_workbook(src_path)
fs_check = wb_check['Fees Summary']
print(f"  v3 C4 (Trend USD Mgmt): {fs_check['C4'].value}")
print(f"  v3 D4 (Trend USD Perf): {fs_check['D4'].value}")
wb_check.close()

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
print(f"\nSaved: {out_name}")

# Verify fees + source paths
wb2 = openpyxl.load_workbook(out_path)
fs2 = wb2['Fees Summary']
for r in [4, 6, 7]:
    a = fs2.cell(row=r, column=1).value
    c = fs2.cell(row=r, column=3).value
    d = fs2.cell(row=r, column=4).value
    e = fs2.cell(row=r, column=5).value
    f = fs2.cell(row=r, column=6).value
    print(f"  Row {r} ({a}): Mgmt={c}, Perf={d}, File={e}")
wb2.close()
