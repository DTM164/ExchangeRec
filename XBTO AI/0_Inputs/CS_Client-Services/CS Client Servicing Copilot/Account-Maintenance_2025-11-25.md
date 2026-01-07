- **Analyse** the root cause and identify improvement opportunities
- **Engage** relevant departments depending on the complaint type
- **Document** all findings in the Complaint Closure Form, including:
  - Customer information and Customer ID   - Breakdown of the issue, root cause, and supporting evidence   - MLRO Notification (Bermuda or UAE jurisdiction)

- **Inform** the MLRO for the jurisdiction where the client is registered. Send a summary with relevant client details and supporting evidence
**How to extract the ID to complete the complaint form**:

1. Open Backoffice 2. Click on organizations and search the user's profile 3. Click the name of the client and the organization window will be opened

*Screenshot reference: Example view in Backoffice showing where to locate the Organization ID under "Organizations → Organization Details."*

The Head of Customer Service, or other relevant stakeholders will provide direction on how to proceed and what solutions can be offered, *if any.*

**Step 3 - Response**:

- **Respond** to the client within **15 business days**
- **If more time** is required, notify the client of the delay and provide an updated timeline
- **If a resolution** is ready, proceed directly to Step 4
**Step 4 - Resolution and Escalation**:

- **Provide** the final response and proposed resolution
- **If the client** is dissatisfied, escalate the matter to senior management
- **Inform** the client the case is under further review and provide an expected resolution timeframe
- **CS is responsible** for logging the complaints in the KRI tracker
---

### 2.5 Hub_ClientProcedures_CryptoRefunds_Process → § Crypto Refunds Process

Crypto refund processing is not a standard practice for current clients.

Refunds typically occur in legacy cases, particularly when former CFD clients reach out to reclaim funds from accounts that have been closed.

These CFD accounts were part of a previous business strategy aimed at retail clients, which has since been discontinued.

As a result, refund requests are rare and should always be verified carefully, ensuring there is clear evidence of the client's entitlement and proper authorization before proceeding.

**Step 1 - Selfie Request**

Request a selfie of the client holding a handwritten note, including:

- **Today's date**
- **The wallet address** to which funds will be sent
- **A statement** authorizing XBTO to process the refund
- **Include** the client's ID document in the same image, if possible
- **Save** the image in the HubSpot ticket or client record
**Step 2 - Compliance Screening**

Before executing the refund, submit the destination crypto address to the Compliance team for wallet screening.

- **Email** Compliance with the wallet address and ticket reference
- **Wait** for confirmation before proceeding with the transaction
---

### 2.6 Hub_ClientProcedures_FiatRefunds_Process → § Fiat Refunds Process

Fiat refunds are primarily linked to legacy CFD accounts that have since been closed.

Occasionally, current clients may request funds to be sent directly to their bank accounts; these are non-standard and must be handled with full documentation and internal approvals to ensure compliance and auditability.

**Required Documentation (No Selfie Required)**

Collect the following from the client:

- **Recent bank statement** showing the client's full name and account details
- **The bank's international** wire instructions
- **The account number** in plain text (within the email)
A selfie is not required for fiat refunds, since funds are sent to a bank account in the client's name.

**Verification & Risk Checks**:

- **Confirm** the bank account belongs to the client (name matches statement)
- **Verify** KYC details (name, DOB) match the ID on file
- **Apply** a risk-based approach: if anything looks off on the customer's profile, ask Compliance to review before proceeding
Compliance pre-approval is not required by default for standard fiat refunds; use judgment and escalate where risk indicators exist.

**Processing Steps**:

1. **Open/Update** HubSpot ticket (title: "Fiat Refund Request") and attach all collected documents 2. **Validate** client identity & KYC match against BackOffice records 3. **Confirm** refund approval with Head of Customer Service (or designated approver) 4. **Execute** the bank transfer per Finance/BackOffice SOPs (use client-provided wire details) 5. **Record** transaction details (date, amount, reference) in the ticket and Refund Log 6. **Notify** client with confirmation that the refund has been sent; include bank reference if available

**Notes**:

- **Most fiat refunds** stem from legacy CFD cases; be extra careful validating entitlement
- **If bank details**, names, or documents do not match, do not proceed—escalate to Compliance
- **Keep** a complete audit trail (documents, approvals, confirmations) in HubSpot and the Refund Log
**Example ticket**: https://app-eu1.hubspot.com/contacts/46231866/record/0-5/170397924583/

---

### 2.7 Hub_ClientProcedures_Refunds_Overview → § Refunds Overview

Refund requests arise when clients mistakenly deposit funds into the wrong account or when balances need to be returned (e.g., clients requesting refunds from legacy CFD accounts).

Refunds may be processed in either crypto or fiat, and each type has its own verification requirements.

These requests must always be handled with caution, as they require clear client authorization and thorough record-keeping to prevent fraud and ensure compliance.

All refund cases must include auditable evidence, such as a signed note or supporting documentation.

For crypto refunds, addresses must be screened by Compliance before execution to add an extra layer of risk management.

**General Process**:

- **Always collect** client authorization before executing a refund
- **Authorization** must be saved as evidence within the corresponding HubSpot ticket
- **If processed** via email, attach a note in the client's HubSpot profile
To request the relevant information from the client, use the **Refund Requests manual execution** email template and tailor it accordingly.

The template also includes a conversion statement in case the refund involves converting crypto to fiat.

**File-Type**: Knowledge

**Department**: CS

**Topic**: Client Procedures & Account Maintenance

## 2. Client Procedures & Account Maintenance

### 2.1 Hub_ClientProcedures_2FAResets_Guide → § Two-Factor Authentication Reset Procedure

Enabling Two-factor authentication (2FA) is a mandatory requirement when creating an account, as it provides an essential layer of security to prevent unauthorized access.

Clients typically request a reset if they lose their phone, change devices, or forget which authenticator app they used.

Resetting 2FA allows them to regain secure access to their account.

Because this is a sensitive action that directly impacts account security, strong verification steps are required before approving a reset.

