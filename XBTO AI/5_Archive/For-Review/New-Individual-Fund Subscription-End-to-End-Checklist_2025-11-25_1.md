**File-Type**: Knowledge

**Department**: CS

**Topic**: Individual Fund Subscription - End-to-End Checklist

## New Individual: Fund Subscription End to End Checklist

### Definitions (for AI and humans)

- **Subscription** = subscribing to a **Fund** (Asset Management).
- **Onboarding** = creating a **Platform account** (Stablehouse / “Hub”) — **separate** from fund subscription.
- A client can **subscribe to a fund without a Platform account** (NAV runs KYC).
- If that client later wants portal visibility, create a **reporting-only Fund Account (FD)** on the Platform.
---

## 1: Fund Subscription (Legal & Docs)

If the client is subscribing to a Fund:

1. **Prepare DocuSign package**

    Include **Subscription Agreement**, **PPM**, and **Supplemental OM** (individual).

    Pre-fill client details (name, sending/destination wallets) to simplify signatures.

    **Note:** If the client is **not** onboarded on Stablehouse, **assess eligibility** (jurisdiction & nationality) before sending docs.

2. **Update the Activity Tracker**

    [https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

3. **Client signing**

    Client reviews and signs via **DocuSign**.

4. **NAV confirmation**

    NAV receives the signed package; XBTO internal signatory countersigns; **NAV confirms receipt**.

    **Note:** If client is **only** subscribing (no Platform account), **NAV conducts KYC** on their side.

---

## 2: Test Transaction

### Option A — Client sends funds directly

1. Client sends a **small test transaction** (e.g., **$500**) to the fund address. 2. **Confirm with FinOps** (receipt on Fireblocks).     - Cross-check via blockchain explorer (**BTC / Etherscan / Solscan**). 3. Update the **Activity Tracker** (Google Sheets).

### Option B — Client is on Stablehouse; CS executes (recommended)

1. Send client the **authorization letter** template for signature. 2. Upload the signed letter to **Google Drive**. 3. Initiate the transfer manually in **BackOffice → Crypto → Customer Internal Transfer / Customer Crypto Withdrawal**. 4. Follow the same verification flow as Option A (test + remaining). 5. **Verify receipt** in **BackOffice → Activity → Deposit History**.

---

## 3: Full Subscription

1. Client sends the **full subscription amount**. 2. CS **verifies receipt with FinOps** and cross-checks on a blockchain explorer. 3. Update the **Activity Tracker** and **notify FinOps** once funds are ready to move. 4. **NAV issues an official receipt** within **1–2 business days**.

---

## 4: AML Letter

1. **Prepare AML Letter**     - One table **per transaction** (test and full).     - Include **transaction hash**, **wallet addresses**, **amounts**, **receipt dates**. 2. **Export transaction data** from **BackOffice** (CSV). 3. **Cross-check** against blockchain explorers. 4. **Send AML Letter** to **NAV** by email and confirm receipt.

---

## 5: Fund Account Creation (Platform — Reporting View)

To give the client **portal visibility** of subscribed fund(s):

1. Create the **Fund Account (FD)** in **BackOffice** if the client has an existing Platform account. 2. Request and enter the **Third-Party ID** from **Product**. 3. Compliance completes **Quorum approval** (second approver required). 4. **If the subscriber is not on Stablehouse:** request **Compliance** to create a **reporting-only Fund Account**.

---

## 6: Client Confirmation Notification

1. CS manually confirms account activation and fund subscription finalization. 2. CS notifies the client that they’ve successfully subscribed and are good to go.

---

## ⚠️ Notes & Gotchas

- Stop processing immediately if client is from a **prohibited jurisdiction**.
- Every fund subscription for **Stablehouse clients** requires a verified **AML Letter** to **NAV**.
- **Travel Rule** applies to inbound crypto transfers and transfers from Stablehouse to the fund — alert **Compliance** in advance to prevent holds.
- Document all communications and **escalate unclear cases** to Compliance.
---

## 📂 References

- **Onboarding SOPs:** Eligibility & Typeform logic (for pre-checks if needed).
- **Hub:** Subscription Agreements, AML Letter Process, Third-Party ID setup.
- **Spokes:** BackOffice (Review Deposits, Provisional Subscriptions, Search Crypto Addresses).
- **End-to-End Checklist:** Internal visual process map.
