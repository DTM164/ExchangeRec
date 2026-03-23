"""Check each movement from the table against the DES across all available NAV packages."""

import os, tempfile, openpyxl

tmp = tempfile.gettempdir()

funds = {
    'DH BTC': os.path.join(tmp, 'nav_package_dh_btc', '202602 XCOF Diamond.XLSX'),
    'Trend USD': os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX'),
    'Trend ETH': os.path.join(tmp, 'nav_package_trend_eth', '20260228 XCOFTrend-ETH.XLSX'),
    'Trend SOL': os.path.join(tmp, 'nav_package_trend_sol', '20260228 XCOFTrend-SOL.XLSX'),
}

movements = [
    ('Raphael Guilleminot', 'Trend USD', 'Redemption'),
    ('Lagodivilla', 'DH BTC', 'Subscription'),
    ('Lagodivilla', 'Trend BTC', 'Subscription'),
    ('Universal Trustee', 'DH BTC', 'Redemption'),
    ('Sotirios Papaioannou', 'Trend BTC', 'Subscription'),
    ('Laurent Depolla', 'Trend BTC', 'Subscription'),
    ('Sidhart Wahi', 'DH BTC', 'Subscription'),
    ('Daniel Delgado', 'Trend USD', 'Swap/Redemption'),
    ('Daniel Delgado', 'Trend BTC', 'Swap/Subscription'),
    ('A.Sik Consulting', 'Trend BTC', 'Subscription'),
    ('A.Sik Consulting', 'Trend ETH', 'Subscription'),
    ('A.Sik Consulting', 'Trend SOL', 'Subscription'),
    ('Artisan Boulangerie', 'DH BTC', 'Redemption'),
]

# Read all DES data
des_data = {}
for fund_name, path in funds.items():
    wb = openpyxl.load_workbook(path)
    des = wb['Detailed Equity Schedule']

    # Find column count
    headers = {}
    for c in range(1, 30):
        h = des.cell(row=7, column=c).value
        if h:
            headers[c] = h

    investors = []
    for r in range(8, 50):
        name = des.cell(row=r, column=2).value
        if not name or name == 'Total :':
            continue

        inv = {'name': name, 'row': r}

        # Additions
        adds = des.cell(row=r, column=8).value  # Period Begin Additions
        if adds and adds != 0:
            inv['addition'] = adds

        # Redemptions
        for c, h in headers.items():
            if 'Redemption' in str(h) and 'Units' not in str(h):
                red = des.cell(row=r, column=c).value
                if red and red != 0:
                    inv['redemption'] = red

        # Sub received in advance (check BS)
        investors.append(inv)

    des_data[fund_name] = investors
    wb.close()

# Also check Balance Sheet for Sub Received In Advance
print("=" * 80)
print("BALANCE SHEET - Subscription Received In Advance & Redemption Payable")
print("=" * 80)
for fund_name, path in funds.items():
    wb = openpyxl.load_workbook(path)
    bs = wb['Balance Sheet']
    for r in range(6, 25):
        acct = str(bs.cell(row=r, column=3).value or '')
        val = bs.cell(row=r, column=4).value
        if 'Subscription' in acct or 'Redemption' in acct:
            print(f"  {fund_name}: {acct} = {val}")
    wb.close()

# Now check each movement
print("\n" + "=" * 80)
print("MOVEMENT CHECK: Does each movement appear in the DES?")
print("=" * 80)

for investor, fund, txn_type in movements:
    # Trend BTC has no NAV package
    if fund == 'Trend BTC':
        print(f"\n  {investor} | {fund} | {txn_type}")
        print(f"    -> NO NAV PACKAGE AVAILABLE for Trend BTC")
        continue

    # Check DES
    found = False
    fund_key = fund.replace('From ', '')  # handle "From Trend USD"
    if fund_key in des_data:
        for inv in des_data[fund_key]:
            if investor.lower() in inv['name'].lower():
                if 'Redemption' in txn_type or 'Swap/Redemption' in txn_type:
                    if 'redemption' in inv:
                        print(f"\n  {investor} | {fund} | {txn_type}")
                        print(f"    -> FOUND in DES: redemption = {inv['redemption']}")
                        found = True
                    else:
                        print(f"\n  {investor} | {fund} | {txn_type}")
                        print(f"    -> INVESTOR EXISTS in DES but NO REDEMPTION this period")
                        found = True
                elif 'Subscription' in txn_type or 'Swap/Subscription' in txn_type:
                    if 'addition' in inv:
                        print(f"\n  {investor} | {fund} | {txn_type}")
                        print(f"    -> FOUND in DES: addition = {inv['addition']}")
                        found = True

    if not found:
        print(f"\n  {investor} | {fund} | {txn_type}")
        print(f"    -> NOT FOUND in {fund_key} DES")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