The Authenticator apps we suggest clients use are Authy or Google Authenticator.

For more information about what 2FA is and why it is important, refer to this Help Centre article.

**Important Security Considerations**

**Thorough Verification**:

- **Always ensure** client-provided details match system records
- **Take into account** the user's age and circumstances. For older clients (over 60), be especially meticulous to ensure accuracy while maintaining a helpful approach
**IP Checks**:

- **Cross-check** login times in Backoffice
- **Note**: The current Backoffice IP check tool may have limitations; proceed with additional diligence if you have any concerns
**Step 1: Contact the client**:

- **Use** the 2FA Reset Request Template in Hubspot to send the first message
- **The message** reminds the client of their initial account setup and prompts them to provide a selfie with a handwritten note
**Step 2: Verify the Information**:

- **Ensure** the selfie and handwritten note are clear and legible
- **Cross-check** the client's face, email and account details with the records in Backoffice and Sumsub
- **Make sure** everything matches before proceeding
---

### 2.2 Hub_ClientProcedures_AccountClosure_Process → § Account Closure Process

Before a customer account can be closed, the total balance should be cleared.

Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

To action account closure requests in BackOffice, please refer to the dedicated procedure (you may need to request Compliance for access).

This process is managed by Compliance, so ensure you escalate the request to them via Slack.

This is a step-by-step guide for deleting client information when they request data deletion.

The Personal Information Protection Act (PIPA) provides that an individual may request that XBTO / Stablehouse ("XBTO") erase or destroy their personal information where that personal information "is no longer relevant for the purposes of its use" (s.19(10)).

To 'start the clock', the individual must first make a written request "setting out sufficient detail to enable the organisation, with a reasonable effort, to identify the personal information in respect of which the request is made" (s.20(1)).

The first issue to consider then is whether you require any further information to identify the information the customer is requesting to be deleted.

Where there is no basis to request ID or other additional information from the individual, the organisation must respond within 45 days from its receipt of the original written request (s.20(4)(a)).

That period can be extended by up to 30 days (so 75 in total), or for such longer period as the Privacy Commissioner may permit (no such permissions have been issued at present), if (a) a large amount of personal information is requested or needs to be searched or corrected, (b) meeting the time limit would unreasonably interfere with the operations of the organisation, or (c) more time is needed to consult with a third party before the organisation is able to determine whether or not to give the applicant access to the requested personal information (s.20(6)).

If you consider there are grounds to require an extension, you must explain the reason to the individual and confirm when you expect to be able to respond (s.20(7)).

**Follow these procedures if you receive an account closure request from a client**:

**Step 1 - Acknowledge the request**:

- **On receiving** such a request, XBTO must erase or destroy the information "that the individual has identified in his request" or provide its written reasons as to why the continued use of such information is justified (s.19(11))
- **Before doing so**, consider whether you require the requester to provide a form of identification, to confirm they have the right to make the request. Verify that the request is coming from the same email that is registered in our backoffice
- **We should consider** what data is still required for legitimate reasons, e.g. to comply with KYC/AML requirements, in which case it need not be erased. It would be good practice to consider whether any retained information could be anonymised, pseudonymised or encrypted in order to further reduce the amount of personal information retained
- **XBTO to send** an email / letter of acknowledgement to note the receipt and confirm that a response will be provided within 45 days of receipt
**Step 2 - Remove data from XBTO systems**:

- **Data held by XBTO** - work with Compliance and Tech to remove relevant data from XBTO systems (provided legitimate use data are retained)
- **The systems** we need to remove the data are:
  - Segment   - Hubspot   - Braze

**Step 3 - Notify Third-Party Providers**:

- **Data held by third parties** - Take reasonable steps to have your third party providers delete customer's data
- **Inform** these providers of the deadline by which you are required to comply with the customer's request
- **Request** that they explain if there is any data which they cannot delete and, if so, why (this information can be incorporated into your final response to the customer)
- **Note** that these providers may be subject to their own relevant obligations under PIPA (if they process data in Bermuda) or under other data protection law in their jurisdiction
---

### 2.3 Hub_ClientProcedures_ChangeEmail_Guide → § Change of Email Procedure

Email addresses are the primary identifier for client login and the main channel for all account communications.

Requests to update an email usually arise when a client changes providers, loses access to an old account, or wants to consolidate accounts.

Since email changes could present security risks if mishandled, the process requires identity verification and system updates to maintain consistency across all platforms (BackOffice, Braze, HubSpot).

Note that if a client is reaching out from an email that is not linked to his account, this may present a security risk.

Avoid at all cost sharing information about accounts if clients reached out from an email address that is not registered to our backend.

We are a financial institution and we take the security of our clients very seriously.

Clients can request to change their emails.

Since this is an online request, we need to confirm their request is coming from the client.

To do this, we will ask for a selfie and a hand written note requesting the change.

To do this, there is a template in Hubspot called "Email Change Request", by following this procedure, we can ensure the security of our users and maintain a smooth process.

Once you receive the selfie with the handwritten note, go to your Sumsub dashboard and cross check the photo with the client's selfie and ID.

If you have successfully verified that the person is the same and there is nothing suspicious, then proceed to update the email in the backend.

---

### 2.4 Hub_ClientProcedures_ComplaintsHandling_Policy → § Complaints Handling Policy

Handling complaints properly is a regulatory requirement under both the BMA (Bermuda) and FSRA (ADGM, UAE).

A complaint is any expression of dissatisfaction where the client believes they were negatively impacted.

These must be acknowledged promptly (2 days BMA / 7 days FSRA) and resolved fairly.

Complaint handling protects the company's reputation, ensures compliance with regulators, and builds trust with clients.

XBTO is regulated in both Bermuda and Abu Dhabi (ADGM).

To ensure compliance, all complaints must be handled in line with the requirements of the Bermuda Monetary Authority (BMA) and the Financial Services Regulatory Authority (FSRA) in ADGM.

