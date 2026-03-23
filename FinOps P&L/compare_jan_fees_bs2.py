"""Compare Account Statement fees vs Balance Sheet payables for Jan NAV packages."""

import os, tempfile, openpyxl

tmp = tempfile.gettempdir()

jan_funds = {
    'XCOF Original': os.path.join(tmp, 'jan_nav_og', '202601 XBTO.XLSX'),
    'XCOF Trend USD': os.path.join(tmp, 'jan_nav_trend', '202601 XCOF Trend.XLSX'),
    'XCOF Trend SOL': os.path.join(tmp, 'jan_nav_sol', '20260131 XCOFTrend-SOL.XLSX'),
}

# Also load Feb packages for comparison
feb_funds = {
    'XCOF Trend USD': os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX'),
    'XCOF Trend SOL': os.path.join(tmp, 'nav_package_trend_sol', '20260228 XCOFTrend-SOL.XLSX'),
}

def extract_acct_stmt(ws):
    """Extract fee rows from Account Statement."""
    results = {}
    for r in range(1, 40):
        label = str(ws.cell(row=r, column=1).value or '')
        val = ws.cell(row=r, column=2).value
        if 'Management Fee' in label or 'Incentive Fee' in label or 'Performance' in label:
            results[label.strip()] = val
    return results

def extract_bs(ws):
    """Extract all liability rows from Balance Sheet."""
    results = {}
    for r in range(6, 25):
        cat = str(ws.cell(row=r, column=1).value or '')
        acct_name = str(ws.cell(row=r, column=3).value or '')
        val = ws.cell(row=r, column=4).value
        if 'Fee' in acct_name or 'Payable' in acct_name or 'Advance' in acct_name or 'Affiliates' in acct_name or 'Administration' in acct_name or 'Legal' in acct_name or 'Professional' in acct_name:
            results[acct_name.strip()] = val
        if 'Total Liabilities' in cat:
            results['Total Liabilities'] = val
        if 'Total Assets' in cat:
            results['Total Assets'] = val
        if 'Ending Net Asset' in acct_name:
            results['Net NAV'] = val
    return results

# Compare January
print("=" * 80)
print("JANUARY - Account Statement fees vs Balance Sheet payables")
print("=" * 80)

for fund, path in jan_funds.items():
    wb = openpyxl.load_workbook(path)
    acct = extract_acct_stmt(wb['Account Statement'])
    bs = extract_bs(wb['Balance Sheet'])
    wb.close()

    print(f"\n--- {fund} ---")
    print(f"  Account Statement (period P&L):")
    for k, v in acct.items():
        print(f"    {k}: {v}")
    print(f"  Balance Sheet (cumulative payable):")
    for k, v in bs.items():
        print(f"    {k}: {v}")

    # Calculate difference
    acct_mgmt = abs(acct.get('Management Fee', 0) or 0)
    bs_mgmt = abs(bs.get('Management Fee Payable', 0) or 0)
    acct_perf = abs(acct.get('Performance/Incentive Fee', 0) or acct.get('Incentive Fee', 0) or 0)
    bs_perf = abs(bs.get('Performance/Incentive Fee Payable', 0) or 0)
    print(f"  DIFF Mgmt: AcctStmt={acct_mgmt:.6f}, BS Payable={bs_mgmt:.6f}, diff={acct_mgmt - bs_mgmt:.6f}")
    print(f"  DIFF Perf: AcctStmt={acct_perf:.6f}, BS Payable={bs_perf:.6f}, diff={acct_perf - bs_perf:.6f}")

# Compare February
print("\n" + "=" * 80)
print("FEBRUARY - Account Statement fees vs Balance Sheet payables")
print("=" * 80)

for fund, path in feb_funds.items():
    wb = openpyxl.load_workbook(path)
    acct = extract_acct_stmt(wb['Account Statement'])
    bs = extract_bs(wb['Balance Sheet'])
    wb.close()

    print(f"\n--- {fund} ---")
    print(f"  Account Statement (period P&L):")
    for k, v in acct.items():
        print(f"    {k}: {v}")
    print(f"  Balance Sheet (cumulative payable):")
    for k, v in bs.items():
        print(f"    {k}: {v}")

    acct_mgmt = abs(acct.get('Management Fee', 0) or 0)
    bs_mgmt = abs(bs.get('Management Fee Payable', 0) or 0)
    acct_perf = abs(acct.get('Performance/Incentive Fee', 0) or acct.get('Incentive Fee', 0) or 0)
    bs_perf = abs(bs.get('Performance/Incentive Fee Payable', 0) or 0)
    print(f"  DIFF Mgmt: AcctStmt={acct_mgmt:.6f}, BS Payable={bs_mgmt:.6f}, diff={acct_mgmt - bs_mgmt:.6f}")
    print(f"  DIFF Perf: AcctStmt={acct_perf:.6f}, BS Payable={bs_perf:.6f}, diff={acct_perf - bs_perf:.6f}")

print("\n" + "=" * 80)
print("CONCLUSION")
print("=" * 80)
print("""
For the G checker to work, we need:
  Unadjusted AUM - (Mgmt Fee Payable + Perf Fee Payable + Other BS Liabilities) = Net NAV

The BS Payable is what reconciles to Net NAV, NOT the Account Statement period fee.

January: Perf Fee Payable = Jan accrual only (1 month into quarter)
  => AcctStmt ~ BS Payable (close because both = 1 month)

February: Perf Fee Payable = Jan + Feb cumulative (2 months into quarter)
  => AcctStmt ≠ BS Payable (AcctStmt = Feb only, BS = Jan + Feb)
  => This is why using AcctStmt for Feb created a ~$748 gap in G5
""")
