"""Extract all trade detail and allocation data from existing workbook."""
import json
from openpyxl import load_workbook

wb_formulas = load_workbook(r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx', data_only=False)
wb_values = load_workbook(r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx', data_only=True)

def dump_tab(name, max_row=None):
    ws_f = wb_formulas[name]
    ws_v = wb_values[name]
    mr = max_row or ws_f.max_row
    mc = ws_f.max_column
    rows = []
    for r in range(1, mr + 1):
        row_data = []
        for c in range(1, mc + 1):
            fv = ws_f.cell(row=r, column=c).value
            ev = ws_v.cell(row=r, column=c).value
            row_data.append({"f": str(fv) if fv is not None else None,
                             "v": str(ev)[:80] if ev is not None else None})
        rows.append(row_data)
    return rows

# Extract each support tab
tabs = {
    "Jan - Support": None,
    "March - Support": None,
    "April - Support": None,
    "May - June Support": None,
    "July Trade Support": None,
    "August - November": None,
    "December Support": None,
}

for name in tabs:
    print(f"Extracting {name}...")
    tabs[name] = dump_tab(name)

# Also extract Fees_Per_Fund (evaluated)
fpf = []
ws = wb_values["Fees_Per_Fund"]
for r in range(1, ws.max_row + 1):
    row_data = []
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=r, column=c).value
        row_data.append(v)
    fpf.append(row_data)

out = {"tabs": {}, "fees_per_fund": fpf}
for name, rows in tabs.items():
    out["tabs"][name] = rows

with open(r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\extracted_data.json", "w") as f:
    json.dump(out, f, default=str)
print("Done. Saved to extracted_data.json")
print(f"Tab sizes: {', '.join(f'{k}: {len(v)} rows' for k, v in tabs.items())}")