A complaint is any expression of dissatisfaction—whether written, verbal, or implied—where the client reasonably believes they have been negatively impacted by our services, platform, products, subsidiaries, or staff.

Complaints require a response and/or resolution.

We follow the complaint-handling policies outlined by the Bermuda Monetary Authority (BMA).

For further reference, see the BMA's Code of Practice for Digital Asset Businesses and the ADGM Legal Framework.

**Examples of complaints include**:

- **Dissatisfaction** with service delivery, platform functionality, or product performance
- **Claims** of errors, omissions, or failures causing negative financial or user outcomes
- **Feedback** expressed with frustration, anger, or distrust
- **Repeated follow-ups** on unresolved matters or escalation requests
- **Allegations** of unfair treatment, delays, unclear communication, or system failures
**Distinction from Non-Complaints**:

- **General inquiries** (e.g., "How do I withdraw funds?")
- **Technical questions** (e.g., "Why is my transaction pending?")
- **Product suggestions** or feature requests
- **Constructive feedback** not critical of the service or outcome
Important: Issues involving service delivery, transaction disputes, security/fraud, or compliance must be carefully assessed and addressed appropriately.

All complaints must be handled with urgency and resolved within a reasonable timeframe given the nature of the issue.

**Departmental Scope & Responsibilities**

**Client Services** is responsible for managing all client-facing communication during the complaint lifecycle, including:

- **Acknowledging** the complaint within **48 hours** (BMA) and seven days for FSRA
- **Providing** timely updates and potential solutions where applicable
- **Conducting** the **initial investigation** by gathering relevant information, reviewing internal records, and liaising with Product, Engineering, Operations, or other departments to identify the root cause
- **Documenting** findings in the **Complaints Investigation Form** with complete, accurate supporting documentation for internal review or regulatory reporting
**Complaint intake channels**:

- **Email**: support@xbto.com
- **Support form** or Talk to us form
- **Postal mail**
If a complaint is received via any other channel, instruct the client to send an email to support@xbto.com to centralise all records.

**Client Communication Tone**:

- **All complaint-related communications** must be professional, empathetic, and solution-focused
- **Use** clear and concise language, avoiding technical jargon unless necessary
- **Demonstrate empathy** by acknowledging the client's concerns and showing understanding of the inconvenience caused
- **Maintain** a calm, respectful, and non-defensive tone, even if the client is frustrated or upset
- **Focus** on providing solutions or next steps rather than reiterating the problem
**Step 1 - Acknowledge the complaint**:

- **Acknowledge** all complaints **within 48 hours** of receipt if it is a Stablehouse client or 7 days if it is a XBTOME client
- **Use** the "Complaint Acknowledge 1/2" template in HubSpot
- **Update** the **Complaints Register** with all relevant details
**Step 2 - Investigation**:

- **Analyse** the root cause and identify improvement opportunities
- **Engage** relevant departments depending on the complaint type
- **Document** all findings in the Complaint Closure Form, including:
  - Customer information and Customer ID   - Breakdown of the issue, root cause, and supporting evidence   - MLRO Notification (Bermuda or UAE jurisdiction)

- **Inform** the MLRO for the jurisdiction where the client is registered. Send a summary with relevant client details and supporting evidence
**How to extract the ID to complete the complaint form**:

1. Open Backoffice 2. Click on organizations and search the user's profile 3. Click the name of the client and the organization window will be opened

*Screenshot reference: Example view in Backoffice showing where to locate the Organization ID under "Organizations → Organization Details."*

The Head of Customer Service, or other relevant stakeholders will provide direction on how to proceed and what solutions can be offered, *if any.*

**Step 3 - Response**:

- **Respond** to the client within **15 business days**
- **If more time** is required, notify the client of the delay and provide an updated timeline
- **If a resolution** is ready, proceed directly to Step 4
**Step 4 - Resolution and Escalation**:

- **Provide** the final response and proposed resolution
- **If the client** is dissatisfied, escalate the matter to senior management
- **Inform** the client the case is under further review and provide an expected resolution timeframe
- **CS is responsible** for logging the complaints in the KRI tracker
---

### 2.5 Hub_ClientProcedures_CryptoRefunds_Process → § Crypto Refunds Process

Crypto refund processing is not a standard practice for current clients.

Refunds typically occur in legacy cases, particularly when former CFD clients reach out to reclaim funds from accounts that have been closed.

These CFD accounts were part of a previous business strategy aimed at retail clients, which has since been discontinued.

As a result, refund requests are rare and should always be verified carefully, ensuring there is clear evidence of the client's entitlement and proper authorization before proceeding.

**Step 1 - Selfie Request**

Request a selfie of the client holding a handwritten note, including:

- **Today's date**
- **The wallet address** to which funds will be sent
- **A statement** authorizing XBTO to process the refund
- **Include** the client's ID document in the same image, if possible
- **Save** the image in the HubSpot ticket or client record
**Step 2 - Compliance Screening**

Before executing the refund, submit the destination crypto address to the Compliance team for wallet screening.

- **Email** Compliance with the wallet address and ticket reference
- **Wait** for confirmation before proceeding with the transaction
---

### 2.6 Hub_ClientProcedures_FiatRefunds_Process → § Fiat Refunds Process

Fiat refunds are primarily linked to legacy CFD accounts that have since been closed.

Occasionally, current clients may request funds to be sent directly to their bank accounts; these are non-standard and must be handled with full documentation and internal approvals to ensure compliance and auditability.

**Required Documentation (No Selfie Required)**

Collect the following from the client:

- **Recent bank statement** showing the client's full name and account details
- **The bank's international** wire instructions
- **The account number** in plain text (within the email)
A selfie is not required for fiat refunds, since funds are sent to a bank account in the client's name.

**Verification & Risk Checks**:

- **Confirm** the bank account belongs to the client (name matches statement)
- **Verify** KYC details (name, DOB) match the ID on file
- **Apply** a risk-based approach: if anything looks off on the customer's profile, ask Compliance to review before proceeding
Compliance pre-approval is not required by default for standard fiat refunds; use judgment and escalate where risk indicators exist.

