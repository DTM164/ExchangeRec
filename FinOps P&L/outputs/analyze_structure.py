"""Analyze allocation + trade detail structure of each tab."""
import json

with open(r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\extracted_data.json") as f:
    data = json.load(f)

# Print Fees_Per_Fund BIBLE
print("=" * 80)
print("FEES PER FUND (BIBLE)")
print("=" * 80)
fpf = data["fees_per_fund"]
for i, row in enumerate(fpf):
    if any(v is not None for v in row):
        print(f"  R{i+1}: {row}")

# For each tab, find and print key sections
for tab_name, rows in data["tabs"].items():
    print(f"\n{'=' * 80}")
    print(f"TAB: {tab_name} ({len(rows)} rows)")
    print("=" * 80)
    for i, row in enumerate(rows):
        # Check if any cell has content
        has_content = any(c["v"] is not None or c["f"] is not None for c in row)
        if not has_content:
            continue
        # Show values
        vals = []
        for c in row:
            v = c["v"]
            if v is not None:
                vals.append(v[:40])
            else:
                vals.append("")
        # Compact display - only show non-empty
        non_empty = [(j+1, v) for j, v in enumerate(vals) if v]
        if non_empty:
            brief = " | ".join(f"C{col}:{val}" for col, val in non_empty[:8])
            print(f"  R{i+1}: {brief}")
