import openpyxl, os, shutil
from datetime import datetime

src_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb"

# Find latest version
files = [f for f in os.listdir(src_dir) if f.startswith("Crypto Notebook 2026 - Feb FINAL") and f.endswith(".xlsx") and not f.startswith("~$")]
files.sort(key=lambda f: os.path.getmtime(os.path.join(src_dir, f)), reverse=True)
latest = files[0]
src_path = os.path.join(src_dir, latest)
print(f"Source: {latest}")

# Read current Fees Summary values before changing
wb = openpyxl.load_workbook(src_path)
fs = wb['Fees Summary']
print("\n=== Current Fees Summary ===")
for r in range(2, 9):
    a = fs.cell(row=r, column=1).value
    c = fs.cell(row=r, column=3).value
    d = fs.cell(row=r, column=4).value
    print(f"  Row {r}: A={a}, C(Mgmt)={c}, D(Perf)={d}")

# Read current AUM Sources I/J formulas to verify they pull from Fees Summary
aum = wb['AUM Sources']
print("\n=== AUM Sources I/J formulas ===")
for r in range(3, 9):
    i_val = aum.cell(row=r, column=9).value
    j_val = aum.cell(row=r, column=10).value
    print(f"  Row {r}: I={repr(i_val)[:100]}, J={repr(j_val)[:100]}")

wb.close()

# Now create new version and fix
ts = datetime.now().strftime("%Y%m%d_%H%M")
out_name = f"Crypto Notebook 2026 - Feb FINAL_v3_{ts}.xlsx"
out_path = os.path.join(src_dir, out_name)
shutil.copy2(src_path, out_path)
print(f"\nNew version: {out_name}")

wb = openpyxl.load_workbook(out_path)
fs = wb['Fees Summary']

# Fix: Use Balance Sheet Payable amounts instead of Account Statement period fees

# Row 4: XCOF Trend USD
fs['C4'] = 4121.644468     # BS Management Fee Payable
fs['D4'] = 4068.619416     # BS Performance/Incentive Fee Payable
print("\nFixed Trend USD (row 4): C4=4121.644468, D4=4068.619416")

# Row 6: XCOF Trend ETH
fs['C6'] = 0.118378        # BS Management Fee Payable
# D6 stays 0 - no Performance Fee Payable on BS
print("Fixed Trend ETH (row 6): C6=0.118378, D6=0 (no change)")

# Row 7: XCOF Trend SOL
fs['C7'] = 8.793005        # BS Management Fee Payable
fs['D7'] = 7.454551        # BS Performance/Incentive Fee Payable
print("Fixed Trend SOL (row 7): C7=8.793005, D7=7.454551")

wb.save(out_path)
print(f"\nSaved: {out_path}")

# Verify by re-reading and manually computing G for each fund
wb2 = openpyxl.load_workbook(out_path)
aum2 = wb2['AUM Sources']
fs2 = wb2['Fees Summary']

print("\n=== Verification: Manual G calculation ===")
fund_rows = {
    'XCOF Trend USD': (5, 4),
    'XCOF Trend ETH': (7, 6),
    'XCOF Trend SOL': (8, 7),
}

for fund_name, (aum_row, fs_row) in fund_rows.items():
    E = aum2.cell(row=aum_row, column=5).value or 0   # Net NAV
    U = aum2.cell(row=aum_row, column=21).value or 0   # Unadj AUM
    I = fs2.cell(row=fs_row, column=3).value or 0      # Mgmt Fee (now BS payable)
    J = fs2.cell(row=fs_row, column=4).value or 0      # Perf Fee (now BS payable)
    K = aum2.cell(row=aum_row, column=11).value or 0
    L = aum2.cell(row=aum_row, column=12).value or 0
    M = aum2.cell(row=aum_row, column=13).value or 0
    N = aum2.cell(row=aum_row, column=14).value or 0
    O = aum2.cell(row=aum_row, column=15).value or 0
    P = aum2.cell(row=aum_row, column=16).value or 0
    Q = K + L + M + N + O + P
    R = I + J + Q
    F = U - R
    G = F - E
    print(f"  {fund_name}: E={E}, U={U}")
    print(f"    I(Mgmt)={I}, J(Perf)={J}, Q(OtherLiab)={Q}, R={R}")
    print(f"    F(Calc Net)={F:.6f}, G(Diff)={G:.6f}")

wb2.close()