**Processing Steps**:

1. **Open/Update** HubSpot ticket (title: "Fiat Refund Request") and attach all collected documents 2. **Validate** client identity & KYC match against BackOffice records 3. **Confirm** refund approval with Head of Customer Service (or designated approver) 4. **Execute** the bank transfer per Finance/BackOffice SOPs (use client-provided wire details) 5. **Record** transaction details (date, amount, reference) in the ticket and Refund Log 6. **Notify** client with confirmation that the refund has been sent; include bank reference if available

**Notes**:

- **Most fiat refunds** stem from legacy CFD cases; be extra careful validating entitlement
- **If bank details**, names, or documents do not match, do not proceed—escalate to Compliance
- **Keep** a complete audit trail (documents, approvals, confirmations) in HubSpot and the Refund Log
**Example ticket**: https://app-eu1.hubspot.com/contacts/46231866/record/0-5/170397924583/

---

### 2.7 Hub_ClientProcedures_Refunds_Overview → § Refunds Overview

Refund requests arise when clients mistakenly deposit funds into the wrong account or when balances need to be returned (e.g., clients requesting refunds from legacy CFD accounts).

Refunds may be processed in either crypto or fiat, and each type has its own verification requirements.

These requests must always be handled with caution, as they require clear client authorization and thorough record-keeping to prevent fraud and ensure compliance.

All refund cases must include auditable evidence, such as a signed note or supporting documentation.

For crypto refunds, addresses must be screened by Compliance before execution to add an extra layer of risk management.

**General Process**:

- **Always collect** client authorization before executing a refund
- **Authorization** must be saved as evidence within the corresponding HubSpot ticket
- **If processed** via email, attach a note in the client's HubSpot profile
To request the relevant information from the client, use the **Refund Requests manual execution** email template and tailor it accordingly.

The template also includes a conversion statement in case the refund involves converting crypto to fiat.

**IP Checks**:

- **Cross-check** login times in Backoffice
- **Note**: The current Backoffice IP check tool may have limitations; proceed with additional diligence if you have any concerns
**Step 1: Contact the client**:

- **Use** the 2FA Reset Request Template in Hubspot to send the first message
- **The message** reminds the client of their initial account setup and prompts them to provide a selfie with a handwritten note
**Step 2: Verify the Information**:

- **Ensure** the selfie and handwritten note are clear and legible
- **Cross-check** the client's face, email and account details with the records in Backoffice and Sumsub
- **Make sure** everything matches before proceeding
---

### 2.2 Hub_ClientProcedures_AccountClosure_Process → § Account Closure Process

Before a customer account can be closed, the total balance should be cleared.

Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

To action account closure requests in BackOffice, please refer to the dedicated procedure (you may need to request Compliance for access).

This process is managed by Compliance, so ensure you escalate the request to them via Slack.

This is a step-by-step guide for deleting client information when they request data deletion.

The Personal Information Protection Act (PIPA) provides that an individual may request that XBTO / Stablehouse ("XBTO") erase or destroy their personal information where that personal information "is no longer relevant for the purposes of its use" (s.19(10)).

To 'start the clock', the individual must first make a written request "setting out sufficient detail to enable the organisation, with a reasonable effort, to identify the personal information in respect of which the request is made" (s.20(1)).

The first issue to consider then is whether you require any further information to identify the information the customer is requesting to be deleted.

Where there is no basis to request ID or other additional information from the individual, the organisation must respond within 45 days from its receipt of the original written request (s.20(4)(a)).

That period can be extended by up to 30 days (so 75 in total), or for such longer period as the Privacy Commissioner may permit (no such permissions have been issued at present), if (a) a large amount of personal information is requested or needs to be searched or corrected, (b) meeting the time limit would unreasonably interfere with the operations of the organisation, or (c) more time is needed to consult with a third party before the organisation is able to determine whether or not to give the applicant access to the requested personal information (s.20(6)).

If you consider there are grounds to require an extension, you must explain the reason to the individual and confirm when you expect to be able to respond (s.20(7)).

**Follow these procedures if you receive an account closure request from a client**:

**Step 1 - Acknowledge the request**:

- **On receiving** such a request, XBTO must erase or destroy the information "that the individual has identified in his request" or provide its written reasons as to why the continued use of such information is justified (s.19(11))
- **Before doing so**, consider whether you require the requester to provide a form of identification, to confirm they have the right to make the request. Verify that the request is coming from the same email that is registered in our backoffice
- **We should consider** what data is still required for legitimate reasons, e.g. to comply with KYC/AML requirements, in which case it need not be erased. It would be good practice to consider whether any retained information could be anonymised, pseudonymised or encrypted in order to further reduce the amount of personal information retained
- **XBTO to send** an email / letter of acknowledgement to note the receipt and confirm that a response will be provided within 45 days of receipt
**Step 2 - Remove data from XBTO systems**:

- **Data held by XBTO** - work with Compliance and Tech to remove relevant data from XBTO systems (provided legitimate use data are retained)
- **The systems** we need to remove the data are:
  - Segment   - Hubspot   - Braze

**Step 3 - Notify Third-Party Providers**:

- **Data held by third parties** - Take reasonable steps to have your third party providers delete customer's data
- **Inform** these providers of the deadline by which you are required to comply with the customer's request
- **Request** that they explain if there is any data which they cannot delete and, if so, why (this information can be incorporated into your final response to the customer)
- **Note** that these providers may be subject to their own relevant obligations under PIPA (if they process data in Bermuda) or under other data protection law in their jurisdiction
---

### 2.3 Hub_ClientProcedures_ChangeEmail_Guide → § Change of Email Procedure

Email addresses are the primary identifier for client login and the main channel for all account communications.

Requests to update an email usually arise when a client changes providers, loses access to an old account, or wants to consolidate accounts.

Since email changes could present security risks if mishandled, the process requires identity verification and system updates to maintain consistency across all platforms (BackOffice, Braze, HubSpot).

