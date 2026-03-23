"""Verify Feb 2026 V2 - check USDC_MM opening balances match Jan closing."""

from openpyxl import load_workbook

XLSX = (
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\02. February"
    r"\Deribit Quantity Walk Feb26 -V2 (manual) (open in excel).xlsx"
)

wb = load_workbook(XLSX, data_only=True)
ws = wb["Summary Values"]
print(f"Month End: {ws['B1'].value}")
print(f"Month Start: {ws['B2'].value}")

# Jan FINAL closing balances for comparison
jan_closing = {
    ("ExchangeTesting", "BTC"): 7.65e-06,
    ("ExchangeTesting", "ETH"): 0,
    ("ExchangeTesting", "USDC"): 226.06092389,
    ("USDC_MM", "USDC"): 2000.000383,
    ("XBTOI", "BTC"): 5.231e-05,
    ("XBTOI", "ETH"): 9.741e-05,
    ("XBTOI", "PAXG"): 0,
    ("XBTOI", "USDC"): 2000.545729,
    ("XBTOI", "USDT"): 1900.001796,
    ("XBTOI_OTC", "BTC"): 3.667e-05,
    ("XBTOI_OTC", "ETH"): 0,
    ("XBTOI_OTC", "USDC"): 0.6804,
    ("XBTOI_OTC", "USDT"): 4.0111,
    ("XBTOI_Strategy_1", "BTC"): 0.00017076,
    ("XBTOI_Strategy_1", "USDC"): 0.0376,
    ("XBTOI_Strategy_1", "USDT"): 0,
}

print("\n--- Feb Opening vs Jan Closing (Token) ---")
print(f"{'Account':20s} {'Token':6s}  {'Feb Open':>18s}  {'Jan Close':>18s}  {'Match':>6s}")
print("-" * 80)

for r in range(6, 40):
    acct = ws.cell(row=r, column=2).value
    token = ws.cell(row=r, column=3).value
    if acct is None or token is None:
        continue
    if str(token).strip().upper() == "SUM":
        break
    opening = ws.cell(row=r, column=4).value or 0
    closing = ws.cell(row=r, column=13).value or 0
    tmc = ws.cell(row=r, column=14).value or 0

    jan_close = jan_closing.get((acct, token))
    if jan_close is not None:
        match = "OK" if abs(opening - jan_close) < 0.01 else "MISMATCH"
    else:
        match = "NEW"

    print(f"  {acct:20s} {token:6s}  {opening:18.8f}  {str(jan_close or 'N/A'):>18s}  {match:>6s}")

# PNL Analysis
for r in range(1, ws.max_row + 1):
    if ws.cell(row=r, column=2).value == "PNL Analysis (USD)":
        print("\n--- PNL Analysis (USD) ---")
        for i in range(1, 12):
            label = ws.cell(row=r + i, column=2).value
            val = ws.cell(row=r + i, column=4).value
            if label and val is not None:
                print(f"  {label}: ${val:,.2f}")
        break
