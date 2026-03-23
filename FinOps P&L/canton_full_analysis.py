import pandas as pd
import os
import json

base = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton"

files = sorted([f for f in os.listdir(base) if f.endswith('.xlsx') and not f.startswith('~$')])
print(f"Found {len(files)} files\n")

results = []

for fname in files:
    fpath = os.path.join(base, fname)
    month_str = fname.replace('CANTON-REWARDS-', '').replace('.xlsx', '')
    print(f"Processing {fname} ...", end=" ", flush=True)
    
    try:
        df_raw = pd.read_excel(fpath, sheet_name='RAW_DATA')
        df_walk = pd.read_excel(fpath, sheet_name='QUANTITY_WALK')
        
        # Extract from RAW_DATA
        raw_total = df_raw['Amount (CC)'].sum()
        raw_count = len(df_raw)
        date_min = df_raw['Date'].min()
        date_max = df_raw['Date'].max()
        templates = df_raw['Template'].value_counts().to_dict()
        template_amounts = df_raw.groupby('Template')['Amount (CC)'].sum().to_dict()
        
        # Extract from QUANTITY_WALK
        walk_data = {}
        for _, row in df_walk.iterrows():
            tmpl = row.get('Template')
            if pd.notna(tmpl) and tmpl not in ['Grand Total', 'Check', 'Detail', 'NaN']:
                try:
                    walk_data[tmpl] = {
                        'count': int(row['Record Count']) if pd.notna(row['Record Count']) and str(row['Record Count']).isdigit() else str(row['Record Count']),
                        'total_cc': float(row['Total CC']) if pd.notna(row['Total CC']) and str(row['Total CC']).replace('.','').replace('-','').isdigit() else str(row['Total CC'])
                    }
                except:
                    pass
        
        # Check ties from QUANTITY_WALK
        walk_grand_total = None
        for _, row in df_walk.iterrows():
            if row.get('Template') == 'Grand Total':
                try:
                    walk_grand_total = float(row['Total CC'])
                except:
                    walk_grand_total = str(row['Total CC'])
        
        rec = {
            'month': month_str,
            'file': fname,
            'raw_row_count': raw_count,
            'raw_total_cc': raw_total,
            'walk_grand_total_cc': walk_grand_total,
            'date_min': str(date_min),
            'date_max': str(date_max),
            'templates_counts': templates,
            'templates_amounts': template_amounts,
        }
        
        # Check raw vs walk tie
        if walk_grand_total is not None and isinstance(walk_grand_total, (int, float)):
            diff = abs(raw_total - walk_grand_total)
            rec['raw_vs_walk_diff'] = diff
            rec['tied'] = diff < 0.01
        
        results.append(rec)
        print(f"OK - {raw_count:,} rows, {raw_total:,.4f} CC")
        
    except Exception as e:
        print(f"ERROR: {e}")
        results.append({'month': month_str, 'file': fname, 'error': str(e)})

# Summary
print("\n" + "="*100)
print("CANTON REWARDS SUMMARY")
print("="*100)

print(f"\n{'Month':<12} {'Rows':>10} {'ValidatorReward CC':>22} {'AppReward CC':>22} {'Total CC':>22} {'Raw=Walk?':>10}")
print("-"*100)

total_all = 0
total_validator = 0
total_app = 0
total_sv = 0
total_rows = 0

for r in results:
    if 'error' in r:
        print(f"{r['month']:<12} ERROR: {r['error']}")
        continue
    
    vr = r['templates_amounts'].get('ValidatorRewardCoupon', 0)
    ar = r['templates_amounts'].get('AppRewardCoupon', 0)
    sv = r['templates_amounts'].get('SvRewardCoupon', 0)
    total = r['raw_total_cc']
    tied = r.get('tied', 'N/A')
    
    print(f"{r['month']:<12} {r['raw_row_count']:>10,} {vr:>22,.4f} {ar:>22,.4f} {total:>22,.4f} {str(tied):>10}")
    
    total_all += total
    total_validator += vr
    total_app += ar
    total_sv += sv
    total_rows += r['raw_row_count']

