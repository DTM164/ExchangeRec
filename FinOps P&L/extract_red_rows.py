import openpyxl

wb_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v7_20260303_1229.xlsx"
wb = openpyxl.load_workbook(wb_path, data_only=True)

portal_tab = None
for sn in wb.sheetnames:
    if 'portal' in sn.lower():
        portal_tab = sn
        break

ws = wb[portal_tab]

print("=== ALL RED-HIGHLIGHTED ROWS (Binance/Deribit with variance > $50) ===\n")

red_rows = []
for r in range(9, ws.max_row + 1):
    c5 = ws.cell(row=r, column=5).value
    if c5 is None:
        continue
    c5s = str(c5).strip().upper()
    if not ('BINANCE' in c5s or 'DERIBIT' in c5s):
        continue
    
    col_p = ws.cell(row=r, column=16).value  # Difference (Tokens)
    col_q = ws.cell(row=r, column=17).value  # Diff in USD
    
    has_big_variance = False
    if col_q is not None:
        try:
            if abs(float(col_q)) > 50:
                has_big_variance = True
        except (ValueError, TypeError):
            pass
    
    if has_big_variance:
        red_rows.append(r)
        print(f"Row {r}: {ws.cell(row=r, column=5).value}")
        print(f"  Fund:       {ws.cell(row=r, column=6).value}")
        print(f"  Bal Ccy:    {ws.cell(row=r, column=8).value}")
        print(f"  Currency:   {ws.cell(row=r, column=9).value}")
        print(f"  NAV bal:    {ws.cell(row=r, column=13).value}")
        print(f"  NAV LCY:    {ws.cell(row=r, column=14).value}")
        print(f"  Diff Tok:   {col_p}")
        print(f"  Diff USD:   {col_q}")
        print()

print(f"Total red rows: {len(red_rows)}")
print(f"Row numbers: {red_rows}")
