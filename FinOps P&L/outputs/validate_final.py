import re
from openpyxl import load_workbook

wb_bible = load_workbook(r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx', data_only=True)
ws_bible = wb_bible['Fees_Per_Fund']

wb_new = load_workbook(r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated.xlsx', data_only=False)
ws_fpf = wb_new['Fees_Per_Fund']
ws_sup = wb_new['All Support']

FORMULA_PAT = re.compile(r"='All Support'!([A-Z]+)(\d+)")

mismatches = 0
total = 0

for r in range(2, ws_bible.max_row + 1):
    month = ws_bible.cell(row=r, column=1).value
    if month is None:
        continue
    total += 1
    fund = ws_bible.cell(row=r, column=3).value
    label = f'R{r} {month} {fund}'

    for col, col_name in [(5, 'Amount'), (6, 'USD')]:
        orig_val = ws_bible.cell(row=r, column=col).value
        new_formula = ws_fpf.cell(row=r, column=col).value

        new_val = new_formula
        if isinstance(new_formula, str) and new_formula.startswith('='):
            m = FORMULA_PAT.match(new_formula)
            if m:
                ref_col_str = m.group(1)
                ref_row = int(m.group(2))
                col_num = 0
                for ch in ref_col_str:
                    col_num = col_num * 26 + (ord(ch) - ord('A') + 1)
                new_val = ws_sup.cell(row=ref_row, column=col_num).value
                if new_val is None:
                    new_val = 0

        # Normalize for comparison
        if orig_val is None:
            orig_val = 0
        if new_val is None:
            new_val = 0

        if isinstance(orig_val, (int, float)) and isinstance(new_val, (int, float)):
            if abs(orig_val - new_val) > 0.01:
                print(f'MISMATCH {label}: {col_name}: orig={orig_val} new={new_val}')
                mismatches += 1
        elif isinstance(orig_val, str) and isinstance(new_val, str):
            if orig_val.strip() != new_val.strip():
                print(f'MISMATCH {label}: {col_name}: orig={repr(orig_val)} new={repr(new_val)}')
                mismatches += 1
        elif str(orig_val).strip() != str(new_val).strip():
            print(f'TYPE_MISMATCH {label}: {col_name}: orig={repr(orig_val)} new={repr(new_val)}')
            mismatches += 1

print(f'\nTotal rows checked: {total}')
print(f'Mismatches: {mismatches}')
if mismatches == 0:
    print('ALL ROWS MATCH THE BIBLE - VALIDATION PASSED')
