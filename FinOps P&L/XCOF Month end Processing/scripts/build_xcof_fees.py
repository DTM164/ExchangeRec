"""
Build XCOF Fee file for January 2026 from Nav Review Fees Summary sheet.
Reads FX rates from the Check tab, fee data from Fees Summary.
"""
import openpyxl

# Configuration
PERIOD = "202601"
PERIOD_LABEL = "January 2026"
IS_QUARTERLY = False  # Jan is not quarter-end (Mar, Jun, Sep, Dec are)

src_path = r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\Jan\Jan Nav Review Jan 2026 FINAL.xlsx'
dest_dir = r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees'

if IS_QUARTERLY:
    dest_name = "%s XCOF Management & Performance Fees.xlsx" % PERIOD
else:
    dest_name = "%s XCOF Management Fees.xlsx" % PERIOD

dest_path = "%s\\%s" % (dest_dir, dest_name)

# -------------------------------------------------------------------
# 1. Read fees from Nav Review Fees Summary
# -------------------------------------------------------------------
print("Reading fees from Nav Review...")
src_wb = openpyxl.load_workbook(src_path, data_only=True)
ws_fees = src_wb['Fees Summary']

fees_data = []
for row in ws_fees.iter_rows(min_row=2, max_row=ws_fees.max_row, values_only=True):
    fund, currency, mgmt_fee, perf_fee = row[0], row[1], row[2], row[3]
    if fund:
        fees_data.append({
            'fund': fund,
            'currency': currency,
            'mgmt_fee': mgmt_fee if mgmt_fee else 0,
            'perf_fee': perf_fee if perf_fee else 0,
        })

# -------------------------------------------------------------------
# 2. Read FX rates from Check tab (row 3-8, column 10)
# -------------------------------------------------------------------
ws_check = src_wb['Check']
fx_rates = {}

# Fund name mapping: Check tab uses fund names in col 2 (rows 3-8)
for row in ws_check.iter_rows(min_row=3, max_row=8, min_col=2, max_col=10, values_only=False):
    fund_name = row[0].value  # column B
    rate = row[8].value       # column J (index 8 in 0-based from col B)
    if fund_name and rate:
        fx_rates[fund_name] = rate

src_wb.close()

print("Fees extracted:")
for f in fees_data:
    print("  %s: mgmt=%.8f %s, perf=%.8f" % (f['fund'], f['mgmt_fee'], f['currency'], f['perf_fee']))

print("\nFX rates:")
for fund, rate in fx_rates.items():
    print("  %s: %s" % (fund, rate))

# -------------------------------------------------------------------
# 3. Fund metadata (fixed account IDs from the portal)
# -------------------------------------------------------------------
FUND_META = {
    'XCOF Original': {
        'acct_id': 1996,
        'acct_name': 'XCOF Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 2912,
        'perf_acct_name': 'XCOF Performance Fee Payable',
    },
    'XCOF DH BTC': {
        'acct_id': 2279,
        'acct_name': 'XCOF DH BTC Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 2280,
        'perf_acct_name': 'XCOF DH BTC Performance Fee Payable',
    },
    'XCOF Trend USD': {
        'acct_id': 2658,
        'acct_name': 'XCOF Trend Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 2659,
        'perf_acct_name': 'XCOF Trend Performance Fee Payable',
    },
    'XCOF Trend BTC': {
        'acct_id': 3054,
        'acct_name': 'XCOF Trend BTC Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 3116,
        'perf_acct_name': 'XCOF Trend BTC Performance Fee Payable',
    },
    'XCOF Trend ETH': {
        'acct_id': 3157,
        'acct_name': 'XCOF Trend ETH Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 3158,
        'perf_acct_name': 'XCOF Trend ETH Performance Fee Payable',
    },
    'XCOF Trend SOL': {
        'acct_id': 3055,
        'acct_name': 'XCOF Trend SOL Management Fee Payable',
        'legal_entity': 'XCOF',
        'perf_acct_id': 3117,
        'perf_acct_name': 'XCOF Trend SOL Performance Fee Payable',
    },
}

# Currency to Fireblocks payment currency mapping
CCY_TO_FB = {
    'USD': 'USDT',
    'BTC': 'BTC',
    'ETH': 'ETH',
    'SOL': 'SOL',
}

# -------------------------------------------------------------------
# 4. Build the workbook
# -------------------------------------------------------------------
print("\nBuilding fee file...")
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'MIF payable'

# Header row
headers = ['Type', 'Current / Noncurrent', 'Subtype', 'AccountId', 'Account Name',
           'Fund', 'Legal Entity', 'Balance in Currency', 'Currency', 'ABSVALUE',
           'Conversion Rate', 'Balance in USD', 'LCY Balance']
for col, h in enumerate(headers, 1):
    ws.cell(row=1, column=col, value=h)

