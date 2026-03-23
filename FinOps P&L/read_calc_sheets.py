import openpyxl, os, tempfile

api_dir = os.path.join(tempfile.gettempdir(), "nav_api_data")

def read_calc(path, label):
    print(f"\n{'='*80}")
    print(f"  {label}")
    print(f"{'='*80}")
    wb = openpyxl.load_workbook(path, data_only=True)
    if 'Calculation' in wb.sheetnames:
        ws = wb['Calculation']
        for r in range(1, ws.max_row + 1):
            vals = []
            for c in range(1, min(ws.max_column + 1, 10)):
                v = ws.cell(row=r, column=c).value
                if v is not None:
                    vals.append(f"C{c}={v}")
            if vals:
                print(f"  Row {r}: {' | '.join(vals)}")
    else:
        print("  No Calculation sheet found")

# DH BTC
read_calc(os.path.join(api_dir, "XCOF Diamond_Balances_02282026.xlsx"), "DH BTC - Calculation Sheet")

# Trend USD
read_calc(os.path.join(api_dir, "XCOF Trend_Balances_02282026.xlsx"), "Trend USD - Calculation Sheet")

# Trend BTC
read_calc(os.path.join(api_dir, "XCOFTrend BTC_Balances_02282026.xlsx"), "Trend BTC - Calculation Sheet")

# Trend ETH
read_calc(os.path.join(api_dir, "XCOFTrend ETH_Balances_02282026.xlsx"), "Trend ETH - Calculation Sheet")

# Trend SOL
read_calc(os.path.join(api_dir, "XCOFTrend SOL_Balances_02282026.xlsx"), "Trend SOL - Calculation Sheet")

# Also get DH BTC Deribit details specifically
print("\n" + "#"*80)
print("DH BTC - DERIBIT SPECIFIC ROWS (full detail)")
print("#"*80)
dh_file = os.path.join(api_dir, "XCOF Diamond_Balances_02282026.xlsx")
wb = openpyxl.load_workbook(dh_file, data_only=True)
ws = wb[wb.sheetnames[0]]
for r in range(1, ws.max_row + 1):
    exchange = ws.cell(row=r, column=1).value
    if exchange and 'deribit' in str(exchange).lower():
        row_data = {}
        for c in range(1, ws.max_column + 1):
            h = ws.cell(row=1, column=c).value
            v = ws.cell(row=r, column=c).value
            if v is not None and h:
                row_data[h.strip()] = v
        print(f"\n  Row {r}:")
        for k, v in row_data.items():
            print(f"    {k}: {v}")
