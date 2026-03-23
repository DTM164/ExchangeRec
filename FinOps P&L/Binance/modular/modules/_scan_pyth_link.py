"""Scan all Binance raw data for PYTH and LINK activity across all months."""
import sys, io, os, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
import pandas as pd

base_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
base_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

month_names = {
    1: "01. January", 2: "02. February", 3: "03. March", 4: "04. April",
    5: "05. May", 6: "06. June", 7: "07. July", 8: "08. August",
    9: "09. September", 10: "10. October", 11: "11. November", 12: "12. December",
}

months = []
for m in range(1, 13):
    p = os.path.join(base_2025, month_names[m])
    if os.path.isdir(p):
        months.append((2025, m, p))
for m in range(1, 13):
    p = os.path.join(base_2026, month_names[m])
    if os.path.isdir(p):
        months.append((2026, m, p))

tokens = ["LINK", "PYTH"]
results = []

for year, month, path in months:
    key = f"{year}-{month:02d}"
    raw_dir = os.path.join(path, "Raw Files")
    if not os.path.isdir(raw_dir):
        print(f"  {key}: No Raw Files dir")
        continue

    csv_files = sorted(glob.glob(os.path.join(raw_dir, "*.csv")))
    print(f"  {key}: scanning {len(csv_files)} CSVs in Raw Files ...")

    for csv_file in csv_files:
        fname = os.path.basename(csv_file)
        try:
            df = pd.read_csv(csv_file, low_memory=False)
        except Exception as e:
            continue

        cols = list(df.columns)
        token_cols = [c for c in cols if any(x in c.lower() for x in ["asset", "coin", "symbol", "currency", "pair"])]
        if not token_cols:
            continue

        for tc in token_cols:
            vals = df[tc].astype(str).str.upper().str.strip()
            for tok in tokens:
                exact_mask = vals == tok
                contains_mask = vals.str.contains(tok, na=False)
                exact_count = int(exact_mask.sum())
                contains_count = int(contains_mask.sum())
                if exact_count > 0 or contains_count > 0:
                    results.append({
                        "month": key,
                        "file": fname,
                        "column": tc,
                        "token": tok,
                        "exact_matches": exact_count,
                        "contains_matches": contains_count,
                    })

print()
print("=" * 120)
print("PYTH & LINK Activity Summary Across All Months")
print("=" * 120)
if not results:
    print("No PYTH or LINK activity found.")
else:
    rdf = pd.DataFrame(results)
    for tok in tokens:
        sub = rdf[rdf["token"] == tok]
        if sub.empty:
            print(f"\n--- {tok}: No activity found ---")
            continue
        print(f"\n--- {tok} ---")
        for _, row in sub.iterrows():
            print(f"  {row['month']} | {row['file']:55s} | col={row['column']:20s} | exact={row['exact_matches']:5d} | contains={row['contains_matches']:5d}")

    # Also check for trade files specifically
    print()
    print("=" * 120)
    print("Detailed: Files likely containing SALES (trades/fills)")
    print("=" * 120)
    trade_keywords = ["trade", "fill", "order", "transaction"]
    for _, row in rdf.iterrows():
        fname_lower = row["file"].lower()
        if any(kw in fname_lower for kw in trade_keywords):
            print(f"  {row['month']} | {row['file']:55s} | {row['token']} | exact={row['exact_matches']} contains={row['contains_matches']}")
