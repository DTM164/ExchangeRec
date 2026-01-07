**File-Type**: Knowledge  
**Department**: CS  
**Topic**: Master Retrieval Pack

**Description**: Retrieval pack consolidating all procedural and reference data from CS Client Servicing Coach, covering Sections 1–4 of the Hub Knowledge Base.

Use this file to ensure unified, evidence-based reasoning and consistent citations across client-servicing flows (subscriptions, redemptions, withdrawals, custody, fund operations, and account maintenance).

---

## 1. About XBTO & Core Products

**1.1 Hub_AboutXBTO_CoreOfferings_Overview → § Core Offerings**

- **XBTO provides** institutional-grade digital-asset services: Asset Management, Platform Services, and Capital Markets
- **Asset Management**: active, multi-strategy and yield-oriented funds
- **Platform Services**: custody, trading, and white-label SaaS for partners
- **Capital Markets**: market-making, tokenization, and liquidity provisioning

**1.2 Hub_AssetManagement_Product_Overview → § Product Overview**

- **Describes** XBTO's flagship funds (Yield Strategy, Digital Opportunity, Multi-Strategy)
- **Key attributes**: audited, monthly liquidity, independent NAV
- **Clients**: qualified investors under BMA / FSRA rules

---

## 2. Client Procedures & Account Maintenance

**2.1 Hub_ClientProcedures_2FAResets_Guide → § 2FA Reset**

- **Mandatory verification** before reset (selfie + note + BackOffice checks)
- **Use** HubSpot template "2FA Reset Request"
- **BackOffice logs** must match Sumsub ID

**2.2 Hub_ClientProcedures_AccountClosure_Process → § Account Closure**

- **Applies** when clients request data deletion or account termination under PIPA
- **Confirm** zero balances; escalate to Compliance
- **Remove** from: Segment, HubSpot, Braze; notify third parties

**2.3 Hub_ClientProcedures_ChangeEmail_Guide → § Change Email**

- **Requires** selfie + handwritten note; verify via Sumsub
- **Cross-check** KYC data and update email in BackOffice

**2.4 Hub_ClientProcedures_ComplaintsHandling_Policy → § Complaints Policy**

- **Governed** by BMA (48 h ack) and FSRA (7 d ack)
- **CS owns** client communication + logging in Complaints Register
- **4 steps**: Acknowledge → Investigate → Respond (≤ 15 days) → Resolve/Escalate

**2.5 Hub_ClientProcedures_Refunds_Overview → § Refunds Overview**

- **Refunds triggered** by mistaken deposits / legacy CFD balances
- **Evidence**: signed authorization or selfie note; compliance screening for crypto wallets
- **Use** HubSpot template "Refund Requests – Manual Execution"

**2.6 Hub_ClientProcedures_CryptoRefunds_Process → § Crypto Refunds**

- **Legacy process**; verify ownership and authorization before sending
- **Destination address** must be screened by Compliance

**2.7 Hub_ClientProcedures_FiatRefunds_Process → § Fiat Refunds**

- **Requires** bank statement + wire instructions
- **Confirm** account matches client KYC; no selfie needed
- **Approval** from Head of CS; record in Refund Log

**2.8 Spoke_BackOffice_2FAResets_Process → § BackOffice 2FA Reset**

- **Perform** after CS authorization; Reset 2FA button → activity log updates
- **Notify** CS via HubSpot

**2.9 Spoke_BackOffice_ChangeEmail_Process → § BackOffice Change Email**

- **Update** verified email in BackOffice → notify CS

**2.10 Spoke_BackOffice_FreezeAccounts_Process → § Freeze Accounts**

- **Used** for compliance investigations or security holds
- **Record** reason + approver initials in HubSpot

**2.11 Spoke_BackOffice_CancelCustodyWithdrawal_Process → § Cancel Withdrawal**

- **Valid** only if status = pending or under review
- **Cancel** → comment reason → notify CS

**2.12 Spoke_BackOffice_InitiateInternalTransfer_Guide → § Internal Transfers**

