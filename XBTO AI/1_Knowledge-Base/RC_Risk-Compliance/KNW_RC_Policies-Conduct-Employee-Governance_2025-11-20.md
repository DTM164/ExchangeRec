## Reference Documents

**Related source documents** (available in [RC_Risk-Compliance](https://www.notion.so/xbto/RC_Risk-Compliance-2ad9a0d59e49811dab9deb0407221a6c)):

- REF_RC_BMA-Code-of-Practice
- REF_RC_BMA-Custody-Code-of-Practice
- REF_RC_BMA-Custody-Rules
- REF_RC_BMA-Cyber-Risk-Management
- REF_RC_BMA-Digital-Asset-Business-Act
- REF_RC_BMA-Investment-Business-Act
- REF_RC_BMA-Statement-of-Principles
- REF_RC_XBTO-Information-Security-Policy
- REF_RC_XBTO-Marketing-Compliance-Policy
**File-Type**: Knowledge Source

**Source-Type**: Primary Knowledge

**Last-Updated**: 2025-10-28

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

**Includes**:

- Code of Practice Obligations (https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing)
- Complaints Handling Policy (https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing)
- Dual Hatting Policy (https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing)
- Personal Account Dealing Policy (PO.COM.006) (https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing)
- Know Your Customer (KYC) Policy (https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing)
---

# POLICY: Code of Practice Obligations

**Version:**

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing

## 1. Code of Practice Obligations

### 1.1 Business control requirements — Liquidity

Stablehouse must have documented mechanisms in place to assess its liquidity needs, including sums required for trading and other client transaction types.

### 1.2 Hot and cold storage

A risk assessment must be completed for cold storage (offline) and hot storage (online). Factors for determining the best method of storage include, but may not be limited to, nature of the assets, the volume of transactions and speed at which transactions need to be completed, the ability to reverse transactions, and the risk tolerance of the Stablehouse clients.

### 1.3 Fraud detection and compliance standards

Stablehouse must develop a protocol for fraud detection and adherence to internal compliance requirements. This should include a detection system for identifying suspicious transactions as well as a procedure for reviewing suspicious transactions.

### 1.4 Personnel dedicated roles and responsibilities

Stablehouse must have established roles and responsibilities for custody operations and custody operational risk management that are formally documented and formally approved by the senior management team.

### 1.5 Insurability and other protections

Stablehouse must demonstrate that assets under custody carry appropriate insurance or other financial protections to cover or mitigate potential loss exposure.

### 1.6 Proof of Reserves (POR)

Section 18(3) of the Act requires that, "A ... [DAB] that has custody of one or more digital assets for one or more clients must maintain in its custody a sufficient amount of each type of digital asset in order to meet its obligations to clients." To fulfil this requirement, a Stablehouse must maintain adequate accounting and other relevant records and adequate systems and controls to accurately track ownership and quantity of client digital assets it has taken into custody.

Stablehouse must have adequate segregation of duties to protect the integrity of the record-keeping process and appropriate redundancy and business continuity processes, procedures and controls to be able to access records of client digital assets in custody at all times, including post-natural and other disasters.

### 1.7 Collusion Mitigation

Stablehouse must demonstrate a method for controlling the signing process that prevents a quorum of individuals from acting in bad faith and/or collusion. Collusion mitigation may be accomplished in any of the following ways including but not limited to:

- Controls including oversight or separation of duties that prevent a linear ability to create, approve, sign transactions and broadcast to distributed ledger networks;
- Distribution of signatories with differing incentives (e.g., client, custodian, third parties);
- Unknown identities of signatories among each other; and
- Rotation of signatories, signing times or signing locations.
The risk of collusion and other malicious acts must be addressed as part of recurring operational risk assessments.

### 1.8 Technology controls — custody safekeeping

One of the most important responsibilities of Stablehouse is the safekeeping of digital assets in its custody. Controls must be in place to ensure digital assets are securely created and stored. Additionally, uninterrupted availability of assets is another important requirement.

### 1.8.1 Seed generation

The secure creation of cryptographic keys and seeds requires two things to be secure: confidentiality and unguessable numbers. Confidentiality is required to ensure that the newly created keys or seeds are not read/copied by an unintended party. Un-guessable numbers are required to ensure the newly created key cannot be guessed or determined by an unintended party.

- The seed should be created using a compliant deterministic random bit generator. Stablehouse must create safeguards in the seed and subsequent key generation process that demonstrates resistance to supposition and potential bad actor collusion (note that secure non-deterministic key generation mechanisms may also be used).
- The seed must have, as a minimum, random sequence 256-bit entropy. The result must be at least a 256-bit entropy input that is encoded into a mnemonic 24-word phrase, as a minimum. DABs must then utilise a hashing function to generate a 512-bit value minimally (note that the 24-word phrase is considered the backup seed because it can be utilised to regenerate a seed).
- Stablehouse must, at a minimum, utilise three individuals to perform the process of creating entropy in the creation and production of the seed, with no single person ever possessing the entirety of the seed or backup mnemonic word phrase. When a single seed is produced for a signatory, the signatory must not be involved in the production of the public and private keys. None of the seed creators are permitted to participate in the act of cryptographically signing or having access to the systems that facilitate transactions.
### 1.8.2 Key pair generation

Stablehouse must demonstrate adherence to an industry-standard method of key generation. Key generation must be performed in a manner in which a revoked signatory does not have access to the backup seed or knowledge of the phrase used in its creation. All keys must be encrypted in a manner preventing a compromised signatory from recovering the seed.

### 1.8.3 Data sanitisation post seed and key generation

Secure deletion and destruction mechanisms must be in place to prevent unwanted artefacts from seed, key and wallet generation.

### 1.8.4 Seed and key management procedure

A procedure must be formally documented detailing security, redundancy, backup, availability and logical access controls. This must include as a minimum:

- Strong encryption and secure device storage are in place for client private keys that are not in use (i.e., client private keys stored in cold wallets);
- Stablehouse must, at all times, maintain logical access controls rendering it impossible to achieve a quorum of transaction signatures from keys stored in a single location;
- Stablehouse must demonstrate that once the mnemonic backup seed phrase has been generated, it is broken into at least two or more parts. Stablehouse must demonstrate that under no circumstances will a sufficient number of backup seed phrases that could be used to facilitate a transaction be stored in any single facility;
- Key and seed back-ups must be stored separately from the primary key and seed. Key and seed backups must be stored with strong encryption equal to or better than that used to protect the primary key. The seed and key backup must be protected by access controls to prevent unauthorised access; and
- For the storage of critical seeds, keys and key parts, Hardware Security Modules (HSM) that are Federal Information Processing Standard 140-2 certified are recommended as the most secure key storage mechanism. Note that HSMs can be physical or virtual devices.
### 1.8.5 Key access and compromise procedure

A formal documented procedure must be in place outlining the process to follow where a member of staff has had any access to keys or seeds. An audit trail must record every change of access including who performed the change. Stablehouse must document a key compromise procedure. An event triggering the procedure must include, but not be limited to, the compromise of the whole seed, a partial seed or a key derived from a seed. In such a situation, if the underlying seed is believed to be compromised, Stablehouse response procedure must include the mechanism for new wallet creation and asset migration. If it is determined by Stablehouse that a key is compromised, a risk event must be documented and investigated.

### 1.8.6 Key revocation procedure

Stablehouse must promulgate procedures for immediately revoking a signatory's access. Procedures must follow the standard protocol around removing user access without the need to create a new wallet. Internal audits to recertify access should be performed at least quarterly. Stablehouse must have a written procedure document that is followed for on/off-boarding. The procedure must outline every permission to grant/revoke for every role in the information system. In addition, all grant/revoke requests must be made via an authenticated communication channel (transmitted using an encrypted protocol).

### 1.8.7 Perpetual access

Stablehouse must demonstrate that it can provide clients with perpetual access to all assets in custody in the event Stablehouse ceases to operate or cannot fulfil its custody agreement. Any exceptions to this must be clearly defined as a service level agreement and communicated to the customer. This may include a formal disbursement or custody transfer process.

### 1.8.8 Account segregation

While keeping client assets separate from their own, Stablehouse may commingle client assets in order to benefit clients; however, proper accounting must be in place to accurately allocate each holding to the respective client. Where Stablehouse commingles client assets, it must document and implement measures to demonstrate that the level of security achieved is commensurate with an arrangement where every client has a one-to-one relationship with a given address.

### 1.8.9 Physical security and access standards for on-site cold storage

For on-site cold storage, a risk assessment must assess what assets are stored at each storage facility and what associated physical controls are required. Stablehouse must demonstrate that all storage facilities are equipped to an appropriate industry standard.

### 1.9 Technology controls — custody transaction handling and operations

### 1.9.1 Multi-signature authorisation

A documented procedure must be in place detailing the use of multiple signature authorisation. Stablehouse should use an M-of-N multi-signature standard with a minimum of three signatories required for a quorum signature standard for all transaction types. Where this is not possible, an appropriate mitigating authorisation control that uses the principle of multiple signatures must be used. Multi-signature authorisations must be audited on an annual basis.

### 1.9.2 Transaction authorisation requirements

A risk assessment of transaction types must be completed. This assessment must define appropriate transaction authorisation control requirements. Based on the assessment outcome, appropriate controls must be put in place. Decision approval evidence, including chain of custody, must be retained for review for five years.

### 1.9.3 Periodic transaction audit

Each quarter Stablehouse must draw a sample of transactions to be audited internally to ensure that internal processes are functioning as intended. Stablehouse must take remediation action as needed in the event faults are discovered. Integrity controls must be in place to ensure that records and audit trails cannot be changed.

- **Contractual Nature of Evidence:** The evidence required for each signatory to prove true in order to authorise a transaction must be contractually agreed upon by all signatories. In the event approval signing and transaction (Tx) signing are abstracted, Tx approvers must have access and appropriate expertise to evaluate required evidence prior to an authorised signing ceremony.
- **Proof of Evidence:** Each approver or signatory is required to provide proof of the evidence referenced for an authorisation.
- **Proof of Elapsed Time:** Each transaction and signature action associated with a transaction must have a specific time duration tracked against each option for any transaction where the conditions of the evidence are time-based.
- **Auditability:** DABs must store all evidence internally and must have it reviewed at multiple-levels within a transaction. A minimum of two separate individuals must perform reviews around a specific request. Evidence is collected based on a set checklist of necessary documentation based on the role the signatory is representing. Stablehouse must establish controls around the processes, which must be evaluated on a periodic basis and adjusted if necessary.
**Books and records:** Stablehouse must maintain a full audit trail of all user/admin actions. This includes specific information about each transaction, including but not limited to:

- Date and time of the transaction
- Transaction event type
- Jurisdiction of the client and relevant signatories
- Account balances and the value of the transaction
This audit log must be stored so that it is available for review by the Authority for at least five years.

### 1.10 Technology controls — audit

An annual IT audit plan must be developed and approved by the audit committee of the board or its equivalent. Audits may be carried out by a qualified internal audit resource or by qualified third parties.

### 1.10.1 Recurring audit requirements for digital assets

The following procedures must be subject to an audit every six months as a minimum frequency. Evidence of the audits must be documented and made available to the BMA upon request.

The bulleted list below details audit requirements that are referenced throughout this document and must be audited every six months as a minimum frequency:

- Key and seed generation and management processes
    consisting of:

    - Contractual nature of evidence — quarterly audits     - Proof of evidence — quarterly audits     - Proof of elapsed time — quarterly audits     - Completed transaction audit to ensure compliance of proof of evidence protocols

- Suspicious transaction handling
- Migration of storage devices (cold to hot storage)
- Proof of solvency random address
All audit records must be retained for at least five years in a manner that can be made available to the Authority upon request.

### Annex 1 — Glossary

**Address:** A cryptocurrency address is (usually) an encoded form of a public key from a wallet that can be used as the recipient of a transaction. In multi-signature schemes, an address may be an encoding of information, including several public keys and other information like a bitcoin Pay to Script Hash (P2SH) address.

**Cold storage:** A method of storing information that is not connected to the internet.

**Custodian:** A financial institution, including a DAB, charged with the custody of digital asset keys on behalf of clients. The custodian may have sole or partial control over the digital asset keys.

**Custody:** The protective care or guardianship of digital assets that are held or being transacted.

**Entropy:** Randomness or unpredictability within source code applied during generation of a cryptographic seed to ensure a seed cannot easily be recreated.

**Evidence:** The available body of facts or information indicating whether a belief or proposition is true or valid.

**Multi-signature:** An M-of-N method of transacting. This refers to needing a minimum number of signatures (M) out of the total available signatures on a wallet (N).

**Safekeeping:** The contractual responsibility of securing and preserving digital assets held in custody by a custodian.

**Seed:** A slice of entropy typically used to initialise a random number generator, pseudorandom number generator/deterministic random bit generator (PRNG/DRBG) or other crypto-system (e.g., hierarchical deterministic wallets, deterministic signatures).

**Signatory:** An individual tasked with providing one of the signatures in an M-of-N multi-signature scenario.

**Signature:** A cryptographic authorisation applied by a designated signatory in a transaction.

**Transaction:** An exchange or interaction specific to the digital assets in custody.

**Transaction type:** Classification of a transaction purpose and distinguishable by its purpose (e.g., “withdraw” versus “deposit” versus “fee”).

---

# POLICY: Complaints Handling Policy

**Version:** 1.0

**Jurisdiction:** BMA

**Owner:** Head of Legal

**Source:** https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing

## 1. Introduction

This Complaints Handling Policy (“Policy”) sets out the framework for complaints handling at XBTO Group (“XBTOG”) and its subsidiaries. The objective of this Policy is to ensure fair, transparent, and efficient resolution of customer complaints in compliance with the regulations of the Bermuda Monetary Authority (“BMA”).

## 2. Scope

This Policy applies to all customer complaints, including but not limited to:

- Service issues
- Transaction disputes
- Security and fraud concerns
- Compliance related matters
The scope of this Policy will also extend to any XBTOG subsidiary applying for regulatory permissions.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to Complaints Handling.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Head of Legal and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Definition of Complaint

A complaint is any expression of dissatisfaction, whether oral or written about the products of the subsidiaries of XBTOG, services, or staff that requires a response or resolution.

## 6. How to Lodge a Complaint

Customers can submit complaints through the following channels

*(Add specific channels if defined in the original source.)*

## 7. Complaints Handling Process

The subsidiaries of XBTOG will process complaints handling as follows:

*(Retain/insert full step-by-step process as per source; structure with numbered steps if available.)*

## 8. Escalation to the Relevant Regulatory Body

If a complaint remains unresolved, customers can escalate to the relevant regulatory body.

- Bermuda Monetary Authority
- Financial Services Regulatory Authority
If a complaint remains unresolved, customers can escalate to the BMA.

## 9. Record Keeping and Reporting

All complaints and their resolutions will be documented and retained for a minimum of five years, as per regulatory requirements.

## 10. Data Protection

All complaints will be handled confidentially, and customer data will be protected per Bermuda’s Personal Information Protection Act (PIPA) and applicable data privacy laws.

---

# POLICY: Dual Hatting Policy

**Version:** 1.0

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing

## 1. Introduction

To ensure transparency, proper oversight, and risk mitigation when individuals perform dual-hatted roles within the organization.

A dual-hatted role refers to a situation where a single individual holds two distinct positions or responsibilities within an organization, often simultaneously reporting to different departments or having different sets of duties.

## 2. Definition

A dual-hatted role exists when a single individual holds two or more roles or responsibilities within the organization, especially where those roles may span across independent functions (e.g., Risk and Compliance, Finance and Operations).

- **Independence and Conflicts:** Dual-hatting can create conflicts of interest, especially in risk, audit, or compliance functions where independence is critical.
- **Disclosure:** Any identified Dual-Hatting roles will be tracked by Compliance and Risk and disclosed to the Board.
## 3. Policy Requirements

- **Disclosure:** All dual-hatted roles must be disclosed to the Board and, where applicable, to regulatory authorities (e.g., Bermuda Monetary Authority).
- **Independence Safeguards:** Roles that require independence (e.g., Internal Audit, Compliance, Risk Management) must not be dual-hatted with operational or revenue-generating functions unless explicitly approved by the Board and regulators.
- **Board Approval:** Any proposed dual-hatted arrangement must be reviewed and approved by the Board, considering potential conflicts of interest, workload, and control effectiveness.
- **Segregation of Duties:** Where dual-hatting is permitted, compensating controls (e.g., secondary reviewers, oversight committees) must be implemented to preserve functional independence.
- **Documentation:** A record of the rationale, responsibilities, reporting lines, and oversight measures for all dual-hatted roles must be maintained and subject to periodic review.
- **Review Frequency:** Dual-hatted roles must be reviewed at least annually or upon significant changes in organizational structure or regulatory requirements.
## 4. Non-Compliance

Failure to comply with this policy may result in regulatory findings, conflicts of interest, or operational breakdowns and will be escalated to the Board.

---

# POLICY: Personal Account Dealing Policy (PO.COM.006)

**Version:**

**Jurisdiction:**

**Owner:** Head of Compliance

**Source:** https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing

## 1. Introduction

XBTO Global Ltd and its subsidiaries (“XBTO”) are committed to maintaining the appropriate and proportionate standards of ethical conduct in relation to Personal Account Dealing / Investing by its employees. As a vertically integrated digital assets business operating across exchange operations, custody, market making and asset management unique challenges are faced in relation to managing potential conflicts of interest and ensuring the integrity of our operations.

This Personal Account Dealing Policy (“Policy”) sets forth the standards XBTO employees follow when engaging in personal trading / investing of digital assets.

## 2. Policy Objectives

The purpose Policy is to:

- Mitigate the threat of conflicts of interest arising in relation to personal account dealing / investing.
- Facilitate alignment to regulations, laws and regulatory expectations.
- Provide employees of XBTO the necessary and clear guidelines to remain compliant with this Policy.
## 3. Related Documentation

- Conflicts of Interest Policy
- Coin Committee
## 4. Policy Owner & Reviews

This Policy is owned by the Head of Compliance and will be reviewed at minimum annually and updated accordingly.

The Risk Committee will review and approve this Policy on an annual basis.

## 5. Policy Exceptions

There are no exceptions to this Policy, in the event of a Policy breach disciplinary action will be taken which may lead to employment termination.

## 6. Policy Scope

- Tokens listed on the Stablehouse platform (see Annex 1)
- Tokens which XBTO is a market maker (See Annex 2)
- Tokens available on the OTC product (See Annex 3)
- The funds which are managed under the Asset Management business (See Annex 4)
## 7. The Coin Committee

The Coin Committee (“Committee”) at XBTO is the governance structure used to determine:

- Which Tokens are listed on the Stablehouse platform
- Tokens which XBTOI is a Designated Market Maker
- Tokens which XBTOI provides coverage as part of OTC product
Members of the Committee are prohibited from personal dealing / investing in any Token where listing is being considered by the Committee. In the scenario where a member of the committee has a significant holding of any proposed crypto-asset to list, this must be declared in advance.

Once a Token has been listed the guidance contained in this policy will apply.

## 8. Designated Market Marking

- All employees of XBTO that are involved in Designated Market Making must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
- All employees involved in the due diligence process of a project are prohibited from any personal dealing in that specific token
## 9. OTC Execution Services

- All employees of XBTO that provide OTC execution services must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
## 10. Asset Management

- All employees of XBTO that provide provision of Asset Management services to clients must conduct all virtual asset personal dealing through the XBTO platform
—-- END —--

## Policy Update Log

Log of changes to the policy along with a brief reason and approval date.

---

# POLICY: Know Your Customer (KYC) Policy

**Version:** 1.1

**Jurisdiction:**

**Owner:** Global Head of Compliance

**Source:** https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing

## 1. Introduction

This Know Your Customer (“KYC”) Policy (the “Policy”) outlines the customer onboarding requirements for XBTO Group (“XBTOG”) and should be read in conjunction with the XBTOG AML/CFT/PF Policy.

KYC and Customer Due Diligence are integral processes employed by XBTOG to mitigate the risks that its products and services could be abused for the purposes of Money Laundering (“ML”), Terrorist Financing (“TF”) and Proliferation Financing (“PF”).

While KYC and Customer Due Diligence serve distinct purposes, they are inherently interconnected to ensure compliance with jurisdictional Anti-Money Laundering (“AML”) regulations.

KYC is a broader regulatory framework that mandates the XBTOG subsidiaries to verify the identity of its customers prior to establishing a business relationship. It includes:

- Customer Identification
- Risk Assessment, and
- Monitoring to prevent money laundering, terrorist financing and proliferation financing.
Customer Due Diligence is the component of KYC that focuses and assesses the risk associated with a customer and ultimately determines the level of scrutiny to be applied to each customer, classifying them into risk categories (low, medium or high).

## 2. Scope

This Policy applies to all employees of XBTOG and its wholly owned subsidiaries. It has been designed to ensure implementation of appropriate risk-based measures for customer identification, due diligence and ongoing monitoring.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to KYC.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Global Head of Compliance and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Customer Identification Programme

XBTOG shall collect and verify sufficient customer information before establishing a business relationship. At minimum this will include:

- Full legal name
- Date of birth (for natural persons)
- Residential or business address
- Identification document
- Source of funds
- Legal person documents
The wholly owned subsidiaries may have different requirements and are individually listed in .

## 6. Customer Due Diligence

Customer Due Diligence measures are implemented based on the level of risk and generally categorized as follows:

- **Simplified Due Diligence (“SDD”)**
- **Standard Customer Due Diligence (“CDD”)**
- **Enhanced Due Diligence (“EDD”)**
XBTOG acknowledges that digital assets pose a higher risk from an AML/CFT/PF perspective and, as a result, will not apply SDD under any circumstances.

CDD will be applied to the majority of customers where there is no immediate indication of heightened risk.

EDD will be applied when a customer presents a higher risk of financial crime, i.e.

- Politically Exposed Person
- From a high risk jurisdiction
**EDD will involve**

- More in-depth identity verification, which extends to source of funds and source of wealth
- Periodic reviews performed at increased frequently
- Senior management approval for onboarding and continued business relationship
## 7. Ongoing Monitoring

On-going monitoring consists of:

- Transaction Monitoring
- On-going screening (sanctions, PEPs and adverse media)
- **Periodic Review cadence:**
    - High Risk = Every 12 months     - Medium Risk = Every two years     - Low Risk = Every three years

## 8. Suspicious Activity Reporting (SAR)

All employees are obligated to report to the Money Laundering Reporting Officer any suspicious activity. The MLRO will assess, and if necessary file a SAR with the respective national Financial Intelligence Unit.

## 9. Record Keeping

XBTOG shall maintain all customer identification records, transaction data and compliance reports for at least five years or as required by applicable law.

## 10. Compliance and Training

Employees shall undergo regular AML training to stay informed about regulatory changes, red flags and reporting obligations.

## Annex 1 — Wholly owned subsidiaries

### Stablehouse Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYC questionnaire.

### XBTO International Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYB/C questionnaire.

### XBTO Crypto Opportunities Fund SAC Ltd

Customers subscribing to XCOF Funds are obliged to follow the onboarding requirements of NAV.

---

## Reference Documents

**Related source documents** (available in [RC_Risk-Compliance](https://www.notion.so/xbto/RC_Risk-Compliance-2ad9a0d59e49811dab9deb0407221a6c)):

- REF_RC_BMA-Code-of-Practice
- REF_RC_BMA-Custody-Code-of-Practice
- REF_RC_BMA-Custody-Rules
- REF_RC_BMA-Cyber-Risk-Management
- REF_RC_BMA-Digital-Asset-Business-Act
- REF_RC_BMA-Investment-Business-Act
- REF_RC_BMA-Statement-of-Principles
- REF_RC_XBTO-Information-Security-Policy
- REF_RC_XBTO-Marketing-Compliance-Policy
**File-Type**: Knowledge Source

**Source-Type**: Primary Knowledge

**Last-Updated**: 2025-10-28

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

**Includes**:

- Code of Practice Obligations (https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing)
- Complaints Handling Policy (https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing)
- Dual Hatting Policy (https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing)
- Personal Account Dealing Policy (PO.COM.006) (https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing)
- Know Your Customer (KYC) Policy (https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing)
---

# POLICY: Code of Practice Obligations

**Version:**

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing

## 1. Code of Practice Obligations

### 1.1 Business control requirements — Liquidity

Stablehouse must have documented mechanisms in place to assess its liquidity needs, including sums required for trading and other client transaction types.

### 1.2 Hot and cold storage

A risk assessment must be completed for cold storage (offline) and hot storage (online). Factors for determining the best method of storage include, but may not be limited to, nature of the assets, the volume of transactions and speed at which transactions need to be completed, the ability to reverse transactions, and the risk tolerance of the Stablehouse clients.

### 1.3 Fraud detection and compliance standards

Stablehouse must develop a protocol for fraud detection and adherence to internal compliance requirements. This should include a detection system for identifying suspicious transactions as well as a procedure for reviewing suspicious transactions.

### 1.4 Personnel dedicated roles and responsibilities

Stablehouse must have established roles and responsibilities for custody operations and custody operational risk management that are formally documented and formally approved by the senior management team.

### 1.5 Insurability and other protections

Stablehouse must demonstrate that assets under custody carry appropriate insurance or other financial protections to cover or mitigate potential loss exposure.

### 1.6 Proof of Reserves (POR)

Section 18(3) of the Act requires that, "A ... [DAB] that has custody of one or more digital assets for one or more clients must maintain in its custody a sufficient amount of each type of digital asset in order to meet its obligations to clients." To fulfil this requirement, a Stablehouse must maintain adequate accounting and other relevant records and adequate systems and controls to accurately track ownership and quantity of client digital assets it has taken into custody.

Stablehouse must have adequate segregation of duties to protect the integrity of the record-keeping process and appropriate redundancy and business continuity processes, procedures and controls to be able to access records of client digital assets in custody at all times, including post-natural and other disasters.

### 1.7 Collusion Mitigation

Stablehouse must demonstrate a method for controlling the signing process that prevents a quorum of individuals from acting in bad faith and/or collusion. Collusion mitigation may be accomplished in any of the following ways including but not limited to:

- Controls including oversight or separation of duties that prevent a linear ability to create, approve, sign transactions and broadcast to distributed ledger networks;
- Distribution of signatories with differing incentives (e.g., client, custodian, third parties);
- Unknown identities of signatories among each other; and
- Rotation of signatories, signing times or signing locations.
The risk of collusion and other malicious acts must be addressed as part of recurring operational risk assessments.

### 1.8 Technology controls — custody safekeeping

One of the most important responsibilities of Stablehouse is the safekeeping of digital assets in its custody. Controls must be in place to ensure digital assets are securely created and stored. Additionally, uninterrupted availability of assets is another important requirement.

### 1.8.1 Seed generation

The secure creation of cryptographic keys and seeds requires two things to be secure: confidentiality and unguessable numbers. Confidentiality is required to ensure that the newly created keys or seeds are not read/copied by an unintended party. Un-guessable numbers are required to ensure the newly created key cannot be guessed or determined by an unintended party.

- The seed should be created using a compliant deterministic random bit generator. Stablehouse must create safeguards in the seed and subsequent key generation process that demonstrates resistance to supposition and potential bad actor collusion (note that secure non-deterministic key generation mechanisms may also be used).
- The seed must have, as a minimum, random sequence 256-bit entropy. The result must be at least a 256-bit entropy input that is encoded into a mnemonic 24-word phrase, as a minimum. DABs must then utilise a hashing function to generate a 512-bit value minimally (note that the 24-word phrase is considered the backup seed because it can be utilised to regenerate a seed).
- Stablehouse must, at a minimum, utilise three individuals to perform the process of creating entropy in the creation and production of the seed, with no single person ever possessing the entirety of the seed or backup mnemonic word phrase. When a single seed is produced for a signatory, the signatory must not be involved in the production of the public and private keys. None of the seed creators are permitted to participate in the act of cryptographically signing or having access to the systems that facilitate transactions.
### 1.8.2 Key pair generation

Stablehouse must demonstrate adherence to an industry-standard method of key generation. Key generation must be performed in a manner in which a revoked signatory does not have access to the backup seed or knowledge of the phrase used in its creation. All keys must be encrypted in a manner preventing a compromised signatory from recovering the seed.

### 1.8.3 Data sanitisation post seed and key generation

Secure deletion and destruction mechanisms must be in place to prevent unwanted artefacts from seed, key and wallet generation.

### 1.8.4 Seed and key management procedure

A procedure must be formally documented detailing security, redundancy, backup, availability and logical access controls. This must include as a minimum:

- Strong encryption and secure device storage are in place for client private keys that are not in use (i.e., client private keys stored in cold wallets);
- Stablehouse must, at all times, maintain logical access controls rendering it impossible to achieve a quorum of transaction signatures from keys stored in a single location;
- Stablehouse must demonstrate that once the mnemonic backup seed phrase has been generated, it is broken into at least two or more parts. Stablehouse must demonstrate that under no circumstances will a sufficient number of backup seed phrases that could be used to facilitate a transaction be stored in any single facility;
- Key and seed back-ups must be stored separately from the primary key and seed. Key and seed backups must be stored with strong encryption equal to or better than that used to protect the primary key. The seed and key backup must be protected by access controls to prevent unauthorised access; and
- For the storage of critical seeds, keys and key parts, Hardware Security Modules (HSM) that are Federal Information Processing Standard 140-2 certified are recommended as the most secure key storage mechanism. Note that HSMs can be physical or virtual devices.
### 1.8.5 Key access and compromise procedure

A formal documented procedure must be in place outlining the process to follow where a member of staff has had any access to keys or seeds. An audit trail must record every change of access including who performed the change. Stablehouse must document a key compromise procedure. An event triggering the procedure must include, but not be limited to, the compromise of the whole seed, a partial seed or a key derived from a seed. In such a situation, if the underlying seed is believed to be compromised, Stablehouse response procedure must include the mechanism for new wallet creation and asset migration. If it is determined by Stablehouse that a key is compromised, a risk event must be documented and investigated.

### 1.8.6 Key revocation procedure

Stablehouse must promulgate procedures for immediately revoking a signatory's access. Procedures must follow the standard protocol around removing user access without the need to create a new wallet. Internal audits to recertify access should be performed at least quarterly. Stablehouse must have a written procedure document that is followed for on/off-boarding. The procedure must outline every permission to grant/revoke for every role in the information system. In addition, all grant/revoke requests must be made via an authenticated communication channel (transmitted using an encrypted protocol).

### 1.8.7 Perpetual access

Stablehouse must demonstrate that it can provide clients with perpetual access to all assets in custody in the event Stablehouse ceases to operate or cannot fulfil its custody agreement. Any exceptions to this must be clearly defined as a service level agreement and communicated to the customer. This may include a formal disbursement or custody transfer process.

### 1.8.8 Account segregation

While keeping client assets separate from their own, Stablehouse may commingle client assets in order to benefit clients; however, proper accounting must be in place to accurately allocate each holding to the respective client. Where Stablehouse commingles client assets, it must document and implement measures to demonstrate that the level of security achieved is commensurate with an arrangement where every client has a one-to-one relationship with a given address.

### 1.8.9 Physical security and access standards for on-site cold storage

For on-site cold storage, a risk assessment must assess what assets are stored at each storage facility and what associated physical controls are required. Stablehouse must demonstrate that all storage facilities are equipped to an appropriate industry standard.

### 1.9 Technology controls — custody transaction handling and operations

### 1.9.1 Multi-signature authorisation

A documented procedure must be in place detailing the use of multiple signature authorisation. Stablehouse should use an M-of-N multi-signature standard with a minimum of three signatories required for a quorum signature standard for all transaction types. Where this is not possible, an appropriate mitigating authorisation control that uses the principle of multiple signatures must be used. Multi-signature authorisations must be audited on an annual basis.

### 1.9.2 Transaction authorisation requirements

A risk assessment of transaction types must be completed. This assessment must define appropriate transaction authorisation control requirements. Based on the assessment outcome, appropriate controls must be put in place. Decision approval evidence, including chain of custody, must be retained for review for five years.

### 1.9.3 Periodic transaction audit

Each quarter Stablehouse must draw a sample of transactions to be audited internally to ensure that internal processes are functioning as intended. Stablehouse must take remediation action as needed in the event faults are discovered. Integrity controls must be in place to ensure that records and audit trails cannot be changed.

- **Contractual Nature of Evidence:** The evidence required for each signatory to prove true in order to authorise a transaction must be contractually agreed upon by all signatories. In the event approval signing and transaction (Tx) signing are abstracted, Tx approvers must have access and appropriate expertise to evaluate required evidence prior to an authorised signing ceremony.
- **Proof of Evidence:** Each approver or signatory is required to provide proof of the evidence referenced for an authorisation.
- **Proof of Elapsed Time:** Each transaction and signature action associated with a transaction must have a specific time duration tracked against each option for any transaction where the conditions of the evidence are time-based.
- **Auditability:** DABs must store all evidence internally and must have it reviewed at multiple-levels within a transaction. A minimum of two separate individuals must perform reviews around a specific request. Evidence is collected based on a set checklist of necessary documentation based on the role the signatory is representing. Stablehouse must establish controls around the processes, which must be evaluated on a periodic basis and adjusted if necessary.
**Books and records:** Stablehouse must maintain a full audit trail of all user/admin actions. This includes specific information about each transaction, including but not limited to:

- Date and time of the transaction
- Transaction event type
- Jurisdiction of the client and relevant signatories
- Account balances and the value of the transaction
This audit log must be stored so that it is available for review by the Authority for at least five years.

### 1.10 Technology controls — audit

An annual IT audit plan must be developed and approved by the audit committee of the board or its equivalent. Audits may be carried out by a qualified internal audit resource or by qualified third parties.

### 1.10.1 Recurring audit requirements for digital assets

The following procedures must be subject to an audit every six months as a minimum frequency. Evidence of the audits must be documented and made available to the BMA upon request.

The bulleted list below details audit requirements that are referenced throughout this document and must be audited every six months as a minimum frequency:

- Key and seed generation and management processes
    consisting of:

    - Contractual nature of evidence — quarterly audits     - Proof of evidence — quarterly audits     - Proof of elapsed time — quarterly audits     - Completed transaction audit to ensure compliance of proof of evidence protocols

- Suspicious transaction handling
- Migration of storage devices (cold to hot storage)
- Proof of solvency random address
All audit records must be retained for at least five years in a manner that can be made available to the Authority upon request.

### Annex 1 — Glossary

**Address:** A cryptocurrency address is (usually) an encoded form of a public key from a wallet that can be used as the recipient of a transaction. In multi-signature schemes, an address may be an encoding of information, including several public keys and other information like a bitcoin Pay to Script Hash (P2SH) address.

**Cold storage:** A method of storing information that is not connected to the internet.

**Custodian:** A financial institution, including a DAB, charged with the custody of digital asset keys on behalf of clients. The custodian may have sole or partial control over the digital asset keys.

**Custody:** The protective care or guardianship of digital assets that are held or being transacted.

**Entropy:** Randomness or unpredictability within source code applied during generation of a cryptographic seed to ensure a seed cannot easily be recreated.

**Evidence:** The available body of facts or information indicating whether a belief or proposition is true or valid.

**Multi-signature:** An M-of-N method of transacting. This refers to needing a minimum number of signatures (M) out of the total available signatures on a wallet (N).

**Safekeeping:** The contractual responsibility of securing and preserving digital assets held in custody by a custodian.

**Seed:** A slice of entropy typically used to initialise a random number generator, pseudorandom number generator/deterministic random bit generator (PRNG/DRBG) or other crypto-system (e.g., hierarchical deterministic wallets, deterministic signatures).

**Signatory:** An individual tasked with providing one of the signatures in an M-of-N multi-signature scenario.

**Signature:** A cryptographic authorisation applied by a designated signatory in a transaction.

**Transaction:** An exchange or interaction specific to the digital assets in custody.

**Transaction type:** Classification of a transaction purpose and distinguishable by its purpose (e.g., “withdraw” versus “deposit” versus “fee”).

---

# POLICY: Complaints Handling Policy

**Version:** 1.0

**Jurisdiction:** BMA

**Owner:** Head of Legal

**Source:** https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing

## 1. Introduction

This Complaints Handling Policy (“Policy”) sets out the framework for complaints handling at XBTO Group (“XBTOG”) and its subsidiaries. The objective of this Policy is to ensure fair, transparent, and efficient resolution of customer complaints in compliance with the regulations of the Bermuda Monetary Authority (“BMA”).

## 2. Scope

This Policy applies to all customer complaints, including but not limited to:

- Service issues
- Transaction disputes
- Security and fraud concerns
- Compliance related matters
The scope of this Policy will also extend to any XBTOG subsidiary applying for regulatory permissions.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to Complaints Handling.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Head of Legal and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Definition of Complaint

A complaint is any expression of dissatisfaction, whether oral or written about the products of the subsidiaries of XBTOG, services, or staff that requires a response or resolution.

## 6. How to Lodge a Complaint

Customers can submit complaints through the following channels

*(Add specific channels if defined in the original source.)*

## 7. Complaints Handling Process

The subsidiaries of XBTOG will process complaints handling as follows:

*(Retain/insert full step-by-step process as per source; structure with numbered steps if available.)*

## 8. Escalation to the Relevant Regulatory Body

If a complaint remains unresolved, customers can escalate to the relevant regulatory body.

- Bermuda Monetary Authority
- Financial Services Regulatory Authority
If a complaint remains unresolved, customers can escalate to the BMA.

## 9. Record Keeping and Reporting

All complaints and their resolutions will be documented and retained for a minimum of five years, as per regulatory requirements.

## 10. Data Protection

All complaints will be handled confidentially, and customer data will be protected per Bermuda’s Personal Information Protection Act (PIPA) and applicable data privacy laws.

---

# POLICY: Dual Hatting Policy

**Version:** 1.0

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing

## 1. Introduction

To ensure transparency, proper oversight, and risk mitigation when individuals perform dual-hatted roles within the organization.

A dual-hatted role refers to a situation where a single individual holds two distinct positions or responsibilities within an organization, often simultaneously reporting to different departments or having different sets of duties.

## 2. Definition

A dual-hatted role exists when a single individual holds two or more roles or responsibilities within the organization, especially where those roles may span across independent functions (e.g., Risk and Compliance, Finance and Operations).

- **Independence and Conflicts:** Dual-hatting can create conflicts of interest, especially in risk, audit, or compliance functions where independence is critical.
- **Disclosure:** Any identified Dual-Hatting roles will be tracked by Compliance and Risk and disclosed to the Board.
## 3. Policy Requirements

- **Disclosure:** All dual-hatted roles must be disclosed to the Board and, where applicable, to regulatory authorities (e.g., Bermuda Monetary Authority).
- **Independence Safeguards:** Roles that require independence (e.g., Internal Audit, Compliance, Risk Management) must not be dual-hatted with operational or revenue-generating functions unless explicitly approved by the Board and regulators.
- **Board Approval:** Any proposed dual-hatted arrangement must be reviewed and approved by the Board, considering potential conflicts of interest, workload, and control effectiveness.
- **Segregation of Duties:** Where dual-hatting is permitted, compensating controls (e.g., secondary reviewers, oversight committees) must be implemented to preserve functional independence.
- **Documentation:** A record of the rationale, responsibilities, reporting lines, and oversight measures for all dual-hatted roles must be maintained and subject to periodic review.
- **Review Frequency:** Dual-hatted roles must be reviewed at least annually or upon significant changes in organizational structure or regulatory requirements.
## 4. Non-Compliance

Failure to comply with this policy may result in regulatory findings, conflicts of interest, or operational breakdowns and will be escalated to the Board.

---

# POLICY: Personal Account Dealing Policy (PO.COM.006)

**Version:**

**Jurisdiction:**

**Owner:** Head of Compliance

**Source:** https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing

## 1. Introduction

XBTO Global Ltd and its subsidiaries (“XBTO”) are committed to maintaining the appropriate and proportionate standards of ethical conduct in relation to Personal Account Dealing / Investing by its employees. As a vertically integrated digital assets business operating across exchange operations, custody, market making and asset management unique challenges are faced in relation to managing potential conflicts of interest and ensuring the integrity of our operations.

This Personal Account Dealing Policy (“Policy”) sets forth the standards XBTO employees follow when engaging in personal trading / investing of digital assets.

## 2. Policy Objectives

The purpose Policy is to:

- Mitigate the threat of conflicts of interest arising in relation to personal account dealing / investing.
- Facilitate alignment to regulations, laws and regulatory expectations.
- Provide employees of XBTO the necessary and clear guidelines to remain compliant with this Policy.
## 3. Related Documentation

- Conflicts of Interest Policy
- Coin Committee
## 4. Policy Owner & Reviews

This Policy is owned by the Head of Compliance and will be reviewed at minimum annually and updated accordingly.

The Risk Committee will review and approve this Policy on an annual basis.

## 5. Policy Exceptions

There are no exceptions to this Policy, in the event of a Policy breach disciplinary action will be taken which may lead to employment termination.

## 6. Policy Scope

- Tokens listed on the Stablehouse platform (see Annex 1)
- Tokens which XBTO is a market maker (See Annex 2)
- Tokens available on the OTC product (See Annex 3)
- The funds which are managed under the Asset Management business (See Annex 4)
## 7. The Coin Committee

The Coin Committee (“Committee”) at XBTO is the governance structure used to determine:

- Which Tokens are listed on the Stablehouse platform
- Tokens which XBTOI is a Designated Market Maker
- Tokens which XBTOI provides coverage as part of OTC product
Members of the Committee are prohibited from personal dealing / investing in any Token where listing is being considered by the Committee. In the scenario where a member of the committee has a significant holding of any proposed crypto-asset to list, this must be declared in advance.

Once a Token has been listed the guidance contained in this policy will apply.

## 8. Designated Market Marking

- All employees of XBTO that are involved in Designated Market Making must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
- All employees involved in the due diligence process of a project are prohibited from any personal dealing in that specific token
## 9. OTC Execution Services

- All employees of XBTO that provide OTC execution services must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
## 10. Asset Management

- All employees of XBTO that provide provision of Asset Management services to clients must conduct all virtual asset personal dealing through the XBTO platform
—-- END —--

## Policy Update Log

Log of changes to the policy along with a brief reason and approval date.

---

# POLICY: Know Your Customer (KYC) Policy

**Version:** 1.1

**Jurisdiction:**

**Owner:** Global Head of Compliance

**Source:** https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing

## 1. Introduction

This Know Your Customer (“KYC”) Policy (the “Policy”) outlines the customer onboarding requirements for XBTO Group (“XBTOG”) and should be read in conjunction with the XBTOG AML/CFT/PF Policy.

KYC and Customer Due Diligence are integral processes employed by XBTOG to mitigate the risks that its products and services could be abused for the purposes of Money Laundering (“ML”), Terrorist Financing (“TF”) and Proliferation Financing (“PF”).

While KYC and Customer Due Diligence serve distinct purposes, they are inherently interconnected to ensure compliance with jurisdictional Anti-Money Laundering (“AML”) regulations.

KYC is a broader regulatory framework that mandates the XBTOG subsidiaries to verify the identity of its customers prior to establishing a business relationship. It includes:

- Customer Identification
- Risk Assessment, and
- Monitoring to prevent money laundering, terrorist financing and proliferation financing.
Customer Due Diligence is the component of KYC that focuses and assesses the risk associated with a customer and ultimately determines the level of scrutiny to be applied to each customer, classifying them into risk categories (low, medium or high).

## 2. Scope

This Policy applies to all employees of XBTOG and its wholly owned subsidiaries. It has been designed to ensure implementation of appropriate risk-based measures for customer identification, due diligence and ongoing monitoring.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to KYC.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Global Head of Compliance and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Customer Identification Programme

XBTOG shall collect and verify sufficient customer information before establishing a business relationship. At minimum this will include:

- Full legal name
- Date of birth (for natural persons)
- Residential or business address
- Identification document
- Source of funds
- Legal person documents
The wholly owned subsidiaries may have different requirements and are individually listed in .

## 6. Customer Due Diligence

Customer Due Diligence measures are implemented based on the level of risk and generally categorized as follows:

- **Simplified Due Diligence (“SDD”)**
- **Standard Customer Due Diligence (“CDD”)**
- **Enhanced Due Diligence (“EDD”)**
XBTOG acknowledges that digital assets pose a higher risk from an AML/CFT/PF perspective and, as a result, will not apply SDD under any circumstances.

CDD will be applied to the majority of customers where there is no immediate indication of heightened risk.

EDD will be applied when a customer presents a higher risk of financial crime, i.e.

- Politically Exposed Person
- From a high risk jurisdiction
**EDD will involve**

- More in-depth identity verification, which extends to source of funds and source of wealth
- Periodic reviews performed at increased frequently
- Senior management approval for onboarding and continued business relationship
## 7. Ongoing Monitoring

On-going monitoring consists of:

- Transaction Monitoring
- On-going screening (sanctions, PEPs and adverse media)
- **Periodic Review cadence:**
    - High Risk = Every 12 months     - Medium Risk = Every two years     - Low Risk = Every three years

## 8. Suspicious Activity Reporting (SAR)

All employees are obligated to report to the Money Laundering Reporting Officer any suspicious activity. The MLRO will assess, and if necessary file a SAR with the respective national Financial Intelligence Unit.

## 9. Record Keeping

XBTOG shall maintain all customer identification records, transaction data and compliance reports for at least five years or as required by applicable law.

## 10. Compliance and Training

Employees shall undergo regular AML training to stay informed about regulatory changes, red flags and reporting obligations.

## Annex 1 — Wholly owned subsidiaries

### Stablehouse Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYC questionnaire.

### XBTO International Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYB/C questionnaire.

### XBTO Crypto Opportunities Fund SAC Ltd

Customers subscribing to XCOF Funds are obliged to follow the onboarding requirements of NAV.

---

**File-Type**: Knowledge Source

**Source-Type**: Primary Knowledge

**Last-Updated**: 2025-10-28

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

**Includes**:

- Code of Practice Obligations (https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing)
- Complaints Handling Policy (https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing)
- Dual Hatting Policy (https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing)
- Personal Account Dealing Policy (PO.COM.006) (https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing)
- Know Your Customer (KYC) Policy (https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing)
---

# POLICY: Code of Practice Obligations

**Version:**

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit?usp=sharing

## 1. Code of Practice Obligations

### 1.1 Business control requirements — Liquidity

Stablehouse must have documented mechanisms in place to assess its liquidity needs, including sums required for trading and other client transaction types.

### 1.2 Hot and cold storage

A risk assessment must be completed for cold storage (offline) and hot storage (online). Factors for determining the best method of storage include, but may not be limited to, nature of the assets, the volume of transactions and speed at which transactions need to be completed, the ability to reverse transactions, and the risk tolerance of the Stablehouse clients.

### 1.3 Fraud detection and compliance standards

Stablehouse must develop a protocol for fraud detection and adherence to internal compliance requirements. This should include a detection system for identifying suspicious transactions as well as a procedure for reviewing suspicious transactions.

### 1.4 Personnel dedicated roles and responsibilities

Stablehouse must have established roles and responsibilities for custody operations and custody operational risk management that are formally documented and formally approved by the senior management team.

### 1.5 Insurability and other protections

Stablehouse must demonstrate that assets under custody carry appropriate insurance or other financial protections to cover or mitigate potential loss exposure.

### 1.6 Proof of Reserves (POR)

Section 18(3) of the Act requires that, "A ... [DAB] that has custody of one or more digital assets for one or more clients must maintain in its custody a sufficient amount of each type of digital asset in order to meet its obligations to clients." To fulfil this requirement, a Stablehouse must maintain adequate accounting and other relevant records and adequate systems and controls to accurately track ownership and quantity of client digital assets it has taken into custody.

Stablehouse must have adequate segregation of duties to protect the integrity of the record-keeping process and appropriate redundancy and business continuity processes, procedures and controls to be able to access records of client digital assets in custody at all times, including post-natural and other disasters.

### 1.7 Collusion Mitigation

Stablehouse must demonstrate a method for controlling the signing process that prevents a quorum of individuals from acting in bad faith and/or collusion. Collusion mitigation may be accomplished in any of the following ways including but not limited to:

- Controls including oversight or separation of duties that prevent a linear ability to create, approve, sign transactions and broadcast to distributed ledger networks;
- Distribution of signatories with differing incentives (e.g., client, custodian, third parties);
- Unknown identities of signatories among each other; and
- Rotation of signatories, signing times or signing locations.
The risk of collusion and other malicious acts must be addressed as part of recurring operational risk assessments.

### 1.8 Technology controls — custody safekeeping

One of the most important responsibilities of Stablehouse is the safekeeping of digital assets in its custody. Controls must be in place to ensure digital assets are securely created and stored. Additionally, uninterrupted availability of assets is another important requirement.

### 1.8.1 Seed generation

The secure creation of cryptographic keys and seeds requires two things to be secure: confidentiality and unguessable numbers. Confidentiality is required to ensure that the newly created keys or seeds are not read/copied by an unintended party. Un-guessable numbers are required to ensure the newly created key cannot be guessed or determined by an unintended party.

- The seed should be created using a compliant deterministic random bit generator. Stablehouse must create safeguards in the seed and subsequent key generation process that demonstrates resistance to supposition and potential bad actor collusion (note that secure non-deterministic key generation mechanisms may also be used).
- The seed must have, as a minimum, random sequence 256-bit entropy. The result must be at least a 256-bit entropy input that is encoded into a mnemonic 24-word phrase, as a minimum. DABs must then utilise a hashing function to generate a 512-bit value minimally (note that the 24-word phrase is considered the backup seed because it can be utilised to regenerate a seed).
- Stablehouse must, at a minimum, utilise three individuals to perform the process of creating entropy in the creation and production of the seed, with no single person ever possessing the entirety of the seed or backup mnemonic word phrase. When a single seed is produced for a signatory, the signatory must not be involved in the production of the public and private keys. None of the seed creators are permitted to participate in the act of cryptographically signing or having access to the systems that facilitate transactions.
### 1.8.2 Key pair generation

Stablehouse must demonstrate adherence to an industry-standard method of key generation. Key generation must be performed in a manner in which a revoked signatory does not have access to the backup seed or knowledge of the phrase used in its creation. All keys must be encrypted in a manner preventing a compromised signatory from recovering the seed.

### 1.8.3 Data sanitisation post seed and key generation

Secure deletion and destruction mechanisms must be in place to prevent unwanted artefacts from seed, key and wallet generation.

### 1.8.4 Seed and key management procedure

A procedure must be formally documented detailing security, redundancy, backup, availability and logical access controls. This must include as a minimum:

- Strong encryption and secure device storage are in place for client private keys that are not in use (i.e., client private keys stored in cold wallets);
- Stablehouse must, at all times, maintain logical access controls rendering it impossible to achieve a quorum of transaction signatures from keys stored in a single location;
- Stablehouse must demonstrate that once the mnemonic backup seed phrase has been generated, it is broken into at least two or more parts. Stablehouse must demonstrate that under no circumstances will a sufficient number of backup seed phrases that could be used to facilitate a transaction be stored in any single facility;
- Key and seed back-ups must be stored separately from the primary key and seed. Key and seed backups must be stored with strong encryption equal to or better than that used to protect the primary key. The seed and key backup must be protected by access controls to prevent unauthorised access; and
- For the storage of critical seeds, keys and key parts, Hardware Security Modules (HSM) that are Federal Information Processing Standard 140-2 certified are recommended as the most secure key storage mechanism. Note that HSMs can be physical or virtual devices.
### 1.8.5 Key access and compromise procedure

A formal documented procedure must be in place outlining the process to follow where a member of staff has had any access to keys or seeds. An audit trail must record every change of access including who performed the change. Stablehouse must document a key compromise procedure. An event triggering the procedure must include, but not be limited to, the compromise of the whole seed, a partial seed or a key derived from a seed. In such a situation, if the underlying seed is believed to be compromised, Stablehouse response procedure must include the mechanism for new wallet creation and asset migration. If it is determined by Stablehouse that a key is compromised, a risk event must be documented and investigated.

### 1.8.6 Key revocation procedure

Stablehouse must promulgate procedures for immediately revoking a signatory's access. Procedures must follow the standard protocol around removing user access without the need to create a new wallet. Internal audits to recertify access should be performed at least quarterly. Stablehouse must have a written procedure document that is followed for on/off-boarding. The procedure must outline every permission to grant/revoke for every role in the information system. In addition, all grant/revoke requests must be made via an authenticated communication channel (transmitted using an encrypted protocol).

### 1.8.7 Perpetual access

Stablehouse must demonstrate that it can provide clients with perpetual access to all assets in custody in the event Stablehouse ceases to operate or cannot fulfil its custody agreement. Any exceptions to this must be clearly defined as a service level agreement and communicated to the customer. This may include a formal disbursement or custody transfer process.

### 1.8.8 Account segregation

While keeping client assets separate from their own, Stablehouse may commingle client assets in order to benefit clients; however, proper accounting must be in place to accurately allocate each holding to the respective client. Where Stablehouse commingles client assets, it must document and implement measures to demonstrate that the level of security achieved is commensurate with an arrangement where every client has a one-to-one relationship with a given address.

### 1.8.9 Physical security and access standards for on-site cold storage

For on-site cold storage, a risk assessment must assess what assets are stored at each storage facility and what associated physical controls are required. Stablehouse must demonstrate that all storage facilities are equipped to an appropriate industry standard.

### 1.9 Technology controls — custody transaction handling and operations

### 1.9.1 Multi-signature authorisation

A documented procedure must be in place detailing the use of multiple signature authorisation. Stablehouse should use an M-of-N multi-signature standard with a minimum of three signatories required for a quorum signature standard for all transaction types. Where this is not possible, an appropriate mitigating authorisation control that uses the principle of multiple signatures must be used. Multi-signature authorisations must be audited on an annual basis.

### 1.9.2 Transaction authorisation requirements

A risk assessment of transaction types must be completed. This assessment must define appropriate transaction authorisation control requirements. Based on the assessment outcome, appropriate controls must be put in place. Decision approval evidence, including chain of custody, must be retained for review for five years.

### 1.9.3 Periodic transaction audit

Each quarter Stablehouse must draw a sample of transactions to be audited internally to ensure that internal processes are functioning as intended. Stablehouse must take remediation action as needed in the event faults are discovered. Integrity controls must be in place to ensure that records and audit trails cannot be changed.

- **Contractual Nature of Evidence:** The evidence required for each signatory to prove true in order to authorise a transaction must be contractually agreed upon by all signatories. In the event approval signing and transaction (Tx) signing are abstracted, Tx approvers must have access and appropriate expertise to evaluate required evidence prior to an authorised signing ceremony.
- **Proof of Evidence:** Each approver or signatory is required to provide proof of the evidence referenced for an authorisation.
- **Proof of Elapsed Time:** Each transaction and signature action associated with a transaction must have a specific time duration tracked against each option for any transaction where the conditions of the evidence are time-based.
- **Auditability:** DABs must store all evidence internally and must have it reviewed at multiple-levels within a transaction. A minimum of two separate individuals must perform reviews around a specific request. Evidence is collected based on a set checklist of necessary documentation based on the role the signatory is representing. Stablehouse must establish controls around the processes, which must be evaluated on a periodic basis and adjusted if necessary.
**Books and records:** Stablehouse must maintain a full audit trail of all user/admin actions. This includes specific information about each transaction, including but not limited to:

- Date and time of the transaction
- Transaction event type
- Jurisdiction of the client and relevant signatories
- Account balances and the value of the transaction
This audit log must be stored so that it is available for review by the Authority for at least five years.

### 1.10 Technology controls — audit

An annual IT audit plan must be developed and approved by the audit committee of the board or its equivalent. Audits may be carried out by a qualified internal audit resource or by qualified third parties.

### 1.10.1 Recurring audit requirements for digital assets

The following procedures must be subject to an audit every six months as a minimum frequency. Evidence of the audits must be documented and made available to the BMA upon request.

The bulleted list below details audit requirements that are referenced throughout this document and must be audited every six months as a minimum frequency:

- Key and seed generation and management processes
    consisting of:

    - Contractual nature of evidence — quarterly audits     - Proof of evidence — quarterly audits     - Proof of elapsed time — quarterly audits     - Completed transaction audit to ensure compliance of proof of evidence protocols

- Suspicious transaction handling
- Migration of storage devices (cold to hot storage)
- Proof of solvency random address
All audit records must be retained for at least five years in a manner that can be made available to the Authority upon request.

### Annex 1 — Glossary

**Address:** A cryptocurrency address is (usually) an encoded form of a public key from a wallet that can be used as the recipient of a transaction. In multi-signature schemes, an address may be an encoding of information, including several public keys and other information like a bitcoin Pay to Script Hash (P2SH) address.

**Cold storage:** A method of storing information that is not connected to the internet.

**Custodian:** A financial institution, including a DAB, charged with the custody of digital asset keys on behalf of clients. The custodian may have sole or partial control over the digital asset keys.

**Custody:** The protective care or guardianship of digital assets that are held or being transacted.

**Entropy:** Randomness or unpredictability within source code applied during generation of a cryptographic seed to ensure a seed cannot easily be recreated.

**Evidence:** The available body of facts or information indicating whether a belief or proposition is true or valid.

**Multi-signature:** An M-of-N method of transacting. This refers to needing a minimum number of signatures (M) out of the total available signatures on a wallet (N).

**Safekeeping:** The contractual responsibility of securing and preserving digital assets held in custody by a custodian.

**Seed:** A slice of entropy typically used to initialise a random number generator, pseudorandom number generator/deterministic random bit generator (PRNG/DRBG) or other crypto-system (e.g., hierarchical deterministic wallets, deterministic signatures).

**Signatory:** An individual tasked with providing one of the signatures in an M-of-N multi-signature scenario.

**Signature:** A cryptographic authorisation applied by a designated signatory in a transaction.

**Transaction:** An exchange or interaction specific to the digital assets in custody.

**Transaction type:** Classification of a transaction purpose and distinguishable by its purpose (e.g., “withdraw” versus “deposit” versus “fee”).

---

# POLICY: Complaints Handling Policy

**Version:** 1.0

**Jurisdiction:** BMA

**Owner:** Head of Legal

**Source:** https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing

## 1. Introduction

This Complaints Handling Policy (“Policy”) sets out the framework for complaints handling at XBTO Group (“XBTOG”) and its subsidiaries. The objective of this Policy is to ensure fair, transparent, and efficient resolution of customer complaints in compliance with the regulations of the Bermuda Monetary Authority (“BMA”).

## 2. Scope

This Policy applies to all customer complaints, including but not limited to:

- Service issues
- Transaction disputes
- Security and fraud concerns
- Compliance related matters
The scope of this Policy will also extend to any XBTOG subsidiary applying for regulatory permissions.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to Complaints Handling.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Head of Legal and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Definition of Complaint

A complaint is any expression of dissatisfaction, whether oral or written about the products of the subsidiaries of XBTOG, services, or staff that requires a response or resolution.

## 6. How to Lodge a Complaint

Customers can submit complaints through the following channels

*(Add specific channels if defined in the original source.)*

## 7. Complaints Handling Process

The subsidiaries of XBTOG will process complaints handling as follows:

*(Retain/insert full step-by-step process as per source; structure with numbered steps if available.)*

## 8. Escalation to the Relevant Regulatory Body

If a complaint remains unresolved, customers can escalate to the relevant regulatory body.

- Bermuda Monetary Authority
- Financial Services Regulatory Authority
If a complaint remains unresolved, customers can escalate to the BMA.

## 9. Record Keeping and Reporting

All complaints and their resolutions will be documented and retained for a minimum of five years, as per regulatory requirements.

## 10. Data Protection

All complaints will be handled confidentially, and customer data will be protected per Bermuda’s Personal Information Protection Act (PIPA) and applicable data privacy laws.

---

# POLICY: Dual Hatting Policy

**Version:** 1.0

**Jurisdiction:**

**Owner:**

**Source:** https://docs.google.com/document/d/1BnBOaCwsVTHatwDh9vt_NfLY0GYsVU3TKx7c9wPoboc/edit?usp=sharing

## 1. Introduction

To ensure transparency, proper oversight, and risk mitigation when individuals perform dual-hatted roles within the organization.

A dual-hatted role refers to a situation where a single individual holds two distinct positions or responsibilities within an organization, often simultaneously reporting to different departments or having different sets of duties.

## 2. Definition

A dual-hatted role exists when a single individual holds two or more roles or responsibilities within the organization, especially where those roles may span across independent functions (e.g., Risk and Compliance, Finance and Operations).

- **Independence and Conflicts:** Dual-hatting can create conflicts of interest, especially in risk, audit, or compliance functions where independence is critical.
- **Disclosure:** Any identified Dual-Hatting roles will be tracked by Compliance and Risk and disclosed to the Board.
## 3. Policy Requirements

- **Disclosure:** All dual-hatted roles must be disclosed to the Board and, where applicable, to regulatory authorities (e.g., Bermuda Monetary Authority).
- **Independence Safeguards:** Roles that require independence (e.g., Internal Audit, Compliance, Risk Management) must not be dual-hatted with operational or revenue-generating functions unless explicitly approved by the Board and regulators.
- **Board Approval:** Any proposed dual-hatted arrangement must be reviewed and approved by the Board, considering potential conflicts of interest, workload, and control effectiveness.
- **Segregation of Duties:** Where dual-hatting is permitted, compensating controls (e.g., secondary reviewers, oversight committees) must be implemented to preserve functional independence.
- **Documentation:** A record of the rationale, responsibilities, reporting lines, and oversight measures for all dual-hatted roles must be maintained and subject to periodic review.
- **Review Frequency:** Dual-hatted roles must be reviewed at least annually or upon significant changes in organizational structure or regulatory requirements.
## 4. Non-Compliance

Failure to comply with this policy may result in regulatory findings, conflicts of interest, or operational breakdowns and will be escalated to the Board.

---

# POLICY: Personal Account Dealing Policy (PO.COM.006)

**Version:**

**Jurisdiction:**

**Owner:** Head of Compliance

**Source:** https://docs.google.com/document/d/1nHZ-0_g_SOxy7H5oKyowAMTFseRtXge-sgUXZfG9YXA/edit?usp=sharing

## 1. Introduction

XBTO Global Ltd and its subsidiaries (“XBTO”) are committed to maintaining the appropriate and proportionate standards of ethical conduct in relation to Personal Account Dealing / Investing by its employees. As a vertically integrated digital assets business operating across exchange operations, custody, market making and asset management unique challenges are faced in relation to managing potential conflicts of interest and ensuring the integrity of our operations.

This Personal Account Dealing Policy (“Policy”) sets forth the standards XBTO employees follow when engaging in personal trading / investing of digital assets.

## 2. Policy Objectives

The purpose Policy is to:

- Mitigate the threat of conflicts of interest arising in relation to personal account dealing / investing.
- Facilitate alignment to regulations, laws and regulatory expectations.
- Provide employees of XBTO the necessary and clear guidelines to remain compliant with this Policy.
## 3. Related Documentation

- Conflicts of Interest Policy
- Coin Committee
## 4. Policy Owner & Reviews

This Policy is owned by the Head of Compliance and will be reviewed at minimum annually and updated accordingly.

The Risk Committee will review and approve this Policy on an annual basis.

## 5. Policy Exceptions

There are no exceptions to this Policy, in the event of a Policy breach disciplinary action will be taken which may lead to employment termination.

## 6. Policy Scope

- Tokens listed on the Stablehouse platform (see Annex 1)
- Tokens which XBTO is a market maker (See Annex 2)
- Tokens available on the OTC product (See Annex 3)
- The funds which are managed under the Asset Management business (See Annex 4)
## 7. The Coin Committee

The Coin Committee (“Committee”) at XBTO is the governance structure used to determine:

- Which Tokens are listed on the Stablehouse platform
- Tokens which XBTOI is a Designated Market Maker
- Tokens which XBTOI provides coverage as part of OTC product
Members of the Committee are prohibited from personal dealing / investing in any Token where listing is being considered by the Committee. In the scenario where a member of the committee has a significant holding of any proposed crypto-asset to list, this must be declared in advance.

Once a Token has been listed the guidance contained in this policy will apply.

## 8. Designated Market Marking

- All employees of XBTO that are involved in Designated Market Making must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
- All employees involved in the due diligence process of a project are prohibited from any personal dealing in that specific token
## 9. OTC Execution Services

- All employees of XBTO that provide OTC execution services must conduct all virtual asset personal dealing through the XBTO platform.
- All activity will be monitored by Compliance / Risk
## 10. Asset Management

- All employees of XBTO that provide provision of Asset Management services to clients must conduct all virtual asset personal dealing through the XBTO platform
—-- END —--

## Policy Update Log

Log of changes to the policy along with a brief reason and approval date.

---

# POLICY: Know Your Customer (KYC) Policy

**Version:** 1.1

**Jurisdiction:**

**Owner:** Global Head of Compliance

**Source:** https://docs.google.com/document/d/1BEa2E6DbytOi4PHNt5GByf38dAyMZKiHxgC4qpveswM/edit?usp=sharing

## 1. Introduction

This Know Your Customer (“KYC”) Policy (the “Policy”) outlines the customer onboarding requirements for XBTO Group (“XBTOG”) and should be read in conjunction with the XBTOG AML/CFT/PF Policy.

KYC and Customer Due Diligence are integral processes employed by XBTOG to mitigate the risks that its products and services could be abused for the purposes of Money Laundering (“ML”), Terrorist Financing (“TF”) and Proliferation Financing (“PF”).

While KYC and Customer Due Diligence serve distinct purposes, they are inherently interconnected to ensure compliance with jurisdictional Anti-Money Laundering (“AML”) regulations.

KYC is a broader regulatory framework that mandates the XBTOG subsidiaries to verify the identity of its customers prior to establishing a business relationship. It includes:

- Customer Identification
- Risk Assessment, and
- Monitoring to prevent money laundering, terrorist financing and proliferation financing.
Customer Due Diligence is the component of KYC that focuses and assesses the risk associated with a customer and ultimately determines the level of scrutiny to be applied to each customer, classifying them into risk categories (low, medium or high).

## 2. Scope

This Policy applies to all employees of XBTOG and its wholly owned subsidiaries. It has been designed to ensure implementation of appropriate risk-based measures for customer identification, due diligence and ongoing monitoring.

## 3. Policy Adoption

This Policy is effective from the date of approval by the Board of Directors as noted in the version control history section and supersedes all previous policy documentation in relation to KYC.

Failure to adhere to this Policy can result in disciplinary action being taken up to and including dismissal.

## 4. Policy Owner

This Policy is owned by the Global Head of Compliance and will be reviewed at a minimum annually, with updates made as often as necessary. The Board will review and approve all revisions to this Policy on an annual basis or more frequently as required.

## 5. Customer Identification Programme

XBTOG shall collect and verify sufficient customer information before establishing a business relationship. At minimum this will include:

- Full legal name
- Date of birth (for natural persons)
- Residential or business address
- Identification document
- Source of funds
- Legal person documents
The wholly owned subsidiaries may have different requirements and are individually listed in .

## 6. Customer Due Diligence

Customer Due Diligence measures are implemented based on the level of risk and generally categorized as follows:

- **Simplified Due Diligence (“SDD”)**
- **Standard Customer Due Diligence (“CDD”)**
- **Enhanced Due Diligence (“EDD”)**
XBTOG acknowledges that digital assets pose a higher risk from an AML/CFT/PF perspective and, as a result, will not apply SDD under any circumstances.

CDD will be applied to the majority of customers where there is no immediate indication of heightened risk.

EDD will be applied when a customer presents a higher risk of financial crime, i.e.

- Politically Exposed Person
- From a high risk jurisdiction
**EDD will involve**

- More in-depth identity verification, which extends to source of funds and source of wealth
- Periodic reviews performed at increased frequently
- Senior management approval for onboarding and continued business relationship
## 7. Ongoing Monitoring

On-going monitoring consists of:

- Transaction Monitoring
- On-going screening (sanctions, PEPs and adverse media)
- **Periodic Review cadence:**
    - High Risk = Every 12 months     - Medium Risk = Every two years     - Low Risk = Every three years

## 8. Suspicious Activity Reporting (SAR)

All employees are obligated to report to the Money Laundering Reporting Officer any suspicious activity. The MLRO will assess, and if necessary file a SAR with the respective national Financial Intelligence Unit.

## 9. Record Keeping

XBTOG shall maintain all customer identification records, transaction data and compliance reports for at least five years or as required by applicable law.

## 10. Compliance and Training

Employees shall undergo regular AML training to stay informed about regulatory changes, red flags and reporting obligations.

## Annex 1 — Wholly owned subsidiaries

### Stablehouse Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYC questionnaire.

### XBTO International Limited

### KYC Documents — Natural person

Validating the identity of a natural person, compared to a legal person is more straightforward and must involve:

- The collection of valid government issued photographic ID, and
- Proof of Address, no more than 3 months old
**Acceptable documents**

A mobile telephone bill is not acceptable.

### KYC Documents — Legal Person

Validating of a legal person entails the collection and verification of the incorporation documents of the legal person. The entity type will determine the documents required, per hyperlinked onboarding packs below:

The UBOs, directors and/or persons of influence in the business will be subject to KYC, per the .

**Questionnaire**

Both customer types will be subjected to the completion of KYB/C questionnaire.

### XBTO Crypto Opportunities Fund SAC Ltd

Customers subscribing to XCOF Funds are obliged to follow the onboarding requirements of NAV.

---

## Reference Documents

**Related source documents** (available in [RC_Risk-Compliance](https://www.notion.so/xbto/RC_Risk-Compliance-2ad9a0d59e49811dab9deb0407221a6c)):

- REF_RC_BMA-Code-of-Practice
- REF_RC_BMA-Custody-Code-of-Practice
- REF_RC_BMA-Custody-Rules
- REF_RC_BMA-Cyber-Risk-Management
- REF_RC_BMA-Digital-Asset-Business-Act
- REF_RC_BMA-Investment-Business-Act
- REF_RC_BMA-Statement-of-Principles
- REF_RC_XBTO-Information-Security-Policy
- REF_RC_XBTO-Marketing-Compliance-Policy
