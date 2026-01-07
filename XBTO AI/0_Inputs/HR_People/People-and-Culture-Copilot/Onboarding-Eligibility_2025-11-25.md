Eligible clients receive an invitation email to start onboarding in Sumsub.

*Displayed message:* “Thank you — please check your email to begin onboarding.”

---

### 3. Asset Management Only (Funds Only)

Restricted clients can subscribe to funds but not use the trading platform.

- No Sumsub link is sent.
- NAV performs KYC instead of Stablehouse.*Displayed message:* “You are eligible to invest in our funds but cannot access the platform.”
---

### 4. Non-Qualified Clients

Clients selecting “None of the Above” for investor type see:

*Displayed message:* “We appreciate your interest but you must qualify as a High-Income, High-Net-Worth, or Sophisticated Investor to proceed.”

---

For context on the Typeform remediation project, refer to the internal Notion documentation.

---

## 2.8 Hub_Onboarding_Entities_TypeformLogic → § Entities (Typeform Logic)

**Onboarding – Entities (Typeform Logic)**

Entities are classified based on Compliance-defined country criteria.

### 1. Prohibited Countries

Entities registered in prohibited jurisdictions cannot proceed.

*Displayed message:* “We’re sorry — we cannot offer services to companies registered in this jurisdiction.”

---

### 2. Non-Restricted Countries

Entities in eligible jurisdictions may continue.

Process:

1. After Typeform completion, HubSpot automatically emails the onboarding form. 2. Workflow trigger sends instructions and link to begin onboarding.*Displayed message:* “Thank you — please check your email for your entity onboarding form.”

---

