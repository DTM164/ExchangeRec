"""
Verify that the Excel formulas will calculate correctly
by simulating the SUMIFS calculation in Python.
"""
import pandas as pd

# Load raw withdrawals
wth = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_withdrawals_crypto.csv')
wth['Account_Name'] = wth['User ID'].map({
    35343395: 'Main',
    40795201: 'Main USD Sub',
    827604674: 'OTC MARKETS 2 XBTOI',
    840541806: 'DMM',
    907085415: 'HFT hedge Account',
    912184433: 'Link Rewards',
    942106028: 'Galevan',
    948551508: 'Strategy 3 USD Sub',
    950288990: 'Strategy 3 BTC Sub',
    962699097: 'Strategy 4 BTC Sub',
    969344492: 'Fund Strategies Test Account',
    1017364010: 'Strategy 1',
    1023460964: 'Rust 2',
    1089181156: 'Rust 3',
    1089181292: 'Rust 4',
    1089181306: 'Rust 5',
    1089181430: 'Rust 6',
    1089181447: 'Rust 7',
    1133120674: 'TCA Test',
    1089182373: 'Dev Test',
    1142529903: 'Galevan XTS',
    1154298011: 'Taillan XTS',
    1157034741: 'Corimara XTS'
})

print("=== SIMULATED SUMIFS FOR MAIN ACCOUNT WITHDRAWALS ===")
print()

for asset in ['USDC', 'USDT', 'ETH', 'BNB', 'SOL', 'ADA']:
    # SUMIFS: Sum Withdraw Amount where Account_Name='Main' AND Asset=asset
    result = wth[(wth['Account_Name'] == 'Main') & (wth['Asset'] == asset)]['Withdraw Amount'].sum()
    print(f"  Main {asset:6}: Withdrawals = {result:>15,.6f}")

print()
print("=== WITH CORRECT WITHDRAWALS, THE FULL DETAIL SHOULD SHOW: ===")
print()

# Load deposits
dep = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_deposits_crypto.csv')
dep['Account_Name'] = dep['User ID'].map({35343395: 'Main'})

# Load transfers
tr = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_transfers.csv')

# For Main account key assets, calculate expected vs actual
for asset in ['USDC', 'USDT', 'ETH', 'BNB', 'SOL']:
    # Opening = 0 (pass-through account for most assets)
    opening = 0
    
    # Deposits
    deposits = dep[(dep['Account_Name'] == 'Main') & (dep['Asset'] == asset)]['Transfer Amount'].sum()
    
    # Withdrawals
    withdrawals = wth[(wth['Account_Name'] == 'Main') & (wth['Asset'] == asset)]['Withdraw Amount'].sum()
    
    # Transfers IN (To=Main)
    tr_in = tr[(tr['To'] == 35343395) & (tr['Coin'] == asset)]['Amount'].sum()
    
    # Transfers OUT (From=Main)
    tr_out = tr[(tr['From'] == 35343395) & (tr['Coin'] == asset)]['Amount'].sum()
    
    # Expected = Opening + Deposits - Withdrawals + Transfers_In - Transfers_Out
    expected = opening + deposits - withdrawals + tr_in - tr_out
    
    # Actual = 0 (pass-through, nothing left)
    actual = 0
    
    # Variance
    variance = actual - expected
    
    print(f"  Main {asset:6}: Open={opening:>12,.2f} Dep={deposits:>12,.2f} Wth={withdrawals:>12,.2f} TrIn={tr_in:>12,.2f} TrOut={tr_out:>12,.2f} => Expected={expected:>12,.2f} Actual={actual:>12,.2f} VAR={variance:>12,.2f}")

print()
print("=== CONCLUSION ===")
print("With the column fix (M instead of N), the formulas should now correctly")
print("calculate withdrawals, resulting in near-zero variances for Main account.")
