"""Map BS Subscription Received In Advance to specific investors, and print all DES investors."""

import os, tempfile, openpyxl

tmp = tempfile.gettempdir()

funds = {
    'DH BTC': {
        'path': os.path.join(tmp, 'nav_package_dh_btc', '202602 XCOF Diamond.XLSX'),
        'zip': '20260228_XCOF DH BTC_NavPortalPackage.zip',
    },
    'Trend USD': {
        'path': os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX'),
        'zip': '20260228_XCOF Trend USD_NavPortalPackage.zip',
    },
    'Trend ETH': {
        'path': os.path.join(tmp, 'nav_package_trend_eth', '20260228 XCOFTrend-ETH.XLSX'),
        'zip': '20260228_XCOF Trend ETH_NavPortalPackage.zip',
    },
    'Trend SOL': {
        'path': os.path.join(tmp, 'nav_package_trend_sol', '20260228 XCOFTrend-SOL.XLSX'),
        'zip': '20260228_XCOF Trend SOL_NavPortalPackage.zip',
    },
}

for fund_name, info in funds.items():
    wb = openpyxl.load_workbook(info['path'])
    print("=" * 90)
    print(f"FUND: {fund_name}")
    print(f"FILE: {os.path.basename(info['path'])}")
    print(f"SOURCE ZIP: {info['zip']}")
    print("=" * 90)

    # --- Balance Sheet: Subscription Received In Advance & Redemption Payable ---
    bs = wb['Balance Sheet']
    print("\n  BALANCE SHEET LIABILITIES:")
    for r in range(6, 30):
        acct = str(bs.cell(row=r, column=3).value or '')
        val = bs.cell(row=r, column=4).value
        if val and val != 0 and ('Subscription' in acct or 'Redemption' in acct):
            print(f"    {acct} = {val}")

    # --- DES: All investors with additions and redemptions ---
    des = wb['Detailed Equity Schedule']

    # Read headers
    headers = {}
    for c in range(1, 40):
        h = des.cell(row=7, column=c).value
        if h:
            headers[c] = str(h).strip()

    print(f"\n  DES HEADERS (row 7):")
    for c, h in sorted(headers.items()):
        print(f"    Col {c}: {h}")

    print(f"\n  DES INVESTORS (all rows with data):")
    for r in range(8, 60):
        name = des.cell(row=r, column=2).value
        if not name:
            continue
        if 'Total' in str(name):
            # Print total row
            row_vals = []
            for c in sorted(headers.keys()):
                v = des.cell(row=r, column=c).value
                if v and v != 0:
                    row_vals.append(f"{headers[c]}={v}")
            print(f"    [{name}] {', '.join(row_vals)}")
            continue

        row_vals = []
        for c in sorted(headers.keys()):
            v = des.cell(row=r, column=c).value
            if v and v != 0:
                row_vals.append(f"{headers[c]}={v}")
        print(f"    {name}: {', '.join(row_vals)}")

    wb.close()
    print()

# Summary mapping
print("\n" + "=" * 90)
print("MAPPING: Screenshot amounts vs BS 'Subscription Received In Advance'")
print("=" * 90)
print("""
From screenshot:
  Lagodivilla      | DH BTC    | BTC | 24.409230    | Subscription
  Sidhart Wahi     | DH BTC    | BTC |  1.000       | Subscription
  A.Sik Consulting | Trend ETH | ETH | 14.92733684  | Subscription
  A.Sik Consulting | Trend SOL | SOL |201.09365278  | Subscription
  Daniel Delgado   | Trend BTC | BTC |  0.10505061  | Swap (sub side)

  (Trend BTC subs: Lagodivilla, Sotirios, Laurent Depolla, A.Sik, Daniel Delgado - no NAV package available)
""")
