# DMM Onboarding Procedures

# Onboarding

| Onboarding DMM Type | Descriptions | Integration | Expected SLA for due diligence |
| --- | --- | --- | --- |
| New Exchange |  | 1 month | 1 week |
| New Tokens | Existing Exchange but new tokens to be added | 2 hours | 2 weeks |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

# WIP Process Flow

The below steps are outlined by Mike Miller. Input required by [Nicolas.Genechesi@xbto.bm](mailto:Nicolas.Genechesi@xbto.bm) [bill.mayott@xbto.com](mailto:bill.mayott@xbto.com) [Loic Bravetti](mailto:loic.bravetti@stablehouse.com) [alhoudiery.saripullah@xbto.com](mailto:alhoudiery.saripullah@xbto.com) [simon.petit@xbto.com](mailto:simon.petit@xbto.com) [vincent.bardin@xbto.com](mailto:vincent.bardin@xbto.com) [guillaume.torrente@xbto.com](mailto:guillaume.torrente@xbto.com) to make sure the list is complete.

1. Implementation tracking (Trading, Tech and Finance configuration/responsibilities for launch)
    1. After client signs contract, DMM implementation begins and workflow moves from Zendesk to Jira
2. Client communication (sales lead)
    1. Sends MNDA template for client to sign and populate in Hellosign (data gathering: effective date, company, country of company, registered number, registered office company address)
    2. Sends to Asset Management to countersign
    3. Saves executed MNDA to Zendesk & Google Drive.
    4. Sales to check if token is on CMC or Gecko.
    A. If not, will need to get fair value assessment from an indirect price streaming source for compliance purposes.
    5. Sales starts a Telegram between client and XBTO - to prevent chat modification.
    6. Sales initial introductory call with the client (see [DMM talking points](https://docs.google.com/document/d/1HxRrrZrwgAMiE6x4KGt5Gc29yNvh-CXFwJlt8ZXyH54/edit))
3. Sales to obtain API information for price consumption with token issuer for Tech team or wss endpoints to listen for updates.
4. Client sends Tokenomics along with any corresponding external distribution materials.
5. Sales uses client documents and drafts a pricing proposal (For the proposal, excel sheet does warrant pricing and utilizes ‘Black Scholes’ for options pricing which yields a draft)
6. Send the draft proposal for the token project to slack channel #dmm-delivery to Asset Management (Javier and Nico) for sign off containing details: how many tokens, length of the loan and the options are inside the loan and payment amount for call option
7. Sales to send out official email along with [client deck](https://docs.google.com/presentation/d/11CwtK4ZthljSnqSnvLaS3rowUOKNkvw1m-buVUDG-Hs/edit#slide=id.g2529f425268_1_0) and proposal.
8. Hand off to Business Development - Negotiation to follow.
9. Once the client agrees to the terms, Sales proceeds with
i. back office ([onboarding](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.kfhfu9nl7mn)) to start DMM KYB process by sending out a link to the client
10. trader to TG client chat

iii. sends drafted contract and/or compiled tokenomics review to [Legal](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.popco7yngl4a) for approval and then client signature. All supporting documents are saved in Zendesk & Google Drive.

1. Once the contract is executed (signed by all parties) this should triggers an event when downstream teams can start their configuration and set ups. DMM KYB process has been initiated already but can continue at this point as it is not a process roadblock.

*NOTE: Two types of Token onboarding:*

*Token - agree premium amount (USDC or USDT) to be paid by XBTO no more than 2 months in advance in exchange for token loan. If earlier than 2 months, tokens will need to be sent first.*

- *Exchange - Already posted elsewhere and launch date can happen as soon as Day 1 (ie: already launched elsewhere on another exchange). Sales obtains preliminary parameters from Exchange includes: decimal places and launch price to be passed to [Tech & Trading teams](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.qoh1352bhzxg))*
- *New Exchange*
1. Sales organizes touchpoint call day before launch for the following actions:
2. Deposit tokens on an exchange(s)
3. Trading bots start

*NOTE: A scenario may potentially occur where XBTO is not listed on one of the exchanges so integration may be needed by the tech teams which will take at least 1 month. [See list of exchanges and supported tokens.](https://confluence.xbto.com/pages/viewpage.action?spaceKey=GW&title=Supported+Exchanges)  ***MANUAL currently, can be helpful if dashboard is created here.***

## Accounting (confirm owner /assignee)

All slack internal slack comms for this process is in #dmm-ops

1. Finance team ([alhoudiery.saripullah@xbto.com](mailto:alhoudiery.saripullah@xbto.com)) receives authorization to open an exchange account from Asset Management Team and creates sub accounts on exchanges for token launch to prevent commingled funds.

***EXCEPTION PROCESSING:*** If the creation of sub accounts is a limitation at the exchange:
Short term solution if there are limitations: <insert>

Long term solution: to automate tracking wherein we'll have a dashboard of the  summary of the trades. The assets in the exchange will then be broken down into balances for each DMM agreement. The total of these balance should be equal to the total holdings in the exchange.

1. Client reporting - For token issuer post trade sent out on a weekly basis every Friday.
    1. This is manually created by the [design team](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.qoh1352bhzxg) with communication from slack #dmm-reports and consists of two pieces: Content (Dynamic) and Fixed (Design)

[Michael Wallaeys](mailto:michael.wallaeys@xbto.com) processes the dynamic graph generations on [google sheets](https://docs.google.com/spreadsheets/d/1cM7uXl7Z-MEjkRXa0EgZABbLEPNBq9R1MKIRe4kSMt0/edit#gid=2114427455), then copy+pastes them into [google slides](https://docs.google.com/presentation/d/) (out templates) where the Design team reviews and amend from a design standpoint, then generates PDF from there.

1. Who will manage client reporting? In the beginning sales will manage.
2. Exchange integration
    1. Integrating an exchange takes at least one 1 month
    2. Sales needs to make sure we are integrated with the exchange.
    3. Then configuring. Strategies, parameters of strategy / algos
    4. Then maintenance and monitoring (BAU) by Trading teams.

*NOTE: BAU processes include:*

- *Finance will fund the wallet based on instructions from the Trading Team. This manual rebalancing process takes ~12 hours based on different time zones which may cause a failure to meet Client KPIs.*
- *Trading Team to ensure tokens have been funded. Traders will instruct [Finance (see segregation of duties)](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.44updw9675c7) to move funds as needed to the exchange.*
1. Loan (confirm owner /assignee)
    1. Back office (confirm who) starts the process of getting loan, do a test transfer then full amount (two weeks before token launch and if already launched then right away)
    2. If new layer one, engineering needs to work on creating new wallet
2. Custody (confirm owner /assignee)
    1. Tech makes sure tokens can be taken into custody if not on exchange
    2. Trading makes sure bots are setup for token
3. Deposit (confirm owner /assignee)
    1. When exchange(s) open up deposits, back office coordinates with Trading and determines how much to deposit on to each exchange for trading
4. Launch Day (confirm owner /assignee)
    1. Trading begins

Need to confirm who the assignee / owner / sign off person is for each of the sections above and sub steps below.

# Accounting steps

Accounting and process outline developed by [Loic Bravetti](mailto:loic.bravetti@stablehouse.com). Needs to be finalized and integrated into final process flow

# Action plan

## Initial reporting and month end accounting

Greg has sent all the trades from the beginning of August until now that will be reconciled in the accounting format we have discussed.

We will use the snapshot sent also by Greg for the options values at month end.

We have the contracts with the loan values and fees.

**Owner**:   Alhou, Loic, Mimo to action

Vincent and Greg to provide further data if needed

## Portal/XTS actions

All the collection of data needs to be at the strategy level. Hence each transaction can be filtered per strategy and reconciled to all the accounts on the exchanges.

**Transactions**: Record every deposits and withdrawals from exchanges

**Trades**:  Store the trade values on a daily basis with all the underlying data. Manual trades will need to be booked and reconciled.

**Options**: ability to input the options: start date /end date / Status if exercised and value exercised at.

Store the prices of each option at the end of the day with the parameters associated.

Store the option price at the starting date

**Loan**: Store the loan value, start date and end date with $ equivalent on a daily basis.

**Loan fee / option admin fee**: store the loan fee amount, date payment or due date.

**Total Inventory value**: Store the total inventory value on a daily basis with $ equivalent.

**Stipend**: Book the stipend accruals (reward)

**Stipend** **Inventory**: Store the stipend accruals and $ equivalent on a daily basis

**Vested Stipend** : Book the vested Stipend

**Owner**: Greg & Vincent

## Subaccounts

For each contract a sub account needs to be created for the strategy in the exchange we are trading with.

We need to be able to reconcile the inventory with the transactions (deposits, trades, withdrawals) on a daily basis.

The Finance Accounting team is currently broken down by the following responsibilities:

| **Responsibilities** | **Person** |
| --- | --- |
| Exchange Account Creation | [Alhoudiery Saripullah](mailto:alhoudiery.saripullah@xbto.com) |
| Sub Account creation (test trades) | [Allan Van Der Meer](mailto:allan.vdmeer@xbto.com) |
| Creates connector API Keys for 3 XTS process | [Allan Van Der Meer](mailto:allan.vdmeer@xbto.com) |
| Deposits test amounts for XTS team | [Alhoudiery Saripullah](mailto:alhoudiery.saripullah@xbto.com) |
| Process Fireblocks Transfers and/or any exchanges linked to Fireblocks | [Alhoudiery Saripullah](mailto:alhoudiery.saripullah@xbto.com) |
| Withdrawal directly from exchanges through log in | [Allan Van Der Meer](mailto:allan.vdmeer@xbto.com) |
| Access to provide Ascendex Team account number (UID) | [Allan Van Der Meer](mailto:allan.vdmeer@xbto.com) [Nicolas Genechesi](mailto:nicolas.genechesi@xbto.com) |

## Connectivity on the XTS side

All Slack comms are in #dmm-ops and #dmm-tech

Currently support exchanges are maintained by the Tech Team [here](https://confluence.xbto.com/pages/viewpage.action?spaceKey=GW&title=Supported+Exchanges).

- Connector: The development of the connect itself involves the following:

Pollen - the process that retrieves the price from the exchange

Gateway - the process that deals with orders with the exchange

Minotaur - the process that retrieves trades from the exchange

- Set up of the Exchange:

Deploy the above for the given account on the exchange which is created by Accounting Team

**Owner**: Simon Petit

## Creation of the reporting

All Slack comms are in #dmm-reports and all decks are saved [here](https://drive.google.com/drive/folders/1Q6YEzOrC4ukeYOc5ToDuzZJ1SN0V0KFq?usp=drive_link).

The reporting will be created using 1. and will provide  daily, weekly, monthly, yearly PnLs.

Report and gaps will be identified in comparing Bill Mayott's reporting.

The goal is to have numbers that can be audited in one place.

A management report will also be created using the data above.

Currently reports for tokens are created manually to be sent out weekly on Mondays to token issuers. The initial report is generated at least a 1 week post token go live displaying data from Thursday-Thursday. This process takes about ~2 hours for the design team to create.

| **Responsibilities** | **Person** |
| --- | --- |
| Graph generation done on google sheets and transfers this over into google slides | [Michael Wallaeys](mailto:michael.wallaeys@xbto.com) |
| Design clean up and PDF conversion | [David Dos Santos](mailto:david.dossantos@xbto.com) |

Owner: [David Dos Santos](mailto:david.dossantos@xbto.com) [Michael Wallaeys](mailto:michael.wallaeys@xbto.com)

## Movement of money outside of DMM

A policy will need to be defined, to move the money outside of the strategy. The money can be kept in CCY but will need to be stored in custody (fireblocks if possible) and will be subject to FV adjustment.

**Owner**: Nicolas, Mark

Mimo Loic to support

# DMM Flow and Accounting Note

## Deal flow

- Agreement with the token issuer to make market on exchanges
- A loan is received in kind (a forward) in the token amount with a x months term (contract maturity)
- A hedging strategy (ie: TWAP bee) is then applied to a trade where we are selling 50% of the token position in USDT (operational)
- A warrant is given (with a fee associated) with a strike price and so a value is defined after two weeks of trading with a maturity of months also known as the warrant maturity is generated
- At the end of the period if the warrant is “in the money” potential to execute it
- The loan is returned
- A new loan and warrant are opened

## The warrant

- The TWAP is estimated after a number of trades to determine the actual price of the token which will become the option price.
- The algorithm is generating 4 legs with different strike price from the global price of the option to diversify the offering pool and create more liquidity
- if the warrant can only be price contractually 15 days after the start (due to the calculation of the strike that needs 15 days of data back) then the warrant will be recognized when it has been priced
- Warrants Accounting considerations from [Morgan Norful](mailto:morgan.norful@stablehouse.com)
    - The warrant should be accounted for at fair value and black scholes would be the best tool to perform the valuation (one the auditors would approve of!).
    - It would be accounted for under ASC 820 and it is a level 3 asset for disclosure purposes.
    - Confirm, fair value movement should be recorded in the p&l monthly with a corresponding current asset on the balance sheet.
    - Although this is unlikely given the tenor of the warrants, any severe market conditions over an audit period or even quarterly where there is a reason to think the fair value is unlikely to recover, the asset should be assessed for other than temporary impairment.

## Trading activities

- The trading is mostly done via algorithms with only a few trades being manually executed.
- Trading “h”: Market making
- Trading TWAP: Inventory of the 50% sell
- Trading delta hedge: trading the difference between the options and inventory

## Revenue Booking

During the x months periods, the following revenue will be booked

- DMM Warrant Acquisition Gain
- DMM Warrant FV Adjustment
- DMM Trading (Gains)/Loss
- Position FV Adjustment
- Loan from Counterparty FV Adjustment
- Stipend Accrued Rewards in kind
- Reward FV Adjustment

The cost of revenue associated

- Loan fee or Option contribution
- Reward FV Adjustment

Once the contract is finished the Inventory of the token needs to be recorded separately Two revenue can come from it

- Holding Inventory FV Adjustment

## Balance sheet

- Assets
    - FV of DMM token position
    - Inventory DMM in stablecoins
    - Warrant Value
- Liability
    - Fair Value of Loan
    - Accrued Loan Fee or any loan fee accrued for future payment. ie: specific case for PYTH loan fee

## Accounting Policy Assessment

The DMM business line encompasses the use of digital currencies, warrants, and loans.  The transaction work by…(need to explain how a transaction works)

- Digital Currency: ASC 350-60 (treatment explanation)
- Warrants: ASC 815 (treatment explanation)
- Loans: ASC 320/326 (treatment explanation)
- Fees/Rewards: ASC 606 (treatment explanation)

| Product | Account Description | GL Account | Asset/Liability/P&L |
| --- | --- | --- | --- |
| Derivative | DMM Warrant Acquisition Gain |  |  |
| Derivative | DMM Warrant FV Adjustment |  |  |
| Derivative | DMM Trading (Gains)/Loss |  |  |
| Derivative | Position FV Adjustment |  |  |
| Loan | Loan - 360K FV Adjustment |  |  |
|  | Stipend Accrued Rewards in kind |  |  |
|  | Reward FV Adjustment |  |  |
|  | Loan fee or Option contribution |  |  |
|  | Reward FV Adjustment |  |  |
|  | Inventory DMM in crypto |  |  |
|  | Inventory DMM in Cash |  |  |
|  | Warrant Value |  |  |
|  | Loan (Term) |  |  |

### **Go Live Checklist -**

All comms for this is communicated through slack #dmm-delivery

No work is started until contract is executed (signed by all parties) 

Tokens : Existing on an Exchange or Brand new launch?

1. Trading Team - A week prior to go live, the trading team needs the following information to configure trading algos in XTS on the business side and monitor balances.

***Information needed for Trading Team from Sales upfront: (this information is currently in the contract and populated in Zendesk)***

| **New Exchange onboarding (if token is not already on an existing exchange)** | **Info needed for Token Onboarding** |
| --- | --- |
| Fees Structures | Where does it currently quote ie: Cefi, Defi 
(info needed to determine settings and bots. If XBTO is launching the token different metrics are used for bots) |
| Rebates | Where do they need us to quote. |
| Uptime
Product Types | KPIs established for each exchange: uptime, depth and any other requirements |
| Other: Public Trades, Top of books, L2 updates | Size of the loan and repayment schedule. (see ii) |
| Decimal places and launch price | Liquidity Levels |
|  | Amounts per Exchange or Cumulative? |
1. Technology team
- Confirm connectivity is complete in #dmm-ops
1. Finance #dmm-ops
- Prefund wallet with amount specified by Sales.
- Check to make sure Exchange listing fees are paid.
- Ensure tokens have been funded with USDT or USDC with the Trading Team.
- Obtain tick size and lot size from Sales or Trading Team. This information is stored in ZenDesk.
- Provide Ascendex team account number (UID number) where tokens are sitting. This can be retrieved from the [Asset Management team](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.qoh1352bhzxg) or [Allan Van Der Meer](mailto:allan.vdmeer@xbto.com). This is to ensure lower trading fees.
- Confirm FULL loan amount has been received in #dmm-delivery

### **Post trading Client Report Checklist -**

Exception processing is required based on analysis info for sell side data.

- [Trading team](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.qoh1352bhzxg) to manually generate a graph or chart to display the overtime of the amount XBTO has been buying over the time range and send it over to the [Design Team](https://docs.google.com/document/d/1gzkkj1wxAulrVl7jE-ilFq4YHs_VkbD98ag6cdFujXg/edit#heading=h.qoh1352bhzxg) to include addition. Ie: If XBTO has maximized the long position of the token (which means there is a low demand for the specified token)

# Sous-pages

[JIRA Ticket Procedure](DMM%20Onboarding%20Procedures/JIRA%20Ticket%20Procedure%201bc9a0d59e4981dfa214c6ff9f0485ca.md)