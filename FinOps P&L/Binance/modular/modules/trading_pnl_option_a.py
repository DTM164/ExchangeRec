"""
Option A: Trading PnL from raw data (separate from Quantity Walk)

Goal
- Compute realized trading PnL per account for a given month without using the balance-bridge metric.
- Spot: FIFO cost basis.
- UM Futures (USDT-M): position-based realized PnL from fills.
- Preserve cost basis across internal transfers (FIFO lots moved between accounts).
- External inflows (deposits / unknown-source transfers-in): set cost basis to FMV using daily prices.

Outputs
- An audit-friendly Excel workbook written to the month folder.

This module intentionally does NOT modify or depend on the Quantity Walk workbook logic.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import numpy as np
import pandas as pd


STABLES = {"USDT", "USDC", "BUSD", "FDUSD"}


@dataclass
class Lot:
    qty: float
    cost_usdt: float
    acquired_ts: pd.Timestamp
    source: str


def _month_start_end(month: str) -> Tuple[pd.Timestamp, pd.Timestamp]:
    start = pd.Timestamp(f"{month}-01", tz=None)
    end = (start + pd.offsets.MonthEnd(0)).normalize()
    return start, end


def _month_folder(base_2025: Path, month: str) -> Path:
    # Folder naming pattern in drive: "06. June"
    start, _ = _month_start_end(month)
    return base_2025 / start.strftime("%m. %B")


def load_account_mappings(mapping_path: Path) -> Dict[int, str]:
    import json

    data = json.loads(mapping_path.read_text(encoding="utf-8"))
    accounts = data.get("accounts", {})
    return {int(uid): name for uid, name in accounts.items()}


def load_prices(month_folder: Path) -> Dict[Tuple[str, str], float]:
    """
    prices.csv columns: Date, Asset, Price_USD, Source
    Treat Price_USD as USDT for our purposes (stablecoins -> 1).
    """
    p = month_folder / "prices.csv"
    df = pd.read_csv(p)
    df["Date"] = df["Date"].astype(str)
    df["Asset"] = df["Asset"].astype(str)
    df["Price_USD"] = pd.to_numeric(df["Price_USD"], errors="coerce")
    px = {(d, a): float(v) for d, a, v in zip(df["Date"], df["Asset"], df["Price_USD"]) if pd.notna(v)}
    for d in df["Date"].unique():
        for s in STABLES:
            px[(d, s)] = 1.0
    return px


def px_on(px: Dict[Tuple[str, str], float], ts: pd.Timestamp, asset: str) -> float:
    d = ts.strftime("%Y-%m-%d")
    if asset in STABLES:
        return 1.0
    return float(px.get((d, asset), 0.0))


def parse_spot_trades(raw_folder: Path) -> pd.DataFrame:
    df = pd.read_csv(raw_folder / "activity_trades_spot.csv")
    df["User ID"] = pd.to_numeric(df["User ID"], errors="coerce").astype("Int64")
    df["Insert Time"] = pd.to_datetime(df["Insert Time"], errors="coerce")
    for c in ("Price", "Quantity", "Fee"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["Side"] = df["Side"].astype(str).str.upper()
    df["Symbol"] = df["Symbol"].astype(str)
    df["Commission Asset"] = df["Commission Asset"].astype(str)
    # Parse base/quote for common stable quotes only (USDT/USDC/BUSD/FDUSD)
    quote = None
    for q in ("USDT", "USDC", "BUSD", "FDUSD"):
        m = df["Symbol"].str.endswith(q)
        if quote is None:
            quote = pd.Series(np.where(m, q, None), index=df.index, dtype="object")
        else:
            quote = quote.where(~m, q)
    df["Quote_Asset"] = quote
    df["Base_Asset"] = df.apply(
        lambda r: r["Symbol"].replace(str(r["Quote_Asset"]), "") if pd.notna(r["Quote_Asset"]) and r["Quote_Asset"] else None,
        axis=1,
    )
    df = df[df["Quote_Asset"].notna() & df["Base_Asset"].notna()].copy()
    return df


def parse_um_trades(raw_folder: Path) -> pd.DataFrame:
    df = pd.read_csv(raw_folder / "activity_trades_um.csv")
    df["User ID"] = pd.to_numeric(df["User ID"], errors="coerce").astype("Int64")
    df["Insert Time"] = pd.to_datetime(df["Insert Time"], errors="coerce")
    for c in ("Price", "Quantity", "Fee"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["Side"] = df["Side"].astype(str).str.upper()
    df["Symbol"] = df["Symbol"].astype(str)
    df["Commission Asset"] = df["Commission Asset"].astype(str)
    return df


def parse_internal_transfers(raw_folder: Path, uid_to_name: Dict[int, str]) -> pd.DataFrame:
    """
    Internal transfers: activity_transfers.csv
    Columns: Tran Time, Status, Coin, Amount, From, To
    We'll treat SUCCESS only.
    """
    df = pd.read_csv(raw_folder / "activity_transfers.csv")
    df["Status"] = df["Status"].astype(str).str.upper()
    df = df[df["Status"] == "SUCCESS"].copy()
    df["Tran Time"] = pd.to_datetime(df["Tran Time"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["From"] = pd.to_numeric(df["From"], errors="coerce").astype("Int64")
    df["To"] = pd.to_numeric(df["To"], errors="coerce").astype("Int64")
    df["Coin"] = df["Coin"].astype(str)
    df["From_Name"] = df["From"].map(lambda x: uid_to_name.get(int(x), None) if pd.notna(x) else None)
    df["To_Name"] = df["To"].map(lambda x: uid_to_name.get(int(x), None) if pd.notna(x) else None)
    return df


def parse_deposits_withdrawals(raw_folder: Path, uid_to_name: Dict[int, str]) -> Tuple[pd.DataFrame, pd.DataFrame]:
    dep = pd.read_csv(raw_folder / "activity_deposits_crypto.csv")
    dep["User ID"] = pd.to_numeric(dep["User ID"], errors="coerce").astype("Int64")
    dep["Trans Time"] = pd.to_datetime(dep["Trans Time"], errors="coerce")
    dep["Transfer Amount"] = pd.to_numeric(dep["Transfer Amount"], errors="coerce")
    dep["Asset"] = dep["Asset"].astype(str)
    dep["Account_Name"] = dep["User ID"].map(lambda x: uid_to_name.get(int(x), None) if pd.notna(x) else None)
    # Status: 1 appears to be success in exports
    if "Status" in dep.columns:
        dep = dep[dep["Status"].astype(str).isin({"1", "SUCCESS", "True", "TRUE"})].copy()

    wd = pd.read_csv(raw_folder / "activity_withdrawals_crypto.csv")
    wd["User ID"] = pd.to_numeric(wd["User ID"], errors="coerce").astype("Int64")
    wd["Trans Time"] = pd.to_datetime(wd["Trans Time"], errors="coerce")
    wd["Withdraw Amount"] = pd.to_numeric(wd["Withdraw Amount"], errors="coerce")
    wd["Asset"] = wd["Asset"].astype(str)
    wd["Account_Name"] = wd["User ID"].map(lambda x: uid_to_name.get(int(x), None) if pd.notna(x) else None)
    return dep, wd


def fifo_realized_spot(
    trades: pd.DataFrame,
    transfers: pd.DataFrame,
    deposits: pd.DataFrame,
    withdrawals: pd.DataFrame,
    px: Dict[Tuple[str, str], float],
    uid_to_name: Dict[int, str],
    month: str,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Returns:
      - realized_events: per event realized rows (timestamp, account, type, asset, qty, proceeds_usdt, cost_usdt, pnl_usdt, fee_usdt)
      - lots_snapshot: ending lots per account/asset
      - warnings: pricing / inventory warnings
    """
    start, end = _month_start_end(month)
    realized_rows: List[dict] = []
    warnings: List[dict] = []

    # Maintain lots per account per asset
    lots: Dict[Tuple[str, str], List[Lot]] = {}

    def add_lot(acct: str, asset: str, qty: float, cost_usdt: float, ts: pd.Timestamp, source: str):
        if qty <= 0:
            return
        key = (acct, asset)
        lots.setdefault(key, []).append(Lot(qty=qty, cost_usdt=cost_usdt, acquired_ts=ts, source=source))

    def remove_fifo(acct: str, asset: str, qty: float, ts: pd.Timestamp, reason: str) -> Tuple[float, float]:
        """
        Remove qty from lots FIFO. Return (qty_removed, cost_usdt_removed).
        If insufficient inventory, treat missing qty as external with FMV cost basis (for trading PnL correctness).
        """
        if qty <= 0:
            return 0.0, 0.0
        key = (acct, asset)
        q_rem = qty
        cost = 0.0
        q_removed = 0.0
        lot_list = lots.get(key, [])
        # FIFO by acquired_ts
        lot_list.sort(key=lambda l: l.acquired_ts)
        i = 0
        while q_rem > 1e-12 and i < len(lot_list):
            l = lot_list[i]
            take = min(q_rem, l.qty)
            if take > 0:
                frac = take / l.qty if l.qty else 0.0
                cost += l.cost_usdt * frac
                l.qty -= take
                l.cost_usdt -= l.cost_usdt * frac
                q_rem -= take
                q_removed += take
            if l.qty <= 1e-12:
                i += 1
            else:
                break
        # prune empty
        lot_list = [l for l in lot_list if l.qty > 1e-12]
        lots[key] = lot_list

        if q_rem > 1e-9:
            # inventory shortfall -> assume external cost basis at FMV
            pxv = px_on(px, ts, asset)
            if pxv <= 0:
                warnings.append(
                    {"ts": ts, "account": acct, "asset": asset, "issue": "Missing price for inventory shortfall FMV", "qty": q_rem, "reason": reason}
                )
                pxv = 0.0
            extra_cost = q_rem * pxv
            cost += extra_cost
            q_removed += q_rem
            warnings.append(
                {"ts": ts, "account": acct, "asset": asset, "issue": "Inventory shortfall, assumed FMV basis", "qty": q_rem, "reason": reason}
            )
        return q_removed, cost

    # Seed inventory with deposits within month as FMV basis (external inflows)
    dep_month = deposits[(deposits["Trans Time"] >= start) & (deposits["Trans Time"] <= end)].copy()
    for _, r in dep_month.iterrows():
        acct = r.get("Account_Name") or uid_to_name.get(int(r["User ID"])) if pd.notna(r.get("User ID")) else None
        if not acct:
            continue
        asset = str(r["Asset"])
        ts = pd.Timestamp(r["Trans Time"])
        qty = float(r["Transfer Amount"] or 0.0)
        pxv = px_on(px, ts, asset)
        if pxv <= 0:
            warnings.append({"ts": ts, "account": acct, "asset": asset, "issue": "Missing price for deposit FMV", "qty": qty})
        add_lot(acct, asset, qty, qty * pxv, ts, "deposit_fmv")

    # Handle internal transfers: move FIFO lots across accounts; unknown endpoints -> treat as external FMV
    tr_month = transfers[(transfers["Tran Time"] >= start) & (transfers["Tran Time"] <= end)].copy()
    for _, r in tr_month.iterrows():
        ts = pd.Timestamp(r["Tran Time"])
        asset = str(r["Coin"])
        qty = float(r["Amount"] or 0.0)
        from_acct = r.get("From_Name")
        to_acct = r.get("To_Name")
        # If both mapped: move lots
        if from_acct and to_acct:
            q_removed, cost_removed = remove_fifo(from_acct, asset, qty, ts, "internal_transfer_out")
            add_lot(to_acct, asset, q_removed, cost_removed, ts, f"internal_transfer_from_{from_acct}")
        elif to_acct and not from_acct:
            # external inflow to mapped acct
            pxv = px_on(px, ts, asset)
            add_lot(to_acct, asset, qty, qty * pxv, ts, "transfer_in_fmv_unknown_source")
            warnings.append({"ts": ts, "account": to_acct, "asset": asset, "issue": "Transfer-in from unknown source treated as FMV basis", "qty": qty})
        elif from_acct and not to_acct:
            # external outflow from mapped acct: remove inventory, no trading pnl
            _, cost_removed = remove_fifo(from_acct, asset, qty, ts, "transfer_out_unknown_dest")
            realized_rows.append(
                {
                    "ts": ts,
                    "account": from_acct,
                    "event_type": "transfer_out",
                    "asset": asset,
                    "qty": -qty,
                    "proceeds_usdt": 0.0,
                    "cost_usdt": cost_removed,
                    "pnl_usdt": 0.0,
                    "fee_usdt": 0.0,
                    "note": "Non-trading outflow; inventory removed at FIFO basis",
                }
            )

    # Withdrawals: external outflows (inventory removal only)
    wd_month = withdrawals[(withdrawals["Trans Time"] >= start) & (withdrawals["Trans Time"] <= end)].copy()
    for _, r in wd_month.iterrows():
        acct = r.get("Account_Name") or uid_to_name.get(int(r["User ID"])) if pd.notna(r.get("User ID")) else None
        if not acct:
            continue
        ts = pd.Timestamp(r["Trans Time"])
        asset = str(r["Asset"])
        qty = float(r["Withdraw Amount"] or 0.0)
        _, cost_removed = remove_fifo(acct, asset, qty, ts, "withdrawal")
        realized_rows.append(
            {
                "ts": ts,
                "account": acct,
                "event_type": "withdrawal",
                "asset": asset,
                "qty": -qty,
                "proceeds_usdt": 0.0,
                "cost_usdt": cost_removed,
                "pnl_usdt": 0.0,
                "fee_usdt": 0.0,
                "note": "Non-trading outflow; inventory removed at FIFO basis",
            }
        )

    # Process spot trades FIFO
    t_month = trades[(trades["Insert Time"] >= start) & (trades["Insert Time"] <= end)].copy()
    t_month = t_month.sort_values("Insert Time")

    for _, r in t_month.iterrows():
        ts = pd.Timestamp(r["Insert Time"])
        uid = r["User ID"]
        acct = uid_to_name.get(int(uid)) if pd.notna(uid) else None
        if not acct:
            continue
        base = str(r["Base_Asset"])
        quote = str(r["Quote_Asset"])
        side = str(r["Side"]).upper()
        price_ = float(r["Price"])
        qty_ = float(r["Quantity"])
        fee_qty = float(r["Fee"] or 0.0)
        fee_asset = str(r["Commission Asset"])

        # Fee in USDT terms
        fee_usdt = fee_qty * px_on(px, ts, fee_asset)
        if fee_asset not in STABLES and px_on(px, ts, fee_asset) == 0:
            warnings.append({"ts": ts, "account": acct, "asset": fee_asset, "issue": "Missing price for fee asset", "qty": fee_qty})

        if side == "BUY":
            # Acquire base; pay quote
            cost_quote = price_ * qty_
            cost_usdt = cost_quote * (1.0 if quote in STABLES else px_on(px, ts, quote))
            # Add base lot
            add_lot(acct, base, qty_, cost_usdt, ts, "spot_buy")
            # Remove quote inventory (if quote is a crypto asset tracked) - for stables we ignore inventory tracking
            if quote not in STABLES:
                remove_fifo(acct, quote, cost_quote, ts, "spot_buy_quote_spent")
            # Fee reduces inventory of fee asset
            if fee_qty > 0:
                if fee_asset in STABLES:
                    # treat as cash fee
                    realized_rows.append(
                        {
                            "ts": ts,
                            "account": acct,
                            "event_type": "spot_fee",
                            "asset": fee_asset,
                            "qty": -fee_qty,
                            "proceeds_usdt": 0.0,
                            "cost_usdt": 0.0,
                            "pnl_usdt": 0.0,
                            "fee_usdt": fee_usdt,
                            "note": "Fee paid (stable)",
                        }
                    )
                else:
                    remove_fifo(acct, fee_asset, fee_qty, ts, "spot_fee")
        else:
            # SELL: dispose base; receive quote
            proceeds_quote = price_ * qty_
            proceeds_usdt = proceeds_quote * (1.0 if quote in STABLES else px_on(px, ts, quote))
            _, cost_usdt = remove_fifo(acct, base, qty_, ts, "spot_sell")
            pnl = proceeds_usdt - cost_usdt - fee_usdt
            realized_rows.append(
                {
                    "ts": ts,
                    "account": acct,
                    "event_type": "spot_sell",
                    "symbol": r["Symbol"],
                    "base_asset": base,
                    "quote_asset": quote,
                    "qty": qty_,
                    "price": price_,
                    "proceeds_usdt": proceeds_usdt,
                    "cost_usdt": cost_usdt,
                    "pnl_usdt": pnl,
                    "fee_usdt": fee_usdt,
                    "note": "",
                }
            )
            # Receiving quote increases stable cash; we don't track stable inventory.
            # If quote is non-stable (rare in our parsing), add lot
            if quote not in STABLES:
                add_lot(acct, quote, proceeds_quote, proceeds_usdt, ts, "spot_sell_quote_received")
            # Fee in non-stable: remove inventory
            if fee_qty > 0 and fee_asset not in STABLES:
                remove_fifo(acct, fee_asset, fee_qty, ts, "spot_fee")

    realized_events = pd.DataFrame(realized_rows)
    warn_df = pd.DataFrame(warnings)

    # Snapshot lots
    lot_rows = []
    for (acct, asset), ll in lots.items():
        for l in ll:
            lot_rows.append(
                {
                    "account": acct,
                    "asset": asset,
                    "qty": l.qty,
                    "cost_usdt": l.cost_usdt,
                    "acquired_ts": l.acquired_ts,
                    "source": l.source,
                }
            )
    lots_df = pd.DataFrame(lot_rows)
    return realized_events, lots_df, warn_df


