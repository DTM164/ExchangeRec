"""Read full DH BTC Feb 2026 Account Statement to see how redemptions impact AUM."""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
zip_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_XCOF DH BTC_NavPortalPackage.zip"

extract_dir = os.path.join(tempfile.gettempdir(), "dhbtc_feb26_full")
if os.path.exists(extract_dir):
    shutil.rmtree(extract_dir)
os.makedirs(extract_dir)

with zipfile.ZipFile(zip_path, 'r') as z:
    try:
        z.extractall(extract_dir, pwd=pwd.encode())
    except RuntimeError:
        z.extractall(extract_dir)

for root, dirs, files in os.walk(extract_dir):
    for f in files:
        if f.startswith('~$'):
            continue
        fp = os.path.join(root, f)
        print(f"\n{'='*100}")
        print(f"FILE: {f}")
        print(f"{'='*100}")

        if not f.lower().endswith(('.xlsx', '.xlsm')):
            continue

        try:
            wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
            for sn in wb.sheetnames:
                ws = wb[sn]
                print(f"\n  --- Sheet: {sn} ---")

                if 'account statement' in sn.lower():
                    print("  (FULL DUMP - every row)")
                    for r in range(1, 60):
                        vals = []
                        for c in range(1, 10):
                            v = ws.cell(row=r, column=c).value
                            if v is not None:
                                vals.append(f"C{c}={v}")
                        if vals:
                            print(f"    Row {r}: {vals}")

                elif 'capital roll' in sn.lower() or 'investor' in sn.lower():
                    print("  (FULL DUMP)")
                    for r in range(1, 30):
                        vals = []
                        for c in range(1, 20):
                            v = ws.cell(row=r, column=c).value
                            if v is not None:
                                vals.append(f"C{c}={v}")
                        if vals:
                            print(f"    Row {r}: {vals}")

                elif 'balance' in sn.lower() or 'detailed' in sn.lower():
                    print("  (FULL DUMP)")
                    for r in range(1, 80):
                        vals = []
                        for c in range(1, 15):
                            v = ws.cell(row=r, column=c).value
                            if v is not None:
                                vals.append(f"C{c}={v}")
                        if vals:
                            print(f"    Row {r}: {vals}")

                else:
                    for r in range(1, 10):
                        vals = []
                        for c in range(1, 10):
                            v = ws.cell(row=r, column=c).value
                            if v is not None:
                                vals.append(f"C{c}={v}")
                        if vals:
                            print(f"    Row {r}: {vals}")
                    print(f"    ... (showing first 9 rows only)")

            wb.close()
        except Exception as e:
            print(f"  ERROR: {e}")

shutil.rmtree(extract_dir, ignore_errors=True)
print("\nDone.")
