"""
Populate Crypto Notebook Feb FINAL with NAV package data for:
- Fees Summary: Trend USD (row 4), Trend ETH (row 6), Trend SOL (row 7)
- AUM Sources: rows 5, 7, 8 for Trend USD, Trend ETH, Trend SOL
- AUM Sources movement table: P20-P32 NAV amounts where available
Saves a new versioned copy each time.
"""
import openpyxl
import shutil
import os
from datetime import datetime

SRC = r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL.xlsx'
OUT_DIR = r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb'

timestamp = datetime.now().strftime('%Y%m%d_%H%M')
out_path = os.path.join(OUT_DIR, f'Crypto Notebook 2026 - Feb FINAL_v2_{timestamp}.xlsx')

shutil.copy2(SRC, out_path)
print(f"Copied to: {out_path}")

wb = openpyxl.load_workbook(out_path)

# ============================================================
# 1. FEES SUMMARY TAB
# ============================================================
fs = wb['Fees Summary']
# Row 4 = XCOF Trend USD (A4 already says 'XCOF Trend USD', B4='USD')
# Mgmt Fee from Account Statement: -4108.3373669 (negative = expense, store as positive)
# Perf Fee from Incentive Fee schedule L19: 4829.65537571 (positive = credit back)
# The OG row has C2=381.58739304 (positive), D2=0
# Account Statement shows Mgmt Fee = -4108.3373669, so store absolute value
fs['C4'] = 4108.3373669
fs['D4'] = -4829.65537571  # Perf fee was a credit (negative expense), keep sign consistent with OG which has 0

# Actually let me check OG: C2=381.58739304 which matches the absolute of the mgmt fee from OG acct stmt
# OG acct stmt had Mgmt Fee = -381.58739304, so C stores the absolute value
# OG acct stmt had Perf Fee = 0, so D=0
# For Trend USD: Mgmt Fee = -4108.3373669 -> C4 = 4108.3373669 (absolute)
# Perf Fee = 4829.65537571 (this is positive meaning a credit/reversal) -> D4 = -4829.65537571
# Wait - let me reconsider. The Perf Fee on the Account Statement is listed as an expense.
# If positive, it means the fund earned back incentive fees (reversal).
# For the Fees Summary, I should store the actual fee amount.
# The Balance Sheet shows: Perf/Incentive Fee Payable = 4068.619416
# The Incentive Fee schedule shows: Incentive Fee For The Period (L19) = 4829.65537571
# This is the period accrual. Let me use the Balance Sheet payable as the source.
# Actually, looking at the AUM Sources formulas: I3 pulls from Fees Summary C (mgmt fee), J3 from D (perf fee)
# And the formula is =IFERROR(ABS(N(VLOOKUP(...))),0) - it takes absolute value
# So the sign doesn't matter for AUM Sources, but let's be consistent with the source.
# The Account Statement line items are: Management Fee = -4108.34 (expense), Performance/Incentive Fee = 4829.66 (credit)
# Store the absolute of the period fee from the Account Statement
fs['C4'] = abs(-4108.3373669)  # = 4108.3373669
fs['D4'] = abs(4829.65537571)  # = 4829.65537571

# Row 6 = XCOF Trend ETH (A6='XCOF Trend ETH', B6='ETH')
# Mgmt Fee from Account Statement: -0.11747582
# Perf Fee: not listed separately in acct stmt (no performance fee line)
# Incentive Fee L14 = 0
fs['C6'] = abs(-0.11747582)  # = 0.11747582
fs['D6'] = 0

# Row 7 = XCOF Trend SOL (A7='XCOF Trend SOL', B7='SOL')
# Mgmt Fee from Account Statement: -8.79300414
# Perf Fee from Account Statement: 10.25543397 (credit)
fs['C7'] = abs(-8.79300414)  # = 8.79300414
fs['D7'] = abs(10.25543397)  # = 10.25543397

print("Fees Summary populated for Trend USD (row 4), Trend ETH (row 6), Trend SOL (row 7)")

# ============================================================
# 2. AUM SOURCES TAB - Main data rows
# ============================================================
aum = wb['AUM Sources']

# --- Row 5: XCOF Trend USD ---
# E5 = Net NAV (Ending Balance) = 3119305.16212375
aum['E5'] = 3119305.16212375

# K5 = Administration Expenses Payable = 0 (not on balance sheet)
aum['K5'] = 0

