import os, tempfile, openpyxl

fpath = os.path.join(tempfile.gettempdir(), 'nav_package_dh_btc', '202602 XCOF Diamond.XLSX')
wb = openpyxl.load_workbook(fpath)
print(f"Sheets: {wb.sheetnames}")

# Account Statement
acct = wb['Account Statement']
print("\n=== ACCOUNT STATEMENT ===")
for r in range(1, 30):
    label = acct.cell(row=r, column=1).value
    val = acct.cell(row=r, column=2).value
    if label:
        print(f"  Row {r}: {label} = {val}")

# Balance Sheet
bs = wb['Balance Sheet']
print("\n=== BALANCE SHEET ===")
for r in range(6, 25):
    cat = bs.cell(row=r, column=1).value
    acct_name = bs.cell(row=r, column=3).value
    amount = bs.cell(row=r, column=4).value
    if cat:
        print(f"  Row {r}: {cat} | {acct_name} = {amount}")

# Detailed Equity Schedule
if 'Detailed Equity Schedule' in wb.sheetnames:
    des = wb['Detailed Equity Schedule']
    print("\n=== DETAILED EQUITY SCHEDULE ===")
    for r in range(1, 40):
        row_data = []
        for c in range(1, 15):
            v = des.cell(row=r, column=c).value
            if v is not None:
                row_data.append(f"C{c}={v}")
        if row_data:
            print(f"  Row {r}: " + " | ".join(row_data))

# Operating Expense Schedule (for Due to Affiliates)
if 'Operating Expense Schedule' in wb.sheetnames:
    oes = wb['Operating Expense Schedule']
    print("\n=== OPERATING EXPENSE SCHEDULE ===")
    for r in range(1, 25):
        row_data = []
        for c in range(1, 10):
            v = oes.cell(row=r, column=c).value
            if v is not None:
                row_data.append(f"C{c}={v}")
        if row_data:
            print(f"  Row {r}: " + " | ".join(row_data))

wb.close()
