import openpyxl, os, tempfile

trend_dir = os.path.join(tempfile.gettempdir(), 'nav_package_trend')
eth_dir = os.path.join(tempfile.gettempdir(), 'nav_package_trend_eth')
sol_dir = os.path.join(tempfile.gettempdir(), 'nav_package_trend_sol')

# TREND USD
wb = openpyxl.load_workbook(os.path.join(trend_dir, '202602 XCOF Trend.XLSX'), data_only=True)
mf = wb['Management Fee']
total_mf = sum(mf.cell(row=r, column=7).value for r in range(8, 19) if isinstance(mf.cell(row=r, column=7).value, (int, float)))
acct = wb['Account Statement']
bs = wb['Balance Sheet']
ifee = wb['Incentive Fee']
oe = wb['Operating Expense Schedule']

print("=== XCOF Trend USD ===")
print(f"Net NAV (Ending Balance): {acct.cell(row=27, column=2).value}")
print(f"Mgmt Fee (sum from schedule): {total_mf}")
print(f"Mgmt Fee (from acct stmt): {acct.cell(row=17, column=2).value}")
print(f"Perf Fee (from acct stmt): {acct.cell(row=18, column=2).value}")
print(f"Perf Fee (L19 incentive): {ifee.cell(row=19, column=12).value}")
print(f"Total Assets: {bs.cell(row=10, column=4).value}")
print(f"Total Liabilities: {bs.cell(row=17, column=4).value}")
print(f"Redemption Payable: {bs.cell(row=12, column=4).value}")
print(f"Mgmt Fee Payable: {bs.cell(row=15, column=4).value}")
print(f"Perf Fee Payable: {bs.cell(row=16, column=4).value}")
print(f"Short PV Cost: {bs.cell(row=13, column=4).value}")
print(f"Short PV UGL: {bs.cell(row=14, column=4).value}")
print(f"Due from Affiliates: {bs.cell(row=9, column=4).value}")
print(f"OpEx Due to Affiliates ending: {oe.cell(row=11, column=7).value}")
net_nav = acct.cell(row=27, column=2).value
gross_nav = bs.cell(row=10, column=4).value  # Total Assets
print(f"Gross NAV (Total Assets): {gross_nav}")

# TREND ETH
print()
print("=== XCOF Trend ETH ===")
wb2 = openpyxl.load_workbook(os.path.join(eth_dir, '20260228 XCOFTrend-ETH.XLSX'), data_only=True)
mf2 = wb2['Management Fee']
total_mf2 = sum(mf2.cell(row=r, column=7).value for r in range(8, 14) if isinstance(mf2.cell(row=r, column=7).value, (int, float)))
acct2 = wb2['Account Statement']
bs2 = wb2['Balance Sheet']
ifee2 = wb2['Incentive Fee']
oe2 = wb2['Operating Expense Schedule']

print(f"Net NAV (Ending Balance): {acct2.cell(row=23, column=2).value}")
print(f"Mgmt Fee (sum from schedule): {total_mf2}")
print(f"Mgmt Fee (from acct stmt): {acct2.cell(row=15, column=2).value}")
print(f"Perf Fee (from acct stmt): None (not in acct stmt)")
print(f"Perf Fee (L14 incentive): {ifee2.cell(row=14, column=12).value}")
print(f"Total Assets: {bs2.cell(row=10, column=4).value}")
print(f"Total Liabilities: {bs2.cell(row=16, column=4).value}")
print(f"Sub Received In Advance: {bs2.cell(row=12, column=4).value}")
print(f"Mgmt Fee Payable: {bs2.cell(row=15, column=4).value}")
print(f"Short PV Cost: {bs2.cell(row=13, column=4).value}")
print(f"Short PV UGL: {bs2.cell(row=14, column=4).value}")
print(f"OpEx Due to Affiliates ending: {oe2.cell(row=9, column=7).value}")
net_nav2 = acct2.cell(row=23, column=2).value
gross_nav2 = bs2.cell(row=10, column=4).value
print(f"Gross NAV (Total Assets): {gross_nav2}")

# TREND SOL
print()
print("=== XCOF Trend SOL ===")
wb3 = openpyxl.load_workbook(os.path.join(sol_dir, '20260228 XCOFTrend-SOL.XLSX'), data_only=True)
mf3 = wb3['Management Fee']
total_mf3 = sum(mf3.cell(row=r, column=7).value for r in range(8, 17) if isinstance(mf3.cell(row=r, column=7).value, (int, float)))
acct3 = wb3['Account Statement']
bs3 = wb3['Balance Sheet']
ifee3 = wb3['Incentive Fee']
oe3 = wb3['Operating Expense Schedule']

print(f"Net NAV (Ending Balance): {acct3.cell(row=24, column=2).value}")
print(f"Mgmt Fee (sum from schedule): {total_mf3}")
print(f"Mgmt Fee (from acct stmt): {acct3.cell(row=15, column=2).value}")
print(f"Perf Fee (from acct stmt): {acct3.cell(row=16, column=2).value}")
print(f"Perf Fee (L17 incentive): {ifee3.cell(row=17, column=12).value}")
print(f"Total Assets: {bs3.cell(row=10, column=4).value}")
print(f"Total Liabilities: {bs3.cell(row=17, column=4).value}")
print(f"Sub Received In Advance: {bs3.cell(row=12, column=4).value}")
print(f"Mgmt Fee Payable: {bs3.cell(row=15, column=4).value}")
print(f"Perf Fee Payable: {bs3.cell(row=16, column=4).value}")
print(f"Short PV Cost: {bs3.cell(row=13, column=4).value}")
print(f"Short PV UGL: {bs3.cell(row=14, column=4).value}")
net_nav3 = acct3.cell(row=24, column=2).value
gross_nav3 = bs3.cell(row=10, column=4).value
print(f"Gross NAV (Total Assets): {gross_nav3}")