Note that if a client is reaching out from an email that is not linked to his account, this may present a security risk.

Avoid at all cost sharing information about accounts if clients reached out from an email address that is not registered to our backend.

We are a financial institution and we take the security of our clients very seriously.

Clients can request to change their emails.

Since this is an online request, we need to confirm their request is coming from the client.

To do this, we will ask for a selfie and a hand written note requesting the change.

To do this, there is a template in Hubspot called "Email Change Request", by following this procedure, we can ensure the security of our users and maintain a smooth process.

Once you receive the selfie with the handwritten note, go to your Sumsub dashboard and cross check the photo with the client's selfie and ID.

If you have successfully verified that the person is the same and there is nothing suspicious, then proceed to update the email in the backend.

---

### 2.4 Hub_ClientProcedures_ComplaintsHandling_Policy → § Complaints Handling Policy

Handling complaints properly is a regulatory requirement under both the BMA (Bermuda) and FSRA (ADGM, UAE).

A complaint is any expression of dissatisfaction where the client believes they were negatively impacted.

These must be acknowledged promptly (2 days BMA / 7 days FSRA) and resolved fairly.

Complaint handling protects the company's reputation, ensures compliance with regulators, and builds trust with clients.

XBTO is regulated in both Bermuda and Abu Dhabi (ADGM).

To ensure compliance, all complaints must be handled in line with the requirements of the Bermuda Monetary Authority (BMA) and the Financial Services Regulatory Authority (FSRA) in ADGM.

A complaint is any expression of dissatisfaction—whether written, verbal, or implied—where the client reasonably believes they have been negatively impacted by our services, platform, products, subsidiaries, or staff.

Complaints require a response and/or resolution.

We follow the complaint-handling policies outlined by the Bermuda Monetary Authority (BMA).

For further reference, see the BMA's Code of Practice for Digital Asset Businesses and the ADGM Legal Framework.

**Examples of complaints include**:

- **Dissatisfaction** with service delivery, platform functionality, or product performance
- **Claims** of errors, omissions, or failures causing negative financial or user outcomes
- **Feedback** expressed with frustration, anger, or distrust
- **Repeated follow-ups** on unresolved matters or escalation requests
- **Allegations** of unfair treatment, delays, unclear communication, or system failures
**Distinction from Non-Complaints**:

- **General inquiries** (e.g., "How do I withdraw funds?")
- **Technical questions** (e.g., "Why is my transaction pending?")
- **Product suggestions** or feature requests
- **Constructive feedback** not critical of the service or outcome
Important: Issues involving service delivery, transaction disputes, security/fraud, or compliance must be carefully assessed and addressed appropriately.

All complaints must be handled with urgency and resolved within a reasonable timeframe given the nature of the issue.

**Departmental Scope & Responsibilities**

**Client Services** is responsible for managing all client-facing communication during the complaint lifecycle, including:

- **Acknowledging** the complaint within **48 hours** (BMA) and seven days for FSRA
- **Providing** timely updates and potential solutions where applicable
- **Conducting** the **initial investigation** by gathering relevant information, reviewing internal records, and liaising with Product, Engineering, Operations, or other departments to identify the root cause
- **Documenting** findings in the **Complaints Investigation Form** with complete, accurate supporting documentation for internal review or regulatory reporting
**Complaint intake channels**:

- **Email**: support@xbto.com
- **Support form** or Talk to us form
- **Postal mail**
If a complaint is received via any other channel, instruct the client to send an email to support@xbto.com to centralise all records.

**Client Communication Tone**:

- **All complaint-related communications** must be professional, empathetic, and solution-focused
- **Use** clear and concise language, avoiding technical jargon unless necessary
- **Demonstrate empathy** by acknowledging the client's concerns and showing understanding of the inconvenience caused
- **Maintain** a calm, respectful, and non-defensive tone, even if the client is frustrated or upset
- **Focus** on providing solutions or next steps rather than reiterating the problem
**Step 1 - Acknowledge the complaint**:

- **Acknowledge** all complaints **within 48 hours** of receipt if it is a Stablehouse client or 7 days if it is a XBTOME client
- **Use** the "Complaint Acknowledge 1/2" template in HubSpot
- **Update** the **Complaints Register** with all relevant details
**Step 2 - Investigation**:

- **Analyse** the root cause and identify improvement opportunities
- **Engage** relevant departments depending on the complaint type
- **Document** all findings in the Complaint Closure Form, including:
  - Customer information and Customer ID   - Breakdown of the issue, root cause, and supporting evidence   - MLRO Notification (Bermuda or UAE jurisdiction)

- **Inform** the MLRO for the jurisdiction where the client is registered. Send a summary with relevant client details and supporting evidence
**How to extract the ID to complete the complaint form**:

1. Open Backoffice 2. Click on organizations and search the user's profile 3. Click the name of the client and the organization window will be opened

*Screenshot reference: Example view in Backoffice showing where to locate the Organization ID under "Organizations → Organization Details."*

The Head of Customer Service, or other relevant stakeholders will provide direction on how to proceed and what solutions can be offered, *if any.*

**Step 3 - Response**:

- **Respond** to the client within **15 business days**
- **If more time** is required, notify the client of the delay and provide an updated timeline
- **If a resolution** is ready, proceed directly to Step 4
**Step 4 - Resolution and Escalation**:

- **Provide** the final response and proposed resolution
- **If the client** is dissatisfied, escalate the matter to senior management
- **Inform** the client the case is under further review and provide an expected resolution timeframe
- **CS is responsible** for logging the complaints in the KRI tracker
---

### 2.5 Hub_ClientProcedures_CryptoRefunds_Process → § Crypto Refunds Process

Crypto refund processing is not a standard practice for current clients.

Refunds typically occur in legacy cases, particularly when former CFD clients reach out to reclaim funds from accounts that have been closed.

These CFD accounts were part of a previous business strategy aimed at retail clients, which has since been discontinued.

