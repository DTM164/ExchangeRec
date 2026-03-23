import pandas as pd
import os

base = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton"
files = sorted([f for f in os.listdir(base) if f.endswith('.xlsx') and not f.startswith('~$')])

# We already know the raw data totals from the first run. Let's use QUANTITY_WALK (small) 
# plus the known raw totals to build the summary.

# Known raw totals from first run
raw_totals = {
    '2024-10': {'rows': 1, 'total_cc': 6667.3332},
    '2024-12': {'rows': 55410, 'total_cc': 6030072.2966},
    '2025-01': {'rows': 156284, 'total_cc': 17708414.1240},
    '2025-02': {'rows': 216655, 'total_cc': 27575368.0337},
    '2025-03': {'rows': 365890, 'total_cc': 9112692.7974},
    '2025-04': {'rows': 659114, 'total_cc': 6022017.7115},
    '2025-05': {'rows': 1137050, 'total_cc': 7883009.2942},
    '2025-06': {'rows': 1379955, 'total_cc': 9435631.3080},
    '2025-07': {'rows': 1891558, 'total_cc': 16590616.7083},
    '2025-08': {'rows': 1962647, 'total_cc': 26654503.6207},
    '2025-09': {'rows': 2130982, 'total_cc': 21396014.8919},
    '2025-10': {'rows': 1704929, 'total_cc': 10821731.4087},
    '2025-11': {'rows': 615355, 'total_cc': 7209332.6682},
    '2025-12': {'rows': 507456, 'total_cc': 11578376.9683},
    '2026-01': {'rows': 283131, 'total_cc': 2890126.6149},
}

results = []

for fname in files:
    fpath = os.path.join(base, fname)
    month_str = fname.replace('CANTON-REWARDS-', '').replace('.xlsx', '')
    
    print(f"Reading QUANTITY_WALK from {fname} ...", end=" ", flush=True)
    
    try:
        df_walk = pd.read_excel(fpath, sheet_name='QUANTITY_WALK')
        
        walk_info = {}
        meta = {}
        
        for _, row in df_walk.iterrows():
            tmpl = str(row.get('Template', ''))
            rec_count = row.get('Record Count', '')
            total_cc = row.get('Total CC', '')
            
            if tmpl == 'ValidatorRewardCoupon':
                walk_info['validator_count'] = int(rec_count) if pd.notna(rec_count) else 0
                walk_info['validator_cc'] = float(total_cc) if pd.notna(total_cc) else 0
            elif tmpl == 'AppRewardCoupon':
                walk_info['app_count'] = int(rec_count) if pd.notna(rec_count) else 0
                walk_info['app_cc'] = float(total_cc) if pd.notna(total_cc) else 0
            elif tmpl == 'ValidatorLivenessActivityRecord':
                walk_info['liveness_count'] = int(rec_count) if pd.notna(rec_count) else 0
                walk_info['liveness_cc'] = float(total_cc) if pd.notna(total_cc) else 0
            elif tmpl == 'SvRewardCoupon':
                walk_info['sv_count'] = int(rec_count) if pd.notna(rec_count) else 0
                walk_info['sv_cc'] = float(total_cc) if pd.notna(total_cc) else 0
            elif tmpl == 'Grand Total':
                walk_info['grand_total_count'] = int(rec_count) if pd.notna(rec_count) else 0
                walk_info['grand_total_cc'] = float(total_cc) if pd.notna(total_cc) else 0
            elif tmpl == 'Total Raw Rows':
                meta['total_raw_rows'] = rec_count
            elif tmpl == 'Sum of Template Counts':
                meta['sum_template_counts'] = rec_count
                meta['sum_template_status'] = total_cc
            elif tmpl == 'Total CC from Raw':
                meta['total_cc_raw'] = rec_count
            elif tmpl == 'Total CC from Templates':
                meta['total_cc_templates'] = rec_count
                meta['total_cc_status'] = total_cc
            elif tmpl == 'Month':
                meta['month'] = rec_count
            elif tmpl == 'First Round':
                meta['first_round'] = rec_count
            elif tmpl == 'Last Round':
                meta['last_round'] = rec_count
            elif tmpl == 'First Date':
                meta['first_date'] = rec_count
            elif tmpl == 'Last Date':
                meta['last_date'] = rec_count
        
        raw = raw_totals.get(month_str, {})
        
        rec = {
            'month': month_str,
            **walk_info,
            **meta,
            'raw_rows': raw.get('rows', 0),
            'raw_total_cc': raw.get('total_cc', 0),
        }
        
        results.append(rec)
        print("OK")
        
    except Exception as e:
        print(f"ERROR: {e}")

