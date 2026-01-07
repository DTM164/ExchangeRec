# Fund timeline and XCOF events

- Relevant links:
    
    Fund timeline: https://docs.google.com/spreadsheets/d/1l8k7iZop2MmyQLXmbekFYJULjI5BXBhF/edit?gid=117803490#gid=117803490
    
    XCOF Process Improvements:
    
    [https://docs.google.com/spreadsheets/d/1QoBdsf2As_k6AAF15WRlJw71tSLhUcZc/edit?gid=1456304722#gid=1456304722](https://docs.google.com/spreadsheets/d/1QoBdsf2As_k6AAF15WRlJw71tSLhUcZc/edit?gid=1456304722#gid=1456304722)
    
    Activity Tracker: 
    
    [https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)
    

[](https://docs.google.com/spreadsheets/d/1l8k7iZop2MmyQLXmbekFYJULjI5BXBhF/edit?gid=117803490#gid=117803490)

![image.png](Fund%20timeline%20and%20XCOF%20events/image.png)

- BD-21 days to BD-7: Onboarding and API set up
    1. If there are new funds, create New Fund Dashboards in Portal - See [Create Subaccounts](https://www.notion.so/Set-Ups-and-Exchange-Configuration-Account-Creation-for-Exchanges-or-Platforms-1d09a0d59e49811db64aface2241fc36?pvs=21)
    2. After XTS team has activated gateway. 
    3. Ensure that the test deposit is reflected in the Hourly Balance Snapshot is reflected in the portal
- BD-3
    1. Check with BD team to ensure NAV has received subscriptions and redemptions including last minute sub/reds. 
    2. Once completed, **Fin Ops** reach out to Fund Admin to confirm no “surprises” (meaning new fund launches) with upcoming month end or any unrecognized activity from NAV’s standpoint.
    -NAV team to let Fin Ops know if there will be any delays in delivering NAV package. 
    
        
        ![image.png](Fund%20timeline%20and%20XCOF%20events/image%201.png)
        
        1. Review activity for the month to confirm no new funds and/or exchange accounts have been set up.

- BD - 3-2 (Needs to be done prior to last day of the month at 4PM EST)
    1. **Business Development team** to Gather and download Subscription & redemption documents from BD dropbox. (to gain access, reach out to NAV team) This dependent on BD obtaining all subscription/red signatures.
    **All documents Must be signed by Investor + Director (Nico). POC Daniel D/R 
        1. **FinOps** to verify subscriptions vaults are properly funded in XCOF Fireblocks
        2. [Activity tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0) is updated by BD.
            
            NOTE: BD team is responsible for ensuring their amounts in the activity tracker are aligned with the agreements. 
            
        3. Ensure [all signed agreements](https://drive.google.com/drive/folders/16OYaWsodzmKdOQ0wxqoGQuR0EKVGfejT?usp=drive_link) in the shared drive have sub/red that sum up to the total in the activity tracker for the month
        
        ![image.png](Fund%20timeline%20and%20XCOF%20events/image%202.png)
        
        d. **FinOps** will need to finalize some numbers in events where clients are withdrawing 100% as an example and we need to look at MTD + BOP balance 
        
    2. Are there any investors asking for exception to our Redemption waiver of 45 days notice? For the waiver this is dependent on Directors approval. [Slack channel](https://xbto-workspace.slack.com/archives/C07UC6WKD6V): team_xcof-investor-activity
        1. If yes, go to waivers section of the nav portal. Current communications is being sent via and possibly lost/delayed in email. *** Then, the Director needs to approve the waiver of advance notice in NAV portal. [https://portal.navfundservices.com/navrtacore/fundwaivers](https://portal.navfundservices.com/navrtacore/fundwaivers)
            
            ![image.png](Fund%20timeline%20and%20XCOF%20events/image%203.png)
            
        2. If no, proceed to next step as no additional procedure required
    3. Are there any investor asking for redemption lower than our set minimum threshold of 50K USDC worth/amount equivalent ie: BTC or ETH? 
        1. If yes, BD team will need to obtain a waiver from the director and this would need to be shared with NAV. NAV team will check the redemption figures and if it is lower than the threshold they will reach out to Nico G/director. BD is accountable for this, not Fin Ops but we can provide a gentle reminder.
        2. If no, proceed to next step. 
    4. Review subscriptions were actually received/confirmed in Fireblocks XCOF (for all items in column H for dates end of last month - current month). We need to search the txn hash in Fireblocks (Comparing customer incoming subscriptions activity tracker to Fireblocks XCOF) 
        1. Update the Fireblocks incoming for subscription memos
        ”Fund+subscription+Investor name” ie: XCOF DH BTC+subscription+Vadrina
    
    ![Screenshot 2025-07-29 at 3.47.15 PM.png](Fund%20timeline%20and%20XCOF%20events/Screenshot_2025-07-29_at_3.47.15_PM.png)
    
- BD-1 (this is last day of the month after 20 UTC: after 4PM EST/5PM Bermuda time)
    1. Are there any investors transferring from one fund to another fund with a different base asset?
        
        a. If yes, follow the [SOP.](Scenario%20XCOF%20Transferring%20Funds%20to%20a%20different%20de%2020d9a0d59e49808fa225d4795cf0eb8c.md)
        
        b. If no, proceed to the next step. 
        
    2. Subscription and redemption Sweep: See  [SOP](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing%201c79a0d59e4980769518f03b6c0e6b6c.md). 
- BD -BD +4
    
    NAV team will start to send across NAV packages for each fund during this time period. (not all at once)
    
    Overview: You will be comparing information received from NAV with information extracted from the Mobo portal and perform reconciliation. 
    
    1. Navigate to the [NAV Portal](https://www.notion.so/DMM-Portal-1b39a0d59e49808b81e4ca266c92beb1?pvs=21) to download all the NAV packages (which contains all the supporting documents that NAV uses to come up with their finalized amounts) and save this in the [shared drive](https://drive.google.com/drive/u/0/folders/1w6qY2QF2-4nIaV5HH4IcqSyK_7ke1M6L) XBTO Crypto Opportunities Fund SAC LTD>XCOF NAV Packages>YYYY and rename the new folders to “YYYYMM XCOF <fund name>”(**month being last month because there is always a month lag, August you will process July NAV amounts)
    2. From the [Mobo Portal](http://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items), Middle Office > select audit extracts>End of Day Balance Sheet Line Items to filter for the following and export. 
    - Entity = XCOF (you are unable to filter out by fund, it will put up everything)
    - Date = Last day of the Month (If you are in August, it would be July 31)
    - End of Day Hour = 20:00 UTC
    
    ![image.png](Fund%20timeline%20and%20XCOF%20events/image%204.png)
    
1. Create a new workbook to load information from Mobo extract. **You will need to clean the Mobo Extract before you paste the data into the workbook. 
To do this you can either go to Templates folder to get a blank template or copy last month’s workbook and clear out the across all the different tabs but leave the existing formulas

![image.png](Fund%20timeline%20and%20XCOF%20events/image%205.png)

- XBTO Portal - Clear out and check all the headers are still aligned with the Mobo csv extract. 
If not aligned, rearrange.

![image.png](Fund%20timeline%20and%20XCOF%20events/image%206.png)

- Check - leave the formulas (ie. Column E) as it links to other tabs
- AUM MTD: Change the date of the workbook and clear out the MTD
- SubRed - delete everything and update the date for period to last day of the past month. (If you are in August, it would be July 31)
- Portal update - just keep the headers
- MIF exp
- Mapping - If there are new funds, you would see this Mobo and see a balance in which you then need to add this to the tab.

Cleaning the Mobo Extract: 

- Copy the menu bar of the template over to a new line item above the extract’s menu bar to give you a sense of what you need to delete. (You will need data from extract Columns B-K and N and O)
- Add a blank column as Column F for Fund, this column will be utilized as a Vlookup for the Mapping tab when pasted in the workbook.

![image.png](Fund%20timeline%20and%20XCOF%20events/image%207.png)

- Check Column N “AsofTimestamp” is 8PM UTC (20 UTC) by selecting Home and Time on the excel file.
- Anything that is manually updated will be denoted as 12:00:01AM instead of reflecting 8PM UTC on the extract. Column Q will show “Manual”.
- Remove any zero balances in Column H “Balance in Currency”
- Add a blank column as Column L for LCY Balance (Local Currency Balance), this column will be utilized to convert balances into base currency of the fund.

Paste the cleaned extract into the workbook. 

- In the blank column F for Fund, do a Vlookup “=vlookup(D10, Mapping!D:F,3,false)” to utilize the Mapping tab data set to apply funds in the extract.
- Reconcile anything that comes up as #N/A without a zero balance.
    
    ![Screenshot 2025-08-04 at 4.10.29 PM.png](Fund%20timeline%20and%20XCOF%20events/Screenshot_2025-08-04_at_4.10.29_PM.png)
    
- Is the fund base currency USD?
    - If yes, you can copy the data in Balance in USD over to LCY Balance. This is the case for XCOF Original and Trend USD
    - If not, you will need to populate the rate and manually do conversion to base currency in LCY Balance. This is the case for XCOF DH BTC and Trend BTC. NOTE: You leverage all amounts that have been converted to USD in the Balance in USD column.
        - Take the conversion rate for a **non manual entry** and populate this in the table referenced in column I.
        - LCY Balance for Base BTC = Balance in USD/Conversion Rate

![Screenshot 2025-08-04 at 4.18.40 PM.png](Fund%20timeline%20and%20XCOF%20events/Screenshot_2025-08-04_at_4.18.40_PM.png)

- Now filter the fund Trend SOL and repeat this process for Trend only.
- Now filter for fund Trend ETH.
- Repeat if there are other funds with a different base currency.
- BD+5
    
    Redemptions:
    
    1. Finalize numbers on 5th Business Day when Darlaine completes review of XCOF fund admin reports
    2. True up the conversion, any day T+6 onward
    3. Send True up email to NAV agency: See [SOP](Reconciliation%20of%20XCOF%20Client%20requests%20(sub%20red%20es%202189a0d59e4980a6adc4cc39345baf8c.md)
    
    ![image.png](Fund%20timeline%20and%20XCOF%20events/image%208.png)