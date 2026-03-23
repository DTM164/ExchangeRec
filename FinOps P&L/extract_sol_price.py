import openpyxl, os, zipfile, tempfile, shutil, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

print("SOL price from Trend SOL NAV package (PV By Exchange)")
print("=" * 80)

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip') or 'Trend SOL' not in f:
        continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"sol_{f.replace(' ', '_').replace('.zip','')}")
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
            if fn.lower().endswith('.xlsx') and 'crypto' in fn.lower() and 'notebook' in fn.lower():
                wb = openpyxl.load_workbook(os.path.join(root, fn), data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    if 'portfolio valuation by exchange' in sn.lower():
                        ws = wb[sn]
                        for r in range(6, 40):
                            c2 = ws.cell(row=r, column=2).value
                            c3 = ws.cell(row=r, column=3).value
                            c7 = ws.cell(row=r, column=7).value
                            if c2:
                                print(f"  Row {r}: {c2} | {c3} | Price={c7}")
                        break
                wb.close()

    shutil.rmtree(extract_dir, ignore_errors=True)


print("\n\nCross-check: USD/SOL from Original USD fund")
print("=" * 80)

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip') or 'Original' not in f:
        continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"orig_{f.replace(' ', '_').replace('.zip','')}")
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
            if fn.lower().endswith('.xlsx') and 'crypto' in fn.lower() and 'notebook' in fn.lower():
                wb = openpyxl.load_workbook(os.path.join(root, fn), data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    if 'portfolio valuation by exchange' in sn.lower():
                        ws = wb[sn]
                        for r in range(6, 100):
                            c2 = ws.cell(row=r, column=2).value
                            c3 = ws.cell(row=r, column=3).value
                            c7 = ws.cell(row=r, column=7).value
                            if c2 and c3:
                                c2l = str(c2).lower()
                                if any(k in c2l for k in ['bitcoin', 'btc', 'ethereum', 'eth', 'solana', 'sol']):
                                    print(f"  Row {r}: {c2} | {c3} | Price={c7}")
                        break
                wb.close()

    shutil.rmtree(extract_dir, ignore_errors=True)


print("\n\nJan comparison: prices from Jan NAV packages")
print("=" * 80)

jan_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan"
for f in sorted(os.listdir(jan_dir)):
    if not f.endswith('.zip') or 'Original' not in f:
        continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"jan_{f.replace(' ', '_').replace('.zip','')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    with zipfile.ZipFile(os.path.join(jan_dir, f), 'r') as z:
        try:
            z.extractall(extract_dir, pwd=pwd.encode())
        except:
            z.extractall(extract_dir)

    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith('.xlsx') and 'crypto' in fn.lower() and 'notebook' in fn.lower():
                wb = openpyxl.load_workbook(os.path.join(root, fn), data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    if 'portfolio valuation by exchange' in sn.lower():
                        ws = wb[sn]
                        for r in range(6, 100):
                            c2 = ws.cell(row=r, column=2).value
                            c3 = ws.cell(row=r, column=3).value
                            c7 = ws.cell(row=r, column=7).value
                            if c2 and c3:
                                c2l = str(c2).lower()
                                if any(k in c2l for k in ['bitcoin', 'btc', 'ethereum', 'eth', 'solana', 'sol']):
                                    print(f"  Row {r}: {c2} | {c3} | Price={c7}")
                        break
                wb.close()

    shutil.rmtree(extract_dir, ignore_errors=True)

print("\nDone.")
