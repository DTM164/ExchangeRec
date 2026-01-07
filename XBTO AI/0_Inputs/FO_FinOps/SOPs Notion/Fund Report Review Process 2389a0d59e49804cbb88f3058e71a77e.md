# Fund Report Review Process

The Fund admin report is also known as NAV package report. Each fund’s package consists of Excel Financial Reports (includes balance sheet and income statements), Crypto Notebook , Accounts Statements, Investor Capital History Roll, and Investor statements.

 

- Finance team downloads the NAV package reports from the fund admin portal. [https://portal.navconsulting.net/navportalcore/login](https://portal.navconsulting.net/navportalcore/login) and collected for review and keeping in [https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w](https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w).

Source of NAV package: NAV portal

![image.png](Fund%20Report%20Review%20Process/image.png)

- Finance team performs reconciliation of the balance sheet line items of nav vs mobo portal. [https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report](https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report)

Main comparison in balance sheet are as follows:

- Portfolio (exchange balance)
- Cash balance
- Management fees payable
- Performance fees payable
- Other receivables (Due from affiliates)
- Other liabilities (Trade payables, Due to affiliates)

Open the Financial Reports in excel that consists of balance sheet:

![image.png](Fund%20Report%20Review%20Process/image%201.png)

NAV Package Balance Sheet snapshot:

![image.png](Fund%20Report%20Review%20Process/image%202.png)

**How to extract Balance Sheet from MOBO portal?**

1. *For balance sheet as of 24:00:00 UTC:*
    
    Log-in Mobo Portal >>> Drop down Management >>> Click Hourly Balance Sheet >>> Filter the Legal Entity and select XBTO Crypto Opportunities Fund SAC Ltd. >>> Select a date (month-end; sample: 06/30/2025) >>> Click Expand All in the upper right corner and Click Export.
    
    ![image.png](Fund%20Report%20Review%20Process/image%203.png)
    
    [https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report](https://portal.mobo.trading.prod.xbaws.com/#/management/chart-of-account/balances-report)
    

*b.  For balance sheet report with as of timestamp other than 24:00:00 UTC:*

Log in Mobo portal >>> Drop down Middle Office >>> Click Audit Extracts >>> Click End of Day Balance Sheet Line Items >>> Select Entity XCOF >>> Select a date (month-end; sample: 06/30/2025) >>> Select End of Day Hour (month-end time cut-off; sample: 20:00:00 UTC)

![image.png](Fund%20Report%20Review%20Process/image%204.png)

[https://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items](https://portal.mobo.trading.prod.xbaws.com/#/middle-office/audit-extracts?tab=eod-balance-sheet-line-items)

- Fund month-end cut-off
    
    Previously, the fund report cut-off was 24:00:00 UTC on the last day of the month. Currently, it has been changed to 20:00:00 UTC. However, there’s a limitation in exchange statements as it only allows 24:00:00 UTC to be extracted from the system.
    
- Fund Review Workbook
    - Finance team creates a fund review workbook monthly for recalculation, reconciliation and checking of financial data.
        
        [https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ?q=parent:18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ%20sharedwith:dan.peterson%40xbto.com](https://drive.google.com/drive/folders/18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ?q=parent:18XZSHcOvfdYQc176eDxe7Ce9eTQBJJsZ%20sharedwith:dan.peterson%40xbto.com)
        
    1. Tab “XBTO Portal”:
        
        Plot the mobo balance sheet >>> Identify the Fund name of each account >>> make a summary of  BTC, ETH and SOL conversion rate to USD >>> insert another column for Local Currency Balance ( or which means the converted amount in BTC for DH BTC/Trend BTC, ETH for Trend ETH, SOL for Trend SOL, USD for Original/Trend USD)
        
        Reconciliation of each account amount:
        
        1. Exchanges – compare it with crypto notebook
            - If amounts are tied (mobo same with nav), highlight cell in green.
            - If amounts are different, highlight cell in blue >>> take note of the nav crypto notebook exchange balance >>> calculate the variance.
            - Reconciliation of Exchange balances
                
                The portfolios balance from the nav crypto notebook are manually compared with the portfolio balance reflected in mobo portal. If there’s any difference between these reports, the Finance team assesses whether it’s material or not. If immaterial, it’s being waived. Otherwise, it will be investigated further. Finance Operations Team will then extract the exchange statements from the exchange site to support the correct balance to be recorded.
                
            
            Sample of NAV Crypto Notebook which contains the exchanges balances:
            
            ![image.png](Fund%20Report%20Review%20Process/image%205.png)
            
        2. Cash – update the balance in “Balance in currency” column based on nav records and actual bank balance.
            - If amounts are tied (mobo same with nav), highlight cell in green.
            - If amounts are different, highlight cell in pink >>> update with correct amount.
            - *Reconciliation of Cash*
                
                Finance Team checks on the cash balance from BCB account of each fund and note any difference in the records of either nav or mobo portal.
                
    
    c. Management / Performance Fees Payable & and Other receivables/liabilities 
    
    – update the   balance in “Balance in currency” column based on nav records.
    
    - If amounts are tied (mobo same with nav), highlight cell in green.
    - If amounts are different, highlight cell in pink >>> update with correct amount
    - *Reconciliation of Management & Performance fees payable and Other receivables/liabilities*
        
        Finance Team recalculates the management & performance fees payable and note any difference in the records of either nav or mobo portal. Other receivables/liabilities are also being reassessed if reasonable.
        
    
1. Tab “Check” shows the summary of differences in Fund’s AUM between NAV records vs Recalculation (mobo adjusted aum).
    
    “AUM XBTO Portal” per fund is the formula derived from Tab “XBTO Portal” column “LCY Currency”.  “XBTO portal adjusted AUM” is after deduction of any redemption for the month.
    
    ![image.png](Fund%20Report%20Review%20Process/image%206.png)
    

1. Tab “AUM MTD” shows the summary of AUM and MTD% of each fund as of month-end.
    - AUM is formula driven from NAV aum in “Tab Check”.
    - MTD% is the Net rate of return of the Fund. Source is from NAV package financial report tab “detailed equity schedule.”
    - Rate is the conversion rate in USD from mobo portal as of month-end cut-off timestamp.
        
        ![image.png](Fund%20Report%20Review%20Process/image%207.png)
        
    
2. In tab “SubRed”, Finance team checks if all subscriptions and redemptions for the month was captured by Fund Admin (NAV package financial report excel Tab Detailed equity schedule.
    
    
    Sample scenario: DH BTC Subscription of Andres Rodriguez 1 BTC was recorded by Fund Admin. Finance team checks on the amount, investor name, and if it was recorded in the respective Fund at the right month period.
    
    Fund Review Workbook:
    
    ![image.png](Fund%20Report%20Review%20Process/image%208.png)
    
    NAV package financial report excel Tab “Detailed equity schedule “.
    
    ![image.png](Fund%20Report%20Review%20Process/image%209.png)
    

1. Tab “Portal Update” is the summary of all accounts need to update in the mobo portal. Usually, it includes the management fees payable, performance fees payable, cash and other receivables/liabilities.
    
    ![image.png](Fund%20Report%20Review%20Process/image%2010.png)
    

1. Tab “MIF exp” is the summary of Management fees and Performance fees of each fund with the comparison of nav records vs recalculation.

Recalculation is performed per investor level per fund. Then, total amounts are brought forward to fund review workbook.

![image.png](Fund%20Report%20Review%20Process/image%2011.png)

Nav package financial report excel tab “management fee”:

![image.png](Fund%20Report%20Review%20Process/image%2012.png)

Nav package financial report excel tab “incentive fee”:

![image.png](Fund%20Report%20Review%20Process/image%2013.png)

Management fee per month is the MF rate based on PPM multiplied by ending balance of each investor divided by 12 months.

MF rate range: 1%-2%

Performance fee per month is the PF rate based on PPM multiplied by cumulative profit of each investor less prior month’s incentive.

MF rate range: 10%-20%

Private Placement Memorandum (PPM)/ Offering memorandum (OM):

[https://drive.google.com/drive/folders/1fXjvwuIHf_wI87UCTNRD-LMXxFEPU9oQ](https://drive.google.com/drive/folders/1fXjvwuIHf_wI87UCTNRD-LMXxFEPU9oQ)

1. Tab “MIF payment” is the summary of Management fees and Performance fees payable (amount paid) for each fund.
    
    ![image.png](Fund%20Report%20Review%20Process/image%2014.png)
    

1. Tab “XCOF FB” is the summary list of Management fees and Performance fees transaction payments processed in XCOF Fireblocks workspace. This is the transfer of amount from XCOF fund to XBTOI.

    
    ![image.png](Fund%20Report%20Review%20Process/image%2015.png)
    

- Approval of Funds Reports in NAV Portal
    - Any incorrect balance should be corrected and noted. If nav package is incorrect, Finance team reject the report and leave comments in the portal. On the otherhand, if the incorrect record is mobo portal, it is being adjusted internally.
    - If everything are inline and adjusted accordingly, the Finance team approves the reports in nav portal.

*How to approve nav portal?*

Log in NAV Portal >>> Select NAV Status >>> Click approve for specific Fund  >>> Add approval instructions (sample: Please release the investors statements on July 10, 2025.)

![image.png](Fund%20Report%20Review%20Process/image%2016.png)

![image.png](Fund%20Report%20Review%20Process/image%2017.png)

- Release of Financial reports
    
    Once all funds reports are finalized, Finance team post the AUM, MTD% and rate conversion in the Fund Tracker and will notify the BD team  in slack channel for the summary of final performance for the month.
    
    ![image.png](Fund%20Report%20Review%20Process/image%2018.png)
    
    [https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134](https://docs.google.com/spreadsheets/d/18G1c2ShvPVqiEL9yi0e_kNffcsDa7woX/edit?gid=559199134#gid=559199134)
    

**MOBO Portal Update**

*Steps on how to update mobo portal balance sheet:*

Log in mobo portal >>> Drop down Management >>> Select Balance Entry >>> Open Select Accounts page >>> Filter in the right side the Legal Entity (sample: XCOF) >>> Tickmark the account numbers need to be updated >>> Input start date and end date the upper right corner >>> Click Show Balances.

![image.png](Fund%20Report%20Review%20Process/image%2019.png)

Then, update the balance of each account from the date of month-end to the date of update (sample: June 30 to July 7, 2025). This process of updating the mobo portal should be done once review of nav package has been completed and approved in the nav portal.

![image.png](Fund%20Report%20Review%20Process/image%2020.png)

Other notes:

Delivered Via NAV Fund Services - Accounting Package: DATE 

NAV Portal [https://portal.navfundservices.com/navportalcore/email-preview?routeName=/client/status-page&clientID=2535](https://portal.navfundservices.com/navportalcore/email-preview?routeName=/client/status-page&clientID=2535)

Upload packages to : https://drive.google.com/drive/folders/1Bb-i3Mo5KtbGTe6F9dufY8-veUOiyx7w

There will be 3 excels:

1. Nav Crypto Notebooks: 
2. Date - name of the fund: Just for the month of June. Everything in here is in the capital 
3. Capital Roll - Investors history: From the beginning Subscriptions, redemptions, beginning balance, income. 

First check between 2 and 3 to make sure it’s all reflected. 

On 2 - Operating Expense Schedule - this is what is charged to fund or XBTOI if it’s above/below. 

**Account Category:** 

Audit Fees

Legal Fees

Fund Admin fees

Email: XBTO@nav.com

Amit - 

Bhawana - uses the general email