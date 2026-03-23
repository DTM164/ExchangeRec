import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

rec_path = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\02 Feb\Crypto Notebook 2026 - Feb FINAL_v8_20260304_1018.xlsx"

wb = openpyxl.load_workbook(rec_path, data_only=True)

print("=" * 100)
print("XBTO Portal tab - ALL rows with BTC/ETH/SOL in any column")
print("=" * 100)

ws = wb['XBTO Portal']
headers = {}
for c in range(1, 20):
    v = ws.cell(row=8, column=c).value
    if v:
        headers[c] = str(v).replace('\n', ' ').strip()
print(f"Headers (row 8): {headers}")

btc_rates = set()
eth_rates = set()
sol_rates = set()

for r in range(9, ws.max_row + 1):
    row_vals = {}
    for c in range(1, 15):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            row_vals[c] = v

    row_str = str(row_vals).upper()
    if 'BTC' in row_str or 'ETH' in row_str or 'SOL' in row_str:
        ccy = ws.cell(row=r, column=9).value
        conv_rate = ws.cell(row=r, column=10).value
        bal = ws.cell(row=r, column=8).value
        bal_usd = ws.cell(row=r, column=11).value
        name = ws.cell(row=r, column=5).value
        fund = ws.cell(row=r, column=6).value

        if ccy and str(ccy).strip() in ('BTC', 'ETH', 'SOL') and conv_rate:
            print(f"  Row {r}: Fund={fund} | {name} | Bal={bal} | Ccy={ccy} | ConvRate={conv_rate} | BalUSD={bal_usd}")
            if str(ccy).strip() == 'BTC':
                btc_rates.add(conv_rate)
            elif str(ccy).strip() == 'ETH':
                eth_rates.add(conv_rate)
            elif str(ccy).strip() == 'SOL':
                sol_rates.add(conv_rate)

        elif ccy and str(ccy).strip() in ('BTC', 'ETH', 'SOL'):
            if bal and bal_usd and bal != 0:
                implied = bal_usd / bal
                print(f"  Row {r}: Fund={fund} | {name} | Bal={bal} | Ccy={ccy} | ConvRate=EMPTY | BalUSD={bal_usd} | IMPLIED={implied:.2f}")
                if str(ccy).strip() == 'BTC':
                    btc_rates.add(implied)
                elif str(ccy).strip() == 'ETH':
                    eth_rates.add(implied)
                elif str(ccy).strip() == 'SOL':
                    sol_rates.add(implied)

print(f"\n\nUnique BTC rates found: {sorted(btc_rates)}")
print(f"Unique ETH rates found: {sorted(eth_rates)}")
print(f"Unique SOL rates found: {sorted(sol_rates)}")


print(f"\n\n{'='*100}")
print("Check tab - look for prices")
print("=" * 100)
if 'Check' in wb.sheetnames:
    ws2 = wb['Check']
    for r in range(1, min(ws2.max_row + 1, 30)):
        vals = []
        for c in range(1, 15):
            v = ws2.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {vals}")


print(f"\n\n{'='*100}")
print("AUM Sources tab - look for prices")
print("=" * 100)
if 'AUM Sources' in wb.sheetnames:
    ws3 = wb['AUM Sources']
    for r in range(1, min(ws3.max_row + 1, 30)):
        vals = []
        for c in range(1, 15):
            v = ws3.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            row_str = str(vals).lower()
            if any(k in row_str for k in ['price', 'rate', 'btc', 'eth', 'sol', 'bitcoin', 'ethereum', 'solana']):
                print(f"  Row {r}: {vals}")

    print("\n  First 15 rows:")
    for r in range(1, min(ws3.max_row + 1, 16)):
        vals = []
        for c in range(1, 15):
            v = ws3.cell(row=r, column=c).value
            if v is not None:
                vals.append(f"C{c}={v}")
        if vals:
            print(f"  Row {r}: {vals}")

wb.close()
print("\nDone.")
