**File-Type**: Knowledge

**Department**: CS

**Topic**: Redemptions & Fund Operations

## 4. Redemptions & Fund Operations

### 4.1 Spoke_FundOperations_DocuSignProcedures_Guide → § DocuSign Procedures Guide

DocuSign is the system of record for sending all fund-related agreements to clients.

**Accessing Documents**:

- **To find documents** sent by other team members, use the "Share access" filter on the DocuSign dashboard to view by user
**Templates**:

- **Templates** for subscriptions, additions, redemptions, and AML supplements are maintained by Legal and uploaded by NAV
- **A standard** subscription package includes three documents: the Subscription Document, the Private Placement Memorandum (PPM), and a Supplemental OM
**Key Subscription Details**:

- **Share Classes**: Class A is for internal staff (no fees); Class B is for external clients
- **Purchase Date**: The purchase date for a subscription is always the 1st of the month
- **Prefilling**: Use information from Sumsub and HubSpot to prefill the client's name, DOB, address, and wallet details in DocuSign to reduce client friction
---

### 4.2 Spoke_FundOperations_AMLLetter_Process → § AML Letter Process

An Anti-Money Laundering (AML) Letter is required for all fund subscriptions, additions, and redemptions.

**Process**:

- **Timing**: Draft the AML letter after the fund transaction is complete (the transaction hash is required)
- **Template**: Use the official template from the shared folder to create a new letter for the specific transaction
- **Content**: Include a table with the following for each transaction (including test transaction):
  - Investor name   - Fund subscribed to   - Amount and currency   - Source address (client wallet)   - Destination address (fund wallet)   - Transaction hash

- **Submission**: Send the completed letter to NAV for their records
---

### 4.3 Spoke_FundOperations_KeySystems_Glossary → § Key Systems Glossary

**Fund Operations: Key Systems Overview**

- **HubSpot**: Primary system for client communications, ticket management, and automated workflows
- **DocuSign**: Used for sending and tracking all legal fund agreements (subscription and redemption)
- **NAV**: Fund administrator and owner of DocuSign templates; receives signed docs and issues official receipts
- **Activity Tracker**: Shared spreadsheet used to log and monitor fund activities (subs/redemps)
- **Blockchain Explorers**: Verify transactions on-chain
  - BTC: Blockchair   - ETH/ERC-20: Etherscan   - SOL: Solscan

---

### 4.4 Spoke_FundOperations_ClientQueriesInHubSpot_Guide → § Handling Client Queries in HubSpot

**Standard Operating Procedure**:

- **Always reply** via HubSpot tickets for audit trail — never personal email
- **For fund transfer** inquiries, change the "Reply to" from no-reply@stablehouse.com to the client's email
- **Update** ticket status, pipeline, and issue type in HubSpot
**Example Response (Custody → Pro-Trading Transfer)**:

> Hi [Client], no worries — the team is moving your funds to your Pro-Trading account. You'll receive a notification once complete. Your funds remain safe.

---

### 4.5 Spoke_FundOperations_TransactionLifecycle_Guide → § Transaction Lifecycle

Provides an end-to-end view of how fund activities move through initiation, verification, execution, and confirmation.

**Steps**:

1. **Initiation**: Client request received via HubSpot ticket or CRM form 2. **Verification**: Identity and documentation checked through Sumsub and Compliance 3. **Execution**: Transaction created and sent through custody process 4. **Confirmation**: AML letter, NAV confirmation, and records updated 5. **Closure**: Ticket closed once NAV acknowledgment received

**Responsible Systems**:

- **HubSpot** – records request and resolution
- **DocuSign** – captures authorization
- **Fireblocks** – executes transaction
- **NAV** – settlement and accounting confirmation
---

### 4.6 Spoke_BackOffice_ProvisionalSubsRedemps → § Provisional Subscriptions and Redemptions

**Purpose**: Create tracking entries for subs/redemps pending final NAV confirmation.

**Process**:

- **Open** BackOffice → create provisional record
- **Attach** supporting docs (email confirmation, hash, approval)
- **When NAV confirms**, update status to "Confirmed" and notify Finance for reconciliation
---

### 4.7 Spoke_BackOffice_ReviewTransactions_Guide → § Reviewing Transactions in BackOffice

**Purpose**: Review fiat and crypto transactions (deposits, withdrawals, subs, redemps).

**Procedure**:

- **Login** → Transactions module
- **Search** by hash, client ID, or date
- **Verify** amount, wallet, network confirmation
- **Escalate** anomalies to Fund Ops
- **Confirm** matching status in Fireblocks and NAV before closing
---

### 4.8 Spoke_BackOffice_WithdrawalStatus_Glossary → § Withdrawal Status Glossary

**Status Definitions**:

- **Verifying**: MPC signing failed — escalate to Engineering
- **Confirmed**: Executed and on-chain — no further action
- **Cancelled**: Cancelled internally — check notes or team
- **Pending**: Awaiting system completion — monitor and escalate if delayed
---

### 4.10 Hub_AssetManagement_ProcessingTimelines_Guide → § Processing Timelines Guide

**Overview**: Reference timelines for fund subs/redemps and transactions.

Varies by asset (USD/crypto) and jurisdiction (BMA/FSRA).

| Activity | Standard Processing Time | Notes | |-----------|---------------------------|-------| | Initial Subscription (USD) | 2–3 business days | Includes AML and test checks. | | Subscription (Crypto) | Within 24 hours | After blockchain confirmation. | | Redemption Notice | ≥ 5 business days before month-end | Per fund terms. | | Redemption Settlement | 5–10 business days post month-end | After NAV finalization. | | NAV Confirmation | 3–5 business days after month-end | From fund administrator. |

**Client Communication**:

- **Use** expected (not guaranteed) language
- **Suggested phrase**: "Settlement is expected within 5–10 business days following NAV confirmation."
---

## Related Resources

- **Fund Fees & Terms (management fees, performance fees, key terms):** See `Knowledge_BU_Company-Overview.md` in BU_ hub (Asset Management section)
- **Fund Product Details (strategies, objectives, deep dives):** See `Knowledge_BU_Company-Overview.md` in BU_ hub (Asset Management section)
- **Corporate Structure & Entity Mapping:** See `Knowledge_BU_Corporate-Structure.md` in BU_ hub
---

*(CS Fund Operations - Updated November 14, 2025)*

