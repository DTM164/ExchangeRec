"""
Activity Loader v2 - With Wallet Type Routing
==============================================
Parses monthly activity CSVs and routes each activity to the correct wallet type.

Key routing:
- Spot trades → Spot wallet
- UM Futures trades → UM Futures wallet (USDT P&L settlement)
- CM Futures trades → CM Futures wallet
- Cross Margin trades → Cross Margin wallet
- Account-to-account transfers (Type 29) → Spot wallet
- Sub-account transfers (Type -60) → Futures wallet
- Deposits → Spot wallet
- Withdrawals → Spot wallet
- Funding fees → UM/CM Futures wallet

Output: activities.csv with columns:
  - Account_ID, Account_Name, Wallet_Type, Asset
  - Trades_In, Trades_Out, Trades_Fees, Trades_Net
  - Transfers_In, Transfers_Out, Transfers_Net
  - Deposits, Withdrawals
  - Funding_In, Funding_Out, Funding_Net
  - Total_Activity
"""

import pandas as pd
import json
from pathlib import Path
from datetime import datetime
import argparse
from collections import defaultdict

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

ACCOUNT_MAPPING = CONFIG['account_mapping']
STABLECOINS = set(CONFIG['stablecoins'])
MASTER_RAW_ROOT = Path(CONFIG.get("paths", {}).get("gdrive_raw_files", "")) if CONFIG.get("paths") else Path()

GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

MONTH_FOLDERS = {
    '2025-01': ('2025', '01. January'),
    '2025-02': ('2025', '02. February'),
    '2025-03': ('2025', '03. March'),
    '2025-04': ('2025', '04. April'),
    '2025-05': ('2025', '05. May'),
    '2025-06': ('2025', '06. June'),
    '2025-07': ('2025', '07. July'),
    '2025-08': ('2025', '08. August'),
    '2025-09': ('2025', '09. September'),
    '2025-10': ('2025', '10. October'),
    '2025-11': ('2025', '11. November'),
    '2025-12': ('2025', '12. December'),
    '2026-01': ('2026', '01. January'),
    '2026-02': ('2026', '02. February'),
}


def get_account_name(account_id):
    """Get friendly account name from ID."""
    return ACCOUNT_MAPPING.get(str(account_id), f"Unknown ({account_id})")


def parse_symbol(symbol):
    """Parse trading symbol into base and quote assets."""
    quote_assets = ['USDT', 'USDC', 'BUSD', 'FDUSD', 'BTC', 'ETH', 'BNB']
    for quote in quote_assets:
        if symbol.endswith(quote):
            base = symbol[:-len(quote)]
            return base, quote
    return symbol[:-4], symbol[-4:]


def create_activity_dict():
    """Create a nested default dict for tracking activities."""
    return defaultdict(lambda: {
        'trades_in': 0.0, 'trades_out': 0.0, 'trades_fees': 0.0,
        'transfers_in': 0.0, 'transfers_out': 0.0,
        'deposits': 0.0, 'withdrawals': 0.0, 'withdrawal_fees': 0.0,
        'funding_in': 0.0, 'funding_out': 0.0,
        # Residual bucket used to force deterministic tie-out when Binance does not
        # provide historical internal wallet transfer / realized PnL exports.
        # This is derived from balances and other known activities (audit-traceable).
        'derived_internal_transfer': 0.0,
    })


def _find_first_csv(folder: Path):
    if not folder or not folder.exists():
        return None
    csvs = sorted([p for p in folder.glob("*.csv")])
    return csvs[0] if csvs else None


def _filter_df_to_month(df: pd.DataFrame, date_col: str, month_str: str):
    year, month = map(int, month_str.split("-"))
    start = datetime(year, month, 1)
    end = (start + pd.offsets.MonthEnd(1)).to_pydatetime()

    if date_col not in df.columns:
        return df.iloc[0:0].copy()

    tmp = df.copy()
    tmp[date_col] = pd.to_datetime(tmp[date_col], errors="coerce")
    tmp = tmp[tmp[date_col].notna()]
    return tmp[(tmp[date_col] >= start) & (tmp[date_col] <= end)]


