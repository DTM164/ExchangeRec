import pandas as pd
import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

files = [
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz', '212393'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1735689600_1746057599_212391_0.csv.gz', '212391'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz', '212390'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz', '212389'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212388_0.csv.gz', '212388'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz', '212392'),
]

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

for path, fid in files:
    print(f"{'='*80}")
    print(f"FILE: {fid} | {path.split(chr(92))[-1]}")
    print(f"{'='*80}")
    try:
        df = pd.read_csv(path, compression='gzip')
        if len(df) == 0:
            print("  EMPTY FILE\n")
            continue
        df['time'] = pd.to_datetime(df['time'])
        print(f"  Rows: {len(df)}")
        print(f"  Date range: {df['time'].min()} to {df['time'].max()}")
        print(f"  Actions: {dict(df['action_desc'].value_counts())}")

        # Detect asset from change_amount
        sample = df['change_amount'].dropna().iloc[0] if len(df) > 0 else ""
        asset = "UNKNOWN"
        if 'ROCK' in str(sample): asset = "ROCK"
        elif 'USDT' in str(sample): asset = "USDT"
        elif 'GT' in str(sample): asset = "GT"
        elif 'BTC' in str(sample): asset = "BTC"
        elif 'ETH' in str(sample): asset = "ETH"
        else:
            for s in df['change_amount'].dropna().head(20):
                txt = str(s)
                for tok in ['ROCK','USDT','GT','BTC','ETH','DOGE','SOL','XRP']:
                    if tok in txt:
                        asset = tok
                        break
                if asset != "UNKNOWN": break
        print(f"  Asset: {asset}")

        # For ROCK/USDT, show totals
        if asset in ('ROCK', 'USDT'):
            buys = df[df['action_desc'] == 'Buy']
            sells = df[df['action_desc'] == 'Sell']
            fees = df[df['action_desc'] == 'Trading Fees']
            transfers = df[df['action_desc'] == 'Subaccount Transfer']
            other = df[~df['action_desc'].isin(['Buy','Sell','Trading Fees','Subaccount Transfer'])]

            if len(buys) > 0:
                buys_amt = buys['change_amount'].apply(parse_amt).sum()
                print(f"  Buys: {len(buys)} rows, total: {buys_amt:,.4f} {asset}")
            if len(sells) > 0:
                sells_amt = sells['change_amount'].apply(parse_amt).abs().sum()
                print(f"  Sells: {len(sells)} rows, total: {sells_amt:,.4f} {asset}")
            if len(fees) > 0:
                fees_amt = fees['change_amount'].apply(parse_amt).sum()
                print(f"  Fees: {len(fees)} rows, total: {fees_amt:,.6f} {asset}")
            if len(transfers) > 0:
                xfer_amt = transfers['change_amount'].apply(parse_amt).sum()
                print(f"  Transfers: {len(transfers)} rows, total: {xfer_amt:,.4f} {asset}")
            if len(other) > 0:
                print(f"  Other actions: {dict(other['action_desc'].value_counts())}")

            # Show first and last rows
            print(f"  First row: {df.iloc[-1]['time']} | {df.iloc[-1]['change_amount']} | {df.iloc[-1]['amount']}")
            print(f"  Last row:  {df.iloc[0]['time']} | {df.iloc[0]['change_amount']} | {df.iloc[0]['amount']}")
        else:
            print(f"  ** NOT ROCK/USDT - will be excluded **")
            print(f"  Sample change_amount: {df['change_amount'].head(3).tolist()}")
    except Exception as e:
        print(f"  ERROR: {e}")
    print()
