"""
Compare March 2026 Activity Tracker vs Capital Roll History ending balances.

Reads Feb 2026 (20260228) NAV packages for:
  1. Investor Capital Roll History -> ending balances
  2. Account Statement -> NET ROR MTD

Then compares activity tracker items against projected balances.
"""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"

ACTIVITY_TRACKER = [
    {"investor": "Raphael Guilleminot", "fund": "Trend USD", "currency": "USDC", "amount": 1085765.0, "activity": "Redemption", "full_red": True, "doc_date": "2026-01-08", "start_day": "2026-02-28"},
    {"investor": "Lagodivilla", "fund": "DH BTC", "currency": "BTC", "amount": 24.409230, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-20", "start_day": "2026-03-01"},
    {"investor": "Lagodivilla", "fund": "Trend BTC", "currency": "BTC", "amount": 4.302744, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-20", "start_day": "2026-03-01"},
    {"investor": "Universal Trustee (Malaysia) Berhad", "fund": "DH BTC", "currency": "BTC", "amount": 1.52, "activity": "Redemption", "full_red": False, "doc_date": "2026-01-22", "start_day": "2026-02-28"},
    {"investor": "Sotirios Papaioannou", "fund": "Trend BTC", "currency": "BTC", "amount": 0.611006800, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-20", "start_day": "2026-03-01"},
    {"investor": "Laurent Depolla", "fund": "Trend BTC", "currency": "BTC", "amount": 0.021395200, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-20", "start_day": "2026-03-01"},
    {"investor": "Sidhart Wahi", "fund": "DH BTC", "currency": "BTC", "amount": 1.000, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-04", "start_day": "2026-03-01"},
    {"investor": "Daniel Delgado", "fund": "Trend USD", "currency": "USDC", "amount": 7000.0, "activity": "Swap", "full_red": False, "doc_date": "2026-02-25", "start_day": "2026-03-01"},
    {"investor": "A Sik Consulting", "fund": "Trend BTC", "currency": "BTC", "amount": 0.48224758, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-26", "start_day": "2026-03-01"},
    {"investor": "A Sik Consulting", "fund": "Trend ETH", "currency": "ETH", "amount": 14.92733684, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-26", "start_day": "2026-03-01"},
    {"investor": "A Sik Consulting", "fund": "Trend SOL", "currency": "SOL", "amount": 201.09365278, "activity": "Subscription", "full_red": False, "doc_date": "2026-02-26", "start_day": "2026-03-01"},
    {"investor": "Artisan Boulangerie", "fund": "DH BTC", "currency": "BTC", "amount": 15.804834, "activity": "Redemption", "full_red": True, "doc_date": "2026-02-26", "start_day": "2026-02-28"},
]

FUND_ZIP_MAP = {
    "DH BTC": "20260228_XCOF DH BTC_NavPortalPackage.zip",
    "Original": "20260228_XCOF Original USD_NavPortalPackage.zip",
    "Trend BTC": "20260228_XCOF Trend BTC_NavPortalPackage.zip",
    "Trend ETH": "20260228_XCOF Trend ETH_NavPortalPackage.zip",
    "Trend SOL": "20260228_XCOF Trend SOL_NavPortalPackage.zip",
    "Trend USD": "20260228_XCOF Trend USD_NavPortalPackage.zip",
}


def read_capital_roll(filepath):
    investors = {}
    try:
        wb = openpyxl.load_workbook(filepath, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            header_row = None
            headers = {}
            for r in range(1, 15):
                for c in range(1, 30):
                    v = ws.cell(row=r, column=c).value
                    if v and 'Investor Name' in str(v):
                        header_row = r
                        break
                if header_row:
                    break

            if not header_row:
                for r in range(1, 15):
                    row_vals = []
                    for c in range(1, 30):
                        v = ws.cell(row=r, column=c).value
                        if v:
                            row_vals.append((c, str(v).strip()))
                    if len(row_vals) >= 3:
                        header_row = r
                        break

            if not header_row:
                continue

            for c in range(1, 30):
                v = ws.cell(row=header_row, column=c).value
                if v:
                    headers[str(v).strip()] = c

            name_col = None
            ending_col = None
            additions_col = None
            redemptions_col = None

            for h, c in headers.items():
                hl = h.lower()
                if 'investor' in hl and 'name' in hl:
                    name_col = c
                elif 'name' in hl and not name_col:
                    name_col = c
                if 'ending' in hl and 'balance' in hl:
                    ending_col = c
                if 'addition' in hl:
                    additions_col = c
                if 'redemption' in hl or 'withdrawal' in hl:
                    redemptions_col = c

            if not name_col or not ending_col:
                continue

            for r in range(header_row + 1, header_row + 80):
                name = ws.cell(row=r, column=name_col).value
                if not name:
                    continue
                name = str(name).strip()
                if name.lower() in ('total', 'total:', 'grand total', ''):
                    continue

                ending = ws.cell(row=r, column=ending_col).value
                try:
                    ending = float(ending) if ending else 0.0
                except (ValueError, TypeError):
                    ending = 0.0

                additions = None
                if additions_col:
                    av = ws.cell(row=r, column=additions_col).value
                    try:
                        additions = float(av) if av else 0.0
                    except (ValueError, TypeError):
                        additions = 0.0

                redemptions = None
                if redemptions_col:
                    rv = ws.cell(row=r, column=redemptions_col).value
                    try:
                        redemptions = float(rv) if rv else 0.0
                    except (ValueError, TypeError):
                        redemptions = 0.0

                investors[name] = {
                    'ending_balance': ending,
                    'additions': additions,
                    'redemptions': redemptions,
                    'sheet': sn,
                }

        wb.close()
    except Exception as e:
        print(f"    ERROR reading {filepath}: {e}")
    return investors


def read_ror(filepath):
    try:
        wb = openpyxl.load_workbook(filepath, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            if 'account statement' in sn.lower():
                ws = wb[sn]
                for r in range(1, 50):
                    c1 = ws.cell(row=r, column=1).value
                    if c1 and str(c1).strip() == 'NET ROR:':
                        mtd = ws.cell(row=r, column=2).value
                        ytd = ws.cell(row=r, column=4).value
                        wb.close()
                        return float(mtd) if mtd else None, float(ytd) if ytd else None
        wb.close()
    except Exception as e:
        print(f"    ERROR reading ROR from {filepath}: {e}")
    return None, None


# ============================================================
# STEP 1: Extract all data from Feb 2026 NAV packages
# ============================================================
print("=" * 100)
print("STEP 1: READING FEB 2026 NAV PACKAGES (Capital Roll + ROR)")
print("=" * 100)

cap_roll_data = {}
ror_data = {}

for fund, zipname in FUND_ZIP_MAP.items():
    zip_path = os.path.join(nav_dir, zipname)
    if not os.path.exists(zip_path):
        print(f"\n  WARNING: {zipname} not found")
        continue

    extract_dir = os.path.join(tempfile.gettempdir(), f"feb26_{fund.replace(' ', '_')}")
    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)
    os.makedirs(extract_dir)

    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            try:
                z.extractall(extract_dir, pwd=pwd.encode())
            except RuntimeError:
                z.extractall(extract_dir)
    except Exception as e:
        print(f"  ERROR extracting {zipname}: {e}")
        continue

    print(f"\n{'─'*80}")
    print(f"  {fund} ({zipname})")

    for root, dirs, files in os.walk(extract_dir):
        for f2 in files:
            if not f2.lower().endswith(('.xlsx', '.xlsm')) or f2.startswith('~$'):
                continue
            fp = os.path.join(root, f2)
            fn_lower = f2.lower()

            if 'capital roll' in fn_lower or 'investor capital' in fn_lower:
                print(f"    Capital Roll: {f2}")
                invs = read_capital_roll(fp)
                if invs:
                    cap_roll_data[fund] = invs
                    for name, data in invs.items():
                        add_str = f"  Add={data['additions']:.8f}" if data['additions'] else ""
                        red_str = f"  Red={data['redemptions']:.8f}" if data['redemptions'] else ""
                        print(f"      {name}: Ending={data['ending_balance']:.8f}{add_str}{red_str}")

            elif 'crypto' not in fn_lower and 'notebook' not in fn_lower:
                mtd, ytd = read_ror(fp)
                if mtd is not None:
                    ror_data[fund] = mtd
                    print(f"    ROR: MTD={mtd*100:.4f}%  YTD={ytd*100:.4f}%" if ytd else f"    ROR: MTD={mtd*100:.4f}%")

    shutil.rmtree(extract_dir, ignore_errors=True)


# ============================================================
# STEP 2: Compare activity tracker vs capital roll
# ============================================================
print("\n\n" + "=" * 100)
print("STEP 2: COMPARISON - ACTIVITY TRACKER vs CAPITAL ROLL + ROR")
print("=" * 100)


def find_investor(investor_name, fund, cap_roll_data):
    fund_key = fund.split("/")[0].strip()
    if fund_key == "Trend USD/USDC" or fund_key == "Trend USD/L":
        fund_key = "Trend USD"

    if fund_key in cap_roll_data:
        for cr_name, cr_data in cap_roll_data[fund_key].items():
            inv_low = investor_name.lower()
            cr_low = cr_name.lower()
            if inv_low in cr_low or cr_low in inv_low:
                return cr_data, cr_name, fund_key
            inv_words = set(inv_low.split())
            cr_words = set(cr_low.split())
            if len(inv_words & cr_words) >= 2:
                return cr_data, cr_name, fund_key

    return None, None, fund_key


for item in ACTIVITY_TRACKER:
    investor = item['investor']
    fund = item['fund']
    amount = item['amount']
    activity = item['activity']
    currency = item['currency']
    full_red = item['full_red']

    print(f"\n{'─'*80}")
    print(f"  {investor} | {fund} | {currency} {amount:,.8f} | {activity} | 100%Red={full_red}")
    print(f"  Doc: {item['doc_date']}  Start: {item['start_day']}")

    cr_data, cr_name, fund_key = find_investor(investor, fund, cap_roll_data)
    mtd_return = ror_data.get(fund_key)

    if cr_data:
        ending = cr_data['ending_balance']
        print(f"  Cap Roll (Feb 2026, {fund_key}): {cr_name}")
        print(f"    Ending Balance: {ending:,.8f} {currency}")

        if cr_data.get('additions'):
            print(f"    Additions (Feb):    {cr_data['additions']:,.8f}")
        if cr_data.get('redemptions'):
            print(f"    Redemptions (Feb):  {cr_data['redemptions']:,.8f}")

        if mtd_return is not None:
            projected = ending * (1 + mtd_return)
            print(f"    Feb ROR MTD: {mtd_return*100:.4f}%")
            print(f"    Projected (ending * (1+ROR)): {projected:,.8f}")
        else:
            projected = ending
            print(f"    No ROR data for {fund_key}")

        if activity == "Redemption":
            if full_red:
                diff = amount - abs(projected)
                pct_diff = (diff / abs(projected) * 100) if projected != 0 else 0
                print(f"\n    >>> 100% REDEMPTION CHECK:")
                print(f"        Tracker Amount:     {amount:,.8f}")
                print(f"        Projected Balance:  {abs(projected):,.8f}")
                print(f"        Difference:         {diff:,.8f} ({pct_diff:+.4f}%)")
                if abs(pct_diff) < 1:
                    print(f"        RESULT: MATCH (within 1%)")
                elif abs(pct_diff) < 5:
                    print(f"        RESULT: APPROXIMATE (within 5%)")
                else:
                    print(f"        RESULT: ** MISMATCH ** ({abs(pct_diff):.1f}%)")
            else:
                pct_of_balance = (amount / abs(ending) * 100) if ending != 0 else 0
                print(f"\n    >>> PARTIAL REDEMPTION:")
                print(f"        Tracker Amount:  {amount:,.8f}")
                print(f"        % of Balance:    {pct_of_balance:.2f}%")

        elif activity == "Subscription":
            print(f"\n    >>> SUBSCRIPTION (new capital):")
            print(f"        Tracker Amount:  {amount:,.8f}")
            if ending > 0:
                pct_increase = (amount / ending * 100)
                print(f"        % of existing:   {pct_increase:.2f}%")

        elif activity == "Swap":
            print(f"\n    >>> SWAP:")
            print(f"        Tracker Amount:  {amount:,.8f}")
            if ending > 0:
                pct_of_balance = (amount / ending * 100)
                print(f"        % of Balance:   {pct_of_balance:.2f}%")
    else:
        print(f"  ** NO CAPITAL ROLL DATA for {investor} in {fund_key} **")
        if activity == "Subscription":
            print(f"    (Likely new subscriber)")


# ============================================================
# STEP 3: Summary
# ============================================================
print("\n\n" + "=" * 100)
print("SUMMARY")
print("=" * 100)

print("\nFeb 2026 Capital Roll data:")
for fund, invs in sorted(cap_roll_data.items()):
    print(f"  {fund}: {len(invs)} investors")

print("\nFeb 2026 Returns (NET ROR MTD):")
for fund in ["DH BTC", "Trend USD", "Trend BTC", "Trend ETH", "Trend SOL", "Original"]:
    mtd = ror_data.get(fund)
    print(f"  {fund}: {mtd*100:.4f}%" if mtd else f"  {fund}: NOT FOUND")

print("\nDone.")
