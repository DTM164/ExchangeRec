import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip') or 'DH BTC' not in f:
        continue

    print(f"Package: {f}")
    extract_dir = os.path.join(tempfile.gettempdir(), f"art_{f.replace(' ', '_').replace('.zip','')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    with zipfile.ZipFile(os.path.join(nav_dir, f), 'r') as z:
        try:
            z.extractall(extract_dir, pwd=pwd.encode())
        except:
            z.extractall(extract_dir)

    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if not fn.lower().endswith(('.xlsx', '.xlsm')):
                continue
            fp = os.path.join(root, fn)
            print(f"\n  File: {fn}")
            wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
            print(f"  Sheets: {wb.sheetnames}")

            for sn in wb.sheetnames:
                ws = wb[sn]
                for r in range(1, ws.max_row + 1):
                    for c in range(1, min(ws.max_column + 1, 20)):
                        v = ws.cell(row=r, column=c).value
                        if v is not None:
                            vs = str(v).lower()
                            if 'artisan' in vs or '15.635' in vs or '-15.63' in vs:
                                row_vals = []
                                for cc in range(1, min(ws.max_column + 1, 15)):
                                    cv = ws.cell(row=r, column=cc).value
                                    if cv is not None:
                                        row_vals.append(f"C{cc}={cv}")
                                col_letter = openpyxl.utils.get_column_letter(c)
                                print(f"\n  >>> FOUND in sheet [{sn}], Row {r}, Col {c} ({col_letter})")
                                print(f"      Cell {col_letter}{r} = {v}")
                                print(f"      Full row: {row_vals}")
                                break
                    else:
                        continue
                    break

            wb.close()

    shutil.rmtree(extract_dir, ignore_errors=True)

print("\n\nAlso checking the rec file...")
rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"
wb = openpyxl.load_workbook(rec_path, data_only=True)
for sn in wb.sheetnames:
    ws = wb[sn]
    for r in range(1, ws.max_row + 1):
        for c in range(1, min(ws.max_column + 1, 25)):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vs = str(v)
                if 'Artisan' in vs or 'artisan' in vs or '15.635' in vs or '-15.63501' in vs:
                    row_vals = []
                    for cc in range(1, min(ws.max_column + 1, 20)):
                        cv = ws.cell(row=r, column=cc).value
                        if cv is not None:
                            col_l = openpyxl.utils.get_column_letter(cc)
                            row_vals.append(f"{col_l}{r}={cv}")
                    print(f"\n  >>> FOUND in rec file sheet [{sn}], Row {r}")
                    print(f"      Full row: {row_vals}")
wb.close()

print("\nDone.")
