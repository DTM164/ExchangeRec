import openpyxl, shutil, sys, os
from copy import copy
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

src = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202601 XCOF Management Fees.xlsx"
dst = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\202602 XCOF Management Fees.xlsx"

shutil.copy2(src, dst)
print(f"Copied Jan file to: {os.path.basename(dst)}")

wb = openpyxl.load_workbook(dst)
ws = wb['MIF payable']

# Feb Management Fee Payable amounts (from Trial Balance ending balances)
mgmt_fees = {
    2: -383.12985198,    # XCOF Original (USD) - AcctId 1996
    3: -0.45793835,      # XCOF DH BTC (BTC) - AcctId 2279
    4: -4121.64446775,   # XCOF Trend USD (USD) - AcctId 2658
    5: -0.28662048,      # XCOF Trend BTC (BTC) - AcctId 3054
    6: -0.11837837,      # XCOF Trend ETH (ETH) - AcctId 3157
    7: -8.7930045,       # XCOF Trend SOL (SOL) - AcctId 3055
}

for row, bal in mgmt_fees.items():
    ws.cell(row=row, column=8).value = bal

# Performance Fee Payable - blank for non-quarter months (Feb is not quarter end)
for row in range(8, 14):
    ws.cell(row=row, column=8).value = None

# Fireblocks payment descriptions - update "January 2026" to "February 2026"
# and set amounts to absolute values of the payable balances
payment_data = {
    16: {"desc": "Payment of XCOF Original Management Fees as at February 2026",
         "fund": "XCOF Original", "amount": abs(mgmt_fees[2]), "ccy": "USDT"},
    17: {"desc": "Payment of XCOF DH BTC Management Fees as at February 2026",
         "fund": "XCOF DH BTC", "amount": abs(mgmt_fees[3]), "ccy": "BTC"},
    18: {"desc": "Payment of XCOF Trend USD Management Fees as at February 2026",
         "fund": "XCOF Trend USD", "amount": abs(mgmt_fees[4]), "ccy": "USDT"},
    19: {"desc": "Payment of XCOF Trend BTC Management Fees as at February 2026",
         "fund": "XCOF Trend BTC", "amount": abs(mgmt_fees[5]), "ccy": "BTC"},
    20: {"desc": "Payment of XCOF Trend ETH Management Fees as at February 2026",
         "fund": "XCOF Trend ETH", "amount": abs(mgmt_fees[6]), "ccy": "ETH"},
    21: {"desc": "Payment of XCOF Trend SOL Management Fees as at February 2026",
         "fund": "XCOF Trend SOL", "amount": abs(mgmt_fees[7]), "ccy": "SOL"},
}

for row, data in payment_data.items():
    ws.cell(row=row, column=1).value = data["desc"]
    ws.cell(row=row, column=6).value = data["fund"]
    ws.cell(row=row, column=7).value = data["amount"]
    ws.cell(row=row, column=8).value = data["ccy"]

    # Clear tracking columns (left side: C9-C13)
    for c in range(9, 14):
        ws.cell(row=row, column=c).value = None

    # Right side duplicate (C15-C22) - same fund/amount/ccy, clear tracking
    ws.cell(row=row, column=15).value = data["fund"]
    ws.cell(row=row, column=16).value = data["amount"]
    ws.cell(row=row, column=17).value = data["ccy"]
    for c in range(18, 23):
        ws.cell(row=row, column=c).value = None

# Clear summary/totals rows (24-27) - these had Jan tracking data
for row in range(23, 28):
    for c in range(9, 14):
        ws.cell(row=row, column=c).value = None

# Update totals formulas (keep same structure as Jan)
ws.cell(row=24, column=4).value = "=G19+G17"       # BTC total from Trend BTC + DH BTC
ws.cell(row=24, column=7).value = "=G16+G18"       # USDT total from Original + Trend USD
ws.cell(row=25, column=4).value = "=G19/D24"       # Trend BTC share
ws.cell(row=25, column=7).value = "=G17+G19"       # Total BTC
ws.cell(row=26, column=4).value = "=1-D25"         # DH BTC share
ws.cell(row=26, column=7).value = "=G20"           # ETH
ws.cell(row=27, column=7).value = "=G21"           # SOL

wb.save(dst)
wb.close()

print(f"\nFeb file created: {dst}")
print(f"\nVerifying contents...")

wb2 = openpyxl.load_workbook(dst, data_only=False)
ws2 = wb2['MIF payable']
print(f"\n{'='*100}")
print("202602 XCOF Management Fees.xlsx - MIF payable")
print(f"{'='*100}")
for r in range(1, ws2.max_row + 1):
    vals = []
    for c in range(1, ws2.max_column + 1):
        v = ws2.cell(row=r, column=c).value
        if v is not None:
            vals.append(f"C{c}={v}")
    if vals:
        print(f"  Row {r}: {vals}")

wb2.close()
print("\nDone.")
