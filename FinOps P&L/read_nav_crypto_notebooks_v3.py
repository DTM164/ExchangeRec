import openpyxl, os, zipfile, tempfile, shutil

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
pwd = "ab$rxoIfJq"

packages = sorted(os.listdir(nav_dir))

for f in packages:
    if not f.endswith('.zip'):
        continue
    
    fund_label = f.replace('.zip', '')
    print(f"\n{'='*100}")
    print(f"  PACKAGE: {f}")
    print(f"{'='*100}")
    
    extract_dir = os.path.join(tempfile.gettempdir(), f"nav_cn3_{fund_label.replace(' ', '_')}")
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
    
    # Find file with BOTH "crypto" AND "notebook" in the name
    crypto_nb_file = None
    all_files = []
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith(('.xlsx', '.xlsm')):
                all_files.append(os.path.join(root, fn))
                bn = fn.lower()
                if 'crypto' in bn and 'notebook' in bn:
                    crypto_nb_file = os.path.join(root, fn)
    
    print(f"  All xlsx files:")
    for af in all_files:
        print(f"    {os.path.basename(af)}")
    
    if not crypto_nb_file:
        print("  ** No 'Crypto Notebook' file found **")
        continue
    
    print(f"\n  >> NAV Crypto Notebook: {os.path.basename(crypto_nb_file)}")
    
    wb = openpyxl.load_workbook(crypto_nb_file, data_only=True)
    print(f"  Sheets: {wb.sheetnames}")
    
    # Dan says the second tab is the one with the data
    for idx, sn in enumerate(wb.sheetnames):
        ws = wb[sn]
        print(f"\n  --- Sheet #{idx+1}: '{sn}' (rows={ws.max_row}, cols={ws.max_column}) ---")
        
        # Print all rows
        for r in range(1, min(ws.max_row + 1, 100)):
            vals = []
            for c in range(1, min(ws.max_column + 1, 15)):
                v = ws.cell(row=r, column=c).value
                if v is not None:
                    col_letter = chr(64 + c) if c <= 26 else f"C{c}"
                    vals.append(f"{col_letter}={v}")
            if vals:
                print(f"    Row {r}: {' | '.join(vals)}")

print("\n\nDone.")
