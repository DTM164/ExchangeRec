import csv, os, tempfile, openpyxl

csv_path = r"C:\Users\DanPeterson\Downloads\eod-balance-sheet-line-items_20260304_092353.csv"

accounts_of_interest = {
    "XCOF DERIBIT XCOF_DH_BTC BTC": {"fund": "DH BTC", "nav_equity": 238.030180, "nav_wallet": 223.192071, "screenshot_20": 235.94, "currency": "BTC"},
    "XCOF BINANCE Trend USDT": {"fund": "Trend USD", "nav_equity": 561538.14, "nav_wallet": 582064.19, "screenshot_20": 580050.96, "currency": "USDT"},
    "XCOF BINANCE Original_Galevan USDT": {"fund": "Original", "nav_equity": 16435.50, "nav_wallet": None, "screenshot_20": 16798.08, "currency": "USDT"},
    "XCOF BINANCE Trend_BTC USDT": {"fund": "Trend BTC", "nav_equity": -516871.29, "nav_wallet": -466701.50, "screenshot_20": -476345, "currency": "USDT"},
    "XCOF BINANCE Trend_ETH USDT": {"fund": "Trend ETH", "nav_equity": None, "nav_wallet": -28303.47, "screenshot_20": -28626.4, "currency": "USDT"},
    "XCOF BINANCE Trend_SOL USDT": {"fund": "Trend SOL", "nav_equity": None, "nav_wallet": -56503.80, "screenshot_20": -57914.1, "currency": "USDT"},
}

with open(csv_path, 'r') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("=" * 120)
print("COMPARISON: 20:00 UTC SNAPSHOT vs 21:00 UTC REPORT vs NAV")
print("=" * 120)

for row in rows:
    acct_name = row.get('AccountName', '').strip()
    if acct_name in accounts_of_interest:
        info = accounts_of_interest[acct_name]
        balance = float(row['BalanceInBaseCurrency'])
        capture_ts = row.get('BalanceCaptureTimestamp', '')
        as_of = row.get('AsOfTimestamp', '')
        fund_name = row.get('FundName', '')
        sub_acct = row.get('SubAccount', '')

        print(f"\n{'*' * 100}")
        print(f"  ACCOUNT: {acct_name}")
        print(f"  Fund: {info['fund']} | SubAccount: {sub_acct} | Currency: {info['currency']}")
        print(f"  AsOf: {as_of} | Captured: {capture_ts}")
        print(f"{'*' * 100}")

        s20 = info['screenshot_20']
        nav_eq = info['nav_equity']
        nav_w = info['nav_wallet']

        print(f"\n  {'Source':<30} {'Balance':>20}  {'vs NAV':>15}")
        print(f"  {'-'*65}")
        print(f"  {'20:00 UTC (screenshot)':<30} {s20:>20.2f}")
        print(f"  {'21:00 UTC (this CSV)':<30} {balance:>20.6f}")
        if nav_w is not None:
            print(f"  {'NAV API Wallet':<30} {nav_w:>20.2f}")
        if nav_eq is not None:
            print(f"  {'NAV API Equity':<30} {nav_eq:>20.2f}")

        print(f"\n  GAPS:")
        if nav_eq is not None:
            gap_20_eq = s20 - nav_eq
            gap_21_eq = balance - nav_eq
            print(f"    20:00 vs NAV Equity: {gap_20_eq:>15.2f} {info['currency']}")
            print(f"    21:00 vs NAV Equity: {gap_21_eq:>15.2f} {info['currency']}  {'<< NARROWED' if abs(gap_21_eq) < abs(gap_20_eq) else '<< WIDENED'}")
        if nav_w is not None:
            gap_20_w = s20 - nav_w
            gap_21_w = balance - nav_w
            print(f"    20:00 vs NAV Wallet: {gap_20_w:>15.2f} {info['currency']}")
            print(f"    21:00 vs NAV Wallet: {gap_21_w:>15.2f} {info['currency']}  {'<< NARROWED' if abs(gap_21_w) < abs(gap_20_w) else '<< WIDENED'}")

        if nav_eq is not None and nav_w is not None:
            if abs(balance - nav_eq) < abs(balance - nav_w):
                print(f"\n    >> Portal at 21:00 is CLOSER to NAV EQUITY than NAV WALLET")
            else:
                print(f"\n    >> Portal at 21:00 is CLOSER to NAV WALLET than NAV EQUITY")

print("\n\n" + "=" * 120)
print("SUMMARY TABLE")
print("=" * 120)
print(f"  {'Account':<30} {'20:00 UTC':>15} {'21:00 UTC':>15} {'NAV Figure':>15} {'Gap @20':>12} {'Gap @21':>12} {'Improved?':>10}")
print(f"  {'-'*110}")

for row in rows:
    acct_name = row.get('AccountName', '').strip()
    if acct_name in accounts_of_interest:
        info = accounts_of_interest[acct_name]
        balance = float(row['BalanceInBaseCurrency'])
        s20 = info['screenshot_20']
        nav_ref = info['nav_equity'] if info['nav_equity'] is not None else info['nav_wallet']
        gap_20 = s20 - nav_ref
        gap_21 = balance - nav_ref
        improved = "YES" if abs(gap_21) < abs(gap_20) else "NO"
        short_name = info['fund'] + " " + info['currency']
        print(f"  {short_name:<30} {s20:>15.2f} {balance:>15.2f} {nav_ref:>15.2f} {gap_20:>12.2f} {gap_21:>12.2f} {improved:>10}")
