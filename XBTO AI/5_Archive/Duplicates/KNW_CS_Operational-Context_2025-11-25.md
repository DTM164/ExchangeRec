**File-Type**: Knowledge

**Department**: CS

**Topic**: Operational Context - Fiat Rails, Travel Rule, Account Types

## CS Operational Context

This file explains key operational and regulatory context relevant to XBTO Client Services: fiat-rails setup, Travel Rule compliance, and account-type definitions.

All details apply across both **BMA** and **FSRA** jurisdictions.

---

## 1. Fiat Rails

**Overview**

"Fiat rails" refer to the banking pathways used for client deposits and withdrawals across jurisdictions.

### Bermuda — Stablehouse Ltd

- **EDB (European Depositary Bank, Luxembourg):** Primary USD rails. EUR deposits are accepted (if mistakenly sent by clients) but IBANs are not issued.
- **BCB Payments:** Active EUR processing and (discontinued) GBP service through BCB's banking partners.
- **Bermuda Commercial Bank (BCB):** Internal operational account only; details not shared with clients.
### UAE — XBTO Middle East Ltd

- Clients can transact in **AED** via Zand Bank.
- **USD rails** not yet supported.
---

## 2. Travel Rule

**Travel Rule Overview**

The Travel Rule requires that sender and recipient information accompany qualifying digital-asset transfers between Virtual Asset Service Providers (VASPs).

Its purpose is to ensure transparency and AML compliance for inbound and outbound crypto flows.

**Operational Guidance**

- Applies to VASP-to-VASP transfers (e.g., from a personal Kraken account to a Stablehouse account).
- Required beneficiary details include **name, address, and country**.
- If information is missing on an inbound transaction, clients receive a follow-up email requesting the required details to complete compliance checks.
- CS must flag any non-compliant or blocked transfers to Compliance for review prior to release.
---

## 3. Account Types

Clients may see different account types when logging into their profiles. Each account type has specific functionality based on service scope and licensing framework.

### Pro-Trading Account (prefix TR)

- **Purpose:** Full-service account for trading and conversions.
- **Features:** Crypto + fiat trading, deposits, withdrawals, and conversions.
- **Limitations:** General platform and compliance rules apply.
### Vault Account (prefix CU)

- **Purpose:** Custody-only account for secure storage of crypto assets.
- **Features:** Deposit / withdraw crypto securely.
- **Limitations:** No fiat rails or trading functionality; annual fees apply if activated.
### Fund Account (prefix FD)

- **Purpose:** Reporting-only account for fund subscriptions and redemptions.
- **Features:** Displays fund performance and enables sub / redemption requests.
- **Limitations:** No trading or direct deposit / withdraw functions.
### Legacy CFD Account (prefix RL)

- **Status:** Discontinued and closed. Legacy RL accounts in BackOffice should not be used.
---

## Related Resources

- **Corporate Structure (entities, licensing):** See `Knowledge_BU_Corporate-Structure.md` in BU_ hub
- **Platform Product Details (custody, trading features):** See `Knowledge_BU_Company-Overview.md` in BU_ hub
- **Account Maintenance Procedures:** See `Knowledge_CS_Account-Maintenance.md`
---

*(CS Operational Context - Updated November 14, 2025)*

