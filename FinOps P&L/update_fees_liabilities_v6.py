"""Update Fees Summary and AUM Sources with correct BS payable values for all funds.
Save as v6."""

import os, glob, shutil, openpyxl
from datetime import datetime

nb_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"
files = glob.glob(os.path.join(nb_dir, "Crypto Notebook 2026 - Feb FINAL*.xlsx"))
files.sort(key=os.path.getmtime, reverse=True)
src = files[0]
print(f"Source: {os.path.basename(src)}")

ts = datetime.now().strftime('%Y%m%d_%H%M')
dst = os.path.join(nb_dir, f"Crypto Notebook 2026 - Feb FINAL_v6_{ts}.xlsx")
shutil.copy2(src, dst)
print(f"Copied to: {os.path.basename(dst)}")

wb = openpyxl.load_workbook(dst)
fs = wb['Fees Summary']
aum = wb['AUM Sources']

# ============================================================
# FEES SUMMARY - Set BS payable values for all funds
# ============================================================
# Row 3: XCOF DH BTC (BS payables)
fs['C3'] = 0.457938       # Management Fee Payable
fs['D3'] = 0.003299       # Performance/Incentive Fee Payable
print("Fees Summary Row 3 (DH BTC): C3=0.457938, D3=0.003299")

# Row 4: XCOF Trend USD (BS payables)
fs['C4'] = 4121.644468    # Management Fee Payable
fs['D4'] = 4068.619416    # Performance/Incentive Fee Payable
print("Fees Summary Row 4 (Trend USD): C4=4121.644468, D4=4068.619416")

# Row 5: XCOF Trend BTC - no NAV package, leave empty

# Row 6: XCOF Trend ETH (BS payables)
fs['C6'] = 0.118378       # Management Fee Payable
fs['D6'] = 0              # No Performance Fee Payable on BS
print("Fees Summary Row 6 (Trend ETH): C6=0.118378, D6=0")

# Row 7: XCOF Trend SOL (BS payables)
fs['C7'] = 8.793005       # Management Fee Payable
fs['D7'] = 7.454551       # Performance/Incentive Fee Payable
print("Fees Summary Row 7 (Trend SOL): C7=8.793005, D7=7.454551")

# ============================================================
# AUM SOURCES - Verify/set K-P liabilities for all funds
# ============================================================
# Row 4 (DH BTC) - already populated, verify
print(f"\nAUM Sources Row 4 (DH BTC): K={aum['K4'].value}, L={aum['L4'].value}, M={aum['M4'].value}, N={aum['N4'].value}, O={aum['O4'].value}, P={aum['P4'].value}")

# Row 5 (Trend USD) - verify K-P
# BS: No Admin, No Due to Affiliates (it's an asset), No Legal, No Professional
# Only Redemption Payable and short portfolio (handled in U)
print(f"AUM Sources Row 5 (Trend USD): K={aum['K5'].value}, L={aum['L5'].value}, M={aum['M5'].value}, N={aum['N5'].value}, O={aum['O5'].value}, P={aum['P5'].value}")

# Row 7 (Trend ETH) - verify K-P
# BS: No Admin, No Due to Affiliates, No Legal, No Professional, No Redemption
# Only Subscription Received In Advance and short portfolio (handled in U)
print(f"AUM Sources Row 7 (Trend ETH): K={aum['K7'].value}, L={aum['L7'].value}, M={aum['M7'].value}, N={aum['N7'].value}, O={aum['O7'].value}, P={aum['P7'].value}")

# Row 8 (Trend SOL) - verify K-P
# BS: No Admin, No Due to Affiliates, No Legal, No Professional, No Redemption
# Only Subscription Received In Advance and short portfolio (handled in U)
print(f"AUM Sources Row 8 (Trend SOL): K={aum['K8'].value}, L={aum['L8'].value}, M={aum['M8'].value}, N={aum['N8'].value}, O={aum['O8'].value}, P={aum['P8'].value}")

wb.save(dst)
print(f"\nSaved: {os.path.basename(dst)}")

# ============================================================
# VERIFY - Read back
# ============================================================
wb2 = openpyxl.load_workbook(dst)
fs2 = wb2['Fees Summary']
aum2 = wb2['AUM Sources']

print("\n" + "=" * 70)
print("VERIFICATION - Fees Summary")
print("=" * 70)
for r in range(1, 8):
    a = fs2.cell(row=r, column=1).value
    c = fs2.cell(row=r, column=3).value
    d = fs2.cell(row=r, column=4).value
    print(f"  Row {r}: {a} | Mgmt={c} | Perf={d}")

print("\nVERIFICATION - AUM Sources K-P")
for r in [4, 5, 7, 8]:
    fund = aum2.cell(row=r, column=1).value
    k = aum2.cell(row=r, column=11).value
    l = aum2.cell(row=r, column=12).value
    m = aum2.cell(row=r, column=13).value
    n = aum2.cell(row=r, column=14).value
    o = aum2.cell(row=r, column=15).value
    p = aum2.cell(row=r, column=16).value
    e = aum2.cell(row=r, column=5).value
    u = aum2.cell(row=r, column=21).value
    print(f"  Row {r} ({fund}): Admin={k} DueToAff={l} Legal={m} Prof={n} RedPay={o} SubRcv={p} | NAV={e} UnAdj={u}")

wb2.close()
