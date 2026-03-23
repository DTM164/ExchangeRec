import openpyxl, os, tempfile

api_dir = os.path.join(tempfile.gettempdir(), "nav_api_data")

def read_balances(path, label):
    print(f"\n{'='*80}")
    print(f"  {label}")
    print(f"{'='*80}")
    wb = openpyxl.load_workbook(path, data_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        headers = {}
        for c in range(1, ws.max_column + 1):
            h = ws.cell(row=1, column=c).value
            if h:
                headers[c] = h.strip()

        print(f"\n  Sheet: {sn} | Headers: {list(headers.values())}")
        print(f"  {'-'*70}")

        for r in range(2, ws.max_row + 1):
            exchange = ws.cell(row=r, column=1).value
            acct = ws.cell(row=r, column=2).value
            acct_type = ws.cell(row=r, column=3).value
            symbol = ws.cell(row=r, column=7).value
            wallet = ws.cell(row=r, column=9).value
            equity = ws.cell(row=r, column=11).value
            unrealized = ws.cell(row=r, column=13).value
            mkt_price = ws.cell(row=r, column=14).value

            if symbol and str(symbol).strip():
                print(f"  Row {r}: Exchange={exchange} | AcctType={acct_type} | "
                      f"Symbol={symbol} | Wallet={wallet} | Equity={equity} | "
                      f"Unrealized={unrealized} | MktPrice={mkt_price}")

# DH BTC - focus on Deribit
print("\n" + "#"*80)
print("1. DH BTC (XCOF Diamond) - DERIBIT POSITIONS")
print("#"*80)
dh_file = os.path.join(api_dir, "XCOF Diamond_Balances_02282026.xlsx")
read_balances(dh_file, "XCOF Diamond (DH BTC)")

# Trend USD - focus on Binance USDT
print("\n" + "#"*80)
print("2. TREND USD - BINANCE USDT POSITIONS")
print("#"*80)
trend_usd_file = os.path.join(api_dir, "XCOF Trend_Balances_02282026.xlsx")
read_balances(trend_usd_file, "XCOF Trend USD")

# Trend BTC
print("\n" + "#"*80)
print("3. TREND BTC - ALL POSITIONS")
print("#"*80)
trend_btc_file = os.path.join(api_dir, "XCOFTrend BTC_Balances_02282026.xlsx")
read_balances(trend_btc_file, "XCOF Trend BTC")
