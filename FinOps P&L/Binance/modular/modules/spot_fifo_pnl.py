"""
Spot FIFO Realized PnL (analysis-only)
=====================================

Goal
----
Compute realized Spot trading PnL using FIFO lots.
This is analysis-only and does NOT modify the quantity-walk workbooks.

Key conventions (approved):
- Cost basis method: FIFO
- External deposits (unknown original basis): create lots at FMV using daily close
- Internal transfers: move lots between accounts, preserving basis
- Prices: daily close from each month's prices.csv (stablecoins default to 1.0)

Outputs are intended to be written to a separate folder (e.g., PNL 2025/SPOT PNL/)
as compact audit artifacts (monthly summaries + optional daily rollups).
"""

from __future__ import annotations

from dataclasses import dataclass
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path
from typing import Deque, Dict, Iterable, Iterator, List, Optional, Tuple

import pandas as pd


STABLECOINS_DEFAULT_1 = {"USDT", "USDC", "BUSD", "FDUSD", "TUSD", "DAI"}


@dataclass
class Lot:
    qty: float
    cost_per_unit_usd: float
    acquired_date: str  # YYYY-MM-DD
    source: str


class FIFOInventory:
    """
    Lots by (account_name, asset) -> deque of Lot.
    """

    def __init__(self):
        self._lots: Dict[Tuple[str, str], Deque[Lot]] = defaultdict(deque)

    def add_lot(self, account: str, asset: str, qty: float, cpu: float, date: str, source: str):
        if qty <= 0:
            return
        self._lots[(account, asset)].append(Lot(qty=qty, cost_per_unit_usd=cpu, acquired_date=date, source=source))

    def remove_qty_fifo(self, account: str, asset: str, qty: float) -> float:
        """
        Consume qty FIFO.
        Returns cost basis USD consumed.
        If inventory is insufficient, consumes what's available and returns partial basis.
        Caller decides how to handle any shortfall.
        """
        if qty <= 0:
            return 0.0
        key = (account, asset)
        q = qty
        basis = 0.0
        dq = self._lots.get(key)
        if not dq:
            return 0.0
        while q > 1e-12 and dq:
            lot = dq[0]
            take = min(q, lot.qty)
            basis += take * lot.cost_per_unit_usd
            lot.qty -= take
            q -= take
            if lot.qty <= 1e-12:
                dq.popleft()
        return basis

    def move_qty_fifo(self, from_acct: str, to_acct: str, asset: str, qty: float) -> None:
        """
        Move qty FIFO from from_acct to to_acct preserving cost basis (lot slices).
        If insufficient, moves what exists (no shortfall handling here).
        """
        if qty <= 0:
            return
        src_key = (from_acct, asset)
        dq = self._lots.get(src_key)
        if not dq:
            return
        q = qty
        while q > 1e-12 and dq:
            lot = dq[0]
            take = min(q, lot.qty)
            self.add_lot(to_acct, asset, take, lot.cost_per_unit_usd, lot.acquired_date, source=f"transfer_from:{from_acct}")
            lot.qty -= take
            q -= take
            if lot.qty <= 1e-12:
                dq.popleft()


def parse_trade_symbol(symbol: str, quote_assets: List[str]) -> Tuple[str, str]:
    for qa in quote_assets:
        if symbol.endswith(qa):
            return symbol[:-len(qa)], qa
    # fallback
    return symbol, "USDT"


class DailyClosePrices:
    def __init__(self, prices_df: pd.DataFrame, stablecoins: Optional[set] = None):
        self._stable = stablecoins or STABLECOINS_DEFAULT_1
        df = prices_df.copy()
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df = df[df["Date"].notna()]
        df["DateKey"] = df["Date"].dt.strftime("%Y-%m-%d")
        df["AssetKey"] = df["Asset"].astype(str).str.upper().str.strip()
        self._px = {(r["DateKey"], r["AssetKey"]): float(r["Price_USD"]) for _, r in df.iterrows()}

    def usd(self, date_key: str, asset: str) -> float:
        a = (asset or "").upper().strip()
        if a in self._stable:
            return 1.0
        return float(self._px.get((date_key, a), 0.0))


def load_month_prices(month_folder: Path) -> pd.DataFrame:
    p = month_folder / "prices.csv"
    if not p.exists():
        raise FileNotFoundError(f"Missing prices.csv: {p}")
    return pd.read_csv(p)


def _read_csv(path: Path, encoding: Optional[str] = None) -> pd.DataFrame:
    return pd.read_csv(path, encoding=encoding) if encoding else pd.read_csv(path)


