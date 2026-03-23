"""Check what January had in K-P (liability line items) and the movement table below."""

import openpyxl

jan_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\01 Jan\Crypto Notebook 2026 FINAL.xlsx"
feb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v3_20260302_1747.xlsx"

jan = openpyxl.load_workbook(jan_path, data_only=True)
feb = openpyxl.load_workbook(feb_path, data_only=True)

jaum = jan['AUM Sources']
faum = feb['AUM Sources']

col_map = {
    9: 'I (Mgmt Fee)',
    10: 'J (Perf Fee)',
    11: 'K (Admin Exp Pay)',
    12: 'L (Due to Affiliates)',
    13: 'M (Legal Exp Pay)',
    14: 'N (Prof Exp Pay)',
    15: 'O (Redemption Pay)',
    16: 'P (Sub Received)',
    17: 'Q (Other Liab Total)',
    18: 'R (Net Adjustments)',
    5: 'E (Net NAV)',
    6: 'F (Nav Net Calc)',
    7: 'G (Checker)',
    21: 'U (Unadj AUM)',
}

fund_names = {3: 'XCOF Original', 4: 'XCOF DH BTC', 5: 'XCOF Trend USD',
              6: 'XCOF Trend BTC', 7: 'XCOF Trend ETH', 8: 'XCOF Trend SOL'}

print("=" * 80)
print("JANUARY - AUM Sources rows 3-8 (calculated values)")
print("=" * 80)
for r in range(3, 9):
    print(f"\n  Row {r}: {fund_names.get(r, '?')}")
    for c, label in sorted(col_map.items()):
        v = jaum.cell(row=r, column=c).value
        if v is not None and v != '' and v != 0:
            print(f"    {label}: {v}")

print("\n" + "=" * 80)
print("FEBRUARY - AUM Sources rows 3-8 (calculated values)")
print("=" * 80)
for r in range(3, 9):
    print(f"\n  Row {r}: {fund_names.get(r, '?')}")
    for c, label in sorted(col_map.items()):
        v = faum.cell(row=r, column=c).value
        if v is not None and v != '' and v != 0:
            print(f"    {label}: {v}")

# Movement table below (rows 18+)
print("\n" + "=" * 80)
print("JANUARY - Movement table (rows 18-35)")
print("=" * 80)
for r in range(18, 36):
    row_data = {}
    for c in range(1, 22):
        v = jaum.cell(row=r, column=c).value
        if v is not None:
            letter = chr(64 + c) if c <= 26 else f"C{c}"
            row_data[letter] = v
    if row_data:
        print(f"  Row {r}: {row_data}")

print("\n" + "=" * 80)
print("FEBRUARY - Movement table (rows 18-35)")
print("=" * 80)
for r in range(18, 36):
    row_data = {}
    for c in range(1, 22):
        v = faum.cell(row=r, column=c).value
        if v is not None:
            letter = chr(64 + c) if c <= 26 else f"C{c}"
            row_data[letter] = v
    if row_data:
        print(f"  Row {r}: {row_data}")

jan.close()
feb.close()

# Fees Summary comparison
print("\n" + "=" * 80)
print("FEES SUMMARY - January stored Account Statement values (NEGATIVE)")
print("=" * 80)
jan2 = openpyxl.load_workbook(jan_path)
jfs = jan2['Fees Summary']
for r in range(2, 8):
    a = jfs.cell(row=r, column=1).value
    c = jfs.cell(row=r, column=3).value
    d = jfs.cell(row=r, column=4).value
    print(f"  {a}: Mgmt={c}, Perf={d}")
jan2.close()

print("\nFEES SUMMARY - February now uses BS Payable values (POSITIVE)")
feb2 = openpyxl.load_workbook(feb_path)
ffs = feb2['Fees Summary']
for r in range(2, 8):
    a = ffs.cell(row=r, column=1).value
    c = ffs.cell(row=r, column=3).value
    d = ffs.cell(row=r, column=4).value
    print(f"  {a}: Mgmt={c}, Perf={d}")
feb2.close()
