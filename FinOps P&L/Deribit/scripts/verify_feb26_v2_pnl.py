"""Check PNL Analysis section of Feb V2."""

from openpyxl import load_workbook

XLSX = (
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\02. February"
    r"\Deribit Quantity Walk Feb26 -V2 (manual) (open in excel).xlsx"
)

wb = load_workbook(XLSX, data_only=True)
ws = wb["Summary Values"]

for r in range(1, ws.max_row + 1):
    if ws.cell(row=r, column=2).value == "PNL Analysis (USD)":
        print("--- PNL Analysis (USD) ---")
        for i in range(1, 12):
            label = ws.cell(row=r + i, column=2).value
            val = ws.cell(row=r + i, column=4).value
            if label:
                if isinstance(val, (int, float)):
                    print(f"  {label}: ${val:,.2f}")
                else:
                    print(f"  {label}: {val}")
        break

# Also check USDC_MM token movement control
print("\n--- Token Movement Control ---")
for r in range(6, 40):
    acct = ws.cell(row=r, column=2).value
    token = ws.cell(row=r, column=3).value
    if acct is None or token is None:
        continue
    if str(token).strip().upper() == "SUM":
        break
    tmc = ws.cell(row=r, column=14).value or 0
    if abs(tmc) > 1e-10:
        print(f"  {acct:20s} {token:6s}  TMC={tmc}")
    else:
        print(f"  {acct:20s} {token:6s}  TMC=0 (OK)")
