"""Update Binance vs Entendre tab with actual data."""
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
import os

# Entendre data extracted from screenshot (Jan-Dec 2025)
ENTENDRE_DATA = {
    'EMM': [69217.88, 3698.87, 1649.90, -28002.76, 10842.87, 734.71, 39373.44, 63562.52, 1943.84, 190086.51, 22641.28, 35702.66],
    'DMM': [0, 0, -566.65, 0, 0, 0, -1393, -1142, -1226, -153368.27, -3, 0],
    'AM': [-12.66, -70.87, -63.94, 111.47, -96.25, 5710.11, -153, -67.98, 100.69, 201.30, -88.52, -71.31],
    'OTC': [-97, -26, -33, -117.59, -395, -1076, -394, -174, -891, -103, -172, -109],
}

MONTH_NAMES = {1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
               7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'}

MONTH_PREFIXES = {
    1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6',
    7: '7', 8: '8', 9: '9', 10: '10', 11: '11', 12: '12'
}

MONTH_SHORT = {
    1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
    7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
}

MONTH_FOLDERS = {
    1: '01. January', 2: '02. February', 3: '03. March', 4: '04. April',
    5: '05. May', 6: '06. June', 7: '07. July', 8: '08. August',
    9: '09. September', 10: '10. October', 11: '11. November', 12: '12. December'
}

ACCOUNT_GROUPS = {
    'AM': ['Corimara XTS', 'Fund Strategies Test Account', 'Galevan', 'Strategy 1'],
    'DMM': ['DMM'],
    'EMM': ['HFT hedge Account', 'Main', 'Rust 2', 'Rust 3', 'Rust 4', 'Rust 5', 'Rust 6', 'Rust 7', 'TCA Test'],
    'OTC': ['OTC MARKETS 2 XBTOI'],
}

BASE_PATH = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025'

def main():
    file_path = os.path.join(BASE_PATH, '13. Binance_PNL_2025_Annual_Summary.xlsx')
    
    wb = load_workbook(file_path)
    
    if 'Binance vs Entendre' in wb.sheetnames:
        del wb['Binance vs Entendre']
    
    ws = wb.create_sheet('Binance vs Entendre', 2)
    
    # Styles
    TITLE_FONT = Font(bold=True, size=14)
    HEADER_FONT = Font(bold=True)
    HEADER_FONT_WHITE = Font(bold=True, color='FFFFFF')
    HEADER_FILL = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    GREEN_FILL = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    RED_FILL = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    MONEY_FORMAT = '#,##0.00'
    
    ws['A1'] = 'BINANCE vs ENTENDRE RECONCILIATION'
    ws['A1'].font = TITLE_FONT
    ws['A3'] = 'Note: Comparing EMM, DMM, AM, OTC. Oracles and DEV are Binance-only (excluded from Entendre).'
    
    # ========== LOAD BINANCE DATA ==========
    binance_by_group = {g: [0]*12 for g in ['AM', 'DMM', 'EMM', 'OTC']}
    
    for month in range(1, 13):
        folder = MONTH_FOLDERS[month]
        month_short = MONTH_SHORT[month]
        prefix = MONTH_PREFIXES[month]
        
        # Try different file name patterns
        possible_names = [
            f'{prefix}. Binance_PNL_{month_short}2025_Analysis.xlsx',
            f'Binance_PNL_{month_short}2025_Analysis.xlsx',
        ]
        
        file_found = None
        for name in possible_names:
            fpath = os.path.join(BASE_PATH, folder, name)
            if os.path.exists(fpath):
                file_found = fpath
                break
        
        if not file_found:
            print(f"Warning: No analysis file found for month {month}")
            continue
        
        try:
            # Read with header at row 4 (0-indexed row 3)
            df = pd.read_excel(file_found, sheet_name='Summary', header=3)
            
            for group, accounts in ACCOUNT_GROUPS.items():
                for acc in accounts:
                    match = df[df['Account Name'] == acc]
                    if len(match) > 0:
                        # Use Economic P&L (adjusted) if available
                        if 'Economic P&L (USDT)' in df.columns:
                            pnl = match['Economic P&L (USDT)'].values[0]
                        elif 'Binance PDF P&L (USDT)' in df.columns:
                            pnl = match['Binance PDF P&L (USDT)'].values[0]
                        else:
                            pnl = 0
                        if pd.notna(pnl):
                            binance_by_group[group][month-1] += pnl
        except Exception as e:
            print(f"Error loading month {month}: {e}")
    
    # ========== WRITE BINANCE SECTION ==========
    ws['A5'] = 'BINANCE (USDT) - Adjusted PNL'
    ws['A5'].font = HEADER_FONT
    
    ws['A7'] = 'Group'
    for i in range(1, 13):
        ws.cell(row=7, column=i+1).value = MONTH_NAMES[i]
    ws.cell(row=7, column=14).value = 'Year Total'
    for col in range(1, 15):
        ws.cell(row=7, column=col).font = HEADER_FONT_WHITE
        ws.cell(row=7, column=col).fill = HEADER_FILL
    
    row = 8
    for group in ['AM', 'DMM', 'EMM', 'OTC']:
        ws[f'A{row}'] = group
        year_total = 0
        for m in range(12):
            col = get_column_letter(m + 2)
            val = binance_by_group[group][m]
            ws[f'{col}{row}'] = val
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            year_total += val
        ws[f'N{row}'] = year_total
        ws[f'N{row}'].number_format = MONEY_FORMAT
        row += 1
    
    # Binance Total
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    for m in range(12):
        col = get_column_letter(m + 2)
        total = sum(binance_by_group[g][m] for g in ['AM', 'DMM', 'EMM', 'OTC'])
        ws[f'{col}{row}'] = total
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
    ws[f'N{row}'] = sum(sum(binance_by_group[g]) for g in ['AM', 'DMM', 'EMM', 'OTC'])
    ws[f'N{row}'].number_format = MONEY_FORMAT
    ws[f'N{row}'].font = HEADER_FONT
    
    # ========== WRITE ENTENDRE SECTION ==========
    row += 3
    ws[f'A{row}'] = 'ENTENDRE (USD) - Net Income'
    ws[f'A{row}'].font = HEADER_FONT
    
    row += 2
    ws[f'A{row}'] = 'Group'
    for i in range(1, 13):
        ws.cell(row=row, column=i+1).value = MONTH_NAMES[i]
    ws.cell(row=row, column=14).value = 'Year Total'
    for col in range(1, 15):
        ws.cell(row=row, column=col).font = HEADER_FONT_WHITE
        ws.cell(row=row, column=col).fill = HEADER_FILL
    
    row += 1
    for group in ['AM', 'DMM', 'EMM', 'OTC']:
        ws[f'A{row}'] = group
        year_total = 0
        for m in range(12):
            col = get_column_letter(m + 2)
            val = ENTENDRE_DATA[group][m]
            ws[f'{col}{row}'] = val
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            year_total += val
        ws[f'N{row}'] = year_total
        ws[f'N{row}'].number_format = MONEY_FORMAT
        row += 1
    
    # Entendre Total
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    for m in range(12):
        col = get_column_letter(m + 2)
        total = sum(ENTENDRE_DATA[g][m] for g in ['AM', 'DMM', 'EMM', 'OTC'])
        ws[f'{col}{row}'] = total
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
    ws[f'N{row}'] = sum(sum(ENTENDRE_DATA[g]) for g in ['AM', 'DMM', 'EMM', 'OTC'])
    ws[f'N{row}'].number_format = MONEY_FORMAT
    ws[f'N{row}'].font = HEADER_FONT
    
    # ========== WRITE VARIANCE SECTION ==========
    row += 3
    ws[f'A{row}'] = 'VARIANCE (Binance - Entendre)'
    ws[f'A{row}'].font = HEADER_FONT
    
    row += 2
    ws[f'A{row}'] = 'Group'
    for i in range(1, 13):
        ws.cell(row=row, column=i+1).value = MONTH_NAMES[i]
    ws.cell(row=row, column=14).value = 'Year Total'
    for col in range(1, 15):
        ws.cell(row=row, column=col).font = HEADER_FONT_WHITE
        ws.cell(row=row, column=col).fill = HEADER_FILL
    
    row += 1
    for group in ['AM', 'DMM', 'EMM', 'OTC']:
        ws[f'A{row}'] = group
        year_total = 0
        for m in range(12):
            col = get_column_letter(m + 2)
            variance = binance_by_group[group][m] - ENTENDRE_DATA[group][m]
            ws[f'{col}{row}'] = variance
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            if variance > 100:
                ws[f'{col}{row}'].fill = GREEN_FILL
            elif variance < -100:
                ws[f'{col}{row}'].fill = RED_FILL
            year_total += variance
        ws[f'N{row}'] = year_total
        ws[f'N{row}'].number_format = MONEY_FORMAT
        row += 1
    
    # Variance Total
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    for m in range(12):
        col = get_column_letter(m + 2)
        binance_total = sum(binance_by_group[g][m] for g in ['AM', 'DMM', 'EMM', 'OTC'])
        entendre_total = sum(ENTENDRE_DATA[g][m] for g in ['AM', 'DMM', 'EMM', 'OTC'])
        variance = binance_total - entendre_total
        ws[f'{col}{row}'] = variance
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
        if variance > 100:
            ws[f'{col}{row}'].fill = GREEN_FILL
        elif variance < -100:
            ws[f'{col}{row}'].fill = RED_FILL
    
    binance_year = sum(sum(binance_by_group[g]) for g in ['AM', 'DMM', 'EMM', 'OTC'])
    entendre_year = sum(sum(ENTENDRE_DATA[g]) for g in ['AM', 'DMM', 'EMM', 'OTC'])
    ws[f'N{row}'] = binance_year - entendre_year
    ws[f'N{row}'].number_format = MONEY_FORMAT
    ws[f'N{row}'].font = HEADER_FONT
    
    # Column widths
    ws.column_dimensions['A'].width = 12
    for i in range(2, 15):
        ws.column_dimensions[get_column_letter(i)].width = 14
    
    wb.save(file_path)
    
    print('Binance vs Entendre tab updated!')
    print()
    print('RECONCILIATION SUMMARY (Year Totals)')
    print('=' * 70)
    print(f"{'Group':8} {'Binance':>15} {'Entendre':>15} {'Variance':>15}")
    print('-' * 70)
    for group in ['AM', 'DMM', 'EMM', 'OTC']:
        b = sum(binance_by_group[group])
        e = sum(ENTENDRE_DATA[group])
        v = b - e
        print(f"{group:8} {b:>15,.2f} {e:>15,.2f} {v:>15,.2f}")
    print('-' * 70)
    print(f"{'TOTAL':8} {binance_year:>15,.2f} {entendre_year:>15,.2f} {binance_year-entendre_year:>15,.2f}")

if __name__ == '__main__':
    main()
