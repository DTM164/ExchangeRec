import openpyxl, os, zipfile, tempfile, shutil

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
pwd = "ab$rxoIfJq"

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue

    fund_label = f.replace('.zip', '')
    print(f"\n{'='*100}")
    print(f"PACKAGE: {f}")
    print(f"{'='*100}")

    extract_dir = os.path.join(tempfile.gettempdir(), f"acct_{fund_label.replace(' ', '_')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    zip_path = os.path.join(nav_dir, f)
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            try:
                z.extractall(extract_dir, pwd=pwd.encode())
            except RuntimeError:
                z.extractall(extract_dir)
    except Exception as e:
        print(f"  ERROR extracting: {e}")
        continue

    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith(('.xlsx', '.xlsm')):
                bn = fn.lower()
                if 'account' in bn and 'statement' in bn:
                    fp = os.path.join(root, fn)
                    print(f"\n  FILE: {fn}")
                    try:
                        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
                        print(f"  Sheets: {wb.sheetnames}")
                        
                        for sn in wb.sheetnames:
                            ws = wb[sn]
                            print(f"\n  --- Sheet: {sn} ---")
                            for r in range(1, min(ws.max_row + 1, 40)):
                                vals = []
                                for c in range(1, 15):
                                    v = ws.cell(row=r, column=c).value
                                    if v is not None:
                                        vals.append(f"C{c}={v}")
                                if vals:
                                    print(f"    Row {r}: {vals}")
                        wb.close()
                    except Exception as e:
                        print(f"  ERROR reading: {e}")

    shutil.rmtree(extract_dir, ignore_errors=True)

print("\nDone.")