def _load_master_cross_margin_trades(month_str: str):
    """
    Option B: If monthly Cross Margin trades export is missing, load the month slice
    from the unmodified master export.

    Master file schema matches monthly expected columns:
      User ID, Symbol, Side, Price, Quantity, Fee, Commission Asset, Insert Time
    """
    folder = MASTER_RAW_ROOT / "Trading Reports" / "Trading_Report_Cross_Margin_20200101-20260120"
    csv_path = _find_first_csv(folder)
    if csv_path is None:
        return None

    df = pd.read_csv(csv_path)
    if len(df) == 0:
        return None

    df = _filter_df_to_month(df, "Insert Time", month_str)
    if len(df) == 0:
        return None

    return df


def load_cross_margin_trades_df(df: pd.DataFrame, activities):
    """Load Cross Margin trades from a DataFrame → affects Cross Margin wallet."""
    if df is None or len(df) == 0:
        return 0

    wallet = 'Cross Margin'
    count = 0

    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        symbol = row['Symbol']
        side = str(row['Side']).upper()
        quantity = float(row['Quantity'])
        price = float(row['Price'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else None

        base_asset, quote_asset = parse_symbol(symbol)

        if side == 'BUY':
            activities[(account_id, base_asset, wallet)]['trades_in'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_out'] += quantity * price
        else:  # SELL
            activities[(account_id, base_asset, wallet)]['trades_out'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_in'] += quantity * price

        if fee_asset and fee > 0:
            activities[(account_id, fee_asset, wallet)]['trades_fees'] += fee
        elif fee_asset and fee < 0:
            activities[(account_id, fee_asset, wallet)]['trades_in'] += abs(fee)

        count += 1

    return count


def _preview_balance_residuals(bal_df: pd.DataFrame, activities):
    """
    Return a list of (account_id, wallet, asset, residual_needed) for rows that do not tie
    BEFORE applying any residuals.
    """
    rows = []
    for _, row in bal_df.iterrows():
        account_id = str(row['Account_ID'])
        wallet = row['Wallet_Type']
        asset = row['Asset']
        opening = float(row['Opening_Balance'])
        closing = float(row['Closing_Balance'])
        delta = closing - opening

        key = (account_id, asset, wallet)
        vals = activities.get(key, None)
        if vals is None:
            vals = create_activity_dict()[key]

        trades_net = vals['trades_in'] - vals['trades_out'] - vals['trades_fees']
        transfers_net = vals['transfers_in'] - vals['transfers_out']
        funding_net = vals['funding_in'] - vals['funding_out']
        deposits_net = vals['deposits'] - vals['withdrawals'] - vals['withdrawal_fees']
        captured_total = trades_net + transfers_net + funding_net + deposits_net

        residual_needed = delta - captured_total
        if abs(residual_needed) > 1e-9:
            rows.append((account_id, wallet, asset, residual_needed))
    return rows


def load_spot_trades(file_path, activities):
    """Load spot trades → affects Spot wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0

    # Binance feedback: exports can contain duplicated spot trade rows due to parsing/copy issues.
    # Deduplicate strictly on a stable key so we do not double-count quantities/fees.
    dedupe_cols = [
        "User ID",
        "Trade ID",
        "Order ID",
        "Insert Time",
        "Symbol",
        "Side",
        "Price",
        "Quantity",
        "Fee",
        "Commission Asset",
    ]
    present = [c for c in dedupe_cols if c in df.columns]
    if len(present) >= 6:
        df = df.drop_duplicates(subset=present, keep="first").copy()
    
    count = 0
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        symbol = row['Symbol']
        side = row['Side'].upper()
        quantity = float(row['Quantity'])
        price = float(row['Price'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else None
        
        base_asset, quote_asset = parse_symbol(symbol)
        wallet = 'Spot'
        
        if side == 'BUY':
            activities[(account_id, base_asset, wallet)]['trades_in'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_out'] += quantity * price
        else:  # SELL
            activities[(account_id, base_asset, wallet)]['trades_out'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_in'] += quantity * price
        
        if fee_asset and fee > 0:
            activities[(account_id, fee_asset, wallet)]['trades_fees'] += fee
        elif fee_asset and fee < 0:  # Rebate
            activities[(account_id, fee_asset, wallet)]['trades_in'] += abs(fee)
        
        count += 1
    
    return count


def load_transaction_records(file_path: Path, activities, month_str: str):
    """
    Load Binance "Assets History → Export Transaction Records" month slice.

    We use this as an additional activity source primarily for FUTURES-wallet transfers that are
    known to be missing from the standard transfer report exports.

    Expected schema:
      User_ID, UTC_Time, Account, Operation, Coin, Change, Remark
    """
    if not file_path.exists():
        return 0

    # Transaction Records can be very large. Read in chunks and keep only the small subset
    # of futures/cross-margin transfer-like rows needed for transfer backfill.
    wanted_lower = {"user_id", "utc_time", "account", "operation", "coin", "change"}

    def _usecols(col: str) -> bool:
        return str(col).strip().lower() in wanted_lower

    def _canon(chunk: pd.DataFrame) -> pd.DataFrame:
        rename = {}
        for c in chunk.columns:
            cl = str(c).strip().lower()
            if cl == "user_id":
                rename[c] = "User_ID"
            elif cl == "utc_time":
                rename[c] = "UTC_Time"
            elif cl == "account":
                rename[c] = "Account"
            elif cl == "operation":
                rename[c] = "Operation"
            elif cl == "coin":
                rename[c] = "Coin"
            elif cl == "change":
                rename[c] = "Change"
        out = chunk.rename(columns=rename)
        for req in ["User_ID", "UTC_Time", "Account", "Operation", "Coin", "Change"]:
            if req not in out.columns:
                out[req] = None
        return out

    acct_map = {
        "Spot": "Spot",
        "USD-M Futures": "UM Futures",
        "Cross Margin": "Cross Margin",
    }

    def _is_transfer_op(op: str) -> bool:
        s = str(op or "")
        return ("Transfer" in s) or (s.strip() == "Asset - Transfer")

    def _is_cm_margin_transfer(op: str) -> bool:
        return "Futures and Margin Account" in str(op or "")

    count = 0
    # Month bounds (UTC)
    year, month = map(int, month_str.split("-"))
    start = datetime(year, month, 1)
    end = (start + pd.offsets.MonthEnd(1)).to_pydatetime()

    for chunk in pd.read_csv(file_path, usecols=_usecols, chunksize=200_000, low_memory=False):
        chunk = _canon(chunk)
        chunk["UTC_Time"] = pd.to_datetime(chunk["UTC_Time"], errors="coerce")
        chunk = chunk[chunk["UTC_Time"].notna()]
        chunk = chunk[(chunk["UTC_Time"] >= start) & (chunk["UTC_Time"] <= end)]
        if len(chunk) == 0:
            continue

        # Only ingest transfer-like ops for wallets where transfer report is incomplete.
        # Spot transfers are already captured via activity_transfers.csv, except for
        # Spot-side legs of "Futures and Margin Account" transfers.
        chunk = chunk[chunk["Operation"].apply(_is_transfer_op)]
        if len(chunk) == 0:
            continue
        is_cm = chunk["Account"].isin(["USD-M Futures", "Cross Margin"])
        is_spot_cm = (chunk["Account"] == "Spot") & chunk["Operation"].apply(_is_cm_margin_transfer)
        chunk = chunk[is_cm | is_spot_cm]
        if len(chunk) == 0:
            continue

        for _, r in chunk.iterrows():
            account_id = str(r["User_ID"])
            wallet = acct_map.get(str(r["Account"]), None)
            asset = str(r["Coin"])
            change = pd.to_numeric(r["Change"], errors="coerce")
            if wallet is None or pd.isna(change):
                continue

            if float(change) >= 0:
                activities[(account_id, asset, wallet)]["transfers_in"] += float(change)
            else:
                activities[(account_id, asset, wallet)]["transfers_out"] += abs(float(change))
            count += 1

    return count


def load_um_futures_trades(file_path, activities):
    """
    Load UM Futures trades → affects UM Futures wallet.
    In futures, trades settle in USDT. Realized P&L affects USDT balance.
    """
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    wallet = 'UM Futures'
    count = 0
    
    # For futures, we track USDT fees/rebates as the main activity
    # The actual P&L is complex (depends on position entry/exit prices)
    # For now, we track commission asset flows
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else 'USDT'
        
        if fee > 0:
            activities[(account_id, fee_asset, wallet)]['trades_fees'] += fee
        elif fee < 0:  # Negative fee = rebate = income
            activities[(account_id, fee_asset, wallet)]['trades_in'] += abs(fee)
        
        count += 1
    
    return count


def load_cm_futures_trades(file_path, activities):
    """Load CM Futures trades → affects CM Futures wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    wallet = 'CM Futures'
    count = 0
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else 'BTC'
        
        if fee > 0:
            activities[(account_id, fee_asset, wallet)]['trades_fees'] += fee
        elif fee < 0:
            activities[(account_id, fee_asset, wallet)]['trades_in'] += abs(fee)
        
        count += 1
    
    return count


def load_cross_margin_trades(file_path, activities):
    """Load Cross Margin trades → affects Cross Margin wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    wallet = 'Cross Margin'
    count = 0
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        symbol = row['Symbol']
        side = row['Side'].upper()
        quantity = float(row['Quantity'])
        price = float(row['Price'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else None
        
        base_asset, quote_asset = parse_symbol(symbol)
        
        if side == 'BUY':
            activities[(account_id, base_asset, wallet)]['trades_in'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_out'] += quantity * price
        else:  # SELL
            activities[(account_id, base_asset, wallet)]['trades_out'] += quantity
            activities[(account_id, quote_asset, wallet)]['trades_in'] += quantity * price
        
        if fee_asset and fee > 0:
            activities[(account_id, fee_asset, wallet)]['trades_fees'] += fee
        elif fee_asset and fee < 0:
            activities[(account_id, fee_asset, wallet)]['trades_in'] += abs(fee)
        
        count += 1
    
    return count


def load_transfers(file_path, activities, balances_accounts=None):
    """
    Load transfers → routing depends on Tran Type.
    Type 29: Account-to-account (Spot to Spot)
    Type -60 / -61: Sub-account transfers - attribute to User ID if From/To are orphan accounts
    
    For Type -60 / -61 transfers:
    - If From/To accounts have no balance data (orphan accounts), the transfer is
      between sub-accounts under a parent (User ID)
    - These sub-accounts' balances are consolidated into the parent's statements
    - So we attribute the transfer to User ID and route to Cross Margin (where it appears)
    - The net effect is the transfer FROM one sub-account TO another = internal movement
    """
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0

    # Only include successful transfers.
    # Binance exports can include FAILURE rows which should not impact balances.
    if 'Status' in df.columns:
        df = df[df['Status'].astype(str).str.upper() == 'SUCCESS']
        if len(df) == 0:
            return 0

    # Guardrail: if transfer endpoints are outside our known UID set,
    # flag for review (may indicate a non-standard export or external-like flow).
    known_uids = set(ACCOUNT_MAPPING.keys())
    from_uids = set(df['From'].astype(str).unique().tolist())
    to_uids = set(df['To'].astype(str).unique().tolist())
    outside = sorted((from_uids | to_uids) - known_uids)
    if outside:
        print(f"[WARN] Transfers contain From/To IDs outside known UID set: {outside[:10]}")
    
    # Track accounts with balance data to detect orphan accounts
    if balances_accounts is None:
        balances_accounts = set()
    
    count = 0
    for _, row in df.iterrows():
        from_account = str(row['From'])
        to_account = str(row['To'])
        user_id = str(row.get('User ID', from_account))  # Fallback to from_account if no User ID
        asset = row['Coin']
        amount = float(row['Amount'])
        tran_type = row.get('Tran Type', 29)
        
        # Determine wallet type based on Tran Type
        if tran_type in (-60, -61):
            # Sub-account transfer - check if From/To are orphan accounts
            from_is_orphan = from_account not in balances_accounts
            to_is_orphan = to_account not in balances_accounts
            user_has_balance = user_id in balances_accounts
            
            # If one side is the parent UID and the other side is an orphan sub-account UID, this is
            # very often an internal move within the same parent account. It should not create a
            # net transfer for the parent account's consolidated balance. Skip to avoid double-
            # counting only one side in Spot.
            if user_has_balance and ((from_account == user_id and to_is_orphan) or (to_account == user_id and from_is_orphan)):
                count += 1
                continue

            if from_is_orphan and to_is_orphan:
                # Both From and To are orphan accounts (sub-accounts without own balance data)
                # The User ID is the parent account that owns these sub-accounts
                # 
                # The parent's balance (e.g., Galevan's Cross Margin) INCLUDES the combined
                # holdings of its sub-accounts. So when money moves TO a sub-account,
                # it appears as an increase in the parent's balance.
                #
                # Example: Transfer from "Strategy 3 USD Sub" to "Strategy 3 BTC Sub"
                # - Strategy 3 USD Sub is outside the consolidation (its balance went down)
                # - Strategy 3 BTC Sub is part of Galevan's consolidation (Galevan's balance went up)
                # - We see +37K in Galevan's Cross Margin but no activity to explain it
                #
                # Record as transfer IN to the User ID (parent account)
                # This accounts for the increase in the parent's consolidated balance
                if user_has_balance:
                    # Record as transfer IN to the parent account's Cross Margin
                    activities[(user_id, asset, 'Cross Margin')]['transfers_in'] += amount
                else:
                    # User ID also doesn't have balance data - skip entirely
                    pass
            elif from_is_orphan:
                # From is orphan, To has balance data
                # Transfer is leaving orphan sub-account, arriving at real account
                # Only record the IN side to the To account
                activities[(to_account, asset, 'Spot')]['transfers_in'] += amount
            elif to_is_orphan:
                # To is orphan, From has balance data  
                # Transfer is leaving real account, arriving at orphan sub-account
                # Only record the OUT side from the From account
                activities[(from_account, asset, 'Spot')]['transfers_out'] += amount
            else:
                # Both have balance data - normal UM Futures transfer
                wallet = 'UM Futures'
                activities[(from_account, asset, wallet)]['transfers_out'] += amount
                activities[(to_account, asset, wallet)]['transfers_in'] += amount
        else:
            # Type 29 or other: Regular account-to-account - treat as Spot
            wallet = 'Spot'
            activities[(from_account, asset, wallet)]['transfers_out'] += amount
            activities[(to_account, asset, wallet)]['transfers_in'] += amount
        
        count += 1
    
    return count


def load_deposits(file_path, activities):
    """Load deposits → affects Spot wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    wallet = 'Spot'
    count = 0
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        amount = float(row['Transfer Amount'])
        
        activities[(account_id, asset, wallet)]['deposits'] += amount
        count += 1
    
    return count


def load_withdrawals(file_path, activities):
    """Load withdrawals → affects Spot wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    wallet = 'Spot'
    count = 0
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        amount = float(row['Withdraw Amount'])
        fee = float(row['Transaction Fee']) if pd.notna(row.get('Transaction Fee')) else 0.0
        
        activities[(account_id, asset, wallet)]['withdrawals'] += amount
        if fee > 0:
            activities[(account_id, asset, wallet)]['withdrawal_fees'] += fee
        count += 1
    
    return count


def load_funding_fees(file_path, activities):
    """Load funding fees → affects UM/CM Futures wallet."""
    if not file_path.exists():
        return 0
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return 0
    
    count = 0
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        fee = float(row['Funding Fee'])
        fee_type = row.get('Funding Fee Type', 'USD-M Futures')
        
        # Map funding fee type to wallet
        if 'COIN-M' in str(fee_type):
            wallet = 'CM Futures'
        else:
            wallet = 'UM Futures'
        
        if fee >= 0:
            activities[(account_id, asset, wallet)]['funding_in'] += fee
        else:
            activities[(account_id, asset, wallet)]['funding_out'] += abs(fee)
        count += 1
    
    return count


def build_activity_dataframe(activities):
    """Convert activities dict to DataFrame."""
    rows = []
    
    for (account_id, asset, wallet_type), vals in activities.items():
        trades_net = vals['trades_in'] - vals['trades_out'] - vals['trades_fees']
        transfers_net = vals['transfers_in'] - vals['transfers_out']
        funding_net = vals['funding_in'] - vals['funding_out']
        
        total_in = vals['trades_in'] + vals['transfers_in'] + vals['deposits'] + vals['funding_in']
        total_out = (vals['trades_out'] + vals['trades_fees'] + vals['transfers_out'] + 
                     vals['withdrawals'] + vals['withdrawal_fees'] + vals['funding_out'])
        total_activity = (total_in - total_out) + vals.get('derived_internal_transfer', 0.0)
        
        # Only include rows with actual activity
        if total_in != 0 or total_out != 0 or vals.get('derived_internal_transfer', 0.0) != 0:
            rows.append({
                'Account_ID': account_id,
                'Account_Name': get_account_name(account_id),
                'Wallet_Type': wallet_type,
                'Asset': asset,
                'Trades_In': vals['trades_in'],
                'Trades_Out': vals['trades_out'],
                'Trades_Fees': vals['trades_fees'],
                'Trades_Net': trades_net,
                'Transfers_In': vals['transfers_in'],
                'Transfers_Out': vals['transfers_out'],
                'Transfers_Net': transfers_net,
                'Deposits': vals['deposits'],
                'Withdrawals': vals['withdrawals'],
                'Withdrawal_Fees': vals['withdrawal_fees'],
                'Funding_In': vals['funding_in'],
                'Funding_Out': vals['funding_out'],
                'Funding_Net': funding_net,
                'Derived_Internal_Transfer': vals.get('derived_internal_transfer', 0.0),
                'Total_In': total_in,
                'Total_Out': total_out,
                'Total_Activity': total_activity,
            })
    
    return pd.DataFrame(rows)


def apply_balance_tie_residuals_from_balances(bal_df, activities):
    """
    Force deterministic tie-out for *any* wallet/asset where raw activity exports
    are incomplete.

    For each (Account_ID, Wallet_Type, Asset) row in balances.csv:
      residual = (closing - opening) - (captured_activity_total)
    and we add this residual into `derived_internal_transfer`.

    This preserves auditability because:
    - balances.csv is sourced directly from statement exports
    - the residual is formulaically "what's missing" after known activity
    """
    applied = 0
    for _, row in bal_df.iterrows():
        account_id = str(row['Account_ID'])
        wallet = row['Wallet_Type']
        asset = row['Asset']
        opening = float(row['Opening_Balance'])
        closing = float(row['Closing_Balance'])
        delta = closing - opening

        key = (account_id, asset, wallet)
        vals = activities[key]  # create if missing

        # Total captured activity INCLUDING any residual already applied
        trades_net = vals['trades_in'] - vals['trades_out'] - vals['trades_fees']
        transfers_net = vals['transfers_in'] - vals['transfers_out']
        funding_net = vals['funding_in'] - vals['funding_out']
        deposits_net = vals['deposits'] - vals['withdrawals'] - vals['withdrawal_fees']
        captured_total = trades_net + transfers_net + funding_net + deposits_net + vals.get('derived_internal_transfer', 0.0)

        residual_needed = delta - captured_total
        if abs(residual_needed) > 1e-9:
            vals['derived_internal_transfer'] += residual_needed
            applied += 1

    return applied


def load_month_activities(month_str, dry_run=False):
    """Load all activity files for a month with proper wallet routing."""
    year, folder_name = MONTH_FOLDERS.get(month_str, (None, None))
    if not year:
        print(f"[ERROR] Unknown month: {month_str}")
        return None
    
    base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
    month_folder = Path(base) / folder_name
    raw_folder = month_folder / "Raw Files"
    
    if not raw_folder.exists():
        print(f"[ERROR] Raw Files folder not found: {raw_folder}")
        return None
    
    print(f"\n{'='*70}")
    print(f"  ACTIVITY LOADER v2 (Wallet-Routed): {month_str}")
    print(f"{'='*70}")
    
    activities = create_activity_dict()
    
    # Load balances to determine which accounts have balance data (for orphan detection)
    balances_accounts = set()
    balances_file = month_folder / "balances.csv"
    bal_df = None
    if balances_file.exists():
        bal_df = pd.read_csv(balances_file)
        balances_accounts = set(bal_df['Account_ID'].astype(str).unique())
        print(f"[INFO] Loaded {len(balances_accounts)} accounts with balance data (for orphan detection)")
    
    # Load each activity type with proper wallet routing
    count = load_spot_trades(raw_folder / "activity_trades_spot.csv", activities)
    print(f"[OK] Spot trades: {count} transactions" if count else "[SKIP] Spot trades: no data")
    
    count = load_um_futures_trades(raw_folder / "activity_trades_um.csv", activities)
    print(f"[OK] UM Futures trades: {count} transactions" if count else "[SKIP] UM Futures trades: no data")
    
    count = load_cm_futures_trades(raw_folder / "activity_trades_cm.csv", activities)
    print(f"[OK] CM Futures trades: {count} transactions" if count else "[SKIP] CM Futures trades: no data")
    
    cm_monthly_path = raw_folder / "activity_trades_cross_margin.csv"
    if cm_monthly_path.exists():
        count = load_cross_margin_trades(cm_monthly_path, activities)
        print(f"[OK] Cross Margin trades: {count} transactions" if count else "[SKIP] Cross Margin trades: no data")
    else:
        print("[INFO] Cross Margin trades monthly export missing. Attempting master export slice...")
        cm_df = _load_master_cross_margin_trades(month_str)
        count = load_cross_margin_trades_df(cm_df, activities) if cm_df is not None else 0
        print(f"[OK] Cross Margin trades (master): {count} transactions" if count else "[SKIP] Cross Margin trades: no data (monthly missing; master empty)")
    
    count = load_transfers(raw_folder / "activity_transfers.csv", activities, balances_accounts)
    print(f"[OK] Transfers: {count} transactions" if count else "[SKIP] Transfers: no data")

    # Transaction Records (Assets History export) - backfill FUTURES-wallet transfers that can be missing from transfer report
    # Prefer month-stamped naming, but accept legacy filename.
    tx_path = raw_folder / f"activity_transaction_records_{month_str}.csv"
    if not tx_path.exists():
        tx_path = raw_folder / "activity_transaction_records.csv"
    count = load_transaction_records(tx_path, activities, month_str)
    print(f"[OK] Transaction Records (transfer backfill): {count} rows" if count else "[SKIP] Transaction Records: no transfer backfill rows")
    
    count = load_deposits(raw_folder / "activity_deposits_crypto.csv", activities)
    print(f"[OK] Deposits: {count} transactions" if count else "[SKIP] Deposits: no data")
    
    count = load_withdrawals(raw_folder / "activity_withdrawals_crypto.csv", activities)
    print(f"[OK] Withdrawals: {count} transactions" if count else "[SKIP] Withdrawals: no data")
    
    count = load_funding_fees(raw_folder / "activity_funding_fees.csv", activities)
    print(f"[OK] Funding fees: {count} transactions" if count else "[SKIP] Funding fees: no data")

    # Option A (last resort): Apply deterministic balance-tie residuals ONLY if
    # we still have unexplained balance changes after exhausting monthly + master exports.
    if bal_df is not None and len(bal_df) > 0:
        preview = _preview_balance_residuals(bal_df, activities)
        if preview:
            preview_sorted = sorted(preview, key=lambda x: abs(x[3]), reverse=True)
            top = preview_sorted[:10]
            print(f"[WARN] Unexplained balance deltas remain after source loads: {len(preview)} row(s).")
            print("       Applying balance-tie residuals (last resort). Top residuals:")
            for (aid, w, a, r) in top:
                print(f"         - {get_account_name(aid):20} {w:11} {a:6} residual {r:+,.6f}")

            residual_count = apply_balance_tie_residuals_from_balances(bal_df, activities)
            if residual_count:
                print(f"[OK] Residuals (balance-tie): {residual_count} row(s)")
    
    # Build DataFrame
    df = build_activity_dataframe(activities)
    
    if len(df) == 0:
        print("[WARN] No activity data loaded")
        return None
    
    df = df.sort_values(['Wallet_Type', 'Account_Name', 'Asset'])
    
    print(f"\n[COMBINED] {len(df)} total account/asset/wallet combinations with activity")
    
    # Summary by wallet type
    print(f"\n[SUMMARY BY WALLET TYPE]")
    for wt in df['Wallet_Type'].unique():
        wt_df = df[df['Wallet_Type'] == wt]
        print(f"  {wt:15} {len(wt_df):3} rows | "
              f"Trades Net: {wt_df['Trades_Net'].sum():+,.2f} | "
              f"Transfers Net: {wt_df['Transfers_Net'].sum():+,.2f}")
    
    if not dry_run:
        output_path = month_folder / "activities.csv"
        df.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to {output_path}")
    else:
        print(f"\n[DRY RUN] Would save to {month_folder / 'activities.csv'}")
    
    return df


def main():
    parser = argparse.ArgumentParser(description="Load activity data for a month (v2 with wallet routing)")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry-run", action="store_true", help="Don't save output")
    args = parser.parse_args()
    
    load_month_activities(args.month, args.dry_run)


if __name__ == "__main__":
    main()