# =====================================================================
# SUMMARY OUTPUT
# =====================================================================

print("\n" + "="*140)
print("CANTON REWARDS - ALL MONTHS SUMMARY")
print("="*140)

header = f"{'Month':<10} {'Rows':>10} {'Validator CC':>20} {'App CC':>20} {'Liveness#':>10} {'SV CC':>12} {'Walk Total CC':>20} {'Raw Total CC':>20} {'Diff':>12}"
print(f"\n{header}")
print("-"*140)

for r in results:
    vcc = r.get('validator_cc', 0)
    acc = r.get('app_cc', 0)
    lc = r.get('liveness_count', 0)
    scc = r.get('sv_cc', 0)
    gtcc = r.get('grand_total_cc', 0)
    rcc = r.get('raw_total_cc', 0)
    diff = abs(gtcc - rcc) if gtcc and rcc else 0
    rows = r.get('raw_rows', 0)
    
    print(f"{r['month']:<10} {rows:>10,} {vcc:>20,.4f} {acc:>20,.4f} {lc:>10,} {scc:>12,.4f} {gtcc:>20,.4f} {rcc:>20,.4f} {diff:>12,.6f}")

# =====================================================================
# 2025 ONLY
# =====================================================================

print("\n\n" + "="*140)
print("2025 CANTON REWARDS SUMMARY (Jan-Dec 2025)")
print("="*140)

header2 = f"{'Month':<10} {'Rows':>10} {'Validator CC':>20} {'App CC':>20} {'Liveness#':>10} {'Total CC':>20} {'First Round':>12} {'Last Round':>12} {'Date Range':<25}"
print(f"\n{header2}")
print("-"*145)

t_rows = 0
t_vcc = 0
t_acc = 0
t_total = 0

for r in results:
    if not r['month'].startswith('2025'):
        continue
    
    vcc = r.get('validator_cc', 0)
    acc = r.get('app_cc', 0)
    lc = r.get('liveness_count', 0)
    rcc = r.get('raw_total_cc', 0)
    rows = r.get('raw_rows', 0)
    fr = r.get('first_round', '')
    lr = r.get('last_round', '')
    fd = str(r.get('first_date', ''))[:10]
    ld = str(r.get('last_date', ''))[:10]
    
    print(f"{r['month']:<10} {rows:>10,} {vcc:>20,.4f} {acc:>20,.4f} {lc:>10,} {rcc:>20,.4f} {str(fr):>12} {str(lr):>12} {fd} to {ld}")
    
    t_rows += rows
    t_vcc += vcc
    t_acc += acc
    t_total += rcc

print("-"*145)
print(f"{'2025 TOTAL':<10} {t_rows:>10,} {t_vcc:>20,.4f} {t_acc:>20,.4f} {'':>10} {t_total:>20,.4f}")
print(f"\nValidator Reward % of Total: {t_vcc/t_total*100:.2f}%")
print(f"App Reward % of Total:       {t_acc/t_total*100:.2f}%")

# =====================================================================
# VALIDATION CHECKS
# =====================================================================

print("\n\n" + "="*100)
print("VALIDATION CHECKS")
print("="*100)

all_ok = True

