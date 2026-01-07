# Last day of the Month: XCOF Subscription Processing

## NOTE: **Take a /equity /aum on the TG channel before doing all the manuals. 

give a heads up on the channel that we are moving. #mobo channel - XCOF Mobo Metrics**

Gas Fees - the cost of transferring funds

- On Fireblocks for ETH, BTC, SOL there will be no gas fees required to move crypto across from one workspace to another. ie: XBTOI old workspace to XBTO Crypto Opportunity Fund LTD.
- However, when you transfer from Trend USD or Original USD funds, the operator will be transferring USDC or USDT on an ETH Chain which will require a gas fee of ETH to be able to make this move.

## Processing Subscriptions Sweep (EOM) after 20:00:00 UTC or 4PM ET

1. Compare [Fund Activity Tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0) to Sub/red extract or use the column on the tracker labeled (”Amount in kind confirmed by Finance”) and sweep the referenced subscription amount over to the main XCOF fund in Fireblocks. 
2. Before you transfer a subscription over to the main account, check if the fund has ETH if gas fees are required. 
3. If there is no ETH in the main vault, ask Nico G to please sell USDC and buy 1 ETH for gas fee funding and put it in the appropriate vault. He will reach out to the traders to obtain this.
4. Last option to obtain gas fees: If there are no traders available, reach out to Nico G to borrow from XBTOI and transfer some into the appropriate vault.
5. Ensure the notes in Fireblocks references what the transaction is. ie: “XCOF <insert fund name> subscription sweep” for easy reconciliation for accounting team (see screenshot below) 

![Screenshot 2025-03-31 at 4.51.38 PM.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/Screenshot_2025-03-31_at_4.51.38_PM.png)

1. Telegram: XCOF Mobo Metrics channel

a. Take a snapshot of the AUM right before the subscription move into the main account (4PM ET) with “/aum” command. See screenshot below

![Screenshot 2025-03-31 at 5.24.06 PM.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/Screenshot_2025-03-31_at_5.24.06_PM.png)

b. The Bot system uses midnight UTC (8pm EDT) as an end of day cut off about as opposed to reflecting the correct MTD data when the move happens, therefore we need to communicate to [tech_portal-users-accounting](https://xbto-workspace.slack.com/archives/C07P0KED9FB) to avoid being out of sync with the TG calculations. 

c. EOM Subscriptions are incorrectly reflected as profits in TG. We will need to determine which manual entry (if any) needs to go into the system and when. (which is typically done via a subscription/redemption entry in the mobo portal) The goal is to get the date correct or a manual line item on the balance sheet. 

To update in the Mobo portal for subscription and redemption entries:

- Subscriptions for trade date entries should be reflected as EOM at 8:01PM. 

# Updating the AUM in the Portal

**Overview:** We need to update this manually because the MTD numbers are reliant on updating the AUM figures. The AUM is updated only when we receive an AUM amount in the package from NAV team which will show amounts from last month. 

This will be required to fix the MTD once NAV numbers are received and reviewed. 

![Screenshot 2025-03-31 at 5.47.11 PM.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/Screenshot_2025-03-31_at_5.47.11_PM.png)

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image.png)

In the image above - this is where we enter the finalized AUM numbers each month once we’ve had a chance to review/confirm the AUM number from the NAV Package. 

**AUM needs to be updated for the following:** 

1. Original Input 
2. Trend Input USD, BTC, SOL, ETH
3. Diamond Hands Input
4. and whatever future funds we do in the future.

Enter in details in the side bar. Optional: include Performance + Management fees - should be available at this point in the cycle. 

In order to log subscriptions and redemptions in the portal, navigate to the **Activity Tracker**. 

**On Activity Tracker:**https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0

a. Summarize all subscriptions/redemptions completed for the month by each fund

For a transfer as an example: You will need to log the outgoing transfer from one fund and the incoming transfer to the other. In the portal the entries are limited to Subscriptions or Redemptions naming conventions. Redemption is outgoing and subscription is incoming. 

b. Ensure the filter also shows Document Date for all the items in June as these are the activities that were logged throughout the month of June to be processed for effective date in July. 
c. Middle Office > XCOF section > click into the fund inputs> Redemptions/Subscriptions
**NOTE: We normally do this piece AFTER we do the transfers because the portal is unable to differentiate whether funds are transferring in/out on Fireblocks as profit/subscription or a loss/redemption.**

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%201.png)

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%202.png)

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%203.png)

       d. Refer to TG screenshot taken at 5PM EST (3:59PM Bermuda) and 4:43PM EST (5:43PM Bermuda) after processing transfers.

