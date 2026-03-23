import openpyxl, os, tempfile

tmp = tempfile.gettempdir()

funds = {
    'Trend USD': os.path.join(tmp, 'nav_package_trend', '202602 XCOF Trend.XLSX'),
    'Trend ETH': os.path.join(tmp, 'nav_package_trend_eth', '20260228 XCOFTrend-ETH.XLSX'),
    'Trend SOL': os.path.join(tmp, 'nav_package_trend_sol', '20260228 XCOFTrend-SOL.XLSX'),
}

for name, path in funds.items():
    wb = openpyxl.load_workbook(path)
    bs = wb['Balance Sheet']
    print(f"=== {name} - Balance Sheet ===")
    for r in range(6, 22):
        row_vals = []
        for c in range(1, 10):
            v = bs.cell(row=r, column=c).value
            if v is not None:
                row_vals.append(f"C{c}={v}")
        if row_vals:
            print(f"  Row {r}: " + " | ".join(row_vals))
    print()
