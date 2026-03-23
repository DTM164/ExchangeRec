import openpyxl, os, shutil
from datetime import datetime

src_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"
src_path = os.path.join(src_dir, "Crypto Notebook 2026 - Feb FINAL_v4_20260302_1803.xlsx")
print(f"Source: v4")

ts = datetime.now().strftime("%Y%m%d_%H%M")
out_name = f"Crypto Notebook 2026 - Feb FINAL_v5_{ts}.xlsx"
out_path = os.path.join(src_dir, out_name)
shutil.copy2(src_path, out_path)

wb = openpyxl.load_workbook(out_path)
fs = wb['Fees Summary']
aum = wb['AUM Sources']

nav_base = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

# ============================================================
# FEES SUMMARY - Row 3: XCOF DH BTC (BS Payable values)
# ============================================================
fs['C3'] = 0.457938      # BS Management Fee Payable
fs['D3'] = 0.003299      # BS Performance/Incentive Fee Payable
fs['E3'] = '202602 XCOF Diamond.XLSX'
fs['F3'] = os.path.join(nav_base, '20260228_XCOF DH BTC_NavPortalPackage.zip')
print("Fees Summary row 3 (DH BTC): C=0.457938, D=0.003299")

# Also update OG source path (renamed file)
fs['E2'] = '202602 XBTO.XLSX'
fs['F2'] = os.path.join(nav_base, '20260228_XCOF Original USD_NavPortalPackage.zip')
print("Fees Summary row 2 (OG): source path updated for renamed file")

# ============================================================
# AUM SOURCES - Row 4: XCOF DH BTC
# ============================================================
# E4: Net NAV (from BS Capital: Ending Net Asset Value)
aum['E4'] = 549.584728

# K4: Administration Expenses Payable
aum['K4'] = 0.075037

# L4: Due to Affiliates
aum['L4'] = 0.918559

# M4: Legal Expenses Payable
aum['M4'] = 0.166067

# N4: Professional Expenses Payable
aum['N4'] = 0.365854

# O4: Redemption Payable
aum['O4'] = 1.461583

# P4: Subscription Received In Advance
aum['P4'] = 1.000112

# U4: Unadjusted AUM = Total Assets (no short portfolio for DH BTC)
aum['U4'] = 554.033178

print("AUM Sources row 4 (DH BTC): E=549.584728, K-P populated, U=554.033178")

# ============================================================
# MOVEMENT TABLE - DH BTC movements (P column = NAV Amount)
# ============================================================
# Row 23: Universal Trustee (Malaysia) Berhad, DH BTC, Redemption
# DES C24 = -1.46158277005
aum.cell(row=23, column=16).value = -1.46158277
print("Movement P23 (Universal Trustee, DH BTC Redemption): -1.46158277")

# Row 21: Lagodivilla, DH BTC, Subscription
# Row 26: Sidhart Wahi, DH BTC, Subscription
# Row 32: Artisan Boulangerie, DH BTC, Redemption
# These are NOT in the DES for this period - leaving blank (user to confirm)

wb.save(out_path)
print(f"\nSaved: {out_name}")

# ============================================================
# VERIFY: manual G calculation
# ============================================================
wb2 = openpyxl.load_workbook(out_path)
fs2 = wb2['Fees Summary']
aum2 = wb2['AUM Sources']

E = aum2['E4'].value
U = aum2['U4'].value
I = fs2['C3'].value   # Mgmt Fee (BS Payable)
J = fs2['D3'].value   # Perf Fee (BS Payable)
K = aum2['K4'].value
L = aum2['L4'].value
M = aum2['M4'].value
N = aum2['N4'].value
O = aum2['O4'].value
P = aum2['P4'].value
Q = K + L + M + N + O + P
R = I + J + Q
F = U - R
G = F - E

print(f"\nVerification (DH BTC row 4):")
print(f"  E (Net NAV) = {E}")
print(f"  U (Unadj AUM) = {U}")
print(f"  I (Mgmt Fee) = {I}, J (Perf Fee) = {J}")
print(f"  K={K}, L={L}, M={M}, N={N}, O={O}, P={P}")
print(f"  Q (Other Liab) = {Q:.6f}")
print(f"  R (Net Adj) = {R:.6f}")
print(f"  F (Calc Net) = {F:.6f}")
print(f"  G (Checker) = {G:.8f}")

wb2.close()
