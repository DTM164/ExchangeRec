import openpyxl, shutil, os
from datetime import datetime

src = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v6_Dan Edits.xlsx"
ts = datetime.now().strftime("%Y%m%d_%H%M")
dst = os.path.join(os.path.dirname(src), f"Crypto Notebook 2026 - Feb FINAL_v7_{ts}.xlsx")

print(f"Copying:\n  FROM: {os.path.basename(src)}\n  TO:   {os.path.basename(dst)}")
shutil.copy2(src, dst)

wb = openpyxl.load_workbook(dst)

# ============================================================
# FEES SUMMARY - Row 5 (XCOF Trend BTC)
# ============================================================
print("\n=== Updating Fees Summary Row 5 (XCOF Trend BTC) ===")
fs = wb['Fees Summary']

# Values from Balance Sheet
fs['C5'] = 0.28662       # Management Fee Payable (BS row 16)
fs['D5'] = 0.029733      # Performance/Incentive Fee Payable (BS row 17)
fs['E5'] = "20260228 XCOFTrend-BTC.XLSX"
fs['F5'] = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_XCOF Trend BTC_NavPortalPackage.zip"

print(f"  C5 (Mgmt Fee): {fs['C5'].value}")
print(f"  D5 (Perf Fee): {fs['D5'].value}")
print(f"  E5 (Source):   {fs['E5'].value}")
print(f"  F5 (Path):     {fs['F5'].value}")

# ============================================================
# AUM SOURCES - Row 6 (XCOF Trend BTC)
# ============================================================
print("\n=== Updating AUM Sources Row 6 (XCOF Trend BTC) ===")
aum = wb['AUM Sources']

# E6: Net NAV (Ending Net Asset Value from BS)
aum['E6'] = 172.099173
print(f"  E6 (Nav Snapshot): {aum['E6'].value}")

# I6: Restore VLOOKUP formula (was manual 0.30224, should match other rows)
aum['I6'] = '=IFERROR(ABS(N(VLOOKUP($A6,\'Fees Summary\'!$A:$D,3,FALSE))),0)'
print(f"  I6 (Mgmt Fee formula): restored VLOOKUP")

# K-P: Balance Sheet liabilities
aum['K6'] = 0.008711     # Administration Expenses Payable (BS row 18)
aum['L6'] = 0            # Due to Affiliates (not on BS)
aum['M6'] = 0.04777      # Legal Expenses Payable (BS row 19)
aum['N6'] = 0.091464     # Professional Expenses Payable (BS row 20)
aum['O6'] = 0.178944     # Redemption Payable (BS row 12)
aum['P6'] = 1.114705     # Subscription Received In Advance (BS row 13)

print(f"  K6 (Admin Exp):    {aum['K6'].value}")
print(f"  L6 (Due Affil):    {aum['L6'].value}")
print(f"  M6 (Legal Exp):    {aum['M6'].value}")
print(f"  N6 (Prof Exp):     {aum['N6'].value}")
print(f"  O6 (Redemp Pay):   {aum['O6'].value}")
print(f"  P6 (Sub Rec Adv):  {aum['P6'].value}")

# U6: Unadjusted AUM = Total Assets - Short Portfolio Value-Cost - Short PV-Unrealized G/L
# Total Assets: 182.485358
# Short Portfolio Value-Cost: 6.961385
# Short Portfolio Value-Unrealized G/L: 1.666852
unadj_aum = 182.485358 - 6.961385 - 1.666852
aum['U6'] = round(unadj_aum, 6)
print(f"  U6 (Unadj AUM):   {aum['U6'].value}  (= 182.485358 - 6.961385 - 1.666852)")

print(f"\nSaving to: {os.path.basename(dst)}")
wb.save(dst)
print("Saved.")

# ============================================================
# VERIFY
# ============================================================
print("\n=== VERIFICATION ===")
wb2 = openpyxl.load_workbook(dst, data_only=True)

fs2 = wb2['Fees Summary']
print("\nFees Summary Row 5:")
for c in range(1, 7):
    col_letter = chr(64+c)
    v = fs2.cell(row=5, column=c).value
    print(f"  {col_letter}5: {v}")

aum2 = wb2['AUM Sources']
print("\nAUM Sources Row 6:")
for c in [1, 2, 5, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21]:
    col_letter = chr(64+c) if c <= 26 else chr(64 + (c-1)//26) + chr(64 + (c-1)%26 + 1)
    hdr = aum2.cell(row=2, column=c).value
    v = aum2.cell(row=6, column=c).value
    print(f"  {col_letter}6 [{hdr}]: {v}")

print("\nAll fund G checkers:")
for r in range(3, 9):
    name = aum2.cell(row=r, column=1).value
    g = aum2.cell(row=r, column=7).value
    print(f"  Row {r}: {name} | G={g}")

print("\nDone.")