As a result, refund requests are rare and should always be verified carefully, ensuring there is clear evidence of the client's entitlement and proper authorization before proceeding.

**Step 1 - Selfie Request**

Request a selfie of the client holding a handwritten note, including:

- **Today's date**
- **The wallet address** to which funds will be sent
- **A statement** authorizing XBTO to process the refund
- **Include** the client's ID document in the same image, if possible
- **Save** the image in the HubSpot ticket or client record
**Step 2 - Compliance Screening**

Before executing the refund, submit the destination crypto address to the Compliance team for wallet screening.

- **Email** Compliance with the wallet address and ticket reference
- **Wait** for confirmation before proceeding with the transaction
---

### 2.6 Hub_ClientProcedures_FiatRefunds_Process → § Fiat Refunds Process

Fiat refunds are primarily linked to legacy CFD accounts that have since been closed.

Occasionally, current clients may request funds to be sent directly to their bank accounts; these are non-standard and must be handled with full documentation and internal approvals to ensure compliance and auditability.

**Required Documentation (No Selfie Required)**

Collect the following from the client:

- **Recent bank statement** showing the client's full name and account details
- **The bank's international** wire instructions
- **The account number** in plain text (within the email)
A selfie is not required for fiat refunds, since funds are sent to a bank account in the client's name.

**Verification & Risk Checks**:

- **Confirm** the bank account belongs to the client (name matches statement)
- **Verify** KYC details (name, DOB) match the ID on file
- **Apply** a risk-based approach: if anything looks off on the customer's profile, ask Compliance to review before proceeding
Compliance pre-approval is not required by default for standard fiat refunds; use judgment and escalate where risk indicators exist.

**Processing Steps**:

1. **Open/Update** HubSpot ticket (title: "Fiat Refund Request") and attach all collected documents 2. **Validate** client identity & KYC match against BackOffice records 3. **Confirm** refund approval with Head of Customer Service (or designated approver) 4. **Execute** the bank transfer per Finance/BackOffice SOPs (use client-provided wire details) 5. **Record** transaction details (date, amount, reference) in the ticket and Refund Log 6. **Notify** client with confirmation that the refund has been sent; include bank reference if available

**Notes**:

- **Most fiat refunds** stem from legacy CFD cases; be extra careful validating entitlement
- **If bank details**, names, or documents do not match, do not proceed—escalate to Compliance
- **Keep** a complete audit trail (documents, approvals, confirmations) in HubSpot and the Refund Log
**Example ticket**: https://app-eu1.hubspot.com/contacts/46231866/record/0-5/170397924583/

---

### 2.7 Hub_ClientProcedures_Refunds_Overview → § Refunds Overview

Refund requests arise when clients mistakenly deposit funds into the wrong account or when balances need to be returned (e.g., clients requesting refunds from legacy CFD accounts).

Refunds may be processed in either crypto or fiat, and each type has its own verification requirements.

These requests must always be handled with caution, as they require clear client authorization and thorough record-keeping to prevent fraud and ensure compliance.

All refund cases must include auditable evidence, such as a signed note or supporting documentation.

For crypto refunds, addresses must be screened by Compliance before execution to add an extra layer of risk management.

**General Process**:

- **Always collect** client authorization before executing a refund
- **Authorization** must be saved as evidence within the corresponding HubSpot ticket
- **If processed** via email, attach a note in the client's HubSpot profile
To request the relevant information from the client, use the **Refund Requests manual execution** email template and tailor it accordingly.

The template also includes a conversion statement in case the refund involves converting crypto to fiat.

**File-Type**: Knowledge

**Department**: CS

**Topic**: Client Procedures & Account Maintenance

## 2. Client Procedures & Account Maintenance

### 2.1 Hub_ClientProcedures_2FAResets_Guide → § Two-Factor Authentication Reset Procedure

Enabling Two-factor authentication (2FA) is a mandatory requirement when creating an account, as it provides an essential layer of security to prevent unauthorized access.

Clients typically request a reset if they lose their phone, change devices, or forget which authenticator app they used.

Resetting 2FA allows them to regain secure access to their account.

Because this is a sensitive action that directly impacts account security, strong verification steps are required before approving a reset.

The Authenticator apps we suggest clients use are Authy or Google Authenticator.

For more information about what 2FA is and why it is important, refer to this Help Centre article.

**Important Security Considerations**

**Thorough Verification**:

- **Always ensure** client-provided details match system records
- **Take into account** the user's age and circumstances. For older clients (over 60), be especially meticulous to ensure accuracy while maintaining a helpful approach
**IP Checks**:

- **Cross-check** login times in Backoffice
- **Note**: The current Backoffice IP check tool may have limitations; proceed with additional diligence if you have any concerns
**Step 1: Contact the client**:

- **Use** the 2FA Reset Request Template in Hubspot to send the first message
- **The message** reminds the client of their initial account setup and prompts them to provide a selfie with a handwritten note
**Step 2: Verify the Information**:

- **Ensure** the selfie and handwritten note are clear and legible
- **Cross-check** the client's face, email and account details with the records in Backoffice and Sumsub
- **Make sure** everything matches before proceeding
---

### 2.2 Hub_ClientProcedures_AccountClosure_Process → § Account Closure Process

Before a customer account can be closed, the total balance should be cleared.

Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

To action account closure requests in BackOffice, please refer to the dedicated procedure (you may need to request Compliance for access).

This process is managed by Compliance, so ensure you escalate the request to them via Slack.

This is a step-by-step guide for deleting client information when they request data deletion.

The Personal Information Protection Act (PIPA) provides that an individual may request that XBTO / Stablehouse ("XBTO") erase or destroy their personal information where that personal information "is no longer relevant for the purposes of its use" (s.19(10)).

To 'start the clock', the individual must first make a written request "setting out sufficient detail to enable the organisation, with a reasonable effort, to identify the personal information in respect of which the request is made" (s.20(1)).

The first issue to consider then is whether you require any further information to identify the information the customer is requesting to be deleted.