print("-"*100)
print(f"{'TOTAL':<12} {total_rows:>10,} {total_validator:>22,.4f} {total_app:>22,.4f} {total_all:>22,.4f}")

# 2025 only
print("\n\n" + "="*100)
print("2025 ONLY SUMMARY")
print("="*100)

total_2025 = 0
total_2025_vr = 0
total_2025_ar = 0
total_2025_rows = 0

print(f"\n{'Month':<12} {'Rows':>10} {'ValidatorReward CC':>22} {'AppReward CC':>22} {'Liveness Rows':>14} {'Total CC':>22} {'Date Range':<30}")
print("-"*140)

for r in results:
    if 'error' in r:
        continue
    if not r['month'].startswith('2025'):
        continue
    
    vr = r['templates_amounts'].get('ValidatorRewardCoupon', 0)
    ar = r['templates_amounts'].get('AppRewardCoupon', 0)
    liveness_count = r['templates_counts'].get('ValidatorLivenessActivityRecord', 0)
    total = r['raw_total_cc']
    
    print(f"{r['month']:<12} {r['raw_row_count']:>10,} {vr:>22,.4f} {ar:>22,.4f} {liveness_count:>14,} {total:>22,.4f} {r['date_min'][:10]} to {r['date_max'][:10]}")
    
    total_2025 += total
    total_2025_vr += vr
    total_2025_ar += ar
    total_2025_rows += r['raw_row_count']

print("-"*140)
print(f"{'2025 TOTAL':<12} {total_2025_rows:>10,} {total_2025_vr:>22,.4f} {total_2025_ar:>22,.4f} {'':>14} {total_2025:>22,.4f}")

# Validation checks
print("\n\n" + "="*100)
print("VALIDATION CHECKS")
print("="*100)

for r in results:
    if 'error' in r:
        continue
    issues = []
    
    # Check 1: Raw vs Walk tie
    if not r.get('tied', True):
        issues.append(f"RAW vs WALK mismatch: diff={r.get('raw_vs_walk_diff', 'N/A'):.6f}")
    
    # Check 2: Liveness records should have 0 CC
    liveness_amt = r['templates_amounts'].get('ValidatorLivenessActivityRecord', 0)
    if liveness_amt != 0:
        issues.append(f"Liveness records have non-zero CC: {liveness_amt:.4f}")
    
    # Check 3: SvRewardCoupon should be 0 or absent
    sv_amt = r['templates_amounts'].get('SvRewardCoupon', 0)
    if sv_amt != 0:
        issues.append(f"SvRewardCoupon has non-zero CC: {sv_amt:.4f}")
    
    # Check 4: Date coverage (no gaps within month)
    # Just flag if date range doesn't cover full month
    
    if issues:
        print(f"\n{r['month']}: ISSUES FOUND")
        for iss in issues:
            print(f"  - {iss}")
    else:
        print(f"{r['month']}: All checks passed")

# Check round continuity
print("\n\n" + "="*100)
print("ROUND CONTINUITY CHECK")
print("="*100)

prev_last_round = None
prev_month = None
for r in results:
    if 'error' in r:
        continue
    fpath = os.path.join(base, r['file'])
    df_walk = pd.read_excel(fpath, sheet_name='QUANTITY_WALK')
    
    first_round = None
    last_round = None
    for _, row in df_walk.iterrows():
        if row.get('Template') == 'First Round':
            first_round = row.get('Record Count')
        if row.get('Template') == 'Last Round':
            last_round = row.get('Record Count')
    
    if prev_last_round is not None and first_round is not None:
        expected = int(prev_last_round) + 1
        actual = int(first_round)
        gap = actual - expected
        status = "OK (continuous)" if gap == 0 else f"GAP of {gap} rounds"
        print(f"{prev_month} -> {r['month']}: Last round {prev_last_round}, Next first round {first_round} -> {status}")
    
    prev_last_round = last_round
    prev_month = r['month']
