"""Check positions for Main and Strategy 1"""
import pandas as pd

# Load position data
pos_df = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Account Statements\Account_Statement_USDMFutures_Position_20200101-20260120\statement_umposition_20200101_20260120_1.csv')

MAIN_UID = 35343395
STRATEGY1_UID = 1017364010

def check_account_positions(uid, name):
    print(f"\n{'='*60}")
    print(f"{name} (UID: {uid}) - POSITION ANALYSIS")
    print(f"{'='*60}")
    
    acct_pos = pos_df[pos_df['User ID'] == uid].copy()
    
    if len(acct_pos) == 0:
        print("No USD-M Futures positions found")
        return
    
    acct_pos['Date'] = pd.to_datetime(acct_pos['Date (UTC)'].astype(str), format='%Y%m%d')
    
    # Get May 31 and June 30 positions
    may31 = acct_pos[acct_pos['Date'] == '2025-05-31']
    jun30 = acct_pos[acct_pos['Date'] == '2025-06-30']
    
    print("\nMAY 31 POSITIONS:")
    if len(may31) > 0:
        print(may31[['Symbol', 'Size', 'Unrealized PNL']].to_string(index=False))
        may31_total = may31['Unrealized PNL'].sum()
        print(f"Total Unrealized: ${may31_total:,.2f}")
    else:
        print("No positions")
        may31_total = 0
    
    print("\nJUNE 30 POSITIONS:")
    if len(jun30) > 0:
        print(jun30[['Symbol', 'Size', 'Unrealized PNL']].to_string(index=False))
        jun30_total = jun30['Unrealized PNL'].sum()
        print(f"Total Unrealized: ${jun30_total:,.2f}")
    else:
        print("No positions")
        jun30_total = 0
    
    print(f"\nUnrealized P&L Change: ${jun30_total - may31_total:,.2f}")

check_account_positions(MAIN_UID, "Main")
check_account_positions(STRATEGY1_UID, "Strategy 1")

# Also check what products Main might be using
print("\n" + "="*60)
print("CHECKING OTHER DATA SOURCES FOR MAIN")
print("="*60)

# Check Cross Margin statement
cm_stmt = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Account Statements\Account_Statement_CrossMargin_20200101-20260120\statement_crossmgn_20200101_20260120_1.csv')
main_cm = cm_stmt[cm_stmt['User ID'] == MAIN_UID]
print(f"\nCross Margin Statement entries for Main: {len(main_cm)}")
if len(main_cm) > 0:
    main_cm['Date'] = pd.to_datetime(main_cm['Date (UTC)'].astype(str), format='%Y%m%d')
    june_cm = main_cm[(main_cm['Date'] >= '2025-06-01') & (main_cm['Date'] <= '2025-06-30')]
    if len(june_cm) > 0:
        print("June 2025 Cross Margin:")
        print(june_cm.head(10).to_string())

# Check Spot statement
spot_stmt = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Account Statements\Account_Statement_Spot_20200101-20260120\statement_spot_20200101_20260120_1.csv')
main_spot = spot_stmt[spot_stmt['User ID'] == MAIN_UID]
print(f"\nSpot Statement entries for Main: {len(main_spot)}")