for r in results:
    issues = []
    
    # Check 1: Walk Grand Total vs Raw Total tie
    gtcc = r.get('grand_total_cc', 0)
    rcc = r.get('raw_total_cc', 0)
    diff = abs(gtcc - rcc)
    if diff > 0.01:
        issues.append(f"Walk Grand Total ({gtcc:,.4f}) vs Raw Total ({rcc:,.4f}) diff = {diff:.6f}")
    
    # Check 2: Liveness CC should be 0
    lcc = r.get('liveness_cc', 0)
    if lcc != 0:
        issues.append(f"Liveness has non-zero CC: {lcc:.4f}")
    
    # Check 3: SV CC should be 0
    scc = r.get('sv_cc', 0)
    if scc != 0:
        issues.append(f"SvRewardCoupon has non-zero CC: {scc:.4f}")
    
    # Check 4: Row count tie
    walk_count = r.get('grand_total_count', 0)
    raw_rows = r.get('raw_rows', 0)
    if walk_count != raw_rows and raw_rows > 0:
        issues.append(f"Walk count ({walk_count:,}) vs Raw rows ({raw_rows:,}) mismatch")
    
    # Check 5: Validator + App + Liveness + SV counts = Grand Total count
    vc = r.get('validator_count', 0)
    ac = r.get('app_count', 0)
    lc = r.get('liveness_count', 0)
    sc = r.get('sv_count', 0)
    sum_counts = vc + ac + lc + sc
    if sum_counts != walk_count and walk_count > 0:
        issues.append(f"Sum of template counts ({sum_counts:,}) != Grand Total count ({walk_count:,})")
    
    # Check 6: Validator CC + App CC should = Grand Total CC (since liveness=0, sv=0)
    vcc = r.get('validator_cc', 0)
    acc = r.get('app_cc', 0)
    sum_cc = vcc + acc
    if abs(sum_cc - gtcc) > 0.01 and gtcc > 0:
        issues.append(f"Validator CC + App CC ({sum_cc:,.4f}) != Grand Total CC ({gtcc:,.4f})")
    
    if issues:
        all_ok = False
        print(f"\n{r['month']}: ISSUES FOUND")
        for iss in issues:
            print(f"  - {iss}")
    else:
        print(f"{r['month']}: PASSED (rows tied, CC tied, templates balanced)")

if all_ok:
    print("\n*** ALL MONTHS PASSED ALL VALIDATION CHECKS ***")

# =====================================================================
# ROUND CONTINUITY
# =====================================================================

print("\n\n" + "="*100)
print("ROUND CONTINUITY CHECK (no gaps between months)")
print("="*100)

prev_lr = None
prev_month = None
continuity_ok = True

for r in results:
    fr = r.get('first_round', None)
    lr = r.get('last_round', None)
    
    if prev_lr is not None and fr is not None:
        expected = int(prev_lr) + 1
        actual = int(fr)
        gap = actual - expected
        if gap == 0:
            print(f"{prev_month} -> {r['month']}: Round {prev_lr} -> {fr} (continuous)")
        else:
            continuity_ok = False
            print(f"{prev_month} -> {r['month']}: Round {prev_lr} -> {fr} *** GAP of {gap} rounds ***")
    
    prev_lr = lr
    prev_month = r['month']

if continuity_ok:
    print("\n*** ALL ROUNDS ARE CONTINUOUS (no gaps) ***")

# =====================================================================
# DATE COVERAGE CHECK
# =====================================================================

print("\n\n" + "="*100)
print("DATE COVERAGE CHECK (full month coverage)")
print("="*100)

import calendar
from datetime import datetime

for r in results:
    if not r['month'].startswith('2025'):
        continue
    
    year, month = r['month'].split('-')
    year, month = int(year), int(month)
    _, last_day = calendar.monthrange(year, month)
    
    fd = str(r.get('first_date', ''))[:10]
    ld = str(r.get('last_date', ''))[:10]
    
    expected_first = f"{year}-{month:02d}-01"
    expected_last = f"{year}-{month:02d}-{last_day:02d}"
    
    issues = []
    if fd != expected_first:
        issues.append(f"First date {fd} != expected {expected_first}")
    if ld != expected_last:
        issues.append(f"Last date {ld} != expected {expected_last}")
    
    if issues:
        print(f"{r['month']}: PARTIAL COVERAGE")
        for iss in issues:
            print(f"  - {iss}")
    else:
        print(f"{r['month']}: Full month ({fd} to {ld})")