Where there is no basis to request ID or other additional information from the individual, the organisation must respond within 45 days from its receipt of the original written request (s.20(4)(a)).

That period can be extended by up to 30 days (so 75 in total), or for such longer period as the Privacy Commissioner may permit (no such permissions have been issued at present), if (a) a large amount of personal information is requested or needs to be searched or corrected, (b) meeting the time limit would unreasonably interfere with the operations of the organisation, or (c) more time is needed to consult with a third party before the organisation is able to determine whether or not to give the applicant access to the requested personal information (s.20(6)).

If you consider there are grounds to require an extension, you must explain the reason to the individual and confirm when you expect to be able to respond (s.20(7)).

**Follow these procedures if you receive an account closure request from a client**:

**Step 1 - Acknowledge the request**:

- **On receiving** such a request, XBTO must erase or destroy the information "that the individual has identified in his request" or provide its written reasons as to why the continued use of such information is justified (s.19(11))
- **Before doing so**, consider whether you require the requester to provide a form of identification, to confirm they have the right to make the request. Verify that the request is coming from the same email that is registered in our backoffice
- **We should consider** what data is still required for legitimate reasons, e.g. to comply with KYC/AML requirements, in which case it need not be erased. It would be good practice to consider whether any retained information could be anonymised, pseudonymised or encrypted in order to further reduce the amount of personal information retained
- **XBTO to send** an email / letter of acknowledgement to note the receipt and confirm that a response will be provided within 45 days of receipt
**Step 2 - Remove data from XBTO systems**:

- **Data held by XBTO** - work with Compliance and Tech to remove relevant data from XBTO systems (provided legitimate use data are retained)
- **The systems** we need to remove the data are:
  - Segment   - Hubspot   - Braze

**Step 3 - Notify Third-Party Providers**:

- **Data held by third parties** - Take reasonable steps to have your third party providers delete customer's data
- **Inform** these providers of the deadline by which you are required to comply with the customer's request
- **Request** that they explain if there is any data which they cannot delete and, if so, why (this information can be incorporated into your final response to the customer)
- **Note** that these providers may be subject to their own relevant obligations under PIPA (if they process data in Bermuda) or under other data protection law in their jurisdiction
---

### 2.3 Hub_ClientProcedures_ChangeEmail_Guide → § Change of Email Procedure

Email addresses are the primary identifier for client login and the main channel for all account communications.

Requests to update an email usually arise when a client changes providers, loses access to an old account, or wants to consolidate accounts.

Since email changes could present security risks if mishandled, the process requires identity verification and system updates to maintain consistency across all platforms (BackOffice, Braze, HubSpot).

Note that if a client is reaching out from an email that is not linked to his account, this may present a security risk.

Avoid at all cost sharing information about accounts if clients reached out from an email address that is not registered to our backend.

We are a financial institution and we take the security of our clients very seriously.

Clients can request to change their emails.

Since this is an online request, we need to confirm their request is coming from the client.

To do this, we will ask for a selfie and a hand written note requesting the change.

To do this, there is a template in Hubspot called "Email Change Request", by following this procedure, we can ensure the security of our users and maintain a smooth process.

Once you receive the selfie with the handwritten note, go to your Sumsub dashboard and cross check the photo with the client's selfie and ID.

If you have successfully verified that the person is the same and there is nothing suspicious, then proceed to update the email in the backend.

---

### 2.4 Hub_ClientProcedures_ComplaintsHandling_Policy → § Complaints Handling Policy

Handling complaints properly is a regulatory requirement under both the BMA (Bermuda) and FSRA (ADGM, UAE).

A complaint is any expression of dissatisfaction where the client believes they were negatively impacted.

These must be acknowledged promptly (2 days BMA / 7 days FSRA) and resolved fairly.

Complaint handling protects the company's reputation, ensures compliance with regulators, and builds trust with clients.

XBTO is regulated in both Bermuda and Abu Dhabi (ADGM).

To ensure compliance, all complaints must be handled in line with the requirements of the Bermuda Monetary Authority (BMA) and the Financial Services Regulatory Authority (FSRA) in ADGM.

A complaint is any expression of dissatisfaction—whether written, verbal, or implied—where the client reasonably believes they have been negatively impacted by our services, platform, products, subsidiaries, or staff.

Complaints require a response and/or resolution.

We follow the complaint-handling policies outlined by the Bermuda Monetary Authority (BMA).

For further reference, see the BMA's Code of Practice for Digital Asset Businesses and the ADGM Legal Framework.

**Examples of complaints include**:

- **Dissatisfaction** with service delivery, platform functionality, or product performance
- **Claims** of errors, omissions, or failures causing negative financial or user outcomes
- **Feedback** expressed with frustration, anger, or distrust
- **Repeated follow-ups** on unresolved matters or escalation requests
- **Allegations** of unfair treatment, delays, unclear communication, or system failures
**Distinction from Non-Complaints**:

- **General inquiries** (e.g., "How do I withdraw funds?")
- **Technical questions** (e.g., "Why is my transaction pending?")
- **Product suggestions** or feature requests
- **Constructive feedback** not critical of the service or outcome
Important: Issues involving service delivery, transaction disputes, security/fraud, or compliance must be carefully assessed and addressed appropriately.

All complaints must be handled with urgency and resolved within a reasonable timeframe given the nature of the issue.

**Departmental Scope & Responsibilities**

**Client Services** is responsible for managing all client-facing communication during the complaint lifecycle, including:

- **Acknowledging** the complaint within **48 hours** (BMA) and seven days for FSRA
- **Providing** timely updates and potential solutions where applicable
- **Conducting** the **initial investigation** by gathering relevant information, reviewing internal records, and liaising with Product, Engineering, Operations, or other departments to identify the root cause
- **Documenting** findings in the **Complaints Investigation Form** with complete, accurate supporting documentation for internal review or regulatory reporting
**Complaint intake channels**:

- **Email**: support@xbto.com
- **Support form** or Talk to us form
- **Postal mail**
If a complaint is received via any other channel, instruct the client to send an email to support@xbto.com to centralise all records.