def um_realized_from_fills(
    um_trades: pd.DataFrame,
    px: Dict[Tuple[str, str], float],
    uid_to_name: Dict[int, str],
    month: str,
) -> pd.DataFrame:
    """
    USDT-M futures realized PnL from fills.
    Track position per (account, symbol):
      - pos_qty (positive long, negative short)
      - avg_entry_price
    Realized when reducing or flipping position.
    Fee is in USDT (typically negative in export), treat as cost.
    """
    start, end = _month_start_end(month)
    df = um_trades[(um_trades["Insert Time"] >= start) & (um_trades["Insert Time"] <= end)].copy()
    df = df.sort_values("Insert Time")

    state: Dict[Tuple[str, str], dict] = {}
    out: List[dict] = []

    for _, r in df.iterrows():
        ts = pd.Timestamp(r["Insert Time"])
        uid = r["User ID"]
        acct = uid_to_name.get(int(uid)) if pd.notna(uid) else None
        if not acct:
            continue
        sym = str(r["Symbol"])
        side = str(r["Side"]).upper()
        price_ = float(r["Price"])
        qty_ = float(r["Quantity"])
        fee = float(r["Fee"] or 0.0)  # typically negative USDT
        fee_asset = str(r["Commission Asset"])

        key = (acct, sym)
        st = state.get(key, {"pos": 0.0, "avg": 0.0})
        pos = float(st["pos"])
        avg = float(st["avg"])

        signed = qty_ if side == "BUY" else -qty_

        realized = 0.0
        closed_qty = 0.0
        # If same direction or flat -> update avg by weighted average
        if pos == 0 or np.sign(pos) == np.sign(signed):
            new_pos = pos + signed
            if new_pos != 0:
                # weighted avg entry for increasing position
                if pos == 0:
                    new_avg = price_
                else:
                    new_avg = (abs(pos) * avg + abs(signed) * price_) / (abs(pos) + abs(signed))
            else:
                new_avg = 0.0
        else:
            # reducing/closing/flip
            # qty that closes existing
            close = min(abs(pos), abs(signed))
            closed_qty = close
            if pos > 0:  # long reduced by sell (signed negative)
                realized = (price_ - avg) * close
            else:  # short reduced by buy (signed positive)
                realized = (avg - price_) * close
            new_pos = pos + signed
            if new_pos == 0:
                new_avg = 0.0
            else:
                # flipped: remaining open at entry price = trade price
                new_avg = price_

        # Fees: keep in USDT terms (fee is negative in export)
        fee_usdt = fee if fee_asset in STABLES else fee * px_on(px, ts, fee_asset)
        if fee_asset not in STABLES and px_on(px, ts, fee_asset) == 0:
            # missing price -> log as 0 cost, but keep note
            fee_usdt = 0.0

        out.append(
            {
                "ts": ts,
                "account": acct,
                "symbol": sym,
                "side": side,
                "price": price_,
                "qty": qty_,
                "pos_before": pos,
                "avg_before": avg,
                "pos_after": new_pos,
                "avg_after": new_avg,
                "closed_qty": closed_qty,
                "realized_pnl_usdt": realized,
                "fee_usdt": fee_usdt,
                "realized_pnl_net_usdt": realized + fee_usdt,
            }
        )

        state[key] = {"pos": new_pos, "avg": new_avg}

    return pd.DataFrame(out)


