"""Verify the Excel output has correct adjustments and zeroed variances"""
from openpyxl import load_workbook

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_202501_v3.xlsx'
wb = load_workbook(path)

print("="*80)
print("VERIFICATION: Quantity Walk January 2025")
print("="*80)

# 1. Check Adjustments_Summary
print("\n1. ADJUSTMENTS_SUMMARY TAB")
print("-" * 60)
ws_adj = wb['Adjustments_Summary']
print(f"Headers: ", end="")
for c in range(1, 6):
    val = ws_adj.cell(row=1, column=c).value
    print(f"{val:20}", end=" | ")
print()
print("-" * 100)
for r in range(2, 10):
    acct = ws_adj.cell(row=r, column=1).value
    if not acct:
        break
    asset = ws_adj.cell(row=r, column=2).value
    var_qty = ws_adj.cell(row=r, column=3).value or 0
    adj_qty = ws_adj.cell(row=r, column=4).value or 0
    exp = str(ws_adj.cell(row=r, column=5).value or '')[:35]
    print(f"{acct:20} | {asset:6} | Var: {var_qty:>12.4f} | Adj: {adj_qty:>12.4f} | {exp}")

# 2. Check Variances tab
print("\n2. VARIANCES TAB (should be nearly empty or show 'No significant variances')")
print("-" * 60)
ws_var = wb['Variances']
cell_a1 = ws_var.cell(row=1, column=1).value
if cell_a1 == "No significant variances - all reconciled!":
    print("SUCCESS: All variances are zeroed out!")
else:
    print(f"Headers in Variances tab:")
    headers = []
    for c in range(1, 15):
        val = ws_var.cell(row=1, column=c).value
        if val:
            headers.append(val)
    print(headers)
    print(f"\nRows with remaining variance:")
    for r in range(2, 15):
        acct = ws_var.cell(row=r, column=1).value
        if not acct:
            break
        # Find Variance_Qty column
        var_col = None
        for c, h in enumerate(headers, 1):
            if h == 'Variance_Qty':
                var_col = c
                break
        if var_col:
            var_qty = ws_var.cell(row=r, column=var_col).value or 0
            asset = ws_var.cell(row=r, column=2).value
            print(f"  {acct:20} | {asset:6} | Variance: {var_qty:>12.6f}")

# 3. Check Full_Detail formulas
print("\n3. FULL_DETAIL TAB - Formula Check")
print("-" * 60)
ws_detail = wb['Full_Detail']
print("Sample row 2 formulas:")
for c in [11, 12, 13, 15, 17]:  # K=Adjustment, L=Total_Activity, M=Expected, O=Variance, Q=Variance_USD
    header = ws_detail.cell(row=1, column=c).value
    formula = str(ws_detail.cell(row=2, column=c).value or '')[:60]
    print(f"  {header}: {formula}")

# 4. Check Total_Entitlement tab
print("\n4. TOTAL_ENTITLEMENT TAB - Variance Summary")
print("-" * 60)
ws_total = wb['Total_Entitlement']
# Find column indices
headers = [ws_total.cell(row=1, column=c).value for c in range(1, 20)]
var_col = headers.index('Variance_Qty') + 1 if 'Variance_Qty' in headers else None
adj_col = headers.index('Adjustment') + 1 if 'Adjustment' in headers else None
print(f"Headers: {headers[:12]}")
if var_col:
    print(f"\nRows with non-zero variance after adjustment:")
    count = 0
    for r in range(2, 50):
        acct = ws_total.cell(row=r, column=1).value
        if not acct:
            break
        var_qty = ws_total.cell(row=r, column=var_col).value or 0
        adj_qty = ws_total.cell(row=r, column=adj_col).value if adj_col else 0
        if abs(var_qty) > 0.0001:
            asset = ws_total.cell(row=r, column=2).value
            print(f"  {acct:25} | {asset:6} | Adj: {adj_qty:>12.4f} | Var: {var_qty:>12.6f}")
            count += 1
    if count == 0:
        print("  SUCCESS: All variances are zeroed out!")
    else:
        print(f"  WARNING: {count} rows still have non-zero variance")

print("\n" + "="*80)
print("VERIFICATION COMPLETE")
print("="*80)
