import openpyxl, os, zipfile, tempfile, shutil

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
wb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v7_20260303_1229.xlsx"
pwd = "ab$rxoIfJq"

RED_ROWS = {
    52:  {"acct": "XCOF BINANCE Original_Galevan USDT",  "fund": "XCOF Original",  "ccy": "USDT", "pkg_key": "Original USD",  "nav_acct": "Galevan",  "nav_exchange": "Binance"},
    91:  {"acct": "XCOF DERIBIT XCOF_DH_BTC BTC",        "fund": "XCOF DH BTC",    "ccy": "BTC",  "pkg_key": "DH BTC",        "nav_acct": "DH_BTC_SUB_NEW",  "nav_exchange": "Deribit"},
    114: {"acct": "XCOF BINANCE Trend USDT",              "fund": "XCOF Trend USD", "ccy": "USDT", "pkg_key": "Trend USD",     "nav_acct": "Trend_USD",  "nav_exchange": "Binance"},
    137: {"acct": "XCOF BINANCE Trend_BTC USDT",          "fund": "XCOF Trend BTC", "ccy": "USDT", "pkg_key": "Trend BTC",     "nav_acct": "Trend_BTC",  "nav_exchange": "Binance"},
    147: {"acct": "XCOF BINANCE Trend_ETH USDT",          "fund": "XCOF Trend ETH", "ccy": "USDT", "pkg_key": "Trend ETH",     "nav_acct": "Trend_ETH",  "nav_exchange": "Binance"},
    157: {"acct": "XCOF BINANCE Trend_SOL USDT",          "fund": "XCOF Trend SOL", "ccy": "USDT", "pkg_key": "Trend SOL",     "nav_acct": "Trend_SOL",  "nav_exchange": "Binance"},
}

print("=" * 100)
print("STEP 1: Read current portal values for 6 red rows")
print("=" * 100)

wb = openpyxl.load_workbook(wb_path, data_only=True)
portal_tab = None
for sn in wb.sheetnames:
    if 'portal' in sn.lower():
        portal_tab = sn
        break
ws = wb[portal_tab]

portal_data = {}
for row_num, info in RED_ROWS.items():
    m_val = ws.cell(row=row_num, column=13).value
    n_val = ws.cell(row=row_num, column=14).value
    h_val = ws.cell(row=row_num, column=8).value
    portal_data[row_num] = {"M": m_val, "N": n_val, "H": h_val}
    print(f"\nRow {row_num}: {info['acct']}")
    print(f"  H (Portal Bal): {h_val}")
    print(f"  M (NAV bal):    {m_val}")
    print(f"  N (NAV LCY):    {n_val}")

wb.close()

print("\n\n" + "=" * 100)
print("STEP 2: Extract NAV Crypto Notebook data for each fund")
print("=" * 100)

