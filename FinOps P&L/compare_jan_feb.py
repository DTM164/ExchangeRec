import openpyxl

jan_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\01 Jan\Crypto Notebook 2026 FINAL.xlsx"
feb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v3_20260302_1747.xlsx"

jan = openpyxl.load_workbook(jan_path)
feb = openpyxl.load_workbook(feb_path)

# ============================================================
# 1. FEES SUMMARY - compare Jan vs Feb
# ============================================================
print("=" * 80)
print("FEES SUMMARY TAB - January")
print("=" * 80)
jfs = jan['Fees Summary']
# Headers first
print(f"  Headers: ", end="")
for c in range(1, 8):
    v = jfs.cell(row=1, column=c).value
    if v:
        print(f"C{c}={v}  ", end="")
print()

for r in range(2, 9):
    a = jfs.cell(row=r, column=1).value
    if not a:
        continue
    print(f"\n  Row {r}: {a}")
    for c in range(2, 8):
        hdr = jfs.cell(row=1, column=c).value
        val = jfs.cell(row=r, column=c).value
        if val is not None:
            print(f"    C{c} ({hdr}): {val}")

print("\n" + "=" * 80)
print("FEES SUMMARY TAB - February")
print("=" * 80)
ffs = feb['Fees Summary']
print(f"  Headers: ", end="")
for c in range(1, 8):
    v = ffs.cell(row=1, column=c).value
    if v:
        print(f"C{c}={v}  ", end="")
print()

for r in range(2, 9):
    a = ffs.cell(row=r, column=1).value
    if not a:
        continue
    print(f"\n  Row {r}: {a}")
    for c in range(2, 8):
        hdr = ffs.cell(row=1, column=c).value
        val = ffs.cell(row=r, column=c).value
        if val is not None:
            print(f"    C{c} ({hdr}): {val}")

# ============================================================
# 2. AUM SOURCES - compare Jan vs Feb (rows 3-8, all key columns)
# ============================================================
print("\n" + "=" * 80)
print("AUM SOURCES TAB - January (rows 3-8)")
print("=" * 80)
jaum = jan['AUM Sources']

# Print headers
print("  Headers: ", end="")
key_cols = [1, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21]
col_letters = ['A', 'E', 'F', 'G', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'U']
for i, c in enumerate(key_cols):
    hdr = jaum.cell(row=2, column=c).value
    print(f"{col_letters[i]}={hdr}  ", end="")
print()

for r in range(3, 9):
    a = jaum.cell(row=r, column=1).value
    if not a:
        continue
    print(f"\n  Row {r}: {a}")
    for i, c in enumerate(key_cols):
        val = jaum.cell(row=r, column=c).value
        if val is not None and col_letters[i] != 'A':
            hdr = jaum.cell(row=2, column=c).value or col_letters[i]
            print(f"    {col_letters[i]} ({hdr}): {repr(val)[:100]}")

print("\n" + "=" * 80)
print("AUM SOURCES TAB - February (rows 3-8)")
print("=" * 80)
faum = feb['AUM Sources']

for r in range(3, 9):
    a = faum.cell(row=r, column=1).value
    if not a:
        continue
    print(f"\n  Row {r}: {a}")
    for i, c in enumerate(key_cols):
        val = faum.cell(row=r, column=c).value
        if val is not None and col_letters[i] != 'A':
            hdr = faum.cell(row=2, column=c).value or col_letters[i]
            print(f"    {col_letters[i]} ({hdr}): {repr(val)[:100]}")

# ============================================================
# 3. AUM SOURCES - Check column headers row 1 and 2
# ============================================================
print("\n" + "=" * 80)
print("AUM SOURCES - Full header rows (Jan)")
print("=" * 80)
for c in range(1, 22):
    h1 = jaum.cell(row=1, column=c).value
    h2 = jaum.cell(row=2, column=c).value
    if h1 or h2:
        letter = chr(64 + c) if c <= 26 else f"C{c}"
        print(f"  {letter}: row1={h1}, row2={h2}")

jan.close()
feb.close()
