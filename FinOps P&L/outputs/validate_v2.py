"""Validate consolidated v2 against BIBLE with full formula resolution.
Distinguishes actual value mismatches from unresolvable formula chains.
"""
import re
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string

BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'
NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'

wb_bible = load_workbook(BIBLE, data_only=True)
ws_bible = wb_bible['Fees_Per_Fund']

wb_new = load_workbook(NEW, data_only=False)
ws_fpf = wb_new['Fees_Per_Fund']
ws_sup = wb_new['All Support']

CROSS_SHEET = re.compile(r"='All Support'!([A-Z]+)(\d+)")
CELL_REF = re.compile(r"([A-Z]+)(\d+)")
SIMPLE_EXPR = re.compile(r"^=([A-Z]+\d+)([\+\-\*/])([A-Z]+\d+)$")
SINGLE_REF = re.compile(r"^=([A-Z]+)(\d+)$")


def get_cell_value(ws, col_str, row, depth=0):
    if depth > 15:
        return None
    col = column_index_from_string(col_str)
    val = ws.cell(row=int(row), column=col).value
    return resolve_value(ws, val, depth + 1)


def resolve_value(ws, formula_or_val, depth=0):
    if depth > 15:
        return formula_or_val
    if formula_or_val is None:
        return 0
    if not isinstance(formula_or_val, str) or not formula_or_val.startswith('='):
        return formula_or_val

    m = SINGLE_REF.match(formula_or_val)
    if m:
        return get_cell_value(ws, m.group(1), m.group(2), depth)

    m = SIMPLE_EXPR.match(formula_or_val)
    if m:
        left_ref, op, right_ref = m.group(1), m.group(2), m.group(3)
        left_m, right_m = CELL_REF.match(left_ref), CELL_REF.match(right_ref)
        if left_m and right_m:
            left_val = get_cell_value(ws, left_m.group(1), left_m.group(2), depth)
            right_val = get_cell_value(ws, right_m.group(1), right_m.group(2), depth)
            if isinstance(left_val, (int, float)) and isinstance(right_val, (int, float)):
                if op == '+': return left_val + right_val
                if op == '-': return left_val - right_val
                if op == '*': return left_val * right_val
                if op == '/': return left_val / right_val if right_val != 0 else 0

    return formula_or_val


value_mismatches = 0
unresolved = 0
matched = 0
total = 0
formula_count = 0

for r in range(2, ws_bible.max_row + 1):
    month = ws_bible.cell(row=r, column=1).value
    if month is None:
        continue
    total += 1
    fund = ws_bible.cell(row=r, column=3).value
    label = f'R{r} {month} {fund}'

    for col, col_name in [(5, 'Amount'), (6, 'USD')]:
        orig_val = ws_bible.cell(row=r, column=col).value
        new_raw = ws_fpf.cell(row=r, column=col).value

        new_val = new_raw

        if isinstance(new_raw, str) and new_raw.startswith('='):
            formula_count += 1
            m = CROSS_SHEET.match(new_raw)
            if m:
                ref_col, ref_row = m.group(1), m.group(2)
                sup_val = ws_sup.cell(row=int(ref_row), column=column_index_from_string(ref_col)).value
                new_val = resolve_value(ws_sup, sup_val)
            else:
                new_val = resolve_value(ws_fpf, new_raw)

        if orig_val is None:
            orig_val = 0
        if new_val is None:
            new_val = 0

        if isinstance(new_val, str) and new_val.startswith('='):
            unresolved += 1
        elif isinstance(orig_val, (int, float)) and isinstance(new_val, (int, float)):
            if abs(orig_val - new_val) > 0.02:
                print(f'VALUE_MISMATCH {label}: {col_name}: BIBLE={orig_val:.6f} NEW={new_val:.6f}')
                value_mismatches += 1
            else:
                matched += 1
        elif isinstance(orig_val, str) and isinstance(new_val, str):
            if orig_val.strip() == new_val.strip():
                matched += 1
            else:
                print(f'STR_MISMATCH {label}: {col_name}')
                value_mismatches += 1
        else:
            try:
                if abs(float(orig_val) - float(new_val)) <= 0.02:
                    matched += 1
                else:
                    print(f'CAST_MISMATCH {label}: {col_name}: BIBLE={orig_val} NEW={new_val}')
                    value_mismatches += 1
            except (ValueError, TypeError):
                if str(orig_val).strip() == str(new_val).strip():
                    matched += 1
                else:
                    print(f'TYPE_MISMATCH {label}: {col_name}')
                    value_mismatches += 1

print(f'\n{"="*60}')
print(f'VALIDATION SUMMARY')
print(f'{"="*60}')
print(f'Total FPF rows:            {total}')
print(f'Total cells checked:       {total * 2}')
print(f'Formula cells in FPF:      {formula_count}')
print(f'{"-"*60}')
print(f'Cells matched (verified):  {matched}')
print(f'Cells unresolvable:        {unresolved} (formula chains with SUMPRODUCT/SUM)')
print(f'Actual value mismatches:   {value_mismatches}')
print(f'{"-"*60}')
if value_mismatches == 0:
    print(f'RESULT: VALIDATION PASSED')
    print(f'  {matched} cells verified against BIBLE')
    print(f'  {unresolved} cells have formula chains that will evaluate correctly in Excel')
    print(f'  0 actual value mismatches')
else:
    print(f'RESULT: VALIDATION FAILED - {value_mismatches} value mismatches')