nav_data = {}

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue
    
    fund_label = f.replace('.zip', '')
    
    matched_row = None
    for row_num, info in RED_ROWS.items():
        if info['pkg_key'] in fund_label:
            matched_row = row_num
            break
    
    if matched_row is None:
        continue
    
    info = RED_ROWS[matched_row]
    print(f"\n--- Package: {f} -> Row {matched_row} ({info['acct']}) ---")
    
    extract_dir = os.path.join(tempfile.gettempdir(), f"nav_recon_{fund_label.replace(' ', '_')}")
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
    
    crypto_nb_file = None
    for root, dirs, files in os.walk(extract_dir):
        for fn in files:
            if fn.lower().endswith(('.xlsx', '.xlsm')):
                bn = fn.lower()
                if 'crypto' in bn and 'notebook' in bn:
                    crypto_nb_file = os.path.join(root, fn)
    
    if not crypto_nb_file:
        print("  ** No Crypto Notebook file found **")
        continue
    
    nav_wb = openpyxl.load_workbook(crypto_nb_file, data_only=True)
    
    recon_sheet = nav_wb.sheetnames[0]
    pv_sheet = nav_wb.sheetnames[1]
    
    print(f"  Recon sheet: {recon_sheet}")
    print(f"  PV sheet:    {pv_sheet}")
    
    ws_recon = nav_wb[recon_sheet]
    ws_pv = nav_wb[pv_sheet]
    
    target_ccy = info['ccy']
    target_exchange = info['nav_exchange']
    target_acct = info['nav_acct']
    
    recon_position = None
    for r in range(7, ws_recon.max_row + 1):
        exchange = ws_recon.cell(row=r, column=1).value
        acct = ws_recon.cell(row=r, column=2).value
        ccy = ws_recon.cell(row=r, column=3).value
        nav_qty = ws_recon.cell(row=r, column=4).value
        
        if exchange is None or ccy is None:
            continue
        
        exchange_s = str(exchange).strip()
        acct_s = str(acct).strip() if acct else ""
        ccy_s = str(ccy).strip()
        
        if target_exchange.lower() in exchange_s.lower() and ccy_s == target_ccy:
            if target_acct.lower().replace('_', ' ') in acct_s.lower().replace('_', ' ') or \
               target_acct.lower().replace('_', '') in acct_s.lower().replace('_', ''):
                recon_position = nav_qty
                print(f"  Recon match: Row {r} | {exchange_s} | {acct_s} | {ccy_s} | NAV Qty = {nav_qty}")
    
    if recon_position is None:
        print(f"  ** Recon: searching broader for {target_exchange} + {target_ccy} **")
        candidates = []
        for r in range(7, ws_recon.max_row + 1):
            exchange = ws_recon.cell(row=r, column=1).value
            acct = ws_recon.cell(row=r, column=2).value
            ccy = ws_recon.cell(row=r, column=3).value
            nav_qty = ws_recon.cell(row=r, column=4).value
            if exchange and ccy:
                if target_exchange.lower() in str(exchange).lower() and str(ccy).strip() == target_ccy:
                    candidates.append((r, str(exchange).strip(), str(acct).strip() if acct else "", str(ccy).strip(), nav_qty))
        for c in candidates:
            print(f"    Candidate Row {c[0]}: {c[1]} | {c[2]} | {c[3]} | Qty={c[4]}")
    
    pv_position = None
    pv_market_value = None
    
    header_row = 6
    for r in range(7, ws_pv.max_row + 1):
        col_a = ws_pv.cell(row=r, column=1).value
        col_b = ws_pv.cell(row=r, column=2).value
        col_d = ws_pv.cell(row=r, column=4).value
        col_g = ws_pv.cell(row=r, column=7).value
        col_i = ws_pv.cell(row=r, column=9).value
        
        if col_a is None and col_d and str(col_d).strip() == "SUB TOTAL":
            continue
        
        if col_a is None:
            continue
        
        col_a_s = str(col_a).strip()
        col_b_s = str(col_b).strip() if col_b else ""
        col_d_s = str(col_d).strip() if col_d else ""
        
        if target_exchange.lower() in col_a_s.lower():
            if col_d_s == target_ccy:
                if target_acct.lower().replace('_', ' ') in col_b_s.lower().replace('_', ' ') or \
                   target_acct.lower().replace('_', '') in col_b_s.lower().replace('_', ''):
                    security = ws_pv.cell(row=r, column=3).value
                    sec_type = ws_pv.cell(row=r, column=6).value
                    if sec_type and "CASH" in str(sec_type):
                        pv_position = col_g
                        pv_market_value = col_i
                        print(f"  PV match (CASH): Row {r} | {col_a_s} | {col_b_s} | {security} | {col_d_s} | G={col_g} | I={col_i}")
    
    if matched_row == 91:
        print(f"\n  ** DH BTC Deribit: Looking at SUB TOTAL for all Deribit DH_BTC_SUB_NEW positions **")
        for r in range(7, ws_pv.max_row + 1):
            col_b = ws_pv.cell(row=r, column=2).value
            col_d = ws_pv.cell(row=r, column=4).value
            col_i = ws_pv.cell(row=r, column=9).value
            
            if col_b and "DH_BTC_SUB_NEW" in str(col_b):
                col_a = ws_pv.cell(row=r, column=1).value
                col_g = ws_pv.cell(row=r, column=7).value
                security = ws_pv.cell(row=r, column=3).value
                print(f"    Row {r}: {col_a} | {col_b} | {security} | D={ws_pv.cell(row=r, column=4).value} | G={col_g} | I={col_i}")
            
            if col_d and str(col_d).strip() == "SUB TOTAL":
                prev_row = r - 1
                while prev_row >= 7:
                    pb = ws_pv.cell(row=prev_row, column=2).value
                    if pb and "DH_BTC_SUB_NEW" in str(pb):
                        pv_market_value = col_i
                        print(f"    >> SUB TOTAL for DH_BTC_SUB_NEW: I = {col_i}")
                        break
                    elif pb and str(pb).strip():
                        break
                    prev_row -= 1
    
    if matched_row in [114, 137, 147, 157]:
        print(f"\n  ** Searching Recon Summary for aggregate {target_exchange} {target_ccy} across all sub-accounts **")
        total_ccy_position = 0
        found_any = False
        for r in range(7, ws_recon.max_row + 1):
            exchange = ws_recon.cell(row=r, column=1).value
            ccy = ws_recon.cell(row=r, column=3).value
            nav_qty = ws_recon.cell(row=r, column=4).value
            
            if exchange and ccy:
                if target_exchange.lower() in str(exchange).lower() and str(ccy).strip() == target_ccy:
                    acct = ws_recon.cell(row=r, column=2).value
                    print(f"    Row {r}: {exchange} | {acct} | {ccy} | Qty={nav_qty}")
                    if nav_qty is not None:
                        total_ccy_position += float(nav_qty)
                        found_any = True
        
        if found_any:
            recon_position = total_ccy_position
            print(f"    >> TOTAL {target_exchange} {target_ccy} position = {total_ccy_position}")
    
    nav_data[matched_row] = {
        "recon_position": recon_position,
        "pv_position": pv_position,
        "pv_market_value": pv_market_value,
    }
    
    nav_wb.close()
    shutil.rmtree(extract_dir, ignore_errors=True)