def write_excel(
    out_path: Path,
    pdf_summary: pd.DataFrame,
    spot_realized_events: pd.DataFrame,
    spot_lots: pd.DataFrame,
    spot_warnings: pd.DataFrame,
    um_fills: pd.DataFrame,
):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(out_path, engine="openpyxl") as xw:
        pdf_summary.to_excel(xw, index=False, sheet_name="Binance_PDF_Summary")
        spot_realized_events.to_excel(xw, index=False, sheet_name="Spot_Realized_Events")
        if len(spot_lots):
            spot_lots.to_excel(xw, index=False, sheet_name="Spot_FIFO_Lots_End")
        if len(spot_warnings):
            spot_warnings.to_excel(xw, index=False, sheet_name="Warnings")
        um_fills.to_excel(xw, index=False, sheet_name="UM_Futures_Fills_PnL")

        # Summary by account
        summary_rows = []
        if len(spot_realized_events):
            spot_pnl = (
                spot_realized_events[spot_realized_events["event_type"] == "spot_sell"]
                .groupby("account")[["pnl_usdt", "fee_usdt"]]
                .sum()
                .rename(columns={"pnl_usdt": "spot_realized_pnl_usdt", "fee_usdt": "spot_fees_usdt"})
                .reset_index()
            )
        else:
            spot_pnl = pd.DataFrame(columns=["account", "spot_realized_pnl_usdt", "spot_fees_usdt"])

        if len(um_fills):
            um_pnl = (
                um_fills.groupby("account")[["realized_pnl_usdt", "fee_usdt", "realized_pnl_net_usdt"]]
                .sum()
                .reset_index()
                .rename(
                    columns={
                        "realized_pnl_usdt": "um_realized_pnl_usdt",
                        "fee_usdt": "um_fees_usdt",
                        "realized_pnl_net_usdt": "um_realized_pnl_net_usdt",
                    }
                )
            )
        else:
            um_pnl = pd.DataFrame(columns=["account", "um_realized_pnl_usdt", "um_fees_usdt", "um_realized_pnl_net_usdt"])

        merged = pd.merge(spot_pnl, um_pnl, on="account", how="outer").fillna(0)
        merged["total_trading_pnl_usdt"] = merged["spot_realized_pnl_usdt"] + merged["um_realized_pnl_net_usdt"]
        merged.sort_values("total_trading_pnl_usdt", ascending=False).to_excel(xw, index=False, sheet_name="Trading_PnL_Summary")


