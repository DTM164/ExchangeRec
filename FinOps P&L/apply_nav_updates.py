import openpyxl, shutil, os, re
from datetime import datetime

src_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v7_20260303_1229.xlsx"

now = datetime.now().strftime("%Y%m%d_%H%M")
dst_name = f"Crypto Notebook 2026 - Feb FINAL_v8_{now}.xlsx"
dst_dir = os.path.dirname(src_path)
dst_path = os.path.join(dst_dir, dst_name)

print(f"Source: {os.path.basename(src_path)}")
print(f"Output: {dst_name}")

shutil.copy2(src_path, dst_path)
print("Copied source to new version.")

wb = openpyxl.load_workbook(dst_path)
portal_tab = None
for sn in wb.sheetnames:
    if 'portal' in sn.lower():
        portal_tab = sn
        break

ws = wb[portal_tab]
print(f"\nWorking on sheet: {portal_tab}")

UPDATES = {
    114: {
        "acct": "XCOF BINANCE Trend USDT",
        "M": 561539.762560841,
        "N": 561539.762560837,
    },
    137: {
        "acct": "XCOF BINANCE Trend_BTC USDT",
        "M": -516779.317459992,
        "N": None,
    },
    147: {
        "acct": "XCOF BINANCE Trend_ETH USDT",
        "M": -31444.0422135697,
        "N": None,
    },
    157: {
        "acct": "XCOF BINANCE Trend_SOL USDT",
        "M": -62426.6675758082,
        "N": None,
    },
}

print("\n" + "=" * 80)
print("APPLYING UPDATES (Column M=13, Column N=14)")
print("=" * 80)

for row_num, upd in UPDATES.items():
    acct_cell = ws.cell(row=row_num, column=5).value
    print(f"\nRow {row_num}: {acct_cell}")

    old_m = ws.cell(row=row_num, column=13).value
    new_m = upd["M"]
    print(f"  M: {old_m} -> {new_m}")
    ws.cell(row=row_num, column=13, value=new_m)

    if upd["N"] is not None:
        old_n = ws.cell(row=row_num, column=14).value
        new_n = upd["N"]
        print(f"  N: {old_n} -> {new_n}")
        ws.cell(row=row_num, column=14, value=new_n)
    else:
        print(f"  N: unchanged ({ws.cell(row=row_num, column=14).value})")

wb.save(dst_path)
wb.close()
print(f"\nSaved: {dst_path}")

print("\n" + "=" * 80)
print("VERIFICATION - Re-read updated file")
print("=" * 80)

wb2 = openpyxl.load_workbook(dst_path, data_only=True)
ws2 = wb2[portal_tab]

for row_num in sorted(UPDATES.keys()):
    m_val = ws2.cell(row=row_num, column=13).value
    n_val = ws2.cell(row=row_num, column=14).value
    h_val = ws2.cell(row=row_num, column=8).value
    acct = ws2.cell(row=row_num, column=5).value
    print(f"\nRow {row_num}: {acct}")
    print(f"  H (Portal Bal): {h_val}")
    print(f"  M (NAV bal):    {m_val}")
    print(f"  N (NAV LCY):    {n_val}")

wb2.close()

print("\n\nOriginal file preserved:")
print(f"  {os.path.basename(src_path)}")
print(f"Updated file saved as:")
print(f"  {dst_name}")