print("\n\n" + "=" * 100)
print("STEP 3: COMPARISON - Current Portal M/N vs NAV Crypto Notebook")
print("=" * 100)

for row_num in sorted(RED_ROWS.keys()):
    info = RED_ROWS[row_num]
    p = portal_data.get(row_num, {})
    n = nav_data.get(row_num, {})
    
    print(f"\n{'='*80}")
    print(f"Row {row_num}: {info['acct']}")
    print(f"{'='*80}")
    print(f"  Portal Balance (H):     {p.get('H')}")
    print(f"  Current NAV bal (M):    {p.get('M')}")
    print(f"  Current NAV LCY (N):    {p.get('N')}")
    print(f"  NAV Recon Position:     {n.get('recon_position')}")
    print(f"  NAV PV Position (G):    {n.get('pv_position')}")
    print(f"  NAV PV Mkt Val (I):     {n.get('pv_market_value')}")
    
    current_m = p.get('M')
    nav_pos = n.get('recon_position')
    
    if current_m is not None and nav_pos is not None:
        try:
            diff = float(nav_pos) - float(current_m)
            print(f"\n  >> M difference (NAV - current): {diff}")
            if abs(diff) > 0.01:
                print(f"  >> ** UPDATE NEEDED: M should be {nav_pos} **")
            else:
                print(f"  >> M matches NAV (diff = {diff})")
        except (ValueError, TypeError):
            print(f"  >> Could not compare")

print("\n\nDone.")
