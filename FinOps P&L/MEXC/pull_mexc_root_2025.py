#!/usr/bin/env python3
"""
MEXC ROOT Token - Full 2025 History Pull
Explicitly queries from Jan 1 2025 through today with proper pagination.
Covers Main + both Sub accounts.
"""

import os, sys, time, hmac, hashlib, json, requests, pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass

BASE_URL = "https://api.mexc.com"
COIN = "ROOT"
START_MS = int(datetime(2025, 1, 1).timestamp() * 1000)
END_MS = int(datetime.now().timestamp() * 1000)


class MEXCClient:
    def __init__(self, api_key, secret_key, label=""):
        self.api_key = api_key
        self.secret_key = secret_key
        self.label = label
        self.session = requests.Session()
        self.session.headers.update({"X-MEXC-APIKEY": api_key})

    def _sign(self, params):
        params["timestamp"] = int(time.time() * 1000)
        qs = urlencode(params)
        sig = hmac.new(self.secret_key.encode(), qs.encode(), hashlib.sha256).hexdigest()
        params["signature"] = sig
        return params

    def get(self, endpoint, params=None, signed=True):
        params = dict(params or {})
        if signed:
            params = self._sign(params)
        try:
            r = self.session.get(f"{BASE_URL}{endpoint}", params=params, timeout=30)
            if r.status_code != 200:
                return {"_error": r.status_code, "_msg": r.text[:300]}
            return r.json()
        except Exception as e:
            return {"_error": str(e)}

    def post(self, endpoint, params=None):
        params = dict(params or {})
        params = self._sign(params)
        try:
            r = self.session.post(f"{BASE_URL}{endpoint}", params=params, timeout=30)
            if r.status_code != 200:
                return {"_error": r.status_code, "_msg": r.text[:300]}
            return r.json()
        except Exception as e:
            return {"_error": str(e)}


def paginate_trades(client, symbol, start_ms, end_ms):
    """Pull all trades with time-window pagination."""
    all_rows = []
    cursor_start = start_ms
    while cursor_start < end_ms:
        params = {
            "symbol": symbol,
            "startTime": cursor_start,
            "endTime": end_ms,
            "limit": 1000,
        }
        data = client.get("/api/v3/myTrades", params)
        if isinstance(data, dict) and "_error" in data:
            print(f"    [WARN] trades {symbol}: {data}")
            break
        if not isinstance(data, list) or len(data) == 0:
            break
        all_rows.extend(data)
        if len(data) < 1000:
            break
        cursor_start = data[-1].get("time", 0) + 1
        time.sleep(0.15)
    return all_rows


def paginate_deposits(client, coin, start_ms, end_ms):
    """Pull deposit history with 7-day window pagination (MEXC limit)."""
    all_rows = []
    window_ms = 7 * 24 * 60 * 60 * 1000
    cursor = start_ms
    while cursor < end_ms:
        window_end = min(cursor + window_ms, end_ms)
        params = {
            "coin": coin,
            "startTime": cursor,
            "endTime": window_end,
            "limit": 1000,
        }
        data = client.get("/api/v3/capital/deposit/hisrec", params)
        if isinstance(data, dict) and "_error" in data:
            print(f"    [WARN] deposits: {data.get('_msg', data)}")
            cursor = window_end
            time.sleep(0.1)
            continue
        if isinstance(data, list):
            all_rows.extend(data)
        elif isinstance(data, dict):
            all_rows.extend(data.get("data", data.get("depositList", [])))
        cursor = window_end
        time.sleep(0.1)
    return all_rows


def paginate_withdrawals(client, coin, start_ms, end_ms):
    """Pull withdrawal history with 7-day window pagination (MEXC limit)."""
    all_rows = []
    window_ms = 7 * 24 * 60 * 60 * 1000
    cursor = start_ms
    while cursor < end_ms:
        window_end = min(cursor + window_ms, end_ms)
        params = {
            "coin": coin,
            "startTime": cursor,
            "endTime": window_end,
            "limit": 1000,
        }
        data = client.get("/api/v3/capital/withdraw/history", params)
        if isinstance(data, dict) and "_error" in data:
            print(f"    [WARN] withdrawals: {data.get('_msg', data)}")
            cursor = window_end
            time.sleep(0.1)
            continue
        if isinstance(data, list):
            all_rows.extend(data)
        elif isinstance(data, dict):
            all_rows.extend(data.get("data", data.get("withdrawList", [])))
        cursor = window_end
        time.sleep(0.1)
    return all_rows


