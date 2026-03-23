"""Quick verification of the Feb 2026 Deribit Quantity Walk output."""

from openpyxl import load_workbook

XLSX = (
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\02. February"
    r"\Deribit Quantity Walk Feb26 -V1 (manual) (open in excel).xlsx"
)

wb = load_workbook(XLSX, data_only=True)
print("Sheets:", wb.sheetnames)

ws = wb["Summary Values"]
print(f"\nMonth End: {ws['B1'].value}")
print(f"Month Start: {ws['B2'].value}")

print("\n--- Token Summary ---")
for r in range(5, 40):
    acct = ws.cell(row=r, column=2).value
    token = ws.cell(row=r, column=3).value
    if acct is None and token is None:
        continue
    if str(token).strip().upper() == "SUM":
        opening = ws.cell(row=r, column=4).value
        closing = ws.cell(row=r, column=13).value
        tmc = ws.cell(row=r, column=14).value
        print(f"  {'SUM':20s} {'':6s}  Open={opening}  Close={closing}  TMC={tmc}")
        continue
    opening = ws.cell(row=r, column=4).value
    closing = ws.cell(row=r, column=13).value
    tmc = ws.cell(row=r, column=14).value
    print(f"  {str(acct):20s} {str(token):6s}  Open={opening}  Close={closing}  TMC={tmc}")

# Find USD section
usd_header = None
for r in range(1, ws.max_row + 1):
    if ws.cell(row=r, column=1).value == "USD Values":
        usd_header = r + 1
        break

if usd_header:
    print("\n--- USD Summary ---")
    r = usd_header + 1
    while r <= ws.max_row:
        acct = ws.cell(row=r, column=2).value
        token = ws.cell(row=r, column=3).value
        if acct is None or token is None:
            break
        if str(token).strip().upper() == "SUM":
            opening_usd = ws.cell(row=r, column=4).value
            closing_usd = ws.cell(row=r, column=13).value
            print(f"  {'SUM':20s} {'':6s}  Open USD=${opening_usd:,.2f}  Close USD=${closing_usd:,.2f}")
            break
        opening_usd = ws.cell(row=r, column=4).value or 0
        closing_usd = ws.cell(row=r, column=13).value or 0
        print(f"  {str(acct):20s} {str(token):6s}  Open USD=${opening_usd:,.2f}  Close USD=${closing_usd:,.2f}")
        r += 1

# PNL Analysis
for r in range(1, ws.max_row + 1):
    if ws.cell(row=r, column=2).value == "PNL Analysis (USD)":
        print("\n--- PNL Analysis (USD) ---")
        for i in range(1, 12):
            label = ws.cell(row=r + i, column=2).value
            val = ws.cell(row=r + i, column=4).value
            if label:
                if val is not None:
                    print(f"  {label}: ${val:,.2f}")
                else:
                    print(f"  {label}: None")
        break
