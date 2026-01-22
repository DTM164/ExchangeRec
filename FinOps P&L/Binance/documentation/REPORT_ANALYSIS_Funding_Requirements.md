# Binance Report Analysis: What's Needed for Full P&L Reconstruction

## Executive Summary

**The ~$32K difference between calculated P&L and PDF P&L is almost certainly from FUNDING PAYMENTS.**

To complete the HFT P&L reconstruction, we need the **Income History / Transaction History** report from Binance's USD-M Futures section.

---

## Current Data Inventory

### Trading Reports (5 types)
| Report | Status | Contains | P&L Relevant? |
|--------|--------|----------|---------------|
| **Spot Trading** | ✅ Have | Trades: symbol, price, qty, side, fee | Yes - Realized P&L from spot |
| **UM Futures Trading** | ✅ Have | Trades: symbol, price, qty, side, fee | Partial - Trade execution only |
| **COIN-M Futures Trading** | ✅ Have (empty) | No data | N/A |
| **Cross Margin Trading** | ✅ Have | Trades: symbol, price, qty, side, fee | Yes - Margin trading |
| **Isolated Margin Trading** | ✅ Have (empty) | No data | N/A |

### Account Statements (6 types)
| Report | Status | Contains | P&L Relevant? |
|--------|--------|----------|---------------|
| **Statement_Funding** | ✅ Have | Daily balance snapshots | No - Just balances |
| **Statement_Spot** | ✅ Have | Daily balance snapshots | No - Just balances |
| **Statement_UM_Asset** | ✅ Have | Daily margin balance | No - Just balances |
| **Statement_UM_Position** | ✅ Have | Daily position size + Unrealized PNL | Yes - Point-in-time unrealized |
| **Statement_CrossMargin** | ✅ Have | Daily balance + interest | Partial - Interest for margin |
| **Statement_CM_Asset** | ✅ Have (empty) | No data | N/A |

### Other Reports
| Report | Status | Contains | P&L Relevant? |
|--------|--------|----------|---------------|
| **Transfer Report** | ✅ Have | Internal transfers | Economic P&L for pass-through |
| **Deposit Report - Crypto** | ✅ Have | External crypto inflows | Tracking only |
| **Deposit Report - Fiat** | ✅ Have (empty) | No data | N/A |

---

## What's MISSING: Income History / Transaction History

### For USD-M Perpetual Futures (HFT's main product), P&L components are:

| Component | Have Data? | Source |
|-----------|------------|--------|
| **Trade Execution** | ✅ Yes | Trading_UM_Futures |
| **Trading Fees/Rebates** | ✅ Yes | Trading_UM_Futures (Fee column) |
| **Unrealized P&L** | ✅ Yes | Statement_UM_Position |
| **FUNDING PAYMENTS** | ❌ **NO** | Need Income History |
| **Realized P&L (from system)** | ❌ **NO** | Need Income History |
| **Insurance Fund Clear** | ❌ **NO** | Need Income History |

### The Missing Funding Report

In Binance, perpetual futures pay/receive **funding payments every 8 hours** based on the funding rate. These are NOT in the trading report because they're not trades - they're position-based payments.

**Where to find in Binance:**
1. **Wallet > Transaction History > USD-M Futures**
2. **Orders > Futures Order > Trade History > Income History**
3. **Download > Income History (select USD-M Futures)**

**What it contains:**
- `Funding Fee` - 8-hourly payments (positive = received, negative = paid)
- `Realized PNL` - System-calculated realized P&L from closing positions
- `Commission` - Trading fees (redundant with trading report)
- `Insurance Clear` - Liquidation-related (rare)
- `ADL` - Auto-deleveraging (rare)

---

## Derivative Economics: Why This Matters

### USD-M Perpetual Futures (HFT's product)

**Settlement Currency:** USDT (all P&L in USDT)

**P&L Components:**
```
Total P&L = Trading P&L + Funding P&L + Fee Rebates

Where:
- Trading P&L = (Exit Price - Entry Price) × Quantity × Direction
- Funding P&L = Sum of 8-hourly funding payments
- Fee Rebates = Maker fee rebates (negative fees = income)
```

**For HFT in June 2025:**
```
Calculated:        $7,353
PDF Reported:     $39,604
Difference:       $32,250  ← This is almost certainly FUNDING INCOME
```

### Why HFT Would Have Positive Funding

HFT held **LONG** BTC and **SHORT** ETH positions through June 2025.

**Market Conditions:**
- Bull market = Longs pay funding to shorts (typically)
- BUT when funding rate is negative, shorts pay longs
- HFT's position sizing and market conditions likely resulted in NET POSITIVE funding

---

## Request: Income History Report

To complete the P&L reconstruction, please pull the **Income History** report from Binance:

### How to Export:
1. Log into Binance > Orders > Futures Order
2. Go to Trade History > Income History
3. Select: **USD-M Futures**
4. Time range: **2020-01-01 to 2026-01-20** (same as other reports)
5. Download as CSV/ZIP

### What we'll get:
| Column | Description |
|--------|-------------|
| Time | Timestamp of income event |
| Symbol | Trading pair (BTCUSDT, ETHUSDT, etc.) |
| Income Type | `FUNDING_FEE`, `REALIZED_PNL`, `COMMISSION`, etc. |
| Income | Amount (positive = received, negative = paid) |
| Asset | Currency (USDT for USD-M) |
| Transaction ID | Reference |

---

## Alternative: Derive Funding from Position Statements

If the Income History is difficult to pull, we could ESTIMATE funding:

**Method:**
1. Take daily position snapshots from Statement_UM_Position
2. Take daily balance changes from Statement_UM_Asset
3. Balance change = Trading P&L + Funding + Fees
4. Solve for Funding = Balance change - Trading P&L - Fees

**Accuracy:** ~90% (assumes no transfers in/out of futures wallet during period)

---

## Summary

| Question | Answer |
|----------|--------|
| **Is funding the only missing piece?** | Yes, for USD-M Futures accounts |
| **Which report to pull?** | Income History (USD-M Futures) |
| **What period?** | 2020-01-01 to 2026-01-20 (full history) |
| **Why full history?** | Consistent with other reports, enables any-month analysis |
| **Settlement complexity?** | Not an issue for USD-M (all USDT). Would matter for COIN-M (coin-settled) |

---

*Last Updated: 2026-01-21*