# Management fee rows
row_num = 2
for fd in fees_data:
    fund = fd['fund']
    meta = FUND_META.get(fund, {})
    ccy = fd['currency']
    mgmt = fd['mgmt_fee']
    abs_val = abs(mgmt)
    conv_rate = fx_rates.get(fund, 1.0)
    usd_bal = mgmt * conv_rate
    lcy_bal = usd_bal

    ws.cell(row=row_num, column=1, value='LIABILITIES')
    ws.cell(row=row_num, column=2, value='Current')
    ws.cell(row=row_num, column=3, value='CURRENT LIABILITIES')
    ws.cell(row=row_num, column=4, value=meta.get('acct_id', ''))
    ws.cell(row=row_num, column=5, value=meta.get('acct_name', ''))
    ws.cell(row=row_num, column=6, value=fund)
    ws.cell(row=row_num, column=7, value=meta.get('legal_entity', 'XCOF'))
    ws.cell(row=row_num, column=8, value=mgmt)
    ws.cell(row=row_num, column=9, value=ccy)
    ws.cell(row=row_num, column=10, value=abs_val)
    ws.cell(row=row_num, column=11, value=conv_rate)
    ws.cell(row=row_num, column=12, value=usd_bal)
    ws.cell(row=row_num, column=13, value=lcy_bal)
    row_num += 1

# Blank row
row_num += 1

# Fireblocks description header for management fees
ws.cell(row=row_num, column=1, value='Fireblocks Description:')
ws.cell(row=row_num, column=6, value='Fund')
ws.cell(row=row_num, column=7, value='Amount')
ws.cell(row=row_num, column=8, value='Currency')
row_num += 1

# Fireblocks management fee payment lines
for fd in fees_data:
    fund = fd['fund']
    ccy = fd['currency']
    mgmt = fd['mgmt_fee']
    abs_val = abs(mgmt)
    fb_ccy = CCY_TO_FB.get(ccy, ccy)

    desc = "Payment of %s Management Fees as at %s" % (fund, PERIOD_LABEL)
    ws.cell(row=row_num, column=1, value=desc)
    ws.cell(row=row_num, column=6, value=fund)
    ws.cell(row=row_num, column=7, value=abs_val)
    ws.cell(row=row_num, column=8, value=fb_ccy)
    row_num += 1

# If quarterly, add performance fee section
if IS_QUARTERLY:
    row_num += 2  # blank rows

    # Performance fee liability rows header
    perf_headers = ['Type', 'Current / Noncurrent', 'Subtype', 'AccountId', 'Account Name',
                    'Fund', 'Legal Entity', 'Balance in Currency', 'Currency', 'ABS VALUE',
                    'Conversion Rate', 'Balance in USD']
    # No separate header for perf - follows same structure
    # Add perf fee rows directly
    for fd in fees_data:
        fund = fd['fund']
        meta = FUND_META.get(fund, {})
        ccy = fd['currency']
        perf = fd['perf_fee']
        abs_val = abs(perf)
        conv_rate = fx_rates.get(fund, 1.0)
        usd_bal = perf * conv_rate

        ws.cell(row=row_num, column=1, value='LIABILITIES')
        ws.cell(row=row_num, column=2, value='Current')
        ws.cell(row=row_num, column=3, value='CURRENT LIABILITIES')
        ws.cell(row=row_num, column=4, value=meta.get('perf_acct_id', ''))
        ws.cell(row=row_num, column=5, value=meta.get('perf_acct_name', ''))
        ws.cell(row=row_num, column=6, value=fund)
        ws.cell(row=row_num, column=7, value=meta.get('legal_entity', 'XCOF'))
        ws.cell(row=row_num, column=8, value=perf)
        ws.cell(row=row_num, column=9, value=ccy)
        ws.cell(row=row_num, column=10, value=abs_val)
        ws.cell(row=row_num, column=11, value=conv_rate)
        ws.cell(row=row_num, column=12, value=usd_bal)
        row_num += 1

    row_num += 1

    # Fireblocks description header for performance fees
    ws.cell(row=row_num, column=1, value='Fireblocks Description:')
    ws.cell(row=row_num, column=6, value='Fund')
    ws.cell(row=row_num, column=7, value='Amount')
    ws.cell(row=row_num, column=8, value='Currency')
    row_num += 1

    for fd in fees_data:
        fund = fd['fund']
        ccy = fd['currency']
        perf = fd['perf_fee']
        abs_val = abs(perf)
        fb_ccy = CCY_TO_FB.get(ccy, ccy)

        desc = "Payment of %s Performance Fees as at %s" % (fund, PERIOD_LABEL)
        ws.cell(row=row_num, column=1, value=desc)
        ws.cell(row=row_num, column=6, value=fund)
        ws.cell(row=row_num, column=7, value=abs_val)
        ws.cell(row=row_num, column=8, value=fb_ccy)
        row_num += 1

# -------------------------------------------------------------------
# 5. Save
# -------------------------------------------------------------------
wb.save(dest_path)
print("\nFile saved: %s" % dest_path)
print("Done!")
