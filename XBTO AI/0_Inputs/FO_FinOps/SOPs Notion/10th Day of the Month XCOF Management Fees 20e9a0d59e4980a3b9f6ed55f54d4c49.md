# 10th Day of the Month: XCOF Management Fees

- To reconcile Management fees: NAV’s raw file is hardcoded with no formulas. Double check 10% is calculated correctly
    
    ![image.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image.png)
    

## Monthly fees aka Management fees

Management Fees from last month are paid out every 6-7th business day of the current month. 

1. In order to access the figures for management fees, navigate to the [shared drive](https://drive.google.com/drive/u/0/folders/1tlLSw97ZUsPlqOpQg63XwE-Fi73Jcrn4) to access NAV Packages —> XLS spreadsheet <YYYYMM Fund Name> for the previous month across all the funds. This is all downloaded from the [NAV Portal](https://portal.navfundservices.com/navportalcore/login) 
    
    ![Screenshot 2025-06-10 at 5.21.26 PM.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/Screenshot_2025-06-10_at_5.21.26_PM.png)
    
2. Instead of accessing all the info individually from the previous step to search for the info, Darlaine will collate all the supporting screenshots of the Account Statements and management fees per fund in [one spreadsheet on shared drive](https://drive.google.com/drive/folders/1-Qx6s1scTorJBzZXsW7_LVDX9vp4APgp). 
3. Balance Management: Ensure XCOF Fireblocks workspace has enough to cover all the management fees in the reporting currency across all existing accounts
    1. If there is insufficient balance in the fund, reach out to Nico G to source the shortfall. 
4. In Telegram “XCOF Mobo Metrics”, click the hyperlink “/equity” to generate a snapshot of the AUM/Daily/MTD to capture before the Fireblocks payment of fees. Include a message indicating that processing the management/performance fees will commence. 
    
    
    Sample communications
    
    ![image.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image%201.png)
    

![image.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image%202.png)

1. Once, sufficient balance is available from Step 3, send the management fees from the Fund Vaults to XBTOI main and insert the FB note: “Payment of <insert fund name> as at <month you are paying for, not the current month><insert year>”

![image (31).png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image_(31).png)

1. When these XCOF FB transactions are completed, switch to the XBTOI Workspace and update in the notes field “Payment of XCOF <insert fund name> Management Fees as of <month><year>” as these notes from the transactions initiated in the XCOF Workspace does not carry over to the receiving end (XBTOI)
2. Take another snapshot from TG (XCOF Mobo Metrics)
3. Update the [portal](https://portal.mobo.trading.prod.xbaws.com/?blkwoasg45ybdm3epe4i3dod5u=rubz6pmvalhmuolcyrzpqh2vtm#/management/chart-of-account/balances-report) to log the following: (Darlaine Action items 8-11)
    1. Navigate to Management —> Balance Entry —> Select today’s date for start and end (which is payment date) 
        
        ![Screenshot 2025-06-11 at 5.39.31 PM.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/Screenshot_2025-06-11_at_5.39.31_PM.png)
        
    - Filter by liabilities and tick the relevant Account IDs from the left boxes.
    
    | **Account IDs in Mobo portal** | **Name** |
    | --- | --- |
    | 2279 | XCOF DH BTC Management Fee Payable |
    | 2485 | XCOF DH ETH Management Fee Payable |
    | 1996 | XCOF Original Management Fee Payable |
    | 3054 | XCOF Trend BTC Management Fee Payable |
    | 3157 | XCOF Trend ETH Management Payable |
    | 3055 | XCOF Trend SOL Management Fee Payable |
    | 2658 | XCOF Trend Management Fee Payable |
    
      b.  Navigate to Management —> Hourly Balance Sheet once the amounts have been zero’ed out (due to the payment) to see if the changes have registered, also check the day prior to make sure no changes were reflected. 
    To do the above, filter for: 
    
    - “XBTO Crypto Opportunities Fund SAC Ltd” under the Legal Entity column
    - “Liabilities” for the Type and
    - For Accounts column type “management” and select all the relevant XCOF accounts
    
    ![Screenshot 2025-06-11 at 1.28.02 PM.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/Screenshot_2025-06-11_at_1.28.02_PM.png)
    
    c. Expand Current Liabilities 
    
4. After portal ledger entries are adjusted to “0” (meaning we paid off the management fees), take the 3rd snapshot by clicking the hyperlink “/equity” from the most recent AUM/Daily/YTD message TG (XCOF Mobo Metrics)
5. Anytime we pay and make updates in the mobo balance sheet, we will need to notify Greg Panzer (Portal) or these management fees will incorrectly be displayed as losses instead. 
6. Once XBTOI collected the funding of **monthly management fees** from XCOF  which is defined by “Monetization Phase”. See below for the steps:
a. **In Fireblocks between 2 different workspaces:** moving funds (ie:BTC) from XCOF FB to XBTOI FB (Collection Phase, this is a total of fees across ALL Funds)
b. **In Fireblocks:** XBTOI FB —> Binance main (or whereever we want to sell this)
c. **In Fireblocks:** Binance main —> whichever sub account Trading team points to to do the trade from BTC to USDC
d. **In Fireblocks:** move converted USDC from Binance subaccount —> Binance Main
e. **In Fireblocks:** Binance Main—> XBTOI Circle **whitelisted in FB** to convert this to USD. 
f. **In Circle:** XBTOI Circle to XBTOI BCB to withdraw. 
7. Send what XBTOI has earned in fees for last month to CFO for approval to be liquidated. Omit anything that is in USDC/USDT. See example attached. 

![image.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image%203.png)

1. Once approved, forward the email to traders (George) to sell for USDC in Binance Link rewards subaccount. 
2. Once we received USDC in Binance subaccount, we then: 
a. move this to XBTOI Main vault
b. move this to Circle to convert USDC to USD. 
3. Update/adjust cash in mobo portal. See Off Ramping for XBTOS notes [here](https://www.notion.so/Off-ramping-for-XBTOS-2169a0d59e4980bc9cd4edc8d91ea77f?pvs=21).

## Quarterly fees aka Performance Fees

Follow the same steps as above but user will need to reference the following. 

NOTE: Performance/Incentive Fees Payable is paid out quarterly.

![Screenshot 2025-06-10 at 5.24.20 PM.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/Screenshot_2025-06-10_at_5.24.20_PM.png)

| **Account IDs in the MOBO portal** | **Name** |
| --- | --- |
| 2280 | XCOF DH BTC Performance Fee Payable |
| 2485 | XCOF DH ETH Performance Fee Payable |
| 2912 | XCOF Original Performance Fee Payable |
| 3116 | XCOF Trend BTC Performance Fee Payable |
| 3158 | XCOF Trend ETH Performance Payable |
| 3117 | XCOF Trend SOL Performance Fee Payable |
| 2659 | XCOF Trend Performance Fee Payable |

After moving fees from XCOF FB Workspace to XBTOI FB Workspace, we will need to adjust liabilities in the Chart of account —> Balances in the portal by amending Balance in Currency to zero. 

![image.png](10th%20Day%20of%20the%20Month%20XCOF%20Management%20Fees/image%204.png)