# L5 = Due to Affiliates
# From Operating Expense Schedule: ending balance = -52 (meaning Due FROM affiliates of 52.014169)
# Balance Sheet shows "Due from Affiliates" = 52.014169 as an ASSET
# So Due to Affiliates = 0 (it's actually due FROM, not TO)
# But the OpEx ending = -52 which means the fund is owed money
# For the AUM Sources, Due to Affiliates should be 0 if the fund is owed money
aum['L5'] = 0

# M5 = Legal Expenses Payable = 0
aum['M5'] = 0

# N5 = Professional Expenses Payable = 0
aum['N5'] = 0

# O5 = Redemption Payable = 1080911.221081 (from Balance Sheet)
aum['O5'] = 1080911.221081

# P5 = Subscription Received In Advance = 0 (not on balance sheet)
aum['P5'] = 0

# U5 = Unadjusted AUM = Total Assets - Short PV Cost - Short PV UGL
# = 4260097.731571 - 2308.03 - 49383.05447 = 4208406.647101
aum['U5'] = 4208406.647101

print("AUM Sources row 5 (Trend USD) populated")

# --- Row 7: XCOF Trend ETH ---
# E7 = Net NAV = 381.38998911
aum['E7'] = 381.38998911

# K7 = Administration Expenses Payable = 0
aum['K7'] = 0

# L7 = Due to Affiliates = 0 (OpEx ending = 0)
aum['L7'] = 0

# M7 = Legal Expenses Payable = 0
aum['M7'] = 0

# N7 = Professional Expenses Payable = 0
aum['N7'] = 0

# O7 = Redemption Payable = 0
aum['O7'] = 0

# P7 = Subscription Received In Advance = 14.927337 (from Balance Sheet)
aum['P7'] = 14.927337

# U7 = Unadjusted AUM = Total Assets - Short PV Cost - Short PV UGL
# = 415.643315 - 15.398052 - 3.809559 = 396.435704
aum['U7'] = 396.435704

print("AUM Sources row 7 (Trend ETH) populated")

# --- Row 8: XCOF Trend SOL ---
# E8 = Net NAV = 16637.23425336
aum['E8'] = 16637.23425336

# K8 = Administration Expenses Payable = 0
aum['K8'] = 0

# L8 = Due to Affiliates = 0 (OpEx = "No data found")
aum['L8'] = 0

# M8 = Legal Expenses Payable = 0
aum['M8'] = 0

# N8 = Professional Expenses Payable = 0
aum['N8'] = 0

# O8 = Redemption Payable = 0
aum['O8'] = 0

# P8 = Subscription Received In Advance = 201.093698 (from Balance Sheet)
aum['P8'] = 201.093698

# U8 = Unadjusted AUM = Total Assets - Short PV Cost - Short PV UGL
# = 17683.933771 - 670.601463 - 158.756334 = 16854.575974
aum['U8'] = 16854.575974

print("AUM Sources row 8 (Trend SOL) populated")

# ============================================================
# 3. AUM SOURCES - Movement table P20-P32 (NAV Amounts)
# ============================================================
# Only populate where we have NAV package data

# Row 20: Raphael Guilleminot, Trend USD/USDC, Redemption
# From Detailed Equity Schedule AA17 = -1073817.59258252 (negative = redemption)
# The Q column already has -1085765 (transfer amount, negative for redemption)
# P should show the NAV amount (also negative for redemption to match Q sign convention)
aum.cell(row=20, column=16).value = -1073817.59258252

# Row 27: Daniel Delgado, From Trend USD, Swap
# From Detailed Equity Schedule AA9 = -7093.62704576
aum.cell(row=27, column=16).value = -7093.62704576

# Row 28: Daniel Delgado, Trend BTC, Swap (receiving side)
# From Trend USD package: the swap converted 7000 USDC to 0.10505061 BTC
# The NAV amount in BTC terms = 0.10505061 (same as transfer since it's a swap)
# But we don't have the Trend BTC package to confirm - skip for now

# Row 30: A.Sik Consulting, Trend ETH, Subscription
# Sub Received In Advance on ETH Balance Sheet = 14.927337
# This matches the transfer amount (14.92733684), so NAV = transfer for unprocessed sub
# Leave blank since it's not yet processed into NAV

# Row 31: A.Sik Consulting, Trend SOL, Subscription
# Sub Received In Advance on SOL Balance Sheet = 201.093698
# Same logic - leave blank since not yet processed

# Rows 21-26, 28-29, 32: DH BTC and Trend BTC movements - no package available
# Leave blank

print("AUM Sources P20, P27 populated (Trend USD movements)")
print("P21-P26, P28-P32 left blank (DH BTC / Trend BTC packages not available)")

# ============================================================
# SAVE
# ============================================================
wb.save(out_path)
print(f"\nSaved to: {out_path}")