- **For** inter-account fund movements
- **Requires** Finance/Operations approval and record in HubSpot ticket

**2.13 Hub_PlatformServices_AccountManagement_StatementsandReportsGuide → § Statements & Reports**

- **Clients** can download PDF or CSV from account portal
- **Pro-Trading only**; CSV includes all activity records

**2.14 Hub_PlatformServices_Custody_AdministrationOfKeys_Service → § Administration of Keys**

- **Institutional service** for customized key management, whitelisting, and monitoring

---

## 3. Deposits, Withdrawals & Trading

**3.1 Deposits (Fiat & Crypto)**

- **Fiat**: Wire 2–5 business days; include unique reference code
- **Crypto**: Deposit via "Receive" function; use correct network (ERC-20 warning)

**3.2 Custody Overview & Security**

- **Segregated**, bankruptcy-remote wallets
- **MPC Fireblocks** infrastructure; ISO 27001 controls; crime insurance (RELM BMU)

**3.3 Trading Overview & How to Trade**

- **Buy/Sell** via Pro-Trading account; real-time execution; custom strategies (TWAP/VWAP)
- **OTC Desk** for large orders and institutional clients

**3.4 Withdrawals (Fiat, Pro-Trading, Vault)**

- **Fiat**: Requires linked bank account matching client name
- **Pro-Trading**: Send crypto → external wallet (after settlement + 2FA/email verify)
- **Vault**: Whitelist-only addresses; 24-hour security delay
- **Add Bank Account**: Verify ownership and confirm via email code

**3.5 White-Label and SaaS Service**

- **Turnkey deployment** for banks and wealth managers; co-branded SaaS integration

---

## 4. Redemptions & Fund Operations

**4.1 DocuSign Procedures**

- **Templates** (Subs/Additions/Redemptions) maintained by Legal/NAV
- **Class A** = internal; Class B = external; purchase date = 1st of month
- **Prefill** client details from Sumsub and HubSpot

**4.2 AML Letter Process**

- **Required** post-transaction for subs/adds/redemps
- **Include**: investor, fund, amount, addresses, hashes
- **Submit** to NAV via secure portal

**4.3 Key Systems Glossary**

- **HubSpot** = communications; DocuSign = agreements; NAV = admin; Fireblocks = execution; Blockchain explorers = verification

**4.4 Client Queries in HubSpot**

- **Always reply** via HubSpot ticket
- **Update** status/pipeline; maintain audit trail

**4.5 Transaction Lifecycle**

- **Flow**: Request → Verify → Execute → Confirm → Close
- **Close ticket** after NAV acknowledgment

**4.6 Provisional Subscriptions / Redemptions**

- **Create** temporary record until NAV confirmation
- **Attach** evidence (email, hash, approval)

**4.7 Review Transactions in BackOffice**

- **Search** by hash/client/date; verify wallet and amount; reconcile with Fireblocks + NAV

**4.8 Withdrawal Status Glossary**

- **Verifying** = MPC error; Confirmed = on-chain; Cancelled = manual; Pending = awaiting process

**4.9 Fund Fees Overview**

- **Mgmt**, Perf, Admin, Audit/Legal fees
- **CS must not** quote rates without confirmation from offering docs

**4.10 Processing Timelines**

- **USD subs** 2–3 days; crypto subs < 24 h
- **Redemptions** 5 business days notice; settlement 5–10 days post-NAV
- **NAV confirmation** ≈ 3–5 days after month-end
- **Phrase for clients**: "Settlement expected within 5–10 business days after NAV confirmation"

---

## Retrieval Usage Notes

- **Each entry** corresponds to a file within Sections 1–4 of the Hub Knowledge Base
- **Use** file name + § anchor in citations (e.g., "see § AML Letter Process, 4.2")
- **All responses** in the CS Client Servicing GPT must include **Summary → Checklist → Notes → Sources** with source citations from this document
- **For cross-section** queries (e.g., subscription → redemption), reference both Section 2 and Section 4 entries
- **Policy references** (BMA, FSRA) should route to the Policy & Compliance Advisor GPT
