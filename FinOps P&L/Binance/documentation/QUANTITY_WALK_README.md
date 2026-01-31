# Binance Quantity Walk - Documentation

## Overview

The Quantity Walk is a balance reconciliation report that verifies:
```
Opening Balance + All Activity = Closing Balance
```

For each account and asset combination, tracked in both **token quantities** and **USD values**.

---

## Script: `generate_quantity_walk_v5.py`

### Usage
```bash
cd "FinOps P&L/Binance/scripts"
python generate_quantity_walk_v5.py 2025-01  # For January 2025
python generate_quantity_walk_v5.py 2025-06  # For June 2025
```

### Output Location
```
G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\
└── [MM]. [Month]\
    └── Binance_Quantity_Walk_[Mon][YYYY].xlsx
```

---

## Report Structure

### Tab Order (Fixed)
1. **Full Detail** - Main reconciliation with token quantities, USD values, and MTM
2. **Raw - Deposits** - Monthly deposit data with source metadata
3. **Raw - Funding** - Monthly funding fee data
4. **Raw - Spot Trades** - Monthly spot trading data with helper columns
5. **Raw - Statements** - Account balances for opening/closing
6. **Raw - Transfers** - Internal/external transfer data
7. **Raw - Withdrawals** - Monthly withdrawal data
8. **Pricing** - CoinGecko prices for all tokens and dates

---

## Full Detail Tab Structure

### Section 1: TOKEN QUANTITIES (Cols A-P)

| Column | Header | Formula/Source |
|--------|--------|----------------|
| A | Account | Account name from mapping |
| B | UID | Binance User ID |
| C | Token | Asset symbol |
| D | Opening | `=SUMIFS('Raw - Statements'!...)` for month start |
| E | Spot P&L | `=SUMIFS('Raw - Spot Trades'!$J...)` + `=SUMIFS(...$K...)` using helper columns |
| F | Fees | `=-SUMIFS('Raw - Spot Trades'!$L...)` (Commission) |
| G | UM Fees | Placeholder (futures fees) |
| H | Funding | `=SUMIFS('Raw - Funding'!$E...)` |
| I | Trans In | `=SUMIFS('Raw - Transfers'!$G...)` (To account) |
| J | Trans Out | `=-SUMIFS('Raw - Transfers'!$G...)` (From account) |
| K | Deposits | `=SUMIFS('Raw - Deposits'!$E...)` |
| L | Withdrawals | `=-SUMIFS('Raw - Withdrawals'!$E...)` |
| M | Total Activity | `=SUM(E:L)` |
| N | Expected | `=D+M` |
| O | Actual | `=SUMIFS('Raw - Statements'!...)` for month end |
| P | Variance | `=O-N` |

### Section 2: USD VALUES (Cols A-P, offset rows)

Same structure as token quantities, but values are multiplied by prices from the Pricing tab:
- Opening USD: Token × Start-of-Month Price
- Activity USD: Token × Event Price (or End Price for approximation)
- Actual USD: Token × End-of-Month Price

### Section 3: MARK-TO-MARKET (Cols R-Y, to the RIGHT)

| Column | Header | Formula |
|--------|--------|---------|
| R | Token | Asset symbol |
| S | Opening Qty | `=D[token_row]` |
| T | Start Price | `=VLOOKUP(R,Pricing!...)` for month start |
| U | End Price | `=VLOOKUP(R,Pricing!...)` for month end |
| V | Price Change | `=U-T` |
| W | MTM (USD) | `=S*V` |
| X | USD Variance | `=P[usd_row]` (from USD section) |
| Y | Net (Should=0) | `=X-W` |

### Section 4: P&L RECONCILIATION

Summary totals:
- Total Activity (P&L columns E-H)
- Total Mark-to-Market
- Total USD Variance
- Net After MTM (should be ~0)

---

## Raw Data Tabs

Each raw data tab includes:
- **Row 1:** SOURCE file name
- **Row 2:** FILTERED TO: month
- **Row 3:** ROW COUNT
- **Row 6:** Headers
- **Row 7+:** Data

### Raw Data Column Mappings

**Raw - Statements:**
| Col | Header | Source Column |
|-----|--------|---------------|
| A | User ID | User ID |
| B | Account Name | Mapped from UID |
| C | Date (UTC) | Date (UTC) |
| D | Asset | Asset |
| E | Total | Total |

**Raw - Spot Trades:**
| Col | Header | Source Column |
|-----|--------|---------------|
| A | User ID | User ID |
| B | Account Name | Mapped from UID |
| C | Insert Time | Insert Time |
| D | Symbol | Symbol |
| E | Side | Side |
| F | Price | Price |
| G | Quantity | Quantity |
| H | Base Asset | Parsed from Symbol |
| I | Quote Asset | Parsed from Symbol |
| J | Base Change | +Qty (BUY) or -Qty (SELL) |
| K | Quote Change | -Price×Qty (BUY) or +Price×Qty (SELL) |
| L | Commission | Commission |
| M | Commission Asset | Commission Asset |

