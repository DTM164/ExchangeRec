#!/usr/bin/env python3
"""Diagnostic: check what's on each MEXC account (main + subs)."""

import os, sys, time, hmac, hashlib, requests
from pathlib import Path
from urllib.parse import urlencode

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass

BASE_URL = "https://api.mexc.com"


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
        r = self.session.get(f"{BASE_URL}{endpoint}", params=params, timeout=30)
        if r.status_code != 200:
            return {"_error": r.status_code, "_msg": r.text[:300]}
        return r.json()

    def post(self, endpoint, params=None):
        params = dict(params or {})
        params = self._sign(params)
        r = self.session.post(f"{BASE_URL}{endpoint}", params=params, timeout=30)
        if r.status_code != 200:
            return {"_error": r.status_code, "_msg": r.text[:300]}
        return r.json()


def main():
    api_key = os.getenv("MEXC_API_KEY")
    secret_key = os.getenv("MEXC_SECRET_KEY")
    client = MEXCClient(api_key, secret_key, "Main")

    print("=" * 60)
    print("  MEXC Diagnostic")
    print("=" * 60)

    # 1. Find all ROOT-related symbols
    print("\n[1] All ROOT-related symbols on MEXC:")
    info = client.get("/api/v3/exchangeInfo", signed=False)
    if isinstance(info, dict) and "symbols" in info:
        root_syms = [
            s for s in info["symbols"]
            if "ROOT" in s.get("symbol", "").upper()
            or "ROOT" in s.get("baseAsset", "").upper()
        ]
        for s in root_syms:
            print(f"  {s['symbol']}  base={s.get('baseAsset')} quote={s.get('quoteAsset')} status={s.get('status')}")
        if not root_syms:
            print("  None found with 'ROOT' in symbol or baseAsset")
    else:
        print(f"  ExchangeInfo error: {info}")

    # 2. Main account balances (non-zero)
    print("\n[2] Main account non-zero balances:")
    acct = client.get("/api/v3/account")
    if isinstance(acct, dict) and "balances" in acct:
        for b in acct["balances"]:
            free = float(b.get("free", 0))
            locked = float(b.get("locked", 0))
            if free > 0 or locked > 0:
                print(f"  {b['asset']}: free={b['free']} locked={b['locked']}")
    else:
        print(f"  Error: {acct}")

    # 3. Sub-accounts
    print("\n[3] Sub-accounts:")
    subs = client.get("/api/v3/sub-account/list")
    sub_list = []
    if isinstance(subs, dict):
        sub_list = subs.get("subAccounts", subs.get("data", []))
    elif isinstance(subs, list):
        sub_list = subs
    for sa in sub_list:
        print(f"  {sa.get('subAccount')} (UID: {sa.get('uid')}) frozen={sa.get('isFreeze')}")

    # 4. Check each sub-account
    for sa in sub_list:
        sub_name = sa.get("subAccount", "")
        sub_uid = sa.get("uid", "")
        print(f"\n[4] Sub-account: {sub_name}")

        # Create API key with ALL read permissions
        perms = "SPOT_ACCOUNT_READ,SPOT_DEAL_READ,SPOT_TRANSFER_READ,CONTRACT_ACCOUNT_READ,CONTRACT_DEAL_READ"
        key_resp = client.post("/api/v3/sub-account/apiKey", {
            "subAccount": sub_name,
            "permissions": perms,
            "note": f"diag-{sub_uid}",
        })
        sub_key = key_resp.get("apikey") or key_resp.get("apiKey")
        sub_secret = key_resp.get("secretKey")
        if not sub_key or not sub_secret:
            print(f"  Could not create key: {key_resp}")
            continue

        sub_client = MEXCClient(sub_key, sub_secret, sub_name)

        # Non-zero balances
        print(f"  Balances (non-zero):")
        sub_acct = sub_client.get("/api/v3/account")
        if isinstance(sub_acct, dict) and "balances" in sub_acct:
            nz = [
                b for b in sub_acct["balances"]
                if float(b.get("free", 0)) > 0 or float(b.get("locked", 0)) > 0
            ]
            for b in nz:
                print(f"    {b['asset']}: free={b['free']} locked={b['locked']}")
            if not nz:
                print(f"    (no non-zero balances)")
        else:
            print(f"    Error: {sub_acct}")

        # Try trades for all ROOT symbols found above
        if isinstance(info, dict) and "symbols" in info:
            for s in root_syms:
                sym = s["symbol"]
                trades = sub_client.get("/api/v3/myTrades", {"symbol": sym, "limit": 5})
                if isinstance(trades, list) and len(trades) > 0:
                    print(f"  {sym} trades: {len(trades)} (showing first)")
                    for t in trades[:3]:
                        print(f"    {t}")

        # Try futures positions (MEXC futures uses separate API base)
        print(f"  Futures: (separate API - checking via contract endpoints)")
        try:
            fr = sub_client.session.get(
                "https://contract.mexc.com/api/v1/private/account/assets",
                timeout=10
            )
            if fr.status_code == 200:
                fd = fr.json()
                if isinstance(fd, dict) and fd.get("data"):
                    for asset in fd["data"][:10]:
                        print(f"    {asset}")
            else:
                print(f"    Futures not accessible ({fr.status_code})")
        except Exception as e:
            print(f"    Futures check failed: {e}")

        time.sleep(0.5)

    # 5. Check main account deposit history (all coins)
    print(f"\n[5] Main account recent deposits (all coins):")
    deps = client.get("/api/v3/capital/deposit/hisrec", {"limit": 10})
    if isinstance(deps, list):
        for d in deps[:10]:
            print(f"  {d.get('coin')}: {d.get('amount')} status={d.get('status')} time={d.get('insertTime')}")
        if not deps:
            print("  No deposits found")
    else:
        print(f"  {deps}")

    # 6. Check main account withdrawal history (all coins)
    print(f"\n[6] Main account recent withdrawals (all coins):")
    wds = client.get("/api/v3/capital/withdraw/history", {"limit": 10})
    if isinstance(wds, list):
        for w in wds[:10]:
            print(f"  {w.get('coin')}: {w.get('amount')} status={w.get('status')}")
        if not wds:
            print("  No withdrawals found")
    else:
        print(f"  {wds}")

    # 7. Check sub-account transfer history (all coins)
    print(f"\n[7] Sub-account transfers (all coins):")
    xfers = client.get("/api/v3/capital/sub-account/universalTransfer", {
        "fromAccountType": "SPOT", "toAccountType": "SPOT", "limit": 20
    })
    if isinstance(xfers, dict):
        rows = xfers.get("result", xfers.get("data", xfers.get("rows", [])))
        if isinstance(rows, list):
            for x in rows[:20]:
                print(f"  {x}")
            if not rows:
                print("  No sub-account transfers found")
    elif isinstance(xfers, list):
        for x in xfers[:20]:
            print(f"  {x}")
    else:
        print(f"  {xfers}")


if __name__ == "__main__":
    main()
