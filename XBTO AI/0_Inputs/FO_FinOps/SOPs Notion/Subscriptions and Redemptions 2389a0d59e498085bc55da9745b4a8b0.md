# Subscriptions and Redemptions

**Subscriptions and Redemptions**

- BD Team sends the signed completed subscriptions/redemption documents to Fund Admin via docusign [https://account.docusign.com](https://account.docusign.com/). The subred document shows the investor information, the amount of investment, in what Fund class he/she decided to invest, wallet crypto address/ bank details and other agreed terms of investments.

- Finance team has given the access to docusign inbox which the subred docs are being downloaded for keeping and future reference [https://drive.google.com/drive/folders/1q1I_PuKLBy947vL-wStqu63WCqGZira4](https://drive.google.com/drive/folders/1q1I_PuKLBy947vL-wStqu63WCqGZira4).

- BD team would list down the sub/red amount in the activity tracker for the summary of all subscriptions and redemptions expected in each month. [https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

- Subscription and Redemption transfers:

**Slack Channel:** 

#[Team_XCOF-Investor-Activity](https://xbto-workspace.slack.com/archives/C07UC6WKD6V) This details sub/red document completely signed. 

**Transfers:** Drop into the [Activity Tracker](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0). They will drop the TX hash, adding comments to confirm. 

***Subscription transfers:***

Transfer timeline: at least 5 business days prior month of planned investment

Example scenario: Investment in Feb 2025 should be received from investors in Jan 2025.

Once the subscription transfer is completed, BD team provides the transaction hashes (test transfer & remaining amount of transfers) and Finance team confirms receipt once the subscription amounts reflect in Fireblocks Transactions.

***Redemption transfers:***

1. *Partial redemption*

Transfer timeline: if partial redemption, it can be transferred 1st day of next month

Example scenario: Redemption in Feb 2025 should be sent to investors in Mar 2025 (1st business day of Mar 2025.

*b.  Full redemption*

Transfer timeline: if full redemption, 95% can be transferred after finalization or approval of Fund NAV package and 5% will be withhold which to be transferred after audit completion (June 30 of next year).

**Example scenario**: Full redemption in Feb 2025 should be sent to investors in Mar 2025 (10th business day of Mar 2025).

**Example scenario 2**: BD team indicates that investor would like to receive the majority of their Redemption as soon as possible (Prior to NAV Finalization of numbers) - in this case we may take a look at the AUM numbers in TG bot and pull MTD % to estimate a conservatively safe amount to send prior to Nav Finalization. this adds complexity as it increases communication between XCOF and Fund Admin. Check with or notify ahead the Fund Admin (NAV) - Group email : [XBTO@navbackoffice.com](mailto:XBTO@navbackoffice.com) *before conducting this approach. 

Once the redemption transfer is completed, Finance Operations will provide the transaction hashes to BD Team. BD team will notify the investor and confirm receipt.

- The person who executed the transfer of subscription (BD Team) and redemption (Finance team) sends an email to Fund Admin for the transaction hashes.

- Once subscription or redemption transfer is completed, BD team (Daniel Ruiz) prepares the AML Letter to be shared to fund admin. [https://drive.google.com/drive/folders/1GU6LdR5KPL8cpzN2Ha66mm4owF1mooXY](https://drive.google.com/drive/folders/1GU6LdR5KPL8cpzN2Ha66mm4owF1mooXY)

- Redemption 45-day notice period -
    - Within 45 days prior to redemption, BD team should notify the Fund Admin of the redemption. Otherwise, it will not be recorded in books of the fund.
    - If the redemption didn’t comply with the requirement, a waiver of 45 day notice period should be provided by the Director of the Fund to the Fund admin.
    
- BD team should ensure that 3 business days prior to month-end closing that all documents and information are provided to Fund Admin.

- Subscription and Redemption Sweep
    
    The Finance operations team will sweep all subscription and redemption from fund vault to its respective subscription and redemption vault on the 1st day of the month. Currently, the funds month-end cut-off is 20:00:00 UTC. This means sweep transfers should be done after this cut-off time.
    

| Task | Owner | Timeline | Description |
| --- | --- | --- | --- |

| 🔍 Monitor DocuSign inbox and archive documents | FinOps | **Ongoing / Real-Time** | Save all completed subscription/redemption docs in Google Drive |
| --- | --- | --- | --- |

| ✅ Confirm receipt of subscription amounts | BD Team  | **T–5 business days** | BD team posts TX hash to Activity Tracker. Finance team confirms amounts received in Fireblocks. |
| --- | --- | --- | --- |

| 🔁 Execute Redemption Transfers |  FinOps | **Partial:** T+1 business day **Full:** T+10 business days | Send redemptions through Fireblocks

For full redemption: withhold 5% which to be sent after audit completion |
| --- | --- | --- | --- |

| 🔁 Sweep Sub/Red transfers between vaults |   **FinOps** | **T+1 calendar day** (i.e. **1st day of the month, post 20:00 UTC**) | Move all sub/red transfers after month cutoff.                                  sub: from sub vault to fund vault   red: from fund vault to red vault  |
| --- | --- | --- | --- |

| 📤 Provide transaction hash to BD | **FinOps** | **Immediately after transfer** | For red, send TX hash to BD for investor communication. (Reverse for subscriptions - BD team shares TX Hash with FinOps )  |
| --- | --- | --- | --- |

| 📧 Email Fund Admin the TX hash | **FinOps / BD (whoever sent the transfer)** | **Immediately after transfer** | Notify Fund Admin of completed sub/red and provide transaction hashes. |
| --- | --- | --- | --- |