def pull_account(client, label, start_ms, end_ms):
    """Pull all ROOT data for one account."""
    result = {"label": label, "trades": [], "deposits": [], "withdrawals": [], "balances": []}

    # Trades
    print(f"  [{label}] ROOTUSDT trades (Jan 2025 - now)...")
    trades = paginate_trades(client, "ROOTUSDT", start_ms, end_ms)
    for t in trades:
        t["account"] = label
    result["trades"] = trades
    print(f"    -> {len(trades)} trades")

    # Deposits
    print(f"  [{label}] ROOT deposits...")
    deps = paginate_deposits(client, COIN, start_ms, end_ms)
    for d in deps:
        d["account"] = label
    result["deposits"] = deps
    print(f"    -> {len(deps)} deposits")

    # Withdrawals
    print(f"  [{label}] ROOT withdrawals...")
    wds = paginate_withdrawals(client, COIN, start_ms, end_ms)
    for w in wds:
        w["account"] = label
    result["withdrawals"] = wds
    print(f"    -> {len(wds)} withdrawals")

    # Current balances
    acct = client.get("/api/v3/account")
    if isinstance(acct, dict) and "balances" in acct:
        nz = [
            {**b, "account": label}
            for b in acct["balances"]
            if float(b.get("free", 0)) > 0 or float(b.get("locked", 0)) > 0
        ]
        result["balances"] = nz
        root = [b for b in acct["balances"] if b.get("asset") == COIN]
        if root:
            print(f"    ROOT balance: {root[0].get('free',0)} free, {root[0].get('locked',0)} locked")

    return result


