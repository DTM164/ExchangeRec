"""
Rebuild Binance 2025 Annual Summary with:
- Full PDF P&L
- Adjusted P&L (Economic P&L for pass-throughs)
- Trading-only P&L (excluding OTC and Link Rewards)

Maintains exact same tab structure and formatting as existing file.
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Border, Side, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows

# ============================================================================
# CONFIGURATION
# ============================================================================

GDRIVE_PATH = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025'
OUTPUT_FILE = os.path.join(GDRIVE_PATH, '13. Binance_PNL_2025_Annual_Summary.xlsx')

MONTH_NAMES = {
    1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
    7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
}

MONTH_FOLDERS = {
    1: '01. January', 2: '02. February', 3: '03. March', 4: '04. April',
    5: '05. May', 6: '06. June', 7: '07. July', 8: '08. August',
    9: '09. September', 10: '10. October', 11: '11. November', 12: '12. December'
}

# Account groupings
ACCOUNT_GROUPS = {
    'Main': 'EMM', 'Strategy 1': 'AM', 'Rust 2': 'EMM', 'OTC MARKETS 2 XBTOI': 'OTC',
    'DMM': 'DMM', 'HFT hedge Account': 'EMM', 'Link Rewards': 'Oracles', 'Galevan': 'AM',
    'Fund Strategies Test Account': 'AM', 'Rust 7': 'EMM', 'Dev Test': 'DEV',
    'TCA Test': 'EMM', 'Corimara XTS': 'EMM', 'Rust 6': 'EMM', 'Rust 5': 'EMM',
    'Rust 4': 'EMM', 'Rust 3': 'EMM'
}

PASS_THROUGH_ACCOUNTS = ['OTC MARKETS 2 XBTOI', 'Link Rewards']

# Styles
HEADER_FONT = Font(bold=True, size=12)
TITLE_FONT = Font(bold=True, size=14)
MONEY_FORMAT = '#,##0.00'
THIN_BORDER = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)
YELLOW_FILL = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')
GREEN_FILL = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
RED_FILL = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
HEADER_FILL = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
HEADER_FONT_WHITE = Font(bold=True, color='FFFFFF')

# ============================================================================
# DATA LOADING
# ============================================================================

def load_all_monthly_data():
    """Load PDF and Adjusted P&L data from all monthly analysis files."""
    
    all_pdf_data = []  # List of {month, account, uid, product, pnl, group}
    all_adjusted_data = []  # List of {month, account, pdf_pnl, adjusted_pnl, adjustment}
    
    for month in range(1, 13):
        month_folder = MONTH_FOLDERS[month]
        month_name = MONTH_NAMES[month]
        
        # Find analysis file
        analysis_path = os.path.join(GDRIVE_PATH, month_folder, f'{month}. Binance_PNL_{month_name}2025_Analysis.xlsx')
        
        if not os.path.exists(analysis_path):
            print(f'  WARNING: Analysis file not found for {month_name}')
            continue
        
        print(f'  Loading {month_name}...')
        
        # Load Summary tab for adjusted P&L
        try:
            df_summary = pd.read_excel(analysis_path, sheet_name='Summary', header=None)
            
            # Find the account P&L table (look for row with "Account Name")
            header_row = 0
            for i, row in df_summary.iterrows():
                if 'Account Name' in str(row.values):
                    header_row = i
                    break
            
            # Load data starting from header row
            df_accounts = pd.read_excel(analysis_path, sheet_name='Summary', header=header_row)
            df_accounts = df_accounts.dropna(subset=['Account Name'])
            
            # Filter out non-account rows (notes, totals, explanations)
            valid_accounts = list(ACCOUNT_GROUPS.keys())
            df_accounts = df_accounts[df_accounts['Account Name'].isin(valid_accounts)]
            
            for _, row in df_accounts.iterrows():
                account_name = row['Account Name']
                if pd.isna(account_name) or account_name in ['TOTAL', 'Account Name']:
                    continue
                
                # Get PDF P&L and Economic P&L (column names vary slightly)
                pdf_pnl = row.get('Binance PDF P&L (USDT)', row.get('Binance PDF P&L', row.get('Total PNL (USDT)', 0)))
                adjusted_pnl = row.get('Economic P&L (USDT)', row.get('Economic P&L', row.get('Adjusted P&L', pdf_pnl)))
                adjustment = row.get('Adjustment', 0)
                
                if pd.isna(pdf_pnl):
                    pdf_pnl = 0
                if pd.isna(adjusted_pnl):
                    adjusted_pnl = pdf_pnl
                if pd.isna(adjustment):
                    adjustment = 0
                
                all_adjusted_data.append({
                    'month': month,
                    'month_name': month_name,
                    'account': account_name,
                    'pdf_pnl': float(pdf_pnl),
                    'adjusted_pnl': float(adjusted_pnl),
                    'adjustment': float(adjustment),
                    'group': ACCOUNT_GROUPS.get(account_name, 'Other')
                })
        except Exception as e:
            print(f'    Error loading Summary: {e}')
        
        # Load Full Detail from original PDF transcription file (for product breakdown)
        try:
            # Original PDF file (without _Analysis suffix)
            pdf_transcription_path = os.path.join(GDRIVE_PATH, month_folder, f'{month}. Binance_PNL_{month_name}2025.xlsx')
            
            if os.path.exists(pdf_transcription_path):
                df_detail = pd.read_excel(pdf_transcription_path, sheet_name='Full Detail')
                df_detail = df_detail.dropna(subset=['Account Name'])
                
                # Filter out Net Profit rows, totals, and non-data rows
                df_detail = df_detail[~df_detail['Account Name'].str.contains('Net Profit|TOTAL|SOURCE|^$', na=False, regex=True)]
                
                for _, row in df_detail.iterrows():
                    account_name = row['Account Name']
                    if pd.isna(account_name):
                        continue
                    
                    pnl = row.get('Total PNL (USDT)', row.get('PNL (USDT)', 0))
                    if pd.isna(pnl):
                        pnl = 0
                    
                    all_pdf_data.append({
                        'month': month,
                        'month_name': month_name,
                        'account': account_name,
                        'uid': row.get('UID', 0),
                        'product': row.get('Product', 'Unknown'),
                        'pnl': float(pnl),
                        'group': ACCOUNT_GROUPS.get(account_name, 'Other')
                    })
        except Exception as e:
            print(f'    Error loading Full Detail: {e}')
    
    return pd.DataFrame(all_pdf_data), pd.DataFrame(all_adjusted_data)

# ============================================================================
# EXCEL REPORT GENERATION
# ============================================================================

def create_annual_summary(df_detail, df_adjusted):
    """Create the annual summary Excel file."""
    
    wb = Workbook()
    
    # ========================================================================
    # TAB 1: Annual Overview
    # ========================================================================
    ws = wb.active
    ws.title = 'Annual Overview'
    
    # Title
    ws['A1'] = 'BINANCE PNL 2025 ANNUAL SUMMARY'
    ws['A1'].font = TITLE_FONT
    ws.merge_cells('A1:E1')
    
    # --- Section: PDF P&L ---
    ws['A3'] = 'BINANCE PDF P&L (As Reported)'
    ws['A3'].font = HEADER_FONT
    
    total_pdf_pnl = df_adjusted.groupby('month')['pdf_pnl'].sum()
    ws['A4'] = 'Year Total:'
    ws['C4'] = total_pdf_pnl.sum()
    ws['C4'].number_format = MONEY_FORMAT
    
    # --- Section: Adjusted P&L ---
    ws['A6'] = 'ADJUSTED P&L (Economic P&L for Pass-Throughs)'
    ws['A6'].font = HEADER_FONT
    
    total_adjusted_pnl = df_adjusted.groupby('month')['adjusted_pnl'].sum()
    ws['A7'] = 'Year Total:'
    ws['C7'] = total_adjusted_pnl.sum()
    ws['C7'].number_format = MONEY_FORMAT
    ws['C7'].fill = GREEN_FILL if total_adjusted_pnl.sum() >= 0 else RED_FILL
    
    # --- Section: Trading-Only P&L ---
    ws['A9'] = 'TRADING P&L (Excluding OTC & Link Rewards)'
    ws['A9'].font = HEADER_FONT
    
    trading_only = df_adjusted[~df_adjusted['account'].isin(PASS_THROUGH_ACCOUNTS)]
    total_trading_pnl = trading_only.groupby('month')['pdf_pnl'].sum()
    ws['A10'] = 'Year Total:'
    ws['C10'] = total_trading_pnl.sum()
    ws['C10'].number_format = MONEY_FORMAT
    ws['C10'].fill = GREEN_FILL if total_trading_pnl.sum() >= 0 else RED_FILL
    
    # --- Section: Month-over-Month Performance ---
    ws['A13'] = 'Month-over-Month Performance'
    ws['A13'].font = HEADER_FONT
    
    ws['A15'] = 'Month'
    ws['B15'] = 'PDF P&L'
    ws['C15'] = 'Adjusted P&L'
    ws['D15'] = 'Trading Only'
    ws['E15'] = 'Cumulative (Adj)'
    for col in ['A', 'B', 'C', 'D', 'E']:
        ws[f'{col}15'].font = HEADER_FONT_WHITE
        ws[f'{col}15'].fill = HEADER_FILL
    
    cumulative = 0
    for i, month in enumerate(range(1, 13)):
        row = 16 + i
        month_name = MONTH_NAMES[month]
        
        pdf_pnl = total_pdf_pnl.get(month, 0)
        adj_pnl = total_adjusted_pnl.get(month, 0)
        trd_pnl = total_trading_pnl.get(month, 0)
        cumulative += adj_pnl
        
        ws[f'A{row}'] = month_name
        ws[f'B{row}'] = pdf_pnl
        ws[f'C{row}'] = adj_pnl
        ws[f'D{row}'] = trd_pnl
        ws[f'E{row}'] = cumulative
        
        for col in ['B', 'C', 'D', 'E']:
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            if ws[f'{col}{row}'].value and ws[f'{col}{row}'].value < 0:
                ws[f'{col}{row}'].fill = RED_FILL
            elif ws[f'{col}{row}'].value and ws[f'{col}{row}'].value > 0:
                ws[f'{col}{row}'].fill = GREEN_FILL
    
    # Totals row
    row = 28
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    ws[f'B{row}'] = total_pdf_pnl.sum()
    ws[f'C{row}'] = total_adjusted_pnl.sum()
    ws[f'D{row}'] = total_trading_pnl.sum()
    for col in ['B', 'C', 'D']:
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
        ws[f'{col}{row}'].font = HEADER_FONT
    
    # Set column widths
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 18
    ws.column_dimensions['C'].width = 18
    ws.column_dimensions['D'].width = 18
    ws.column_dimensions['E'].width = 18
    
    # ========================================================================
    # TAB 2: Performance by Grouping
    # ========================================================================
    ws = wb.create_sheet('Performance by Grouping')
    
    # Title
    ws['A1'] = 'Performance by Grouping'
    ws['A1'].font = TITLE_FONT
    
    # --- Section: Annual P&L by Group (PDF) ---
    ws['A3'] = 'Annual P&L by Group (PDF)'
    ws['A3'].font = HEADER_FONT
    
    ws['A5'] = 'Group'
    ws['B5'] = 'PDF P&L'
    ws['C5'] = 'Adjusted P&L'
    ws['D5'] = 'Trading Only'
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}5'].font = HEADER_FONT_WHITE
        ws[f'{col}5'].fill = HEADER_FILL
    
    group_pdf = df_adjusted.groupby('group')['pdf_pnl'].sum().sort_values(ascending=False)
    group_adj = df_adjusted.groupby('group')['adjusted_pnl'].sum()
    group_trading = df_adjusted[~df_adjusted['account'].isin(PASS_THROUGH_ACCOUNTS)].groupby('group')['pdf_pnl'].sum()
    
    row = 6
    for group in ['AM', 'DEV', 'Oracles', 'EMM', 'DMM', 'OTC']:
        ws[f'A{row}'] = group
        ws[f'B{row}'] = group_pdf.get(group, 0)
        ws[f'C{row}'] = group_adj.get(group, 0)
        ws[f'D{row}'] = group_trading.get(group, 0) if group not in ['OTC', 'Oracles'] else 0
        
        for col in ['B', 'C', 'D']:
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            if group in ['OTC', 'Oracles']:
                ws[f'A{row}'].fill = YELLOW_FILL
                ws[f'B{row}'].fill = YELLOW_FILL
                ws[f'C{row}'].fill = YELLOW_FILL
        row += 1
    
    # Total row
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    ws[f'B{row}'] = group_pdf.sum()
    ws[f'C{row}'] = group_adj.sum()
    ws[f'D{row}'] = group_trading.sum()
    for col in ['B', 'C', 'D']:
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
        ws[f'{col}{row}'].font = HEADER_FONT
    
    # --- Section: Monthly P&L by Group ---
    row += 3
    ws[f'A{row}'] = 'Monthly P&L by Group (Adjusted)'
    ws[f'A{row}'].font = HEADER_FONT
    row += 2
    
    # Headers
    ws[f'A{row}'] = 'Group'
    for i, month in enumerate(range(1, 13)):
        col = get_column_letter(i + 2)
        ws[f'{col}{row}'] = MONTH_NAMES[month]
    ws[f'{get_column_letter(14)}{row}'] = 'Year Total'
    
    for col_idx in range(1, 15):
        ws.cell(row=row, column=col_idx).font = HEADER_FONT_WHITE
        ws.cell(row=row, column=col_idx).fill = HEADER_FILL
    
    row += 1
    for group in ['AM', 'DEV', 'Oracles', 'EMM', 'DMM', 'OTC']:
        ws[f'A{row}'] = group
        group_data = df_adjusted[df_adjusted['group'] == group]
        
        year_total = 0
        for month in range(1, 13):
            col = get_column_letter(month + 1)
            month_pnl = group_data[group_data['month'] == month]['adjusted_pnl'].sum()
            ws[f'{col}{row}'] = month_pnl
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            year_total += month_pnl
        
        ws[f'{get_column_letter(14)}{row}'] = year_total
        ws[f'{get_column_letter(14)}{row}'].number_format = MONEY_FORMAT
        
        if group in ['OTC', 'Oracles']:
            for col_idx in range(1, 15):
                ws.cell(row=row, column=col_idx).fill = YELLOW_FILL
        
        row += 1
    
    # Set column widths
    ws.column_dimensions['A'].width = 12
    for i in range(2, 15):
        ws.column_dimensions[get_column_letter(i)].width = 14
    
    # ========================================================================
    # TAB 3: Binance vs Entendre
    # ========================================================================
    ws = wb.create_sheet('Binance vs Entendre')
    
    ws['A1'] = 'BINANCE vs ENTENDRE RECONCILIATION'
    ws['A1'].font = TITLE_FONT
    ws['A3'] = 'Note: Comparing EMM, DMM, AM, OTC. Oracles & DEV are Binance-only (excluded from Entendre).'
    
    ws['A5'] = 'BINANCE (USDT) - Adjusted P&L'
    ws['A5'].font = HEADER_FONT
    
    # Header row
    ws['A7'] = 'Group'
    for i, month in enumerate(range(1, 13)):
        ws.cell(row=7, column=i+2).value = MONTH_NAMES[month]
    ws.cell(row=7, column=14).value = 'Year Total'
    
    for col_idx in range(1, 15):
        ws.cell(row=7, column=col_idx).font = HEADER_FONT_WHITE
        ws.cell(row=7, column=col_idx).fill = HEADER_FILL
    
    row = 8
    for group in ['AM', 'DMM', 'EMM', 'OTC']:
        ws[f'A{row}'] = group
        group_data = df_adjusted[df_adjusted['group'] == group]
        
        year_total = 0
        for month in range(1, 13):
            col = get_column_letter(month + 1)
            month_pnl = group_data[group_data['month'] == month]['adjusted_pnl'].sum()
            ws[f'{col}{row}'] = month_pnl
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            year_total += month_pnl
        
        ws[f'{get_column_letter(14)}{row}'] = year_total
        ws[f'{get_column_letter(14)}{row}'].number_format = MONEY_FORMAT
        row += 1
    
    # Total
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    for month in range(1, 13):
        col = get_column_letter(month + 1)
        total = df_adjusted[df_adjusted['group'].isin(['AM', 'DMM', 'EMM', 'OTC']) & (df_adjusted['month'] == month)]['adjusted_pnl'].sum()
        ws[f'{col}{row}'] = total
        ws[f'{col}{row}'].number_format = MONEY_FORMAT
    
    ws['A14'] = '(Entendre data to be added manually)'
    
    # Set column widths
    ws.column_dimensions['A'].width = 12
    for i in range(2, 15):
        ws.column_dimensions[get_column_letter(i)].width = 14
    
    # ========================================================================
    # TAB 4: PNL by Account (Combined Annual + Monthly)
    # ========================================================================
    ws = wb.create_sheet('PNL by Account')
    
    # --- ANNUAL SECTION ---
    ws['A1'] = 'Annual PNL by Account'
    ws['A1'].font = TITLE_FONT
    
    ws['A3'] = 'Account Name'
    ws['B3'] = 'PDF P&L'
    ws['C3'] = 'Adjusted P&L'
    ws['D3'] = 'Is Pass-Through'
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}3'].font = HEADER_FONT_WHITE
        ws[f'{col}3'].fill = HEADER_FILL
    
    account_pdf = df_adjusted.groupby('account')['pdf_pnl'].sum().sort_values(ascending=False)
    account_adj = df_adjusted.groupby('account')['adjusted_pnl'].sum()
    
    row = 4
    for account in account_pdf.index:
        ws[f'A{row}'] = account
        ws[f'B{row}'] = account_pdf[account]
        ws[f'C{row}'] = account_adj.get(account, account_pdf[account])
        ws[f'D{row}'] = 'Yes' if account in PASS_THROUGH_ACCOUNTS else 'No'
        
        ws[f'B{row}'].number_format = MONEY_FORMAT
        ws[f'C{row}'].number_format = MONEY_FORMAT
        
        if account in PASS_THROUGH_ACCOUNTS:
            for col in ['A', 'B', 'C', 'D']:
                ws[f'{col}{row}'].fill = YELLOW_FILL
        
        row += 1
    
    # Total
    ws[f'A{row}'] = 'TOTAL'
    ws[f'A{row}'].font = HEADER_FONT
    ws[f'B{row}'] = account_pdf.sum()
    ws[f'C{row}'] = account_adj.sum()
    ws[f'B{row}'].number_format = MONEY_FORMAT
    ws[f'C{row}'].number_format = MONEY_FORMAT
    ws[f'B{row}'].font = HEADER_FONT
    ws[f'C{row}'].font = HEADER_FONT
    
    # Trading Only Total
    row += 1
    ws[f'A{row}'] = 'TRADING ONLY (excl pass-throughs)'
    ws[f'A{row}'].font = HEADER_FONT
    trading_accounts = [a for a in account_pdf.index if a not in PASS_THROUGH_ACCOUNTS]
    ws[f'B{row}'] = sum(account_pdf[a] for a in trading_accounts)
    ws[f'C{row}'] = sum(account_adj.get(a, account_pdf[a]) for a in trading_accounts)
    ws[f'B{row}'].number_format = MONEY_FORMAT
    ws[f'C{row}'].number_format = MONEY_FORMAT
    ws[f'B{row}'].fill = GREEN_FILL if ws[f'B{row}'].value >= 0 else RED_FILL
    ws[f'C{row}'].fill = GREEN_FILL if ws[f'C{row}'].value >= 0 else RED_FILL
    
    # --- MONTHLY SECTION ---
    row += 3
    ws[f'A{row}'] = 'Monthly PNL by Account (Adjusted)'
    ws[f'A{row}'].font = TITLE_FONT
    row += 2
    
    # Headers
    ws[f'A{row}'] = 'Account Name'
    for i, month in enumerate(range(1, 13)):
        ws.cell(row=row, column=i+2).value = MONTH_NAMES[month]
    ws.cell(row=row, column=14).value = 'Year Total'
    
    for col_idx in range(1, 15):
        ws.cell(row=row, column=col_idx).font = HEADER_FONT_WHITE
        ws.cell(row=row, column=col_idx).fill = HEADER_FILL
    
    row += 1
    # Data rows
    accounts = df_adjusted['account'].unique()
    for account in sorted(accounts, key=lambda x: -df_adjusted[df_adjusted['account']==x]['adjusted_pnl'].sum()):
        ws[f'A{row}'] = account
        account_data = df_adjusted[df_adjusted['account'] == account]
        
        year_total = 0
        for month in range(1, 13):
            col = get_column_letter(month + 1)
            month_pnl = account_data[account_data['month'] == month]['adjusted_pnl'].sum()
            ws[f'{col}{row}'] = month_pnl
            ws[f'{col}{row}'].number_format = MONEY_FORMAT
            year_total += month_pnl
        
        ws[f'{get_column_letter(14)}{row}'] = year_total
        ws[f'{get_column_letter(14)}{row}'].number_format = MONEY_FORMAT
        
        if account in PASS_THROUGH_ACCOUNTS:
            for col_idx in range(1, 15):
                ws.cell(row=row, column=col_idx).fill = YELLOW_FILL
        
        row += 1
    
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 18
    ws.column_dimensions['C'].width = 18
    ws.column_dimensions['D'].width = 15
    for i in range(2, 15):
        ws.column_dimensions[get_column_letter(i)].width = 14
    
    # ========================================================================
    # TAB 5: PNL by Product (Combined Annual + Monthly)
    # ========================================================================
    ws = wb.create_sheet('PNL by Product')
    
    # --- ANNUAL SECTION ---
    ws['A1'] = 'Annual PNL by Product'
    ws['A1'].font = TITLE_FONT
    
    ws['A3'] = 'Product'
    ws['B3'] = 'Total P&L (PDF)'
    ws['A3'].font = HEADER_FONT_WHITE
    ws['B3'].font = HEADER_FONT_WHITE
    ws['A3'].fill = HEADER_FILL
    ws['B3'].fill = HEADER_FILL
    
    row = 4
    if len(df_detail) > 0:
        product_pnl = df_detail.groupby('product')['pnl'].sum().sort_values(ascending=False)
        
        for product in product_pnl.index:
            ws[f'A{row}'] = product
            ws[f'B{row}'] = product_pnl[product]
            ws[f'B{row}'].number_format = MONEY_FORMAT
            row += 1
        
        ws[f'A{row}'] = 'TOTAL'
        ws[f'A{row}'].font = HEADER_FONT
        ws[f'B{row}'] = product_pnl.sum()
        ws[f'B{row}'].number_format = MONEY_FORMAT
        ws[f'B{row}'].font = HEADER_FONT
    
    # --- MONTHLY SECTION ---
    row += 3
    ws[f'A{row}'] = 'Monthly PNL by Product (PDF)'
    ws[f'A{row}'].font = TITLE_FONT
    row += 2
    
    # Headers
    ws[f'A{row}'] = 'Product'
    for i, month in enumerate(range(1, 13)):
        ws.cell(row=row, column=i+2).value = MONTH_NAMES[month]
    ws.cell(row=row, column=14).value = 'Year Total'
    
    for col_idx in range(1, 15):
        ws.cell(row=row, column=col_idx).font = HEADER_FONT_WHITE
        ws.cell(row=row, column=col_idx).fill = HEADER_FILL
    
    row += 1
    if len(df_detail) > 0:
        products = [p for p in df_detail['product'].unique() if pd.notna(p)]
        for product in sorted(products):
            ws[f'A{row}'] = product
            product_data = df_detail[df_detail['product'] == product]
            
            year_total = 0
            for month in range(1, 13):
                col = get_column_letter(month + 1)
                month_pnl = product_data[product_data['month'] == month]['pnl'].sum()
                ws[f'{col}{row}'] = month_pnl
                ws[f'{col}{row}'].number_format = MONEY_FORMAT
                year_total += month_pnl
            
            ws[f'{get_column_letter(14)}{row}'] = year_total
            ws[f'{get_column_letter(14)}{row}'].number_format = MONEY_FORMAT
            
            row += 1
    
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 18
    for i in range(2, 15):
        ws.column_dimensions[get_column_letter(i)].width = 14
    
    # ========================================================================
    # TAB 8: Full Detail
    # ========================================================================
    ws = wb.create_sheet('Full Detail')
    
    ws['A1'] = 'Full Detail (All Records)'
    ws['A1'].font = TITLE_FONT
    
    # Headers
    headers = ['Month', 'Group', 'Account Name', 'UID', 'Product', 'Total PNL (USDT)']
    for i, header in enumerate(headers):
        ws.cell(row=3, column=i+1).value = header
        ws.cell(row=3, column=i+1).font = HEADER_FONT_WHITE
        ws.cell(row=3, column=i+1).fill = HEADER_FILL
    
    if len(df_detail) > 0:
        row = 4
        for _, record in df_detail.sort_values(by=['month', 'account']).iterrows():
            ws.cell(row=row, column=1).value = MONTH_NAMES[record['month']]
            ws.cell(row=row, column=2).value = record['group']
            ws.cell(row=row, column=3).value = record['account']
            ws.cell(row=row, column=4).value = record.get('uid', '')
            ws.cell(row=row, column=5).value = record['product']
            ws.cell(row=row, column=6).value = record['pnl']
            ws.cell(row=row, column=6).number_format = MONEY_FORMAT
            
            if record['account'] in PASS_THROUGH_ACCOUNTS:
                for col in range(1, 7):
                    ws.cell(row=row, column=col).fill = YELLOW_FILL
            
            row += 1
    
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 10
    ws.column_dimensions['C'].width = 30
    ws.column_dimensions['D'].width = 12
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 18
    
    # Save
    wb.save(OUTPUT_FILE)
    print(f'\nSaved to: {OUTPUT_FILE}')

# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print('='*70)
    print('REBUILDING BINANCE 2025 ANNUAL SUMMARY')
    print('='*70)
    
    print('\nLoading monthly data...')
    df_detail, df_adjusted = load_all_monthly_data()
    
    print(f'\n  Total detail records: {len(df_detail)}')
    print(f'  Total adjusted records: {len(df_adjusted)}')
    
    print('\nGenerating Annual Summary...')
    create_annual_summary(df_detail, df_adjusted)
    
    print('\n' + '='*70)
    print('SUMMARY')
    print('='*70)
    
    # Calculate totals
    total_pdf = df_adjusted['pdf_pnl'].sum()
    total_adj = df_adjusted['adjusted_pnl'].sum()
    trading_only = df_adjusted[~df_adjusted['account'].isin(PASS_THROUGH_ACCOUNTS)]['pdf_pnl'].sum()
    
    print(f'PDF P&L:         ${total_pdf:>15,.2f}')
    print(f'Adjusted P&L:    ${total_adj:>15,.2f}')
    print(f'Trading Only:    ${trading_only:>15,.2f}')
    
    print('\nDONE!')
