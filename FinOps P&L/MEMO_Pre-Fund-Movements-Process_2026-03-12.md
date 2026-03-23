**MEMO: Formalized Pre-Fund Movement Process**

**From:** FinOps
**To:** Business Development, Operations, Trading, Controller
**Date:** March 12, 2026
**Effective:** April 2026 Month-End Cycle
**Subject:** Formalized Pre-Fund Movement Schedule, Handoff Process, and Verification Requirements

---

# ❯ Background

During the February 2026 month-end cycle, several process gaps resulted in discrepancies that required significant last-minute coordination to resolve.
The issues fell into three categories:

- **Contract accuracy:** Movement amounts were reported in shares rather than the base asset of the fund, creating material discrepancies (e.g., 64 shares vs. 63.5 BTC)
- **Redemption classification:** 100% redemptions were not clearly flagged, leading to incorrect movement amounts
- **Liquidity readiness:** Insufficient stablecoin balances in fund vaults were identified too late, forcing a last-minute USDT-to-USDC conversion that could not settle back into the vault in time to be counted as AUM

These issues are preventable.
This memo establishes a formalized process with hard cutoffs, a mandatory handoff call, and shared verification responsibilities across BD, Operations, Trading, and the Controller.

---

# ❯ New Process: Timeline and Milestones

All timelines are anchored to the **month-end movement date**: 5:00 PM Bermuda time on the last business day of the month.

## T-3 Business Days: Hard Cutoff

All subscription and redemption contracts must be **signed and finalized** by this date.

- Unsigned contracts do not exist. They will not be included in that month's movements.
- This is a hard cutoff with no exceptions.
- BD is responsible for ensuring all contracts are executed by this deadline.

## T-48 Hours: Liquidity Confirmation

Trading must confirm that each fund vault holds sufficient liquidity to cover all redemption movements.

- If conversions are required (e.g., USDT to USDC), they must be initiated and settled by this point.
- 24 hours prior is the absolute worst-case deadline for liquidity confirmation.
- Waiting until the day of movements to discover a shortfall is no longer acceptable.

## T-3 Business Days: Mandatory Handoff Call

A handoff call is held on the same day as the hard cutoff.
The call does not happen unless the pre-call checklist (below) is 100% complete.

- If the checklist is incomplete, the call does not occur.
- Movements that are not ready by the call do not proceed that month.
- There are no exceptions. If the bus is missed, it is missed.

---

# ❯ Pre-Call Checklist

The following must be confirmed **for each fund** before the handoff call can take place.

## BD Delivers to Operations

1. All subscription and redemption contracts: signed and finalized
2. For each redemption: clearly indicated whether it is a **100% redemption (Y/N)** or a specific amount
3. For each movement: amounts stated in the **base asset of the fund** (not shares)
4. Wallet addresses confirmed for all redemptions (destination for outbound transfers)
5. All subscription amounts received into sub-vaults and confirmed with Operations

## Operations (Dan) Independently Verifies

1. Searches every contract on the tracker independently, one by one (does not rely on reported totals or summaries)
2. Confirms 100% redemption status (Y/N) contract by contract against the signed documents
3. Confirms amounts are denominated in the base asset (not shares) contract by contract
4. Confirms wallet addresses are present and correct for all redemptions
5. Confirms sub-vault balances for all subscriptions

## Trading Confirms

1. Sufficient liquidity exists in each fund vault to cover all redemption movements
2. Any required asset conversions have been initiated and settled by T-48 hours

---

# ❯ The Handoff Call

**When:** T-3 business days before month-end (time flexible, to be scheduled each month)
**Attendees:** BD, Operations, Trading, Controller
**Purpose:** Walk through the completed checklist fund by fund and confirm all numbers

**Rules:**

- The call is the hard stop. If the checklist is not complete, the call does not happen.
- Every number is verified against the signed contracts. Verbal totals are not accepted.
- Fund Admin, Operations, and the Controller each independently confirm the final movement amounts.
- 100% redemption status is confirmed by all parties.
- Base asset denomination is confirmed by all parties.
- Responsibility is shared. Everyone double-checks the contracts and the numbers.

---

# ❯ Summary of Responsibilities

| Responsibility | Owner | Deadline |
|---|---|---|
| Contracts signed and finalized | BD | T-3 business days |
| 100% redemption flagged (Y/N) | BD (verified by Ops) | T-3 business days |
| Amounts in base asset (not shares) | BD (verified by Ops) | T-3 business days |
| Wallet addresses confirmed | BD | T-3 business days |
| Subscriptions received in sub-vaults | BD (confirmed with Ops) | T-3 business days |
| Independent contract-by-contract verification | Operations (Dan) | T-3 business days |
| Fund vault liquidity confirmed | Trading | T-48 hours |
| Asset conversions settled | Trading | T-48 hours |
| Handoff call sign-off | All parties | T-3 business days |
| Execute movements | Operations (Dan) | Month-end (5 PM BDA) |

---

# ❯ Effective Date

This process takes effect for the **April 2026 month-end cycle** and applies to all funds under management.
There are no exceptions to the cutoff schedule.

---

*FinOps*
