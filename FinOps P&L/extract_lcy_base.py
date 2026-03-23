import openpyxl, os, zipfile, tempfile, shutil

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
pwd = "ab$rxoIfJq"

TREND_FUNDS = {
    "Trend USD": {"pkg_key": "Trend USD", "ccy": "USDT", "exchange": "Binance", "row": 114},
    "Trend BTC": {"pkg_key": "Trend BTC", "ccy": "USDT", "exchange": "Binance", "row": 137},
    "Trend ETH": {"pkg_key": "Trend ETH", "ccy": "USDT", "exchange": "Binance", "row": 147},
    "Trend SOL": {"pkg_key": "Trend SOL", "ccy": "USDT", "exchange": "Binance", "row": 157},
}

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue

    fund_label = f.replace('.zip', '')
    matched = None
    for name, info in TREND_FUNDS.items():
        if info['pkg_key'] in fund_label:
            matched = name
            break
    if matched is None:
        continue

    info = TREND_FUNDS[matched]
    print(f"\n{'='*80}")
    print(f"Package: {f} -> {matched} (Row {info['row']})")
    print(f"{'='*80}")

    extract_dir = os.path.join(tempfile.gettempdir(), f"lcy_{fund_label.replace(' ', '_')}")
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
        print(f"  ERROR: {e}")
        continue

    crypto_nb_file = None
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith(('.xlsx', '.xlsm')):
                bn = fn.lower()
                if 'crypto' in bn and 'notebook' in bn:
                    crypto_nb_file = os.path.join(root, fn)

    if not crypto_nb_file:
        print("  No Crypto Notebook found")
        continue

    nav_wb = openpyxl.load_workbook(crypto_nb_file, data_only=True)
    print(f"  Sheets: {nav_wb.sheetnames}")

    pv_sheet = nav_wb.sheetnames[1]
    ws_pv = nav_wb[pv_sheet]

    print(f"\n  --- {pv_sheet} headers (row 6) ---")
    for c in range(1, 15):
        print(f"    Col {c}: {ws_pv.cell(row=6, column=c).value}")

    print(f"\n  --- All Binance rows with USDT ---")
    binance_usdt_mkt_val_total = 0
    binance_usdt_position_total = 0
    found = False

    for r in range(7, ws_pv.max_row + 1):
        col_a = ws_pv.cell(row=r, column=1).value
        if col_a is None:
            col_d = ws_pv.cell(row=r, column=4).value
            if col_d and "SUB TOTAL" in str(col_d).strip():
                col_i = ws_pv.cell(row=r, column=9).value
                col_g = ws_pv.cell(row=r, column=7).value
                print(f"    Row {r}: [SUB TOTAL] G={col_g} I={col_i}")
            continue

        col_a_s = str(col_a).strip()
        col_d = ws_pv.cell(row=r, column=4).value
        col_d_s = str(col_d).strip() if col_d else ""

        if 'binance' in col_a_s.lower() and col_d_s == 'USDT':
            col_b = ws_pv.cell(row=r, column=2).value
            col_c = ws_pv.cell(row=r, column=3).value
            col_f = ws_pv.cell(row=r, column=6).value
            col_g = ws_pv.cell(row=r, column=7).value
            col_i = ws_pv.cell(row=r, column=9).value
            print(f"    Row {r}: {col_a_s} | {col_b} | {col_c} | {col_d_s} | Type={col_f} | G={col_g} | I={col_i}")
            if col_i is not None:
                try:
                    binance_usdt_mkt_val_total += float(col_i)
                    found = True
                except (ValueError, TypeError):
                    pass
            if col_g is not None:
                try:
                    binance_usdt_position_total += float(col_g)
                except (ValueError, TypeError):
                    pass

    print(f"\n  ** Binance USDT aggregate from PV By Account **")
    print(f"     Total Position (G sum): {binance_usdt_position_total}")
    print(f"     Total Mkt Val Base (I sum): {binance_usdt_mkt_val_total}")

    if len(nav_wb.sheetnames) >= 4:
        pve_sheet = nav_wb.sheetnames[3]
        ws_pve = nav_wb[pve_sheet]
        print(f"\n  --- {pve_sheet} headers (row 6) ---")
        for c in range(1, 12):
            print(f"    Col {c}: {ws_pve.cell(row=6, column=c).value}")

        print(f"\n  --- All Binance rows in {pve_sheet} ---")
        for r in range(7, ws_pve.max_row + 1):
            col_a = ws_pve.cell(row=r, column=1).value
            if col_a and 'binance' in str(col_a).strip().lower():
                vals = [ws_pve.cell(row=r, column=c).value for c in range(1, 12)]
                print(f"    Row {r}: {vals}")

    nav_wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)

print("\nDone.")