**Raw - Transfers:**
| Col | Header | Source Column |
|-----|--------|---------------|
| A | From | From UID |
| B | From Name | Mapped from UID |
| C | To | To UID |
| D | To Name | Mapped from UID |
| E | Tran Time | Tran Time |
| F | Coin | Coin |
| G | Amount | Amount |

**Raw - Deposits:**
| Col | Header | Source Column |
|-----|--------|---------------|
| A | User ID | User ID |
| B | Account Name | Mapped from UID |
| C | Trans Time | Trans Time |
| D | Asset | Asset |
| E | Transfer Amount | Transfer Amount |

**Raw - Withdrawals:**
| Col | Header | Source Column |
|-----|--------|---------------|
| A | User ID | User ID |
| B | Account Name | Mapped from UID |
| C | Trans Time | Trans Time |
| D | Asset | Asset |
| E | Withdraw Amount | Withdraw Amount |

---

## Account UID Mapping

```python
ACCOUNT_MAPPING = {
    '35343395': 'Main',
    '40795201': 'Main USD Sub',
    '827604674': 'Link Rewards',
    '840541806': 'OTC',
    '907085415': 'HFT hedge Account',
    '912184433': 'Strategy 2',
    '942106028': 'Strategy 3',
    '948551508': 'Strategy 3 USD Sub',
    '950288990': 'Strategy 3 BTC Sub',
    '962699097': 'Strategy 4 BTC Sub',
    '969344492': 'Strategy 4',
    '1017364010': 'Strategy 1',
    '1023460964': 'DMM',
    '1089181156': 'Solana DMM',
    '1089181292': 'Solana DMM Sub 1',
    '1089181306': 'Solana DMM Sub 2',
    '1089181430': 'Solana DMM Sub 3',
    '1089181447': 'Solana DMM Sub 4',
    '1096823677': 'Solana DMM USD Sub',
}
```

---

## Data Sources (File Paths)

```
Raw Files/
├── Account Statements/
│   └── Account_Statement_Spot_20200101-20260120/
├── Trading Reports/
│   ├── Trading_Report_Spot_20200101-20260120/
│   └── Trading_Report_UM_Futures_20200101-20260120/
├── Funding Fee Reports/
│   └── Funding_Fee_All_20200101-20260120/
├── Transfer Reports/
│   └── Transfer_Report_All_20200101-20260120/
├── Deposit Reports/
│   └── Deposit_Report_Crypto_20200101-20260120/
└── Withdrawal Reports/
    └── Withdraw_Crypto_20200101-20260122/
```

---

## Methodology

### Token Quantity Reconciliation
```
Opening + Spot P&L + Fees + Funding + Transfers + Deposits - Withdrawals = Expected
Expected vs Actual = Variance (should be ~0)
```

### USD Value Reconciliation

**Key Insight:** USD values cannot simply be `token qty × single price` because:
- Opening balance priced at **start-of-month**
- Closing balance priced at **end-of-month**
- Price changes cause variance even with no activity

**Mark-to-Market (MTM)** captures this:
```
MTM = Opening Qty × (End Price - Start Price)
```

**Final Reconciliation:**
```
USD Variance - MTM = Net (should be ~0)
```

### Understanding Per-Row Variance

Individual asset rows will show large variances due to cross-asset trading. For example:
- Sell BTC for USDT: BTC row shows negative Spot P&L, USDT row shows positive
- These cancel out at entity level

**TOTAL row variance** is the key metric:
- < $100: Excellent
- $100 - $1,000: Good (likely rounding/price differences)
- > $1,000: Investigate (missing data possible)

---

## Price Cache

Prices are cached locally to avoid repeated API calls:
```
FinOps P&L/Binance/data/price_cache_v5.json
```

To refresh prices, delete this file and re-run.

---

## Troubleshooting

### Missing Deposits/Withdrawals
- Check file paths match actual folder names
- Verify column names (`Trans Time`, `Transfer Amount`, `Withdraw Amount`)

### #VALUE! Errors in Spot P&L
- Ensure helper columns (J, K) exist in Raw - Spot Trades
- Check Base Asset/Quote Asset parsing

### Large Total Variance
- Check for missing reports
- Verify all account UIDs are in mapping
- Check for new activity types not captured

### Opening/Closing Balances All Zero
- Formulas use date strings in YYYYMMDD format (e.g., "20250101")
- Raw - Statements dates must match exactly (string format)
- Formula ranges extend to row 50000 - increase if Raw - Statements exceeds this

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| v3 | 2025-01-21 | Initial formulaic version |
| v4 | 2025-01-22 | Added MTM column, improved pricing |
| v5 | 2025-01-22 | Fixed deposits/withdrawals, reordered tabs, removed Summary |
| v5.1 | 2025-01-22 | Extended formula ranges to 50000 rows, fixed date format (YYYYMMDD as text) |

---

**Last Updated:** 2025-01-22
**Author:** XBTO AI Assistant