def main():
    api_key = os.getenv("MEXC_API_KEY")
    secret_key = os.getenv("MEXC_SECRET_KEY")
    if not api_key or not secret_key:
        print("ERROR: Set MEXC_API_KEY and MEXC_SECRET_KEY in .env")
        sys.exit(1)

    main_client = MEXCClient(api_key, secret_key, "Main")
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print(f"  MEXC {COIN} - Full 2025 History Pull")
    print(f"  Range: Jan 1 2025 -> {datetime.now().strftime('%Y-%m-%d')}")
    print("=" * 60)

    all_results = []

    # Main account
    print("\n--- MAIN ACCOUNT ---")
    main_data = pull_account(main_client, "Main", START_MS, END_MS)
    all_results.append(main_data)

    # Sub-accounts
    print("\n--- SUB-ACCOUNTS ---")
    subs = main_client.get("/api/v3/sub-account/list")
    sub_list = []
    if isinstance(subs, dict):
        sub_list = subs.get("subAccounts", subs.get("data", []))
    elif isinstance(subs, list):
        sub_list = subs

    print(f"  {len(sub_list)} sub-accounts found")

    for sa in sub_list:
        sub_name = sa.get("subAccount", str(sa))
        sub_uid = sa.get("uid", "")
        print(f"\n--- {sub_name} (UID: {sub_uid}) ---")

        perms = "SPOT_ACCOUNT_READ,SPOT_DEAL_READ,SPOT_TRANSFER_READ,CONTRACT_ACCOUNT_READ,CONTRACT_DEAL_READ"
        key_resp = main_client.post("/api/v3/sub-account/apiKey", {
            "subAccount": sub_name,
            "permissions": perms,
            "note": f"root2025-{sub_uid}",
        })
        sub_key = key_resp.get("apikey") or key_resp.get("apiKey")
        sub_secret = key_resp.get("secretKey")
        if not sub_key or not sub_secret:
            print(f"  [WARN] Could not create key: {key_resp}")
            continue

        sub_client = MEXCClient(sub_key, sub_secret, sub_name)
        sub_data = pull_account(sub_client, sub_name, START_MS, END_MS)
        all_results.append(sub_data)
        time.sleep(0.5)

    # Sub-account transfers (from main)
    print("\n--- SUB-ACCOUNT TRANSFERS ---")
    xfer_data = main_client.get("/api/v3/capital/sub-account/universalTransfer", {
        "fromAccountType": "SPOT",
        "toAccountType": "SPOT",
        "startTime": START_MS,
        "endTime": END_MS,
        "limit": 500,
    })
    all_sub_xfers = []
    if isinstance(xfer_data, dict):
        rows = xfer_data.get("result", xfer_data.get("data", xfer_data.get("rows", [])))
        if isinstance(rows, list):
            all_sub_xfers = rows
    elif isinstance(xfer_data, list):
        all_sub_xfers = xfer_data
    root_sub_xfers = [x for x in all_sub_xfers if x.get("asset") == COIN or x.get("coin") == COIN]
    print(f"  All sub-account transfers: {len(all_sub_xfers)}")
    print(f"  ROOT sub-account transfers: {len(root_sub_xfers)}")
    if all_sub_xfers:
        print(f"  Sample (first 5):")
        for x in all_sub_xfers[:5]:
            print(f"    {x}")

    # Internal transfers
    print("\n--- INTERNAL TRANSFERS (SPOT<->FUTURES) ---")
    for direction in [("SPOT", "FUTURES"), ("FUTURES", "SPOT")]:
        data = main_client.get("/api/v3/capital/transfer", {
            "fromAccountType": direction[0],
            "toAccountType": direction[1],
            "startTime": START_MS,
            "endTime": END_MS,
            "limit": 1000,
        })
        if isinstance(data, dict) and "rows" in data:
            rows = data["rows"]
            root_rows = [r for r in rows if r.get("asset") == COIN]
            print(f"  {direction[0]}->{direction[1]}: {len(rows)} total, {len(root_rows)} ROOT")
        elif isinstance(data, dict) and "_error" in data:
            print(f"  {direction[0]}->{direction[1]}: {data.get('_msg', 'error')[:100]}")
        else:
            print(f"  {direction[0]}->{direction[1]}: {data}")

    # Build output
    print("\n" + "=" * 60)
    print("  Building output...")
    ts = datetime.now().strftime("%Y-%m-%d")
    out_path = output_dir / f"MEXC_ROOT_Full_2025_History_{ts}.xlsx"

    all_trades = []
    all_deposits = []
    all_withdrawals = []
    all_balances = []
    for r in all_results:
        all_trades.extend(r["trades"])
        all_deposits.extend(r["deposits"])
        all_withdrawals.extend(r["withdrawals"])
        all_balances.extend(r["balances"])

    with pd.ExcelWriter(out_path, engine="openpyxl") as w:
        summary = [
            ("Date Range", "", "Jan 1 2025 - Now"),
            ("Accounts Checked", len(all_results), ", ".join(r["label"] for r in all_results)),
            ("Total Trades", len(all_trades), "ROOTUSDT"),
            ("Total Deposits", len(all_deposits), COIN),
            ("Total Withdrawals", len(all_withdrawals), COIN),
            ("Sub-Acct Transfers (all coins)", len(all_sub_xfers), ""),
            ("Sub-Acct Transfers (ROOT)", len(root_sub_xfers), COIN),
        ]
        pd.DataFrame(summary, columns=["Category", "Count", "Details"]).to_excel(
            w, sheet_name="Summary", index=False
        )

        if all_trades:
            df = pd.DataFrame(all_trades)
            if "time" in df.columns:
                df["datetime"] = pd.to_datetime(df["time"], unit="ms", errors="coerce")
                df.sort_values("time", inplace=True)
            df.to_excel(w, sheet_name="Trades", index=False)
        else:
            pd.DataFrame({"note": ["No ROOT trades found across any account"]}).to_excel(
                w, sheet_name="Trades", index=False
            )

        if all_deposits:
            df = pd.DataFrame(all_deposits)
            df.to_excel(w, sheet_name="Deposits", index=False)

        if all_withdrawals:
            df = pd.DataFrame(all_withdrawals)
            df.to_excel(w, sheet_name="Withdrawals", index=False)

        if all_sub_xfers:
            pd.DataFrame(all_sub_xfers).to_excel(w, sheet_name="All Sub Transfers", index=False)

        if all_balances:
            pd.DataFrame(all_balances).to_excel(w, sheet_name="Current Balances", index=False)

        pd.DataFrame(sub_list).to_excel(w, sheet_name="Sub-Accounts", index=False)

    print(f"  Saved: {out_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
