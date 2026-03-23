#!/usr/bin/env python3
"""
MEXC ROOT Token - Complete History Pull
Pulls trades, deposits, withdrawals, and transfers across Main + Sub accounts.
"""

import os
import sys
import time
import hmac
import hashlib
import requests
import pandas as pd
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass

BASE_URL = "https://api.mexc.com"
COIN = "ROOT"


class MEXCClient:
    def __init__(self, api_key: str, secret_key: str, label: str = "Main"):
        self.api_key = api_key
        self.secret_key = secret_key
        self.label = label
        self.session = requests.Session()
        self.session.headers.update({"X-MEXC-APIKEY": api_key})

    def _sign_params(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.secret_key.encode(), query_string.encode(), hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _get(self, endpoint: str, params: dict = None, signed: bool = True):
        params = dict(params) if params else {}
        if signed:
            params = self._sign_params(params)
        try:
            resp = self.session.get(f"{BASE_URL}{endpoint}", params=params, timeout=30)
            if resp.status_code != 200:
                print(f"  [WARN] {endpoint} -> {resp.status_code}: {resp.text[:300]}")
                return None
            return resp.json()
        except Exception as e:
            print(f"  [ERROR] {endpoint} -> {e}")
            return None

    def _post(self, endpoint: str, params: dict = None):
        params = dict(params) if params else {}
        params = self._sign_params(params)
        try:
            resp = self.session.post(f"{BASE_URL}{endpoint}", params=params, timeout=30)
            if resp.status_code != 200:
                print(f"  [WARN] POST {endpoint} -> {resp.status_code}: {resp.text[:300]}")
                return None
            return resp.json()
        except Exception as e:
            print(f"  [ERROR] POST {endpoint} -> {e}")
            return None

    # ── Discovery ──────────────────────────────────────────

    def get_root_pairs(self) -> list:
        info = self._get("/api/v3/exchangeInfo", signed=False)
        if not info:
            return []
        symbols = info.get("symbols", [])
        return [
            s["symbol"] for s in symbols
            if s.get("baseAsset") == COIN or s.get("symbol", "").startswith(COIN)
        ]

    def get_account_info(self) -> dict:
        return self._get("/api/v3/account") or {}

    def get_sub_accounts(self) -> list:
        data = self._get("/api/v3/sub-account/list")
        if isinstance(data, dict):
            return data.get("subAccounts", data.get("data", []))
        return data if isinstance(data, list) else []

    # ── Trade History (paginated) ──────────────────────────

    def get_all_trades(self, symbol: str) -> list:
        all_rows = []
        params = {"symbol": symbol, "limit": 1000}
        while True:
            data = self._get("/api/v3/myTrades", params)
            if not data or not isinstance(data, list) or len(data) == 0:
                break
            all_rows.extend(data)
            if len(data) < 1000:
                break
            params["startTime"] = data[-1].get("time", 0) + 1
            time.sleep(0.15)
        return all_rows

    # ── Deposits ───────────────────────────────────────────

    def get_deposits(self, coin: str = COIN) -> list:
        params = {"coin": coin, "limit": 1000}
        data = self._get("/api/v3/capital/deposit/hisrec", params)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return data.get("data", data.get("depositList", []))
        return []

    # ── Withdrawals ────────────────────────────────────────

    def get_withdrawals(self, coin: str = COIN) -> list:
        params = {"coin": coin, "limit": 1000}
        data = self._get("/api/v3/capital/withdraw/history", params)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return data.get("data", data.get("withdrawList", []))
        return []

    # ── Internal Transfers (spot <-> futures/margin) ───────

    def get_internal_transfers(self) -> list:
        all_rows = []
        combos = [
            ("SPOT", "FUTURES"),
            ("FUTURES", "SPOT"),
        ]
        for from_type, to_type in combos:
            params = {
                "fromAccountType": from_type,
                "toAccountType": to_type,
                "limit": 1000,
            }
            data = self._get("/api/v3/capital/transfer", params)
            if isinstance(data, dict):
                rows = data.get("rows", data.get("data", []))
                for r in rows:
                    r["direction"] = f"{from_type}->{to_type}"
                all_rows.extend(rows)
            elif isinstance(data, list):
                for r in data:
                    r["direction"] = f"{from_type}->{to_type}"
                all_rows.extend(data)
            time.sleep(0.1)
        return [r for r in all_rows if r.get("asset") == COIN or r.get("coin") == COIN]

    # ── Sub-Account Transfers ──────────────────────────────

    def get_sub_account_transfers(self) -> list:
        all_rows = []
        combos = [
            ("SPOT", "SPOT"),
        ]
        for from_type, to_type in combos:
            params = {
                "fromAccountType": from_type,
                "toAccountType": to_type,
                "limit": 500,
            }
            data = self._get("/api/v3/capital/sub-account/universalTransfer", params)
            if isinstance(data, dict):
                rows = data.get("result", data.get("data", data.get("rows", [])))
                all_rows.extend(rows if isinstance(rows, list) else [])
            elif isinstance(data, list):
                all_rows.extend(data)
            time.sleep(0.1)
        return [r for r in all_rows if r.get("asset") == COIN or r.get("coin") == COIN]

    # ── Create Sub-Account API Key ─────────────────────────

    def create_sub_api_key(self, sub_account: str, note: str = "root-history-pull"):
        perms = "SPOT_ACCOUNT_READ,SPOT_DEAL_READ,SPOT_TRANSFER_READ"
        return self._post("/api/v3/sub-account/apiKey", {
            "subAccount": sub_account,
            "permissions": perms,
            "note": note,
        })


def run_pull():
    api_key = os.getenv("MEXC_API_KEY")
    secret_key = os.getenv("MEXC_SECRET_KEY")
    if not api_key or not secret_key:
        print("ERROR: MEXC_API_KEY and MEXC_SECRET_KEY must be set in .env")
        sys.exit(1)

    client = MEXCClient(api_key, secret_key)
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print(f"  MEXC {COIN} Token - Complete History Pull")
    print("=" * 60)

    # ── 1. ROOT trading pairs ──────────────────────────────
    print("\n[1/8] Discovering ROOT trading pairs...")
    pairs = client.get_root_pairs()
    for explicit in ["ROOTUSDT"]:
        if explicit not in pairs:
            pairs.append(explicit)
    print(f"  Pairs to check: {pairs}")

    # ── 2. Account balances ────────────────────────────────
    print("\n[2/8] Main account balances...")
    acct = client.get_account_info()
    all_balances = acct.get("balances", [])
    root_bal = [b for b in all_balances if b.get("asset") == COIN]
    nonzero = [
        b for b in all_balances
        if float(b.get("free", 0)) > 0 or float(b.get("locked", 0)) > 0
    ]
    if root_bal:
        b = root_bal[0]
        print(f"  ROOT: {b.get('free', 0)} free, {b.get('locked', 0)} locked")
    else:
        print("  No ROOT balance on main account")
    print(f"  {len(nonzero)} assets with non-zero balance total")

    # ── 3. Trade history ───────────────────────────────────
    print("\n[3/8] Pulling trade history...")
    all_trades = []
    for pair in pairs:
        trades = client.get_all_trades(pair)
        if trades:
            for t in trades:
                t["account"] = "Main"
                t["pair"] = pair
            all_trades.extend(trades)
            print(f"  {pair}: {len(trades)} trades")
        else:
            print(f"  {pair}: 0 trades")
        time.sleep(0.1)

    # ── 4. Deposits ────────────────────────────────────────
    print("\n[4/8] Pulling deposit history...")
    deposits = client.get_deposits()
    for d in deposits:
        d["account"] = "Main"
    print(f"  {len(deposits)} ROOT deposits")

    # ── 5. Withdrawals ─────────────────────────────────────
    print("\n[5/8] Pulling withdrawal history...")
    withdrawals = client.get_withdrawals()
    for w in withdrawals:
        w["account"] = "Main"
    print(f"  {len(withdrawals)} ROOT withdrawals")

    # ── 6. Internal transfers ──────────────────────────────
    print("\n[6/8] Pulling internal transfers (spot <-> futures)...")
    internal_xfers = client.get_internal_transfers()
    print(f"  {len(internal_xfers)} ROOT internal transfers")

    # ── 7. Sub-accounts ────────────────────────────────────
    print("\n[7/8] Discovering sub-accounts...")
    sub_accounts = client.get_sub_accounts()
    print(f"  {len(sub_accounts)} sub-accounts found")
    for sa in sub_accounts:
        print(f"    - {sa}")

    # ── 8. Sub-account transfers ───────────────────────────
    print("\n[8/8] Pulling sub-account transfers...")
    sub_xfers = client.get_sub_account_transfers()
    print(f"  {len(sub_xfers)} ROOT sub-account transfers")

    # ── Build Excel output ─────────────────────────────────
    print("\n" + "=" * 60)
    print("  Building output workbook...")
    ts = datetime.now().strftime("%Y-%m-%d")
    out_path = output_dir / f"MEXC_ROOT_Complete_History_{ts}.xlsx"

    with pd.ExcelWriter(out_path, engine="openpyxl") as w:
        # Summary tab
        summary_rows = [
            ("ROOT Trading Pairs", len(pairs), ", ".join(pairs)),
            ("Main Account Trades", len(all_trades), ""),
            ("Deposits", len(deposits), ""),
            ("Withdrawals", len(withdrawals), ""),
            ("Internal Transfers", len(internal_xfers), "Spot <-> Futures/Margin"),
            ("Sub-Accounts Found", len(sub_accounts), ""),
            ("Sub-Account Transfers", len(sub_xfers), "Main <-> Sub"),
        ]
        pd.DataFrame(summary_rows, columns=["Category", "Count", "Details"]).to_excel(
            w, sheet_name="Summary", index=False
        )

        # Trades
        if all_trades:
            df = pd.DataFrame(all_trades)
            if "time" in df.columns:
                df["datetime"] = pd.to_datetime(df["time"], unit="ms", errors="coerce")
                df.sort_values("time", inplace=True)
            df.to_excel(w, sheet_name="Trades", index=False)
        else:
            pd.DataFrame({"note": ["No ROOT trades on main account"]}).to_excel(
                w, sheet_name="Trades", index=False
            )

        # Deposits
        if deposits:
            df = pd.DataFrame(deposits)
            for col in ["insertTime", "applyTime"]:
                if col in df.columns:
                    df["datetime"] = pd.to_datetime(df[col], unit="ms", errors="coerce")
            df.to_excel(w, sheet_name="Deposits", index=False)
        else:
            pd.DataFrame({"note": ["No ROOT deposits found"]}).to_excel(
                w, sheet_name="Deposits", index=False
            )

        # Withdrawals
        if withdrawals:
            df = pd.DataFrame(withdrawals)
            for col in ["applyTime", "completeTime"]:
                if col in df.columns:
                    df[f"{col}_dt"] = pd.to_datetime(df[col], unit="ms", errors="coerce")
            df.to_excel(w, sheet_name="Withdrawals", index=False)
        else:
            pd.DataFrame({"note": ["No ROOT withdrawals found"]}).to_excel(
                w, sheet_name="Withdrawals", index=False
            )

        # Internal transfers
        if internal_xfers:
            pd.DataFrame(internal_xfers).to_excel(
                w, sheet_name="Internal Transfers", index=False
            )
        else:
            pd.DataFrame({"note": ["No ROOT internal transfers"]}).to_excel(
                w, sheet_name="Internal Transfers", index=False
            )

        # Sub-account transfers
        if sub_xfers:
            pd.DataFrame(sub_xfers).to_excel(
                w, sheet_name="Sub-Acct Transfers", index=False
            )
        else:
            pd.DataFrame({"note": ["No ROOT sub-account transfers"]}).to_excel(
                w, sheet_name="Sub-Acct Transfers", index=False
            )

        # Sub-account list
        if sub_accounts:
            pd.DataFrame(sub_accounts).to_excel(
                w, sheet_name="Sub-Accounts", index=False
            )

        # Non-zero balances snapshot
        if nonzero:
            pd.DataFrame(nonzero).to_excel(
                w, sheet_name="Balances (non-zero)", index=False
            )

    print(f"\n  Saved: {out_path}")
    print("=" * 60)

    if sub_accounts:
        print(f"\n  >> {len(sub_accounts)} sub-accounts found.")
        print("     Main API cannot pull sub-account trade history.")
        print("     Next: I can generate read-only API keys for each sub-account")
        print("     and pull their ROOT trades automatically.")

    return out_path


def pull_sub_account_data():
    """Generate API keys for sub-accounts and pull their ROOT history."""
    api_key = os.getenv("MEXC_API_KEY")
    secret_key = os.getenv("MEXC_SECRET_KEY")
    if not api_key or not secret_key:
        print("ERROR: MEXC_API_KEY and MEXC_SECRET_KEY must be set in .env")
        sys.exit(1)

    main_client = MEXCClient(api_key, secret_key, label="Main")
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print(f"  MEXC {COIN} - Sub-Account History Pull")
    print("=" * 60)

    sub_accounts = main_client.get_sub_accounts()
    if not sub_accounts:
        print("  No sub-accounts found.")
        return

    print(f"\n  Found {len(sub_accounts)} sub-accounts:")
    for sa in sub_accounts:
        print(f"    - {sa.get('subAccount', sa)} (UID: {sa.get('uid', '?')})")

    all_sub_trades = []
    all_sub_deposits = []
    all_sub_withdrawals = []

    for sa in sub_accounts:
        sub_name = sa.get("subAccount", str(sa))
        sub_uid = sa.get("uid", "")
        print(f"\n{'-' * 50}")
        print(f"  Processing: {sub_name} (UID: {sub_uid})")

        # Try to create API key for sub-account
        print(f"  Creating read-only API key...")
        key_result = main_client.create_sub_api_key(sub_name, note=f"root-pull-{sub_uid}")

        if not key_result:
            print(f"  [WARN] Could not create API key for {sub_name}")
            print(f"         May need manual key creation for this sub-account.")
            continue

        sub_api_key = (
            key_result.get("apikey")
            or key_result.get("apiKey")
            or key_result.get("data", {}).get("apikey")
            or key_result.get("data", {}).get("apiKey")
        )
        sub_secret = (
            key_result.get("secretKey")
            or key_result.get("data", {}).get("secretKey")
        )

        if not sub_api_key or not sub_secret:
            print(f"  [WARN] API key response missing credentials: {key_result}")
            continue

        print(f"  API key created: {sub_api_key[:12]}...")

        sub_client = MEXCClient(sub_api_key, sub_secret, label=sub_name)

        # Pull trades
        print(f"  Pulling ROOTUSDT trades...")
        trades = sub_client.get_all_trades("ROOTUSDT")
        for t in trades:
            t["account"] = sub_name
            t["sub_uid"] = sub_uid
        all_sub_trades.extend(trades)
        print(f"    {len(trades)} trades found")

        # Pull deposits
        print(f"  Pulling deposits...")
        deps = sub_client.get_deposits()
        for d in deps:
            d["account"] = sub_name
            d["sub_uid"] = sub_uid
        all_sub_deposits.extend(deps)
        print(f"    {len(deps)} deposits found")

        # Pull withdrawals
        print(f"  Pulling withdrawals...")
        wds = sub_client.get_withdrawals()
        for wd in wds:
            wd["account"] = sub_name
            wd["sub_uid"] = sub_uid
        all_sub_withdrawals.extend(wds)
        print(f"    {len(wds)} withdrawals found")

        # Check balance
        acct = sub_client.get_account_info()
        root_bal = [
            b for b in acct.get("balances", []) if b.get("asset") == COIN
        ]
        if root_bal:
            b = root_bal[0]
            print(f"    ROOT balance: {b.get('free', 0)} free, {b.get('locked', 0)} locked")

        time.sleep(0.5)

    # Build output
    print(f"\n{'=' * 60}")
    print("  Building sub-account output...")
    ts = datetime.now().strftime("%Y-%m-%d")
    out_path = output_dir / f"MEXC_ROOT_SubAccount_History_{ts}.xlsx"

    with pd.ExcelWriter(out_path, engine="openpyxl") as w:
        summary_rows = [
            ("Sub-Accounts Processed", len(sub_accounts), ""),
            ("Total Sub-Account Trades", len(all_sub_trades), "ROOTUSDT"),
            ("Total Sub-Account Deposits", len(all_sub_deposits), COIN),
            ("Total Sub-Account Withdrawals", len(all_sub_withdrawals), COIN),
        ]
        pd.DataFrame(summary_rows, columns=["Category", "Count", "Details"]).to_excel(
            w, sheet_name="Summary", index=False
        )

        if all_sub_trades:
            df = pd.DataFrame(all_sub_trades)
            if "time" in df.columns:
                df["datetime"] = pd.to_datetime(df["time"], unit="ms", errors="coerce")
                df.sort_values("time", inplace=True)
            df.to_excel(w, sheet_name="Sub Trades", index=False)

        if all_sub_deposits:
            df = pd.DataFrame(all_sub_deposits)
            df.to_excel(w, sheet_name="Sub Deposits", index=False)

        if all_sub_withdrawals:
            df = pd.DataFrame(all_sub_withdrawals)
            df.to_excel(w, sheet_name="Sub Withdrawals", index=False)

        pd.DataFrame(sub_accounts).to_excel(w, sheet_name="Sub-Accounts", index=False)

    print(f"  Saved: {out_path}")
    print("=" * 60)
    return out_path


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--sub-accounts":
        pull_sub_account_data()
    else:
        run_pull()