![Screenshot 2025-07-07 at 2.28.22 PM.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/Screenshot_2025-07-07_at_2.28.22_PM.png)

## Subscription and Redemption Input into the Portal: (Step 4)

Initial input: (Follow the date of the actual transfer)
8. Check the Hourly Balance Sheet on the last day of the month to obtain the conversion rate needed for the next step. 

![Screenshot 2025-07-07 at 4.47.43 PM.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/Screenshot_2025-07-07_at_4.47.43_PM.png)

1. +New Entry in the mobo portal located on the upper right, 
Check to see if the Investor Entity is selectable in the dropdown: 
a. if yes, skip to the next step. 

b. If not, return to Middle Office, select Legal Entities (in the Reference Data section) and Create new on the upper right hand corner. 

Populate sections Main and Onboarding Section with:
Short Name: This field will be the name referenced in the subscription documents labeled Sub YYYYMMDD XCOF <fund name> in the “Name of Subscriber field”.
Name: same info as above
Registered Address (populate the country, this info is located the subscription docusign as well)
Internal: No
NDA: No
KYC: No
MTA: No

1. Populate “As of Timestamp” with the last day of the current month 5:30PM, Fund, Flow Type, “Investor Entity” as the investor name. Prior to populating the “Amount”, populate the “Currency” and the “USD rate”. Subsequently, “Amount” as these 3 fields will autocalculate and populates another field, Amount in USD.
2. If fund asset is other than USD then order: Currency, Rate, Amount USD and then Amount will populate

## Update portal: (Step 8)

Subscription timestamp -Follows the date, the 1st day of the next or following month)

Redemption timestamp - Follows the last day of the month

Beginning AUM obtained from Capital roll file in the NAV package located : XLS File: Investor capital roll history_Fund

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%204.png)

MTD Performance: Obtain this percentage from Mobo TG bot at close of day 5PM 

Bermuda. 

this is done at the end of the month: Calculate the shave —> Move redemption vault orange amount (month end)

Add this in the portal as a redemption in orange

1.757-1.652 = liabilities booking it opening the amount (same time we book the redemption at the end of month)

10th of month = need to reduce liability in the portal only after we made adjustment in the activity tracker in AJ sweep true up  (we do the rebates) 

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%205.png)

![image.png](Last%20day%20of%20the%20Month%20XCOF%20Subscription%20Processing/image%206.png)

If it’s the same fund, add liability on month end

once actuals get adjusted, reduce the liability back to 0 

On the 10th, when we pay out the fees, she will do the booking. We need to zero out liabilities for Fees in the chart of accounts —> Balances in the portal. (Darlaine Accounting action item)

How is [MTD calculated](https://www.notion.so/XCOF-Manual-Data-Entry-1e69a0d59e4980e698a0fc7d015ad36e?pvs=21)? 

## **Send TXN Hashes from Fireblocks to NAV team (if this is off-cycle for: 
a. late subscriptions 
b. switches from one fund to another
c. redemptions)

Usually BD does the txn hash sharing to NAV. 

Timeline for this process is usually done during the timeframe when NAV approves the package to [10th business day of month](https://docs.google.com/spreadsheets/d/1tu1w2_C2KySX225scWlRhCGqxQq-wcD1/edit?gid=2077725973#gid=2077725973). 
1. Share the txn hashes from External (Client account) to Fund Subscription (in Fireblocks) with NAV via email.

1. Ensure you populate the notes in Fireblocks for the external to Fund Subscription
a. Test XCOF <insert fund> Subscription of <client name>
b. XCOF <insert fund> Subscription of <client name>
2. If **A**, Update the portal for input for subscription with timestamp after: 8:00pm because it’s UTC time.
3. Take an end snapshot of “/equity” and “/aum” in XCOF mobo metrics in TG. 
4. If any for **B**, process remaining true ups for switches (from one fund to another fund). 
    1. Ensure Fireblocks notes includes “<originating Fund> - Swap to <destination Fund> and <insert investor name> - True up amount”
    2. If the switch from one fund to another has a different base asset, reach out to trading to do the conversion in the exchange of their choice. 
5. If any for **C**, ensure the most updated address is confirmed by BD and whitelisted in Fireblocks for the redemption. Send test transaction and then rest of the amount.
6. Once NAV comes back confirming the subscription, adjust the AUM in the portal.