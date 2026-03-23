import openpyxl, os, tempfile

api_dir = os.path.join(tempfile.gettempdir(), "nav_api_data")
dh_dir = os.path.join(tempfile.gettempdir(), "nav_dh_updated")

def read_balance_file(path, label):
    print(f"\n{'='*80}")
    print(f"  {label}: {os.path.basename(path)}")
    print(f"{'='*80}")
    wb = openpyxl.load_workbook(path, data_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        print(f"\n  --- Sheet: {sn} (max_row={ws.max_row}, max_col={ws.max_column}) ---")
        for r in range(1, min(ws.max_row + 1, 80)):
            vals = []
            for c in range(1, min(ws.max_column + 1, 20)):
                v = ws.cell(row=r, column=c).value
                if v is not None:
                    vals.append(f"C{c}={v}")
            if vals:
                print(f"    Row {r}: {' | '.join(vals)}")

# Read all API balance files
for fn in sorted(os.listdir(api_dir)):
    if fn.endswith('.xlsx'):
        read_balance_file(os.path.join(api_dir, fn), fn.replace('_Balances_02282026.xlsx', ''))

print("\n\n" + "#"*80)
print("UPDATED DH BTC CONSOLIDATED REPORT")
print("#"*80)

dh_file = os.path.join(dh_dir, "Consolidated Financials_XCOF Diamond_20260228 (1).XLSX")
wb = openpyxl.load_workbook(dh_file, data_only=True)
print(f"Sheets: {wb.sheetnames}")

for sn in wb.sheetnames:
    ws = wb[sn]
    print(f"\n{'='*60}")
    print(f"  Sheet: {sn} (max_row={ws.max_row}, max_col={ws.max_column})")
    print(f"{'='*60}")
    max_rows = 60 if sn != 'Detailed Equity Schedule' else 40
    for r in range(1, min(ws.max_row + 1, max_rows)):
        vals = []
        max_c = min(ws.max_column + 1, 12)
        for c in range(1, max_c):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"    Row {r}: {' | '.join(vals)}")

print("\nDone.")