def load_pdf_pnl_export(month_folder: Path) -> pd.DataFrame:
    """
    Use the month’s Binance PnL excel (if present) as a reference source of exchange-reported PnL totals.
    """
    # e.g. "6. Binance_PNL_Jun2025.xlsx"
    candidates = sorted(month_folder.glob("*. Binance_PNL_*.xlsx"))
    if not candidates:
        return pd.DataFrame()
    p = candidates[0]
    df = pd.read_excel(p, sheet_name="Full Detail")
    return df


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--month", required=True, help="YYYY-MM (e.g., 2025-06)")
    ap.add_argument(
        "--base-2025",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025",
        help="Base folder containing monthly folders and Raw Files",
    )
    ap.add_argument(
        "--account-mapping",
        default=str(Path(__file__).resolve().parents[2] / "config" / "account_mappings.json"),
        help="Path to account_mappings.json",
    )
    ap.add_argument(
        "--out",
        default="",
        help="Optional output path. Default writes into the month folder.",
    )
    args = ap.parse_args()

    base_2025 = Path(args.base_2025)
    month_folder = _month_folder(base_2025, args.month)
    raw_folder = month_folder / "Raw Files"
    if not raw_folder.exists():
        raise FileNotFoundError(f"Raw Files folder not found: {raw_folder}")

    uid_to_name = load_account_mappings(Path(args.account_mapping))
    px = load_prices(month_folder)

    spot_trades = parse_spot_trades(raw_folder)
    um_trades = parse_um_trades(raw_folder)
    transfers = parse_internal_transfers(raw_folder, uid_to_name)
    deposits, withdrawals = parse_deposits_withdrawals(raw_folder, uid_to_name)

    spot_realized, spot_lots, spot_warn = fifo_realized_spot(
        trades=spot_trades,
        transfers=transfers,
        deposits=deposits,
        withdrawals=withdrawals,
        px=px,
        uid_to_name=uid_to_name,
        month=args.month,
    )

    um_fills = um_realized_from_fills(um_trades, px, uid_to_name, args.month)

    pdf = load_pdf_pnl_export(month_folder)

    if args.out:
        out_path = Path(args.out)
    else:
        yyyymm = args.month.replace("-", "")
        out_path = month_folder / f"Binance_Trading_PnL_OptionA_{yyyymm}.xlsx"

    write_excel(out_path, pdf, spot_realized, spot_lots, spot_warn, um_fills)
    print(f"[OUTPUT] Wrote: {out_path}")


if __name__ == "__main__":
    main()