def _iter_trades_sorted(trades_path: Path, account_mapping: Dict[str, str], quote_assets: List[str], chunk_rows: int = 250_000) -> Iterator[dict]:
    """
    Stream spot trades as dict events ordered by Insert Time.
    Assumes export is already time-ordered; sorts within chunk as a safety net.
    """
    usecols = ["User ID", "Insert Time", "Symbol", "Side", "Price", "Quantity", "Fee", "Commission Asset"]
    for chunk in pd.read_csv(trades_path, usecols=usecols, chunksize=chunk_rows):
        chunk["Insert Time"] = pd.to_datetime(chunk["Insert Time"], errors="coerce")
        chunk = chunk[chunk["Insert Time"].notna()]
        chunk = chunk.sort_values("Insert Time")
        for _, r in chunk.iterrows():
            uid = str(r["User ID"])
            acct = account_mapping.get(uid)
            if not acct:
                continue
            symbol = str(r["Symbol"])
            base, quote = parse_trade_symbol(symbol, quote_assets)
            t = r["Insert Time"].to_pydatetime()
            date_key = t.strftime("%Y-%m-%d")
            yield {
                "ts": t,
                "date": date_key,
                "type": "trade",
                "account": acct,
                "symbol": symbol,
                "base": base,
                "quote": quote,
                "side": str(r["Side"]).upper(),
                "price": float(r["Price"]),
                "qty": float(r["Quantity"]),
                "fee_qty": float(r["Fee"]),
                "fee_asset": str(r["Commission Asset"]),
            }


def _load_small_events(month_folder: Path, account_mapping: Dict[str, str]) -> List[dict]:
    """
    Load transfers/deposits/withdrawals for the month and return sorted event dicts.
    These are low volume relative to trades, so load fully in-memory.
    """
    raw = month_folder / "Raw Files"
    events: List[dict] = []

    # Deposits (external in)
    dep_path = raw / "activity_deposits_crypto.csv"
    if dep_path.exists():
        df = _read_csv(dep_path)
        if "Status" in df.columns:
            df = df[df["Status"].astype(str).str.upper() == "SUCCESS"]
        df["Trans Time"] = pd.to_datetime(df["Trans Time"], errors="coerce")
        df = df[df["Trans Time"].notna()]
        for _, r in df.iterrows():
            acct = account_mapping.get(str(r["User ID"]))
            if not acct:
                continue
            events.append({
                "ts": r["Trans Time"].to_pydatetime(),
                "date": r["Trans Time"].strftime("%Y-%m-%d"),
                "type": "deposit",
                "account": acct,
                "asset": str(r["Asset"]),
                "qty": float(r["Transfer Amount"]),
            })

    # Withdrawals (external out)
    wd_path = raw / "activity_withdrawals_crypto.csv"
    if wd_path.exists():
        df = _read_csv(wd_path)
        df["Trans Time"] = pd.to_datetime(df["Trans Time"], errors="coerce")
        df = df[df["Trans Time"].notna()]
        for _, r in df.iterrows():
            acct = account_mapping.get(str(r["User ID"]))
            if not acct:
                continue
            events.append({
                "ts": r["Trans Time"].to_pydatetime(),
                "date": r["Trans Time"].strftime("%Y-%m-%d"),
                "type": "withdrawal",
                "account": acct,
                "asset": str(r["Asset"]),
                "qty": float(r["Withdraw Amount"]),
            })

    # Transfers (internal between accounts) – treat as lot moves when both endpoints mapped
    tr_path = raw / "activity_transfers.csv"
    if tr_path.exists():
        df = _read_csv(tr_path)
        if "Status" in df.columns:
            df = df[df["Status"].astype(str).str.upper() == "SUCCESS"]
        df["Tran Time"] = pd.to_datetime(df["Tran Time"], errors="coerce")
        df = df[df["Tran Time"].notna()]
        for _, r in df.iterrows():
            coin = str(r["Coin"])
            qty = float(r["Amount"])
            # derive from/to account names from IDs
            from_acct = account_mapping.get(str(r["From"]))
            to_acct = account_mapping.get(str(r["To"]))
            if not from_acct or not to_acct:
                continue
            events.append({
                "ts": r["Tran Time"].to_pydatetime(),
                "date": r["Tran Time"].strftime("%Y-%m-%d"),
                "type": "transfer",
                "asset": coin,
                "qty": abs(qty),
                "from": from_acct,
                "to": to_acct,
            })

    events.sort(key=lambda x: x["ts"])
    return events


