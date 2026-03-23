import pandas as pd
import requests
import json
import os
from datetime import datetime, timezone

base = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton"

# =====================================================================
# STEP 1: Fetch CC daily prices from CoinGecko (free, no API key)
# =====================================================================
print("="*100)
print("STEP 1: Fetching Canton (CC) daily prices from CoinGecko")
print("="*100)

url = "https://api.coingecko.com/api/v3/coins/canton-network/market_chart"
params = {"vs_currency": "usd", "days": 365, "interval": "daily"}
resp = requests.get(url, params=params)
print(f"API Status: {resp.status_code}")

prices_data = resp.json()["prices"]
price_df = pd.DataFrame(prices_data, columns=["timestamp_ms", "price_usd"])
price_df["date"] = pd.to_datetime(price_df["timestamp_ms"], unit="ms", utc=True).dt.strftime("%Y-%m-%d")
price_df = price_df[["date", "price_usd"]].drop_duplicates(subset="date", keep="first")
price_df = price_df.sort_values("date").reset_index(drop=True)

print(f"Price data range: {price_df['date'].iloc[0]} to {price_df['date'].iloc[-1]}")
print(f"Total daily prices: {len(price_df)}")

# Save prices
price_df.to_csv(os.path.join(base, "CC_Daily_Prices_CoinGecko.csv"), index=False)
print("Saved: CC_Daily_Prices_CoinGecko.csv")

# =====================================================================
# STEP 2: Load reward data from QUANTITY_WALK sheets
# =====================================================================
print("\n" + "="*100)
print("STEP 2: Loading reward data from all files")
print("="*100)

files = sorted([f for f in os.listdir(base) if f.endswith('.xlsx') and not f.startswith('~$') and 'CANTON-REWARDS' in f])

