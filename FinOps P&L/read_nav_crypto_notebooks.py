import openpyxl, os, zipfile, tempfile, shutil

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
pwd = "ab$rxoIfJq"

print("=== NAV PACKAGES IN FEB ===")
for f in sorted(os.listdir(nav_dir)):
    print(f"  {f}")

# Map fund names to accounts we care about
target_accounts = {
    "XCOF Original":  {"account": "XCOF BINANCE Original_Galevan USDT", "search": ["binance", "galevan"], "currency": "USDT"},
    "XCOF DH BTC":    {"account": "XCOF DERIBIT XCOF_DH_BTC BTC", "search": ["deribit"], "currency": "BTC"},
    "XCOF Trend USD":  {"account": "XCOF BINANCE Trend USDT", "search": ["binance", "trend"], "currency": "USDT"},
    "XCOF Trend BTC":  {"account": "XCOF BINANCE Trend_BTC USDT", "search": ["binance", "trend_btc", "trend btc"], "currency": "USDT"},
    "XCOF Trend ETH":  {"account": "XCOF BINANCE Trend_ETH USDT", "search": ["binance", "trend_eth", "trend eth"], "currency": "USDT"},
    "XCOF Trend SOL":  {"account": "XCOF BINANCE Trend_SOL USDT", "search": ["binance", "trend_sol", "trend sol"], "currency": "USDT"},
}

# For each NAV package, find and read the crypto notebook second tab
for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue
    
    fund_label = f.replace('.zip', '')
    print(f"\n{'='*100}")
    print(f"  PACKAGE: {f}")
    print(f"{'='*100}")
    
    extract_dir = os.path.join(tempfile.gettempdir(), f"nav_pkg_{fund_label.replace(' ', '_')}")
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
            
            xlsx_files = [n for n in z.namelist() if n.lower().endswith(('.xlsx', '.xlsm'))]
            print(f"  Excel files in package:")
            for xf in xlsx_files:
                print(f"    {xf}")
    except Exception as e:
        print(f"  ERROR extracting: {e}")
        continue
    
    # Find the main consolidated/NAV file (not investor reports)
    main_file = None
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith(('.xlsx', '.xlsm')):
                bn = fn.lower()
                if 'investor' in bn or 'shareholder' in bn:
                    continue
                if 'consolidated' in bn or 'xcof' in bn:
                    main_file = os.path.join(root, fn)
                    break
        if main_file:
            break
    
    if not main_file:
        for root, dirs, files in os.walk(extract_dir):
            for fn in files:
                if fn.lower().endswith(('.xlsx', '.xlsm')):
                    main_file = os.path.join(root, fn)
                    break
            if main_file:
                break
    
    if not main_file:
        print("  No Excel file found")
        continue
    
    print(f"\n  Main file: {os.path.basename(main_file)}")
    
    try:
        wb = openpyxl.load_workbook(main_file, data_only=True)
    except Exception as e:
        print(f"  ERROR loading: {e}")
        continue
    
    print(f"  Sheets: {wb.sheetnames}")
    
    # The "NAV Crypto Notebook" is typically the second tab
    if len(wb.sheetnames) < 2:
        print("  Only 1 sheet, skipping")
        continue
    
    # Try to find the crypto notebook tab
    crypto_tab = None
    for sn in wb.sheetnames:
        if 'crypto' in sn.lower() or 'notebook' in sn.lower() or 'nav crypto' in sn.lower():
            crypto_tab = sn
            break
    
    if not crypto_tab:
        crypto_tab = wb.sheetnames[1]  # default to second tab
    
    ws = wb[crypto_tab]
    print(f"\n  Crypto Notebook tab: '{crypto_tab}' (rows={ws.max_row}, cols={ws.max_column})")
    
    # Print headers
    print(f"\n  --- HEADERS ---")
    for r in range(1, min(6, ws.max_row + 1)):
        vals = []
        for c in range(1, min(ws.max_column + 1, 15)):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"Col{c}({chr(64+c)})={v}")
        if vals:
            print(f"    Row {r}: {' | '.join(vals)}")
    
    # Print ALL data rows so we can find Binance/Deribit entries
    print(f"\n  --- ALL DATA ROWS (looking for Binance/Deribit) ---")
    for r in range(2, ws.max_row + 1):
        row_text = ""
        for c in range(1, min(ws.max_column + 1, 15)):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                row_text += str(v) + " "
        
        row_lower = row_text.lower()
        if 'binance' in row_lower or 'deribit' in row_lower or 'exchange' in row_lower:
            vals = []
            for c in range(1, min(ws.max_column + 1, 15)):
                v = ws.cell(row=r, column=c).value
                if v is not None:
                    vals.append(f"Col{c}({chr(64+c)})={v}")
            print(f"    Row {r}: {' | '.join(vals)}")

print("\n\nDone.")