**Workflow Reference:** [HubSpot Workflow — Entities Onboarding](https://app-eu1.hubspot.com/workflows/46231866/platform/flow/1633525768/edit)

For Typeform remediation details, see the Notion project documentation.

---

*(End of Hub Section 2 — Onboarding & Eligibility V3-Clean 2025-10)*

**Workflow Reference:** [HubSpot Workflow — Entities Onboarding](https://app-eu1.hubspot.com/workflows/46231866/platform/flow/1633525768/edit)

For Typeform remediation details, see the Notion project documentation.

---

*(End of Hub Section 2 — Onboarding & Eligibility V3-Clean 2025-10)*

**File-Type**: Knowledge

**Department**: CS

**Topic**: Onboarding & Eligibility

## Hub Section 2 — Onboarding & Eligibility

*(Full Clean Version — Updated October 2025)*

This section defines eligibility rules, onboarding prerequisites, and required documentation for **Individuals** and **Entities** under BMA and FSRA regulators.

Eligibility is largely automated through HubSpot and Sumsub integration; however, **Client Services (CS)** must manually confirm accuracy during Sumsub review.

Supported Country lists help CS verify eligibility — automation pre-classifies, but CS must confirm manually if new information shows a client is ineligible.

---

## 2.1 Hub_Onboarding_Process_Get Started → § Process Overview

**Overview**

New clients begin onboarding via the “Get Started” link on the company’s main website.

Both Individuals and Entities complete a Typeform that collects preliminary data.

Typeform is integrated with HubSpot so submissions are captured in CRM.

Based on responses, clients are categorized into the correct onboarding flow.

---

## 2.2 Hub_Onboarding_ComplianceCriteria_Policy → § Compliance Criteria

**Onboarding – Compliance Criteria**

Country eligibility and investor qualification thresholds are defined by Compliance, aligned with the Board-approved risk appetite.

To verify eligibility for both Individuals and Entities, refer to the **internal Compliance reference sheet**.

---

## 2.3 Hub_Onboarding_EligibilityOpenAccount_Guide → § Eligibility

**Eligibility – Who Is Eligible to Open an Account**

XBTO applies distinct eligibility requirements for **individual** and **entity** clients, based on client type and country of residence or incorporation.

### Eligibility for Individual Clients

To access the platform (Custody & Trading), an individual must:

1. **Be a Qualified Investor** – High-Net-Worth, High-Income, or Sophisticated Individual (self-declared). 2. **Reside in an Eligible Country** – Clients from prohibited jurisdictions cannot be onboarded.

If a client is ineligible for platform access, CS informs them via HubSpot email.

Clients in platform-restricted countries may still invest through **Asset Management funds**.

### Eligibility for Entity Clients

Entities are screened by country of incorporation; prohibited jurisdictions are blocked.

All entity applications follow the same onboarding controls and due-diligence steps.

---

## 2.4 Hub_Onboarding_Entity_OtherRequiredDocuments_Guide → § Required Documents

**Eligibility – Entity – Other Required Documents**

### Shareholder and Ownership Structure

Entities must submit an ownership diagram showing relationships and:

- **Ownership Percentages** for each shareholder/entity.
- **Hierarchy** – direct and indirect ownership (parents, subsidiaries, layered structures).
- **Identification of UBOs** (Ultimate Beneficial Owners).
### Proof of Address and Financials

- **Registered Address:** Corporate bank statement or utility bill (≤ 3 months).
- **Financial Statements:** Audited or non-audited copies.
- **AML Policy:** Required only for financial-services firms.
### FATCA & CRS

Once required docs are received, CS sends a separate URL for FATCA & CRS declarations (entity and controlling persons).

### Authorized Representative (Not a Director / Shareholder)

If a designated user is not listed in corporate docs, the entity must provide an **Authorization Letter**.

**Authorization Letter – Minimum Requirements**

- On company letterhead, dated and signed.
- Includes representative’s name, title, email, and scope of authority.
- States authorization to act on behalf of the entity for XBTO services.
- Signed by two directors or equivalent authorized signatories.
- Attach copies of signatories’ IDs and supporting board resolution or POA.
---

## 2.5 Hub_Onboarding_SupportedCountries_Individuals → § Supported Countries — Individuals

**Eligibility – Supported Countries – Individual Accounts**

If a client’s country is **not listed**, onboarding is **prohibited**.

### Full Access to Platform

Individuals in these countries can access **all products** (Platform + Funds):

Anguilla • Antigua and Barbuda • Argentina • Aruba • Bahamas • Bahrain • Barbados • Bermuda • Bonaire / Sint Eustatius / Saba • British Virgin Islands • Cayman Islands • Chile • Dominica • Dominican Republic • Grenada • Guadeloupe • Indonesia • Jamaica • Jordan • Kuwait • Malaysia • Martinique • Monaco • Morocco • Oman • Paraguay • Saint Barthélemy • Saint Helena / Ascension / Tristan • Saint Martin (French part) • Saint Pierre and Miquelon • Sri Lanka • St Kitts & Nevis • St Lucia • St Maarten • St Vincent & Grenadines • Switzerland • Trinidad & Tobago • Turkey • Turks & Caicos • United Arab Emirates • Uruguay

### Restricted Access – Asset Management Only

Residents of these countries may invest in funds but **cannot use platform accounts**:

Andorra • Armenia • Australia • Austria • Azerbaijan • Belgium • Bhutan • Bolivia • Brazil • Canada • Colombia • Costa Rica • Cyprus • Czech Republic • Denmark • Ecuador • Egypt • El Salvador • Finland • France • Germany • Greece • Guyana • Hong Kong • India • Ireland • Isle of Man • Italy • Japan • Jersey • Latvia • Liechtenstein • Lithuania • Luxembourg • Macao • Maldives • Malta • Mexico • Netherlands • New Zealand • Norway • Peru • Philippines • Poland • Portugal • Puerto Rico • Qatar • Romania • Singapore • Spain • Sweden • Taiwan (Province of China) • Thailand • United Kingdom • United States

---

## 2.6 Hub_Onboarding_SupportedCountries_Entities → § Supported Countries — Corporates

**Eligibility – Supported Countries – Entity Clients**

Entities incorporated in these countries have **full access** (Asset Management + Platform):

Andorra • Anguilla • Antigua and Barbuda • Argentina • Armenia • Aruba • Australia • Austria • Azerbaijan • Bahamas • Bahrain • Barbados • Belgium • Bermuda • Bhutan • Bolivia • Bonaire / Sint Eustatius / Saba • Brazil • British Virgin Islands • Canada • Cayman Islands • Chile • Colombia • Costa Rica • Cyprus • Czech Republic • Denmark • Dominica • Ecuador • Egypt • El Salvador • Finland • France • Germany • Greece • Grenada • Guadeloupe • Guernsey • Hong Kong • India • Indonesia • Ireland • Isle of Man • Italy • Jamaica • Japan • Jersey • Jordan • Kuwait • Latvia • Liechtenstein • Lithuania • Luxembourg • Macao • Malaysia • Maldives • Malta • Martinique • Mexico • Monaco • Morocco • Netherlands • New Zealand • Norway • Oman • Paraguay • Peru • Poland • Portugal • Puerto Rico • Qatar • Romania • Saint Barthélemy • Saint Helena / Ascension / Tristan da Cunha • Saint Martin (French part) • Saint Pierre and Miquelon • San Marino • Saudi Arabia • Singapore • Sint Maarten (Dutch part) • Spain • Sri Lanka • St Kitts and Nevis • St Lucia • St Vincent and the Grenadines • Sweden • Switzerland • Taiwan (Province of China) • Thailand • Trinidad and Tobago • Turkey • Turks and Caicos Islands • United Arab Emirates • United Kingdom • Uruguay

---

## 2.7 Hub_Onboarding_Individuals_TypeformLogic → § Individuals (Typeform Logic)

**Onboarding – Individuals (Typeform Logic)**

Natural persons applying to use the platform fall into four categories:

### 1. Prohibited Countries

If a client selects a prohibited country, the application stops immediately.

No Sumsub link is sent.

*Displayed message:* “We’re sorry — we cannot onboard clients from this jurisdiction.”

---

### 2. Full Platform Access

Eligible clients receive an invitation email to start onboarding in Sumsub.

*Displayed message:* “Thank you — please check your email to begin onboarding.”

---

### 3. Asset Management Only (Funds Only)

Restricted clients can subscribe to funds but not use the trading platform.

- No Sumsub link is sent.
- NAV performs KYC instead of Stablehouse.*Displayed message:* “You are eligible to invest in our funds but cannot access the platform.”
---

### 4. Non-Qualified Clients

Clients selecting “None of the Above” for investor type see:

*Displayed message:* “We appreciate your interest but you must qualify as a High-Income, High-Net-Worth, or Sophisticated Investor to proceed.”

---

For context on the Typeform remediation project, refer to the internal Notion documentation.

---

## 2.8 Hub_Onboarding_Entities_TypeformLogic → § Entities (Typeform Logic)

**Onboarding – Entities (Typeform Logic)**

Entities are classified based on Compliance-defined country criteria.

### 1. Prohibited Countries

Entities registered in prohibited jurisdictions cannot proceed.

*Displayed message:* “We’re sorry — we cannot offer services to companies registered in this jurisdiction.”

---

### 2. Non-Restricted Countries

Entities in eligible jurisdictions may continue.

Process:

1. After Typeform completion, HubSpot automatically emails the onboarding form. 2. Workflow trigger sends instructions and link to begin onboarding.*Displayed message:* “Thank you — please check your email for your entity onboarding form.”

---

**Workflow Reference:** [HubSpot Workflow — Entities Onboarding](https://app-eu1.hubspot.com/workflows/46231866/platform/flow/1633525768/edit)

For Typeform remediation details, see the Notion project documentation.

---

*(End of Hub Section 2 — Onboarding & Eligibility V3-Clean 2025-10)*