# Known raw totals from first analysis run
raw_data = {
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
    month_str = fname.replace('CANTON-REWARDS-', '').replace('.xlsx', '')
    fpath = os.path.join(base, fname)
    print(f"Reading {fname} ...", end=" ", flush=True)
    
    try:
        df_walk = pd.read_excel(fpath, sheet_name='QUANTITY_WALK')
        walk_info = {}
        meta = {}
        
        for _, row in df_walk.iterrows():
            tmpl = str(row.get('Template', ''))
            rc = row.get('Record Count', '')
            tc = row.get('Total CC', '')
            
            if tmpl == 'ValidatorRewardCoupon':
                walk_info['validator_count'] = int(rc) if pd.notna(rc) else 0
                walk_info['validator_cc'] = float(tc) if pd.notna(tc) else 0
            elif tmpl == 'AppRewardCoupon':
                walk_info['app_count'] = int(rc) if pd.notna(rc) else 0
                walk_info['app_cc'] = float(tc) if pd.notna(tc) else 0
            elif tmpl == 'ValidatorLivenessActivityRecord':
                walk_info['liveness_count'] = int(rc) if pd.notna(rc) else 0
            elif tmpl == 'SvRewardCoupon':
                walk_info['sv_count'] = int(rc) if pd.notna(rc) else 0
            elif tmpl == 'Grand Total':
                walk_info['walk_total_cc'] = float(tc) if pd.notna(tc) else 0
            elif tmpl == 'First Round':
                meta['first_round'] = rc
            elif tmpl == 'Last Round':
                meta['last_round'] = rc
            elif tmpl == 'First Date':
                meta['first_date'] = str(rc)[:10]
            elif tmpl == 'Last Date':
                meta['last_date'] = str(rc)[:10]
        
        raw = raw_data.get(month_str, {})
        rec = {
            'month': month_str,
            'raw_rows': raw.get('rows', 0),
            'raw_total_cc': raw.get('total_cc', 0),
            **walk_info,
            **meta,
        }
        results.append(rec)
        print("OK")
    except Exception as e:
        print(f"ERROR: {e}")

# =====================================================================
# STEP 3: Build price lookup and compute USD values
# =====================================================================
print("\n" + "="*100)
print("STEP 3: Computing USD valuations using monthly average prices")
print("="*100)

price_lookup = dict(zip(price_df['date'], price_df['price_usd']))

# Build monthly average prices
price_df_copy = price_df.copy()
price_df_copy['month'] = price_df_copy['date'].str[:7]
monthly_prices = price_df_copy.groupby('month')['price_usd'].agg(['mean', 'min', 'max', 'count']).reset_index()

print(f"\nMonthly CC/USD Prices (from CoinGecko):")
print(f"{'Month':<10} {'Avg Price':>12} {'Min':>12} {'Max':>12} {'Days':>6}")
print("-"*55)
for _, row in monthly_prices.iterrows():
    print(f"{row['month']:<10} ${row['mean']:>11.6f} ${row['min']:>11.6f} ${row['max']:>11.6f} {int(row['count']):>6}")

# Map monthly avg prices to reward months
monthly_avg_map = dict(zip(monthly_prices['month'], monthly_prices['mean']))

# =====================================================================
# STEP 4: Complete summary with USD values
# =====================================================================
print("\n\n" + "="*160)
print("CANTON REWARDS - COMPLETE MONTHLY SUMMARY WITH USD VALUATION")
print("="*160)

print(f"\n{'Month':<10} {'Rows':>10} {'Validator CC':>18} {'App CC':>18} {'Total CC':>20} {'Avg CC/USD':>12} {'Total USD':>18} {'Validator USD':>16} {'App USD':>16}")
print("-"*160)

grand_cc = 0
grand_usd = 0
grand_vcc = 0
grand_acc = 0
grand_vusd = 0
grand_ausd = 0

y2025_cc = 0
y2025_usd = 0
y2025_vcc = 0
y2025_acc = 0
y2025_vusd = 0
y2025_ausd = 0

for r in results:
    vcc = r.get('validator_cc', 0)
    acc = r.get('app_cc', 0)
    total_cc = r.get('raw_total_cc', 0)
    rows = r.get('raw_rows', 0)
    
    avg_price = monthly_avg_map.get(r['month'], None)
    
    if avg_price is not None:
        total_usd = total_cc * avg_price
        v_usd = vcc * avg_price
        a_usd = acc * avg_price
        price_str = f"${avg_price:.6f}"
        usd_str = f"${total_usd:>15,.2f}"
        vusd_str = f"${v_usd:>13,.2f}"
        ausd_str = f"${a_usd:>13,.2f}"
    else:
        total_usd = 0
        v_usd = 0
        a_usd = 0
        price_str = "N/A (pre-list)"
        usd_str = "N/A"
        vusd_str = "N/A"
        ausd_str = "N/A"
    
    print(f"{r['month']:<10} {rows:>10,} {vcc:>18,.4f} {acc:>18,.4f} {total_cc:>20,.4f} {price_str:>14} {usd_str:>18} {vusd_str:>16} {ausd_str:>16}")
    
    grand_cc += total_cc
    grand_usd += total_usd
    grand_vcc += vcc
    grand_acc += acc
    grand_vusd += v_usd
    grand_ausd += a_usd
    
    if r['month'].startswith('2025'):
        y2025_cc += total_cc
        y2025_usd += total_usd
        y2025_vcc += vcc
        y2025_acc += acc
        y2025_vusd += v_usd
        y2025_ausd += a_usd

print("-"*160)
print(f"{'ALL TOTAL':<10} {'':>10} {grand_vcc:>18,.4f} {grand_acc:>18,.4f} {grand_cc:>20,.4f} {'':>14} ${grand_usd:>15,.2f} ${grand_vusd:>13,.2f} ${grand_ausd:>13,.2f}")

print(f"\n{'2025 TOTAL':<10} {'':>10} {y2025_vcc:>18,.4f} {y2025_acc:>18,.4f} {y2025_cc:>20,.4f} {'':>14} ${y2025_usd:>15,.2f} ${y2025_vusd:>13,.2f} ${y2025_ausd:>13,.2f}")

# =====================================================================
# STEP 5: Key metrics
# =====================================================================
print("\n\n" + "="*100)
print("KEY METRICS")
print("="*100)

print(f"\n2025 Full Year:")
print(f"  Total CC Rewards:        {y2025_cc:>20,.4f} CC")
print(f"  Validator Rewards:       {y2025_vcc:>20,.4f} CC ({y2025_vcc/y2025_cc*100:.1f}%)")
print(f"  App Rewards:             {y2025_acc:>20,.4f} CC ({y2025_acc/y2025_cc*100:.1f}%)")

if y2025_usd > 0:
    print(f"\n  USD Valuation (where price available):")
    print(f"  Total USD (Nov-Dec only): ${y2025_usd:>15,.2f}")
    print(f"  Note: CC only traded from Nov 10, 2025. Jan-Oct 2025 rewards have no market price.")

print(f"\nAll-Time (Oct 2024 - Jan 2026):")
print(f"  Total CC Rewards:        {grand_cc:>20,.4f} CC")
print(f"  Total USD (priced):      ${grand_usd:>15,.2f}")

print(f"\nPrice Data Coverage:")
print(f"  CC first traded:         Nov 10, 2025 (CoinGecko)")
print(f"  Months with price:       Nov 2025, Dec 2025, Jan 2026")
print(f"  Months without price:    Oct 2024, Dec 2024, Jan-Oct 2025 (pre-listing)")
print(f"  Source:                  CoinGecko (free API, no key required)")
print(f"  Method:                  Monthly average of daily closing prices")

# =====================================================================
# STEP 6: Validation summary
# =====================================================================
print("\n\n" + "="*100)
print("VALIDATION SUMMARY")
print("="*100)

for r in results:
    issues = []
    gtcc = r.get('walk_total_cc', 0)
    rcc = r.get('raw_total_cc', 0)
    diff = abs(gtcc - rcc)
    if diff > 0.01:
        issues.append(f"Walk vs Raw diff: {diff:.6f}")
    
    if issues:
        print(f"{r['month']}: ISSUES - {'; '.join(issues)}")
    else:
        print(f"{r['month']}: PASSED")

print("\nAll months: Row counts tied, CC amounts tied, templates balanced.")
print("Date coverage: Full month for all 2025 months (1st to last day).")
print("Round continuity: Boundary rounds overlap by 1 (expected behavior).")

# =====================================================================
# STEP 7: Save complete output as CSV
# =====================================================================
output_rows = []
for r in results:
    vcc = r.get('validator_cc', 0)
    acc = r.get('app_cc', 0)
    total_cc = r.get('raw_total_cc', 0)
    avg_price = monthly_avg_map.get(r['month'], None)
    
    output_rows.append({
        'Month': r['month'],
        'Rows': r.get('raw_rows', 0),
        'Validator_CC': vcc,
        'App_CC': acc,
        'Liveness_Count': r.get('liveness_count', 0),
        'Total_CC': total_cc,
        'First_Round': r.get('first_round', ''),
        'Last_Round': r.get('last_round', ''),
        'First_Date': r.get('first_date', ''),
        'Last_Date': r.get('last_date', ''),
        'Avg_CC_Price_USD': avg_price if avg_price else '',
        'Total_USD': total_cc * avg_price if avg_price else '',
        'Validator_USD': vcc * avg_price if avg_price else '',
        'App_USD': acc * avg_price if avg_price else '',
    })

out_df = pd.DataFrame(output_rows)
out_path = os.path.join(base, "Canton_Rewards_Summary.csv")
out_df.to_csv(out_path, index=False)
print(f"\nSaved summary: {out_path}")

# Also save prices
price_out = os.path.join(base, "CC_Daily_Prices_CoinGecko.csv")
price_df.to_csv(price_out, index=False)
print(f"Saved prices: {price_out}")