def compute_spot_fifo_for_month(
    month_folder: Path,
    month_str: str,
    account_mapping: Dict[str, str],
    quote_assets: List[str],
    prices: DailyClosePrices,
    inv: FIFOInventory,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Returns:
      - per-trade-type daily aggregation (manageable): account, date, symbol, realized_pnl_usd, proceeds_usd, cost_usd, fees_usd, trade_count
      - per-month summary by account: realized_pnl_usd, proceeds_usd, cost_usd, fees_usd, trade_count
    """
    raw = month_folder / "Raw Files"
    trades_path = raw / "activity_trades_spot.csv"
    if not trades_path.exists():
        return pd.DataFrame(), pd.DataFrame()

    other_events = _load_small_events(month_folder, account_mapping)
    other_i = 0

    daily = defaultdict(lambda: {"realized_pnl_usd": 0.0, "proceeds_usd": 0.0, "cost_usd": 0.0, "fees_usd": 0.0, "trade_count": 0})

    def process_other_until(ts: datetime):
        nonlocal other_i
        while other_i < len(other_events) and other_events[other_i]["ts"] <= ts:
            e = other_events[other_i]
            other_i += 1
            d = e["date"]
            if e["type"] == "deposit":
                px = prices.usd(d, e["asset"])
                cpu = px
                inv.add_lot(e["account"], e["asset"], e["qty"], cpu, d, source="external_deposit_fmv")
            elif e["type"] == "withdrawal":
                inv.remove_qty_fifo(e["account"], e["asset"], e["qty"])
            elif e["type"] == "transfer":
                inv.move_qty_fifo(e["from"], e["to"], e["asset"], e["qty"])

    for trade in _iter_trades_sorted(trades_path, account_mapping, quote_assets):
        process_other_until(trade["ts"])

        acct = trade["account"]
        d = trade["date"]
        sym = trade["symbol"]
        base = trade["base"]
        quote = trade["quote"]
        side = trade["side"]
        qty = trade["qty"]
        price_q_per_b = trade["price"]

        quote_usd = prices.usd(d, quote)
        fee_asset = str(trade["fee_asset"])
        fee_qty = abs(float(trade["fee_qty"]))
        fee_usd = fee_qty * prices.usd(d, fee_asset)

        key = (acct, d, sym)

        if side == "BUY":
            quote_spent = qty * price_q_per_b
            cost_usd = quote_spent * quote_usd
            cpu = cost_usd / qty if qty else 0.0
            inv.add_lot(acct, base, qty, cpu, d, source="trade_buy")
            # fees: consume fee asset lots (no realized pnl, but reduces inventory)
            if fee_qty > 0:
                inv.remove_qty_fifo(acct, fee_asset, fee_qty)
            daily[key]["fees_usd"] += fee_usd
            daily[key]["trade_count"] += 1
        else:  # SELL
            proceeds_quote = qty * price_q_per_b
            proceeds_usd = proceeds_quote * quote_usd
            cost_basis = inv.remove_qty_fifo(acct, base, qty)
            # If inventory shortfall, treat missing basis as FMV on sell day (conservative placeholder)
            if cost_basis <= 0 and qty > 0:
                base_usd = prices.usd(d, base)
                cost_basis = qty * base_usd
            realized = proceeds_usd - cost_basis - fee_usd

            daily[key]["realized_pnl_usd"] += realized
            daily[key]["proceeds_usd"] += proceeds_usd
            daily[key]["cost_usd"] += cost_basis
            daily[key]["fees_usd"] += fee_usd
            daily[key]["trade_count"] += 1

            if fee_qty > 0:
                inv.remove_qty_fifo(acct, fee_asset, fee_qty)

    # process remaining other events after last trade
    while other_i < len(other_events):
        e = other_events[other_i]
        other_i += 1
        d = e["date"]
        if e["type"] == "deposit":
            px = prices.usd(d, e["asset"])
            inv.add_lot(e["account"], e["asset"], e["qty"], px, d, source="external_deposit_fmv")
        elif e["type"] == "withdrawal":
            inv.remove_qty_fifo(e["account"], e["asset"], e["qty"])
        elif e["type"] == "transfer":
            inv.move_qty_fifo(e["from"], e["to"], e["asset"], e["qty"])

    daily_rows = []
    for (acct, d, sym), v in daily.items():
        daily_rows.append({
            "Month": month_str,
            "Date": d,
            "Account_Name": acct,
            "Symbol": sym,
            "Realized_PnL_USD": v["realized_pnl_usd"],
            "Proceeds_USD": v["proceeds_usd"],
            "Cost_Basis_USD": v["cost_usd"],
            "Fees_USD": v["fees_usd"],
            "Trade_Count": v["trade_count"],
        })

    daily_df = pd.DataFrame(daily_rows)
    if len(daily_df) == 0:
        return daily_df, daily_df

    month_summary = daily_df.groupby(["Month", "Account_Name"], as_index=False).agg({
        "Realized_PnL_USD": "sum",
        "Proceeds_USD": "sum",
        "Cost_Basis_USD": "sum",
        "Fees_USD": "sum",
        "Trade_Count": "sum",
    })
    return daily_df, month_summary