**Client Communication Tone**:

- **All complaint-related communications** must be professional, empathetic, and solution-focused
- **Use** clear and concise language, avoiding technical jargon unless necessary
- **Demonstrate empathy** by acknowledging the client's concerns and showing understanding of the inconvenience caused
- **Maintain** a calm, respectful, and non-defensive tone, even if the client is frustrated or upset
- **Focus** on providing solutions or next steps rather than reiterating the problem
**Step 1 - Acknowledge the complaint**:

- **Acknowledge** all complaints **within 48 hours** of receipt if it is a Stablehouse client or 7 days if it is a XBTOME client
- **Use** the "Complaint Acknowledge 1/2" template in HubSpot
- **Update** the **Complaints Register** with all relevant details
**Step 2 - Investigation**:

- **Analyse** the root cause and identify improvement opportunities
- **Engage** relevant departments depending on the complaint type
- **Document** all findings in the Complaint Closure Form, including:
  - Customer information and Customer ID   - Breakdown of the issue, root cause, and supporting evidence   - MLRO Notification (Bermuda or UAE jurisdiction)

- **Inform** the MLRO for the jurisdiction where the client is registered. Send a summary with relevant client details and supporting evidence
**How to extract the ID to complete the complaint form**:

1. Open Backoffice 2. Click on organizations and search the user's profile 3. Click the name of the client and the organization window will be opened

*Screenshot reference: Example view in Backoffice showing where to locate the Organization ID under "Organizations → Organization Details."*

The Head of Customer Service, or other relevant stakeholders will provide direction on how to proceed and what solutions can be offered, *if any.*

**Step 3 - Response**:

- **Respond** to the client within **15 business days**
- **If more time** is required, notify the client of the delay and provide an updated timeline
- **If a resolution** is ready, proceed directly to Step 4
**Step 4 - Resolution and Escalation**:

- **Provide** the final response and proposed resolution
- **If the client** is dissatisfied, escalate the matter to senior management
- **Inform** the client the case is under further review and provide an expected resolution timeframe
- **CS is responsible** for logging the complaints in the KRI tracker
---

### 2.5 Hub_ClientProcedures_CryptoRefunds_Process → § Crypto Refunds Process

Crypto refund processing is not a standard practice for current clients.

Refunds typically occur in legacy cases, particularly when former CFD clients reach out to reclaim funds from accounts that have been closed.

These CFD accounts were part of a previous business strategy aimed at retail clients, which has since been discontinued.

As a result, refund requests are rare and should always be verified carefully, ensuring there is clear evidence of the client's entitlement and proper authorization before proceeding.

**Step 1 - Selfie Request**

Request a selfie of the client holding a handwritten note, including:

- **Today's date**
- **The wallet address** to which funds will be sent
- **A statement** authorizing XBTO to process the refund
- **Include** the client's ID document in the same image, if possible
- **Save** the image in the HubSpot ticket or client record
**Step 2 - Compliance Screening**

Before executing the refund, submit the destination crypto address to the Compliance team for wallet screening.

- **Email** Compliance with the wallet address and ticket reference
- **Wait** for confirmation before proceeding with the transaction
---

### 2.6 Hub_ClientProcedures_FiatRefunds_Process → § Fiat Refunds Process

Fiat refunds are primarily linked to legacy CFD accounts that have since been closed.

Occasionally, current clients may request funds to be sent directly to their bank accounts; these are non-standard and must be handled with full documentation and internal approvals to ensure compliance and auditability.

**Required Documentation (No Selfie Required)**

Collect the following from the client:

- **Recent bank statement** showing the client's full name and account details
- **The bank's international** wire instructions
- **The account number** in plain text (within the email)
A selfie is not required for fiat refunds, since funds are sent to a bank account in the client's name.

**Verification & Risk Checks**:

- **Confirm** the bank account belongs to the client (name matches statement)
- **Verify** KYC details (name, DOB) match the ID on file
- **Apply** a risk-based approach: if anything looks off on the customer's profile, ask Compliance to review before proceeding
Compliance pre-approval is not required by default for standard fiat refunds; use judgment and escalate where risk indicators exist.

**Processing Steps**:

1. **Open/Update** HubSpot ticket (title: "Fiat Refund Request") and attach all collected documents 2. **Validate** client identity & KYC match against BackOffice records 3. **Confirm** refund approval with Head of Customer Service (or designated approver) 4. **Execute** the bank transfer per Finance/BackOffice SOPs (use client-provided wire details) 5. **Record** transaction details (date, amount, reference) in the ticket and Refund Log 6. **Notify** client with confirmation that the refund has been sent; include bank reference if available

**Notes**:

- **Most fiat refunds** stem from legacy CFD cases; be extra careful validating entitlement
- **If bank details**, names, or documents do not match, do not proceed—escalate to Compliance
- **Keep** a complete audit trail (documents, approvals, confirmations) in HubSpot and the Refund Log
**Example ticket**: https://app-eu1.hubspot.com/contacts/46231866/record/0-5/170397924583/

---

### 2.7 Hub_ClientProcedures_Refunds_Overview → § Refunds Overview

Refund requests arise when clients mistakenly deposit funds into the wrong account or when balances need to be returned (e.g., clients requesting refunds from legacy CFD accounts).

Refunds may be processed in either crypto or fiat, and each type has its own verification requirements.

These requests must always be handled with caution, as they require clear client authorization and thorough record-keeping to prevent fraud and ensure compliance.

All refund cases must include auditable evidence, such as a signed note or supporting documentation.

For crypto refunds, addresses must be screened by Compliance before execution to add an extra layer of risk management.

**General Process**:

- **Always collect** client authorization before executing a refund
- **Authorization** must be saved as evidence within the corresponding HubSpot ticket
- **If processed** via email, attach a note in the client's HubSpot profile
To request the relevant information from the client, use the **Refund Requests manual execution** email template and tailor it accordingly.

The template also includes a conversion statement in case the refund involves converting crypto to fiat.

