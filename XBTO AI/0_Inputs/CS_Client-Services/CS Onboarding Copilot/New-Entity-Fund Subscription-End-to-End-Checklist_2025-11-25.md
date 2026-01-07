**File-Type**: Knowledge

**Department**: CS

**Topic**: Entity Fund Subscription - End-to-End Checklist

## New Entity: Fund Subscription End to End Checklist

### Definitions (for AI and humans)

- **Subscription** = subscribing to a **Fund** (Asset Management).
- **Onboarding** = creating a **Platform account** (Stablehouse / “Hub”) — **separate** from subscription.
- A client may **subscribe without a Platform account** (KYC handled by NAV).
- For portal visibility, create a **reporting-only Fund Account (FD)** on the Platform after (or alongside) subscription.
---

## 1: Fund Subscription (Legal & Docs)

If the entity is subscribing to a Fund:

1. **Prepare DocuSign package (CS)**

    Include **Subscription Agreement**, **PPM**, **Supplemental OM** (entity version).

    Pre-fill entity details (legal name, sending/destination wallets) to streamline execution.

    **Note:** If the entity is **not** onboarded on Stablehouse, **assess eligibility** (jurisdiction & nationality) before sending documents.

2. **Update the Activity Tracker (CS)**

    [https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0](https://docs.google.com/spreadsheets/d/1YL-XId4GEboh8tqu-Qti5SxIoMulPlcZD4TSE25XG3A/edit?gid=0#gid=0)

3. **Client signing (Entity + XBTO)**

    Client signs via **DocuSign** → internal signatory executes → **NAV** receives fully signed package.

4. **NAV confirmation**

    NAV confirms receipt.

    **Note:** If the entity is **only** subscribing (no Platform account), **NAV conducts KYC**.

---

## 2: Test Transaction

### Option A — Entity sends funds directly

1. Entity sends a **small test transaction** (e.g., **$500**) to the **fund address**. 2. **CS confirms with FinOps** (receipt on **Fireblocks**).     - Cross-check via blockchain explorer (**BTC / Etherscan / Solscan**). 3. **CS updates** the **Activity Tracker**.

### Option B — Entity is on Stablehouse; CS executes (recommended)

1. **Send authorization letter** template for signature. 2. Upload the signed letter to **Google Drive**. 3. **Initiate transfer** manually in **BackOffice → Crypto → Customer Internal Transfer / Customer Crypto Withdrawal**. 4. Follow the same verification flow as Option A (test + remaining). 5. **Verify receipt** in **BackOffice → Activity → Deposit History**.

---

## 3: Full Subscription

1. Entity sends the **full subscription amount**. 2. CS **verifies receipt** with **FinOps** and cross-checks via blockchain explorer. 3. **Update Activity Tracker** and **notify FinOps** once funds are ready to move. 4. **NAV issues an official receipt** within **1–2 business days**.

---

## 4: AML Letter (CS)

1. **Prepare AML Letter**     - One table **per transaction** (test and full).     - Include **transaction hash**, **wallet addresses**, **amounts**, **receipt dates**. 2. **Export CSV** from **BackOffice** (account activity). 3. **Cross-check** details against blockchain explorers. 4. **Send AML Letter** to **NAV** and confirm receipt.

---

## 5: Fund Account Creation (Platform — Reporting View)

To give the entity **portal visibility** of subscribed fund(s):

1. **Create Fund Account (FD)** in **BackOffice** (if the entity has a Platform org). 2. Request and enter the **Third-Party ID** from **Product**. 3. Compliance completes **Quorum approval** (second approver required). 4. **If the subscriber has no Platform account:** request **Compliance** to create a **reporting-only Fund Account**.

---

## 6: Client Confirmation Notification

1. CS manually confirms fund subscription finalization and (if applicable) FD reporting setup. 2. CS notifies the client they’re fully set and provides next-steps guidance.

---

## ⚠️ Notes & Gotchas

- Stop processing immediately if the entity is from a **prohibited jurisdiction**.
- For **Stablehouse clients**, every fund subscription requires a verified **AML Letter** to **NAV**.
- **Travel Rule** applies to inbound crypto transfers and when moving funds from Stablehouse to the fund — alert **Compliance** in advance to prevent holds.
- Document all communications; **escalate unclear cases** to Compliance.
---

## 📂 References

- **Hub:** Subscription Agreements, AML Letter Process, Third-Party ID setup.
- **Spokes:** BackOffice (Review Deposits, Provisional Subscriptions, Search Crypto Addresses).
- **Onboarding:** See **Entity — Onboard to Platform** for KYB/LabelTech/Compliance steps.
- **End-to-End Checklist:** Internal visual process map.
