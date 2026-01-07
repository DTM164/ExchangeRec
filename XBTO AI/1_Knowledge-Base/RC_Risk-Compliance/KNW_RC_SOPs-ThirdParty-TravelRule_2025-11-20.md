Up on receipt of the manual review alert in the slack channel #travel-rule-customer-requests) for transactions without travel rule message, Compliance will send an email using the below template to request to the client through HubSpot.

Once the response is received from the client, Compliance updates the travel rule message manually in Notabene using the following procedure.

Updating the travel rule message

With the missing information obtained from the customer, the travel rule message is updated directly in the Notabene Platform

Edit Transaction

From the Notabene Dashboard

Under the TRANSFERS Menu

Select Waiting for Data either Outbox/Inbox depending on whether the transaction is Deposit or Withdrawal

Locate the travel rule message

Click on icon “Edit Transaction”

Fill in the missing details with details obtained from the client as shown below:

Counter Party Type:

Enter the name of the counter party VASP or Select Non Custodial Originator Wallet depending on the response received from the client.

Originator PII:

Select either Natural Person or Legal Person and enter the PII details of the Originator in the following screen.

Natural Person: If the originator is an Individual.

Legal Person: If the originator is an entity or a company.

Save Changes:

Once the above details are filled in, click on save changes as shown below.

Sanction screening and risk appetite based rules

With all originator information correctly populating the travel rule message transfer, it is now possible to conduct the fundamental controls relating to travel rule, which is the sanctions screening and risk appetite based rules.

The same logic applied for withdrawals applies to deposits, the only difference being that once the alerts have been dispositioned, the virtual assets can be made available to the customer.

Manual Travel Rule Message

If transaction takes place without API integration of Notabene, Manual Travel Rule Message could be created as follows:

From Notabene Dash Board Navigate to

Out Box for creating a Travel Rule Message for withdrawals

In Box for creating a Travel Rule Message for deposits

and then click on Create Transfer.

Upon clicking of Create Transfer, following screen appears requiring following details to be filled in:

Details of Transfer

Counter Party

Originator

Beneficiary

Details of Transfer:

Enter the transfer (transaction) information as shown below.

Counter Party Details:

Enter the name of the counter party VASP or select Non Custodial Beneficiary Wallet if it is a transfer to self hosted wallet.

Originator Information:

Select the Originator either as a Natural Person OR Legal Person based on the transfer and enter the required details as shown below.

Natural Person as Originator:

Legal Person as Originator:

Beneficiary Information:

Select the Beneficiary either as Natural Person OR Legal Person and enter the required details as shown below:

Natural Person as beneficiary:

Legal Person as beneficiary:

Once all details ( Transfer, Counter Party, Originator and Beneficiary) are entered , click on Create a Transfer.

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

**Last-Updated**: 2025-11-06

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

Includes the following SOPs in full:

- SOP - Third-Party Requests (Relationship Manager) (https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0)
- SOP - Third-Party Requests (Reviewers) (https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0)
- SOP - Account Closures (https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0)
- SOP - Fiat / Sanctions Processing (https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0)
- SOP - Sanctions Screening for Travel Rule (https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0)
- Travel Rule Procedure (https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0)
======================================================================

SOP: SOP - Third-Party Requests (Relationship Manager)

Source: https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0

======================================================================

Third Party Requests

Standard Operating Procedure

Document Control

Introduction

Engaging third-party vendors is an important part of how XBTO delivers its services. To manage these relationships effectively, all new vendor requests must follow a standardised review. This ensures that XBTO’s use of vendors is consistent with regulatory expectations, supports business objectives, and protects the firm from operational, legal, and compliance risks.

This Standard Operating Procedure (SOP) outlines the steps for Relationship Managers when submitting a third-party request in Freshservice.

Workflow Overview

After you submit a vendor request in Freshservice, it will go through the following reviews:

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

Key Responsibilities of the Relationship Manager

Submit complete and accurate information in Freshservice.

Upload all relevant legal documentation (including drafts).

Act as the main point of contact with the vendor throughout the process.

Conduct periodic reviews of the vendor once onboarded (service levels, performance, risk issues).

Instructions for Submission in Freshservice

Use this process only for business-critical vendors:

Outsourcing or material outsourcing vendors (services XBTO would otherwise perform itself).

IT vendors with system access or handling data.

Vendors essential to XBTO’s regulated or core operations.

When submitting a new vendor request in Freshservice, please complete all mandatory fields (*) and any other fields that are relevant.

⚠️ Note: Freshservice will display all questions, but not all will apply to every vendor. Only complete what is relevant to your case.

Log into via Okta (SSO)

Select ‘Request a service’ > ‘Third Party Vendor request’

Complete submission form :

Requestor Name* → Name of person completing the form

Relationship Manager* → Name as the internal RM who owns this vendor relationship.

XBTO Legal Entity* → Which XBTO entities will contract with the vendor.

Function* → Which Function (Department) will use this vendor.

Vendor Name* → Full legal name.

Website / Address / Contact / Email / Phone → Provide detail where available

Conflicts of Interest* → Disclose any personal or company-related conflicts. If “Yes,” provide detail.

Description of Services* → What the vendor will do.

Business Need* → Why XBTO needs this vendor (problem solved / objective met).

IT or non-IT service?* → Tick IT or Non-IT (IT - Technology-related systems, software, infrastructure, or IT services | Non-IT – All other services)

Cost of Service* → Provide actual (or estimate), currency, and time horizon if cost is involved.

Ongoing Activities?* → Is the vendor performing services XBTO would otherwise do itself?

Material Impact?* → Would failure materially impact operations, reputation, or compliance?

Redundancy Measures* → Explain how XBTO would manage if the vendor fails.

Legal Documentation* → Upload all related contracts (Master Service Agreements (MSA), Statement of Works (SoW), Terms & Conditions (T&Cs), Order Form etc.).

Additional Information → Add any details relevant to the review.

Date of Submission*

Material / Non-Material Outsourcing -> Risk to populate

Tier (IT Vendors only) -> IT/Cyber to populate

======================================================================

SOP: SOP - Third-Party Requests (Reviewers)

Source: https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0

======================================================================

Third Party Requests - Reviewers

Standard Operating Procedure

Document Control

Introduction

Reviewing third-party vendor requests is a critical part of XBTO’s governance and risk management framework. This Standard Operating Procedure (SOP) provides an overview for reviewers to ensure requests are assessed consistently, thoroughly, and in line with regulatory expectations.

It explains your responsibilities at each stage, how to document approvals or rejections, and the process for manually routing requests through Freshservice, while maintaining all supporting documentation in Google Drive.

Overview

All new vendor requests are submitted by the Relationship Manager (RM) through Freshservice. Requests may include IT/Non-IT vendors, outsourcing, or material outsourcing vendors.

Review sequence (manual routing):

Relationship Manager - request submission.

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

⚠️ Notes:

Freshservice is for workflow management only; all due diligence documents must be uploaded and maintained in Compliance & Risk Google Drive.

Risk will add a link to the related Google Drive folder in the Freshservice request for easy reference.

Each reviewer must manually pass the request to the next reviewer once their assessment is complete.

Reviewer Responsibilities & Steps

How to Complete Your Review

Open the ticket - Access via Freshservice dashboard or the email link you receive.

Start your review

On the right-hand side, click the ⋮ (three dots) icon → select “Execute Scenario” → choose the scenario for your role.

A commentary box will appear on the left-hand side.

Document your review

Click Edit, enter your review outcome in the commentary box, then click Update.

Save any supporting evidence in the vendor’s Google Drive folder (link provided by Risk in the first commentary box).

Pass to the next reviewer

On the right-hand side under Properties, update the Group and Agent fields.

Click Update to move the ticket forward in the workflow.

A. Risk (Initial)

Review vendor classification and confirm assigned type (Material Outsourcing, Outsourcing, IT Tier, Non-IT).

Ensure the vendor is appropriately flagged before passing to Compliance.

Add a link to the vendor’s Google Drive folder containing all submitted documentation.

Manually route request to Compliance.

B. Compliance Review

Review due diligence based on vendor type:

Enhanced Screening: Material Outsourcing / Outsourcing (Adverse media / sanctions screening / PEPs for legal entity + key individuals)

Standard Screening: Non-outsourcing vendors (Adverse media / sanctions screening for legal entity only)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Populate the following fields:

Compliance Commentary – summary of due diligence (adverse media / sanctions screening / PEP) findings

Compliance Approval (Y/N)

Y: Manually route request to Cybersecurity

N: Populate Rationale for Rejection, notify RM, stop workflow until resubmission

C. Cybersecurity Review

Review vendor’s cybersecurity and resilience controls (if applicable).

Ensure that for all IT vendors the Tier field is correctly populated (Edit the initial request to add the Tier)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

Cybersecurity Commentary – include conditions for approval if needed

Cybersecurity Approval (Y/N)

Y: Manually route to IT (if IT-related) or Legal

N: Populate Rationale for Rejection, notify RM

D. IT Review

Review IT-specific functionality or infrastructure services (if IT vendor).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

IT Commentary – include conditions for approval if needed

IT Approval (Y/N)

Y: Manually route to Legal

N: Populate Rationale for Rejection, notify RM

E. Legal Review

Review vendor contracts and documentation (MSA, SoW, T&Cs, Order Forms etc.).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Provide commentary relevant to compliance, contract terms, Finance considerations etc. (where applicable).

Complete Legal Approval of Vendor (Y/N)

Y: Forward to Finance (if cost applies) or back to Risk for final review

N: Populate Rationale for Rejection and notify RM

Contract discussions or amendments may occur offline, but the final documentation must be uploaded to Google Drive.

F. Finance Review (If Cost Applies)

Review cost/budget information.

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Use the budget approval matrix to determine approvers.

Complete:

Financial Commentary – optional notes on budget or approvals

Financial Approval (Y/N)

Y: Proceed to Risk Final Review

N: Populate Rationale for Rejection, notify RM

G. Risk Review (Final)

Confirm all approvals (Compliance, Cybersecurity, IT, Legal, Finance) are complete.

Stamp request with Completion Date if approved.

If any step is rejected, stamp with Rejection Date.

If RM wishes to continue with a rejected vendor, they may request an exception via the Risk Committee.

======================================================================

SOP: SOP - Account Closures

Source: https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0

======================================================================

Account Closures

Standard Operating Procedure

Document Control

Introduction

This Account Closure standard operating procedure (“SOP”) outlines the processing of closing accounts at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Account Closures.

Overview

An account closure consists of disabling a customer’s profile, account(s), and access credentials, in order to prevent further access and activity. Account closures can occur for three main reasons:

Customer Request - The customer has indicated that they no longer wish to have an account with

Account Inactivity - It has been determined that a customer’s account(s) have had no activity in the 6 months prior to review.

ML-TF Concerns - As the result of a review of the customer and their account activity, Compliance has determined that:

The customer’s activity presents significant money laundering, terrorist financing, and/or financial crime related concerns, or,

The continued servicing of the customer’s account(s) is no longer within the Company’s risk appetite or tolerance.

In either case, when the customer's account is disabled, a status of either ‘Closed’ or ‘Terminated’ is applied.

The ‘Closed’ status is applied for accounts that were disabled by Customer Request;

The ‘Terminated’ status is applied for accounts that were disabled due to Account Inactivity or ML-TF Concerns.

Disabling an account ensures that customer data is retained, in accordance with the record-keeping obligations under the Proceeds of Crime Regulations.

An account closure is considered to be complete when:

The customer’s account(s) are at a zero balance, and,

All levels of the customer’s profile are disabled.

Account Closure by Customer Request

Step 1: Determine account balance(s)

Before a customer account can be closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 1

Step 2: Disable Customer

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 2

Request: Full account closure

If the customer has requested a full closure of all accounts, Client Services can facilitate this by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 3

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure.

Screenshot 4

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Request: Single account closure

If the customer has requested a closure of a specific account only, Client Services can facilitate this by using the search function under the Accounts level, identifying the specific account, and clicking ‘Disable Account’ under “Actions”.

Screenshot 5

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 6

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

**File-Type**: Knowledge Source

**Source-Type**: Primary Knowledge

**Last-Updated**: 2025-11-06

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

Includes the following SOPs in full:

- SOP - Third-Party Requests (Relationship Manager) (https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0)
- SOP - Third-Party Requests (Reviewers) (https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0)
- SOP - Account Closures (https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0)
- SOP - Fiat / Sanctions Processing (https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0)
- SOP - Sanctions Screening for Travel Rule (https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0)
- Travel Rule Procedure (https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0)
======================================================================

SOP: SOP - Third-Party Requests (Relationship Manager)

Source: https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0

======================================================================

Third Party Requests

Standard Operating Procedure

Document Control

Introduction

Engaging third-party vendors is an important part of how XBTO delivers its services. To manage these relationships effectively, all new vendor requests must follow a standardised review. This ensures that XBTO’s use of vendors is consistent with regulatory expectations, supports business objectives, and protects the firm from operational, legal, and compliance risks.

This Standard Operating Procedure (SOP) outlines the steps for Relationship Managers when submitting a third-party request in Freshservice.

Workflow Overview

After you submit a vendor request in Freshservice, it will go through the following reviews:

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

Key Responsibilities of the Relationship Manager

Submit complete and accurate information in Freshservice.

Upload all relevant legal documentation (including drafts).

Act as the main point of contact with the vendor throughout the process.

Conduct periodic reviews of the vendor once onboarded (service levels, performance, risk issues).

Instructions for Submission in Freshservice

Use this process only for business-critical vendors:

Outsourcing or material outsourcing vendors (services XBTO would otherwise perform itself).

IT vendors with system access or handling data.

Vendors essential to XBTO’s regulated or core operations.

When submitting a new vendor request in Freshservice, please complete all mandatory fields (*) and any other fields that are relevant.

⚠️ Note: Freshservice will display all questions, but not all will apply to every vendor. Only complete what is relevant to your case.

Log into via Okta (SSO)

Select ‘Request a service’ > ‘Third Party Vendor request’

Complete submission form :

Requestor Name* → Name of person completing the form

Relationship Manager* → Name as the internal RM who owns this vendor relationship.

XBTO Legal Entity* → Which XBTO entities will contract with the vendor.

Function* → Which Function (Department) will use this vendor.

Vendor Name* → Full legal name.

Website / Address / Contact / Email / Phone → Provide detail where available

Conflicts of Interest* → Disclose any personal or company-related conflicts. If “Yes,” provide detail.

Description of Services* → What the vendor will do.

Business Need* → Why XBTO needs this vendor (problem solved / objective met).

IT or non-IT service?* → Tick IT or Non-IT (IT - Technology-related systems, software, infrastructure, or IT services | Non-IT – All other services)

Cost of Service* → Provide actual (or estimate), currency, and time horizon if cost is involved.

Ongoing Activities?* → Is the vendor performing services XBTO would otherwise do itself?

Material Impact?* → Would failure materially impact operations, reputation, or compliance?

Redundancy Measures* → Explain how XBTO would manage if the vendor fails.

Legal Documentation* → Upload all related contracts (Master Service Agreements (MSA), Statement of Works (SoW), Terms & Conditions (T&Cs), Order Form etc.).

Additional Information → Add any details relevant to the review.

Date of Submission*

Material / Non-Material Outsourcing -> Risk to populate

Tier (IT Vendors only) -> IT/Cyber to populate

======================================================================

SOP: SOP - Third-Party Requests (Reviewers)

Source: https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0

======================================================================

Third Party Requests - Reviewers

Standard Operating Procedure

Document Control

Introduction

Reviewing third-party vendor requests is a critical part of XBTO’s governance and risk management framework. This Standard Operating Procedure (SOP) provides an overview for reviewers to ensure requests are assessed consistently, thoroughly, and in line with regulatory expectations.

It explains your responsibilities at each stage, how to document approvals or rejections, and the process for manually routing requests through Freshservice, while maintaining all supporting documentation in Google Drive.

Overview

All new vendor requests are submitted by the Relationship Manager (RM) through Freshservice. Requests may include IT/Non-IT vendors, outsourcing, or material outsourcing vendors.

Review sequence (manual routing):

Relationship Manager - request submission.

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

⚠️ Notes:

Freshservice is for workflow management only; all due diligence documents must be uploaded and maintained in Compliance & Risk Google Drive.

Risk will add a link to the related Google Drive folder in the Freshservice request for easy reference.

Each reviewer must manually pass the request to the next reviewer once their assessment is complete.

Reviewer Responsibilities & Steps

How to Complete Your Review

Open the ticket - Access via Freshservice dashboard or the email link you receive.

Start your review

On the right-hand side, click the ⋮ (three dots) icon → select “Execute Scenario” → choose the scenario for your role.

A commentary box will appear on the left-hand side.

Document your review

Click Edit, enter your review outcome in the commentary box, then click Update.

Save any supporting evidence in the vendor’s Google Drive folder (link provided by Risk in the first commentary box).

Pass to the next reviewer

On the right-hand side under Properties, update the Group and Agent fields.

Click Update to move the ticket forward in the workflow.

A. Risk (Initial)

Review vendor classification and confirm assigned type (Material Outsourcing, Outsourcing, IT Tier, Non-IT).

Ensure the vendor is appropriately flagged before passing to Compliance.

Add a link to the vendor’s Google Drive folder containing all submitted documentation.

Manually route request to Compliance.

B. Compliance Review

Review due diligence based on vendor type:

Enhanced Screening: Material Outsourcing / Outsourcing (Adverse media / sanctions screening / PEPs for legal entity + key individuals)

Standard Screening: Non-outsourcing vendors (Adverse media / sanctions screening for legal entity only)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Populate the following fields:

Compliance Commentary – summary of due diligence (adverse media / sanctions screening / PEP) findings

Compliance Approval (Y/N)

Y: Manually route request to Cybersecurity

N: Populate Rationale for Rejection, notify RM, stop workflow until resubmission

C. Cybersecurity Review

Review vendor’s cybersecurity and resilience controls (if applicable).

Ensure that for all IT vendors the Tier field is correctly populated (Edit the initial request to add the Tier)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

Cybersecurity Commentary – include conditions for approval if needed

Cybersecurity Approval (Y/N)

Y: Manually route to IT (if IT-related) or Legal

N: Populate Rationale for Rejection, notify RM

D. IT Review

Review IT-specific functionality or infrastructure services (if IT vendor).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

IT Commentary – include conditions for approval if needed

IT Approval (Y/N)

Y: Manually route to Legal

N: Populate Rationale for Rejection, notify RM

E. Legal Review

Review vendor contracts and documentation (MSA, SoW, T&Cs, Order Forms etc.).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Provide commentary relevant to compliance, contract terms, Finance considerations etc. (where applicable).

Complete Legal Approval of Vendor (Y/N)

Y: Forward to Finance (if cost applies) or back to Risk for final review

N: Populate Rationale for Rejection and notify RM

Contract discussions or amendments may occur offline, but the final documentation must be uploaded to Google Drive.

F. Finance Review (If Cost Applies)

Review cost/budget information.

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Use the budget approval matrix to determine approvers.

Complete:

Financial Commentary – optional notes on budget or approvals

Financial Approval (Y/N)

Y: Proceed to Risk Final Review

N: Populate Rationale for Rejection, notify RM

G. Risk Review (Final)

Confirm all approvals (Compliance, Cybersecurity, IT, Legal, Finance) are complete.

Stamp request with Completion Date if approved.

If any step is rejected, stamp with Rejection Date.

If RM wishes to continue with a rejected vendor, they may request an exception via the Risk Committee.

======================================================================

SOP: SOP - Account Closures

Source: https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0

======================================================================

Account Closures

Standard Operating Procedure

Document Control

Introduction

This Account Closure standard operating procedure (“SOP”) outlines the processing of closing accounts at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Account Closures.

Overview

An account closure consists of disabling a customer’s profile, account(s), and access credentials, in order to prevent further access and activity. Account closures can occur for three main reasons:

Customer Request - The customer has indicated that they no longer wish to have an account with

Account Inactivity - It has been determined that a customer’s account(s) have had no activity in the 6 months prior to review.

ML-TF Concerns - As the result of a review of the customer and their account activity, Compliance has determined that:

The customer’s activity presents significant money laundering, terrorist financing, and/or financial crime related concerns, or,

The continued servicing of the customer’s account(s) is no longer within the Company’s risk appetite or tolerance.

In either case, when the customer's account is disabled, a status of either ‘Closed’ or ‘Terminated’ is applied.

The ‘Closed’ status is applied for accounts that were disabled by Customer Request;

The ‘Terminated’ status is applied for accounts that were disabled due to Account Inactivity or ML-TF Concerns.

Disabling an account ensures that customer data is retained, in accordance with the record-keeping obligations under the Proceeds of Crime Regulations.

An account closure is considered to be complete when:

The customer’s account(s) are at a zero balance, and,

All levels of the customer’s profile are disabled.

Account Closure by Customer Request

Step 1: Determine account balance(s)

Before a customer account can be closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 1

Step 2: Disable Customer

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 2

Request: Full account closure

If the customer has requested a full closure of all accounts, Client Services can facilitate this by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 3

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure.

Screenshot 4

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Request: Single account closure

If the customer has requested a closure of a specific account only, Client Services can facilitate this by using the search function under the Accounts level, identifying the specific account, and clicking ‘Disable Account’ under “Actions”.

Screenshot 5

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 6

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Step 3: Quorum Approval

Using the ‘Disable Organization’ and ‘Disable Account’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 7

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to Account Inactivity

Step 1: Determine account balance(s)

If the inactive account(s) to be closed have a positive balance, Client Services should attempt to contact the client, arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 8

Step 2: Disable Customer’s Profile

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 9

Client Services can initiate an inactive customer account closure by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 10

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 11

As the account(s) are being closed due to inactivity, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reference the customer’s inactivity.

Step 3: Quorum Approval

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 12

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to ML-TF Concerns

Step 1: Consider ML-TF Risks

The procedure for Account Closures due to ML-TF Concerns, is informed by the determination of Compliance as to whether the ML-TF concern(s) are Potentially Reportable or Not Potentially Reportable:

Potentially Reportable - Compliance has observed, or has received internal reports of, unusual or suspicious customer activity;

Not Potentially Reportable - Compliance has determined that no unusual or suspicious customer activity has been observed.

If the ML-TF Concerns are Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues with Steps 2 & 3 only, as described below, and ends with the SAR (Suspicious Activity Reporting) Procedure.

If the ML-TF Concerns are Not Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues, with Steps 2-4, as described below.

Step 2: Disable Customer Profile

In the event that Compliance determines that a customer and their associated accounts should be closed due to ML-TF Concerns, they should immediately disable the customer’s access to the account(s), regardless of the balance held.

This can be achieved by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”.

Screenshot 13

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 14

As the account(s) are being closed due to ML/TF/FC concerns, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reflect the decision by Compliance.

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 15

Once the Quorum is approved, the customer’s account(s) will be disabled. The customer will no longer be able to deposit and trade.

Step 3: Edit User Permissions

In order to prevent the customer from withdrawing funds from their account(s), Compliance should edit the user permissions for the customer’s profile.

To achieve this, navigate to the User level for the customer by using the search function. Then, under “Accounts” click ‘Edit User Role’ for an account, . This will open the Permissions screen, .

Screenshot 16

Screenshot 17

Under “Withdrawals” change the values for ‘Can Withdraw Crypto’ and ‘Can Withdraw Fiat’ to “No”, using the drop-down selection, as .

Screenshot 18

Under “Transfer Fiat and Crypto” change all values for to “No”, using the drop-down selection, ..

Screenshot 19

Repeat this step for each account associated with the customer.

Step 4: Determine account balance(s)

Before a customer account can be considered closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s).

Screenshot 20

Compliance must apply sanctions screening measures on the intended destination of any customer assets, before transferring, or allowing the transfer, of said assets off the platform.

======================================================================

SOP: SOP - Fiat / Sanctions Processing

Source: https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0

======================================================================

Fiat /Sanctions Processing Escalations

Standard Operating Procedure

Document Control

Introduction

This Escalation by Fiance to Compliance standard operating procedure (“SOP”) outlines the process of escalating the transactions to compliance for sanctions screening at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to escalation of transactions by Finance to Compliance.

Overview

Finance must escalate cases of fiat deposits and withdrawals to compliance for sanctions screening in situations where the parties involved have not been previously screened and are not set up for ongoing sanctions screening. Compliance is responsible for conducting the sanctions screening of the parties involved in the transaction and configuring them for ongoing screening, based on the scenarios outlined below.

Escalation Notification

Escalation should be through dedicated slack channel notification, Team-fiat-escalation-screening

Escalation Scenarios

Fiat Received from non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a fiat deposit is received from a bank not on the whitelist, Finance will escalate the case to Compliance via the Slack channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat Received from third party:

According to the user agreement between XBTO and the client, fiat deposits can only be accepted from the user's own bank account.

If a fiat deposit is received from a third-party bank account, Finance must escalate the case to Compliance for sanctions screening.

Compliance will conduct a sanctions screening of the Originator's Name using ComplyAdvantage.

If no match is found, Compliance will instruct Finance to return the funds to the originator. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to third party:

As per the user agreement between XBTO and the client, fiat withdrawals can only be processed to the user's own bank account.

If a withdrawal request is made to a third-party bank account, Finance must escalate the case to Compliance for sanctions screening via the Slack channel.

Compliance will perform a sanctions screening of the Beneficiary's name using ComplyAdvantage.

If no match is found, Compliance will direct Finance to reject the request. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a request is received for withdrawal to non whitelisted banks,Finance must escalate the case to Compliance for sanctions screening through Slack Channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

======================================================================

SOP: SOP - Sanctions Screening for Travel Rule

Source: https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0

======================================================================

Sanctions Screening for Travel Rule (ComplyAdvantage)

Standard Operating Procedure

Document Control

Introduction

**File-Type**: Knowledge Source

**Source-Type**: Primary Knowledge

**Last-Updated**: 2025-11-06

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

Includes the following SOPs in full:

- SOP - Third-Party Requests (Relationship Manager) (https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0)
- SOP - Third-Party Requests (Reviewers) (https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0)
- SOP - Account Closures (https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0)
- SOP - Fiat / Sanctions Processing (https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0)
- SOP - Sanctions Screening for Travel Rule (https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0)
- Travel Rule Procedure (https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0)
======================================================================

SOP: SOP - Third-Party Requests (Relationship Manager)

Source: https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0

======================================================================

Third Party Requests

Standard Operating Procedure

Document Control

Introduction

Engaging third-party vendors is an important part of how XBTO delivers its services. To manage these relationships effectively, all new vendor requests must follow a standardised review. This ensures that XBTO’s use of vendors is consistent with regulatory expectations, supports business objectives, and protects the firm from operational, legal, and compliance risks.

This Standard Operating Procedure (SOP) outlines the steps for Relationship Managers when submitting a third-party request in Freshservice.

Workflow Overview

After you submit a vendor request in Freshservice, it will go through the following reviews:

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

Key Responsibilities of the Relationship Manager

Submit complete and accurate information in Freshservice.

Upload all relevant legal documentation (including drafts).

Act as the main point of contact with the vendor throughout the process.

Conduct periodic reviews of the vendor once onboarded (service levels, performance, risk issues).

Instructions for Submission in Freshservice

Use this process only for business-critical vendors:

Outsourcing or material outsourcing vendors (services XBTO would otherwise perform itself).

IT vendors with system access or handling data.

Vendors essential to XBTO’s regulated or core operations.

When submitting a new vendor request in Freshservice, please complete all mandatory fields (*) and any other fields that are relevant.

⚠️ Note: Freshservice will display all questions, but not all will apply to every vendor. Only complete what is relevant to your case.

Log into via Okta (SSO)

Select ‘Request a service’ > ‘Third Party Vendor request’

Complete submission form :

Requestor Name* → Name of person completing the form

Relationship Manager* → Name as the internal RM who owns this vendor relationship.

XBTO Legal Entity* → Which XBTO entities will contract with the vendor.

Function* → Which Function (Department) will use this vendor.

Vendor Name* → Full legal name.

Website / Address / Contact / Email / Phone → Provide detail where available

Conflicts of Interest* → Disclose any personal or company-related conflicts. If “Yes,” provide detail.

Description of Services* → What the vendor will do.

Business Need* → Why XBTO needs this vendor (problem solved / objective met).

IT or non-IT service?* → Tick IT or Non-IT (IT - Technology-related systems, software, infrastructure, or IT services | Non-IT – All other services)

Cost of Service* → Provide actual (or estimate), currency, and time horizon if cost is involved.

Ongoing Activities?* → Is the vendor performing services XBTO would otherwise do itself?

Material Impact?* → Would failure materially impact operations, reputation, or compliance?

Redundancy Measures* → Explain how XBTO would manage if the vendor fails.

Legal Documentation* → Upload all related contracts (Master Service Agreements (MSA), Statement of Works (SoW), Terms & Conditions (T&Cs), Order Form etc.).

Additional Information → Add any details relevant to the review.

Date of Submission*

Material / Non-Material Outsourcing -> Risk to populate

Tier (IT Vendors only) -> IT/Cyber to populate

======================================================================

SOP: SOP - Third-Party Requests (Reviewers)

Source: https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0

======================================================================

Third Party Requests - Reviewers

Standard Operating Procedure

Document Control

Introduction

Reviewing third-party vendor requests is a critical part of XBTO’s governance and risk management framework. This Standard Operating Procedure (SOP) provides an overview for reviewers to ensure requests are assessed consistently, thoroughly, and in line with regulatory expectations.

It explains your responsibilities at each stage, how to document approvals or rejections, and the process for manually routing requests through Freshservice, while maintaining all supporting documentation in Google Drive.

Overview

All new vendor requests are submitted by the Relationship Manager (RM) through Freshservice. Requests may include IT/Non-IT vendors, outsourcing, or material outsourcing vendors.

Review sequence (manual routing):

Relationship Manager - request submission.

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

⚠️ Notes:

Freshservice is for workflow management only; all due diligence documents must be uploaded and maintained in Compliance & Risk Google Drive.

Risk will add a link to the related Google Drive folder in the Freshservice request for easy reference.

Each reviewer must manually pass the request to the next reviewer once their assessment is complete.

Reviewer Responsibilities & Steps

How to Complete Your Review

Open the ticket - Access via Freshservice dashboard or the email link you receive.

Start your review

On the right-hand side, click the ⋮ (three dots) icon → select “Execute Scenario” → choose the scenario for your role.

A commentary box will appear on the left-hand side.

Document your review

Click Edit, enter your review outcome in the commentary box, then click Update.

Save any supporting evidence in the vendor’s Google Drive folder (link provided by Risk in the first commentary box).

Pass to the next reviewer

On the right-hand side under Properties, update the Group and Agent fields.

Click Update to move the ticket forward in the workflow.

A. Risk (Initial)

Review vendor classification and confirm assigned type (Material Outsourcing, Outsourcing, IT Tier, Non-IT).

Ensure the vendor is appropriately flagged before passing to Compliance.

Add a link to the vendor’s Google Drive folder containing all submitted documentation.

Manually route request to Compliance.

B. Compliance Review

Review due diligence based on vendor type:

Enhanced Screening: Material Outsourcing / Outsourcing (Adverse media / sanctions screening / PEPs for legal entity + key individuals)

Standard Screening: Non-outsourcing vendors (Adverse media / sanctions screening for legal entity only)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Populate the following fields:

Compliance Commentary – summary of due diligence (adverse media / sanctions screening / PEP) findings

Compliance Approval (Y/N)

Y: Manually route request to Cybersecurity

N: Populate Rationale for Rejection, notify RM, stop workflow until resubmission

C. Cybersecurity Review

Review vendor’s cybersecurity and resilience controls (if applicable).

Ensure that for all IT vendors the Tier field is correctly populated (Edit the initial request to add the Tier)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

Cybersecurity Commentary – include conditions for approval if needed

Cybersecurity Approval (Y/N)

Y: Manually route to IT (if IT-related) or Legal

N: Populate Rationale for Rejection, notify RM

D. IT Review

Review IT-specific functionality or infrastructure services (if IT vendor).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

IT Commentary – include conditions for approval if needed

IT Approval (Y/N)

Y: Manually route to Legal

N: Populate Rationale for Rejection, notify RM

E. Legal Review

Review vendor contracts and documentation (MSA, SoW, T&Cs, Order Forms etc.).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Provide commentary relevant to compliance, contract terms, Finance considerations etc. (where applicable).

Complete Legal Approval of Vendor (Y/N)

Y: Forward to Finance (if cost applies) or back to Risk for final review

N: Populate Rationale for Rejection and notify RM

Contract discussions or amendments may occur offline, but the final documentation must be uploaded to Google Drive.

F. Finance Review (If Cost Applies)

Review cost/budget information.

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Use the budget approval matrix to determine approvers.

Complete:

Financial Commentary – optional notes on budget or approvals

Financial Approval (Y/N)

Y: Proceed to Risk Final Review

N: Populate Rationale for Rejection, notify RM

G. Risk Review (Final)

Confirm all approvals (Compliance, Cybersecurity, IT, Legal, Finance) are complete.

Stamp request with Completion Date if approved.

If any step is rejected, stamp with Rejection Date.

If RM wishes to continue with a rejected vendor, they may request an exception via the Risk Committee.

======================================================================

SOP: SOP - Account Closures

Source: https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0

======================================================================

Account Closures

Standard Operating Procedure

Document Control

Introduction

This Account Closure standard operating procedure (“SOP”) outlines the processing of closing accounts at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Account Closures.

Overview

An account closure consists of disabling a customer’s profile, account(s), and access credentials, in order to prevent further access and activity. Account closures can occur for three main reasons:

Customer Request - The customer has indicated that they no longer wish to have an account with

Account Inactivity - It has been determined that a customer’s account(s) have had no activity in the 6 months prior to review.

ML-TF Concerns - As the result of a review of the customer and their account activity, Compliance has determined that:

The customer’s activity presents significant money laundering, terrorist financing, and/or financial crime related concerns, or,

The continued servicing of the customer’s account(s) is no longer within the Company’s risk appetite or tolerance.

In either case, when the customer's account is disabled, a status of either ‘Closed’ or ‘Terminated’ is applied.

The ‘Closed’ status is applied for accounts that were disabled by Customer Request;

The ‘Terminated’ status is applied for accounts that were disabled due to Account Inactivity or ML-TF Concerns.

Disabling an account ensures that customer data is retained, in accordance with the record-keeping obligations under the Proceeds of Crime Regulations.

An account closure is considered to be complete when:

The customer’s account(s) are at a zero balance, and,

All levels of the customer’s profile are disabled.

Account Closure by Customer Request

Step 1: Determine account balance(s)

Before a customer account can be closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 1

Step 2: Disable Customer

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 2

Request: Full account closure

If the customer has requested a full closure of all accounts, Client Services can facilitate this by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 3

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure.

Screenshot 4

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Request: Single account closure

If the customer has requested a closure of a specific account only, Client Services can facilitate this by using the search function under the Accounts level, identifying the specific account, and clicking ‘Disable Account’ under “Actions”.

Screenshot 5

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 6

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Step 3: Quorum Approval

Using the ‘Disable Organization’ and ‘Disable Account’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 7

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to Account Inactivity

Step 1: Determine account balance(s)

If the inactive account(s) to be closed have a positive balance, Client Services should attempt to contact the client, arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 8

Step 2: Disable Customer’s Profile

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 9

Client Services can initiate an inactive customer account closure by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 10

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 11

As the account(s) are being closed due to inactivity, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reference the customer’s inactivity.

Step 3: Quorum Approval

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 12

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to ML-TF Concerns

Step 1: Consider ML-TF Risks

The procedure for Account Closures due to ML-TF Concerns, is informed by the determination of Compliance as to whether the ML-TF concern(s) are Potentially Reportable or Not Potentially Reportable:

Potentially Reportable - Compliance has observed, or has received internal reports of, unusual or suspicious customer activity;

Not Potentially Reportable - Compliance has determined that no unusual or suspicious customer activity has been observed.

If the ML-TF Concerns are Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues with Steps 2 & 3 only, as described below, and ends with the SAR (Suspicious Activity Reporting) Procedure.

If the ML-TF Concerns are Not Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues, with Steps 2-4, as described below.

Step 2: Disable Customer Profile

In the event that Compliance determines that a customer and their associated accounts should be closed due to ML-TF Concerns, they should immediately disable the customer’s access to the account(s), regardless of the balance held.

This can be achieved by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”.

Screenshot 13

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 14

As the account(s) are being closed due to ML/TF/FC concerns, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reflect the decision by Compliance.

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 15

Once the Quorum is approved, the customer’s account(s) will be disabled. The customer will no longer be able to deposit and trade.

Step 3: Edit User Permissions

In order to prevent the customer from withdrawing funds from their account(s), Compliance should edit the user permissions for the customer’s profile.

To achieve this, navigate to the User level for the customer by using the search function. Then, under “Accounts” click ‘Edit User Role’ for an account, . This will open the Permissions screen, .

Screenshot 16

Screenshot 17

Under “Withdrawals” change the values for ‘Can Withdraw Crypto’ and ‘Can Withdraw Fiat’ to “No”, using the drop-down selection, as .

Screenshot 18

Under “Transfer Fiat and Crypto” change all values for to “No”, using the drop-down selection, ..

Screenshot 19

Repeat this step for each account associated with the customer.

Step 4: Determine account balance(s)

Before a customer account can be considered closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s).

Screenshot 20

Compliance must apply sanctions screening measures on the intended destination of any customer assets, before transferring, or allowing the transfer, of said assets off the platform.

======================================================================

SOP: SOP - Fiat / Sanctions Processing

Source: https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0

======================================================================

Fiat /Sanctions Processing Escalations

Standard Operating Procedure

Document Control

Introduction

This Escalation by Fiance to Compliance standard operating procedure (“SOP”) outlines the process of escalating the transactions to compliance for sanctions screening at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to escalation of transactions by Finance to Compliance.

Overview

Finance must escalate cases of fiat deposits and withdrawals to compliance for sanctions screening in situations where the parties involved have not been previously screened and are not set up for ongoing sanctions screening. Compliance is responsible for conducting the sanctions screening of the parties involved in the transaction and configuring them for ongoing screening, based on the scenarios outlined below.

Escalation Notification

Escalation should be through dedicated slack channel notification, Team-fiat-escalation-screening

Escalation Scenarios

Fiat Received from non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a fiat deposit is received from a bank not on the whitelist, Finance will escalate the case to Compliance via the Slack channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat Received from third party:

According to the user agreement between XBTO and the client, fiat deposits can only be accepted from the user's own bank account.

If a fiat deposit is received from a third-party bank account, Finance must escalate the case to Compliance for sanctions screening.

Compliance will conduct a sanctions screening of the Originator's Name using ComplyAdvantage.

If no match is found, Compliance will instruct Finance to return the funds to the originator. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to third party:

As per the user agreement between XBTO and the client, fiat withdrawals can only be processed to the user's own bank account.

If a withdrawal request is made to a third-party bank account, Finance must escalate the case to Compliance for sanctions screening via the Slack channel.

Compliance will perform a sanctions screening of the Beneficiary's name using ComplyAdvantage.

If no match is found, Compliance will direct Finance to reject the request. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a request is received for withdrawal to non whitelisted banks,Finance must escalate the case to Compliance for sanctions screening through Slack Channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

======================================================================

SOP: SOP - Sanctions Screening for Travel Rule

Source: https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0

======================================================================

Sanctions Screening for Travel Rule (ComplyAdvantage)

Standard Operating Procedure

Document Control

Introduction

This standard operating procedure (“SOP”) outlines the processing of screening against sanctions lists as part of travel rule processing at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to screening for travel rule.

Overview:

Originator and Beneficiary name must be screened in accordance with Travel Rule regulatory requirements to ensure that XBTO as an organisation does not interact with any sanctioned individual or entity.

For this purpose XBTO has implemented this SOP and will be using screening solution ComplyAdvantage to meet the requirements. ComplyAdvantage is integrated with Notabene and screening alerts can be accessed through Notabene platform but will be handled in ComplyAdvantage.

Following will be subjected to screening through ComplyAdvantage.

Outgoing transfers (withdrawals) names of the Beneficiary of withdrawal

Incoming transfers (deposits) name of the originator of deposit

Step 1: Notification

If the screening results in the generation of alerts, these alerts could be notified by Slack Channel ( Name to be inserted once slack channel is ready).

Alternatively the alert can also be seen in Notabene

Path: Transfers—->Out Box or In Box-> Click on icon “i”

Once clicked on icon “i” the following screen appears, click on tab Counter Party Address Sanctioned

Step 2: Access Alert

The alert can be accessed following two ways:

From Notabene: Click on the counter party screening alert as shown in step 1 from Notabene.

From Comply Advantage: Log into ComplyAdvantage using .

Step 3: Handle Alert

Handle the alert in ComplyAdvantage using following steps:

Step 3.1: Assigning the alert

Compliance Officer/MLRO assigns the alert to self or any staff of the compliance department using ComplyAdvantage under tab Case Management—> Click on Case Name as shown below.

Then by selecting the name of the staff to be assigned with the responsibility of handling alert as shown below

Step 3.2: Investigation

The Officer will investigate the alert comparing the details of the screened person/entity with the details on the list. If needed the officer will obtain further information from SumSub, KYC/KYB Questionnaire

Step 3.3: Resolve match

Post investigation in step 3.2 , Review and Dispose alerts as follows.

Match Status: Select one of the Status from the dropdown list based on the outcome of review.

Unknown

False Positive

Potential Match

True Positive

Step 4: Escalation and Reporting

If the Match is True Positive on the list, escalation to MLRO for further investigation and reporting to local authorities as per regulatory requirements is needed.

======================================================================

SOP: Travel Rule Procedure

Source: https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0

======================================================================

Travel Rule

Standard Operating Procedure

Document Control

Introduction

This Travel Rule standard operating procedure (“SOP”) outlines the processing of travel rule messages at XBTO.

It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Travel Rule.

Procedure Objective

The purpose and objective of this procedure is to provide the operational guidance in relation to how travel rule messages are processed using the . It is highly recommended that the reader references the for visuals and additional context.

Scope

Blockchain wallet screening

Although Notabene does have the functionality to initiate the wallet screening (using Chainalysis) the configuration currently adopted places the initiation of wallet screening outside of Notabene. The rationale behind this decision is based upon the fact that Notabene only facilitates the initiation of the pre-screen and not the subsequent registration using KYT. Thus, the wallet screening process occurs immediately after receiving (travel rule message) status update from Notabene.

Background

Travel Rule processing does not necessarily result with (additional) manual processing. This manual processing will only be required when either key information is missing from the message or that beneficiaries (for withdrawals) or originators (from deposits) have name matches identified during the sanction screening process.

It is vitally important to understand and be aware that travel rule messages and blockchain settlement are independent of each other and that for deposits Stablehouse/XBOTI is at the mercy of the originating VASP.

Transfer Status

All travel rule messages carry a particular status. It is important to recognise and understand that message statuses differ depending on which perspective it is being viewed.

Transfer statuses are located within the “TRANSFERS” tab on the Notabene Platform

Outgoing Messages (withdrawals)

Incoming Messages (deposits)

Message Processing

Travel Rule message processing is based upon a rules based environment, which are

Sanctions lists based rules

Risk appetite rules, which fundamentally are based upon risk appetite.

A Slack Channel has been configured which notifies channel members when there is a travel rule message that requires attention. The channel is titled [platform_travel-rule-alerts]. It is a private channel, thereby requiring invitation to join.

The purpose of the channel is to notify the relevant persons within compliance that a message requires attention.

It is vitally important that all stakeholders understand that blockchain settlement, in the case of withdrawals, and credit of virtual assets to the customer account, in the case of deposits will not occur until the travel rule message has been dealt with.

Withdrawals

The alerts in relation to withdrawals have little if any external dependencies, thereby allowing the dispositioning to be completed in a timely manner.

The following scenarios will result in a Slack notification indicating that a particular travel rule message requires dispositioning.

Sanctions-based screening alerts

The sanctions screening of the beneficiary to the withdrawal is initiated with API integration from Notabene into ComplyAdvantage.

From the Notabene Dashboard

Under the Outgoing Menu

Select Outbox

Locate the travel rule message

Click on ℹ️ which opens transaction details

The transaction details by default required decryption

Scrolling down the screen will take the user to the Blockchain Transaction Information where hyperlinks when selected will take the user to ComplyAdvantage where the sanctions alert must be dispositioned.

Dispositioning of alert in Complyadvantage:

With the sanctions screening alert dispositioned in ComplyAdvantage the user must return to the Notabene Dashboard and disposition the travel rule message, which has one of two outcome per table below

Risk appetite based rules

The risk based rules are configured to ensure that Stablehouse/ XBTOI only engages with ‘trusted VASPs’

Currently there are five outgoing rule configurations.

Waiting for data alerts

For withdrawals any alert under this section are highlighting that Stablehouse/XBTOI has not correctly configured the travel rule message as key information is missing

Deposits

Processing travel rule alerts in relation to deposits, when compared to withdrawals, is more challenging for the simple fact that blockchain settlement, i.e. the deposit into the customers wallet and receipt of travel rule message is independent of each other.

As with the withdrawals alerts are notified through the Slack channel.

With deposits it will be possible that one deposit into customers wallet will generate two types of alerts, as follows

, and

and

Missing data

This scenario will only occur when there has been a deposit into the customers wallet and there is no accompanying travel rule message. At this point of processing Stablehouse/XBOTI has no information on who the originating VASP and originating sender is, thus rendering it impossible to conduct sanctions screening rules and the risk appetite based rules.

From the Notabene dashboard

Under Incoming Menu

Select Waiting for Data

Identify which transfer is to be processed by double clicking on the ℹ️ icon

Double click on DECRYPT to read the data

Upon double clicking, the user is able to read the Personal Identifiable Information, in relation to who the beneficiary is, i.e. the Stablehouse/XBTOI customer.

For illustration purposes, located above the beneficiary personal information is the originator personal information, in this example we can see that all information is blank

In order to conduct sanctions screening and the risk appetite based rules, this information is needed and the only method available is to contact the customer. Until the customer provides the missing information the deposited funds cannot be made available to the customer.

Contacting the customer

Up on receipt of the manual review alert in the slack channel #travel-rule-customer-requests) for transactions without travel rule message, Compliance will send an email using the below template to request to the client through HubSpot.

Once the response is received from the client, Compliance updates the travel rule message manually in Notabene using the following procedure.

Updating the travel rule message

With the missing information obtained from the customer, the travel rule message is updated directly in the Notabene Platform

Edit Transaction

From the Notabene Dashboard

Under the TRANSFERS Menu

Select Waiting for Data either Outbox/Inbox depending on whether the transaction is Deposit or Withdrawal

Locate the travel rule message

Click on icon “Edit Transaction”

Fill in the missing details with details obtained from the client as shown below:

Counter Party Type:

Enter the name of the counter party VASP or Select Non Custodial Originator Wallet depending on the response received from the client.

Originator PII:

Select either Natural Person or Legal Person and enter the PII details of the Originator in the following screen.

Natural Person: If the originator is an Individual.

Legal Person: If the originator is an entity or a company.

Save Changes:

Once the above details are filled in, click on save changes as shown below.

Sanction screening and risk appetite based rules

With all originator information correctly populating the travel rule message transfer, it is now possible to conduct the fundamental controls relating to travel rule, which is the sanctions screening and risk appetite based rules.

The same logic applied for withdrawals applies to deposits, the only difference being that once the alerts have been dispositioned, the virtual assets can be made available to the customer.

Manual Travel Rule Message

If transaction takes place without API integration of Notabene, Manual Travel Rule Message could be created as follows:

From Notabene Dash Board Navigate to

Out Box for creating a Travel Rule Message for withdrawals

In Box for creating a Travel Rule Message for deposits

and then click on Create Transfer.

Upon clicking of Create Transfer, following screen appears requiring following details to be filled in:

Details of Transfer

Counter Party

Originator

Beneficiary

Details of Transfer:

Enter the transfer (transaction) information as shown below.

Counter Party Details:

Enter the name of the counter party VASP or select Non Custodial Beneficiary Wallet if it is a transfer to self hosted wallet.

Originator Information:

Select the Originator either as a Natural Person OR Legal Person based on the transfer and enter the required details as shown below.

Natural Person as Originator:

Legal Person as Originator:

Beneficiary Information:

Select the Beneficiary either as Natural Person OR Legal Person and enter the required details as shown below:

Natural Person as beneficiary:

Legal Person as beneficiary:

Once all details ( Transfer, Counter Party, Originator and Beneficiary) are entered , click on Create a Transfer.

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

**Last-Updated**: 2025-11-06

**Owner**: Risk & Compliance

**Entity**: XBTO Group — Governance Documents — Risk & Compliance **Version**: 2025-10-28 **Jurisdiction**: Global / BMA / FSRA

Includes the following SOPs in full:

- SOP - Third-Party Requests (Relationship Manager) (https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0)
- SOP - Third-Party Requests (Reviewers) (https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0)
- SOP - Account Closures (https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0)
- SOP - Fiat / Sanctions Processing (https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0)
- SOP - Sanctions Screening for Travel Rule (https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0)
- Travel Rule Procedure (https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0)
======================================================================

SOP: SOP - Third-Party Requests (Relationship Manager)

Source: https://docs.google.com/document/d/1p0aTArlkiWoQImARmzikgOhO7tNc4Zl2mQkT--_-1pI/edit?tab=t.0

======================================================================

Third Party Requests

Standard Operating Procedure

Document Control

Introduction

Engaging third-party vendors is an important part of how XBTO delivers its services. To manage these relationships effectively, all new vendor requests must follow a standardised review. This ensures that XBTO’s use of vendors is consistent with regulatory expectations, supports business objectives, and protects the firm from operational, legal, and compliance risks.

This Standard Operating Procedure (SOP) outlines the steps for Relationship Managers when submitting a third-party request in Freshservice.

Workflow Overview

After you submit a vendor request in Freshservice, it will go through the following reviews:

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

Key Responsibilities of the Relationship Manager

Submit complete and accurate information in Freshservice.

Upload all relevant legal documentation (including drafts).

Act as the main point of contact with the vendor throughout the process.

Conduct periodic reviews of the vendor once onboarded (service levels, performance, risk issues).

Instructions for Submission in Freshservice

Use this process only for business-critical vendors:

Outsourcing or material outsourcing vendors (services XBTO would otherwise perform itself).

IT vendors with system access or handling data.

Vendors essential to XBTO’s regulated or core operations.

When submitting a new vendor request in Freshservice, please complete all mandatory fields (*) and any other fields that are relevant.

⚠️ Note: Freshservice will display all questions, but not all will apply to every vendor. Only complete what is relevant to your case.

Log into via Okta (SSO)

Select ‘Request a service’ > ‘Third Party Vendor request’

Complete submission form :

Requestor Name* → Name of person completing the form

Relationship Manager* → Name as the internal RM who owns this vendor relationship.

XBTO Legal Entity* → Which XBTO entities will contract with the vendor.

Function* → Which Function (Department) will use this vendor.

Vendor Name* → Full legal name.

Website / Address / Contact / Email / Phone → Provide detail where available

Conflicts of Interest* → Disclose any personal or company-related conflicts. If “Yes,” provide detail.

Description of Services* → What the vendor will do.

Business Need* → Why XBTO needs this vendor (problem solved / objective met).

IT or non-IT service?* → Tick IT or Non-IT (IT - Technology-related systems, software, infrastructure, or IT services | Non-IT – All other services)

Cost of Service* → Provide actual (or estimate), currency, and time horizon if cost is involved.

Ongoing Activities?* → Is the vendor performing services XBTO would otherwise do itself?

Material Impact?* → Would failure materially impact operations, reputation, or compliance?

Redundancy Measures* → Explain how XBTO would manage if the vendor fails.

Legal Documentation* → Upload all related contracts (Master Service Agreements (MSA), Statement of Works (SoW), Terms & Conditions (T&Cs), Order Form etc.).

Additional Information → Add any details relevant to the review.

Date of Submission*

Material / Non-Material Outsourcing -> Risk to populate

Tier (IT Vendors only) -> IT/Cyber to populate

======================================================================

SOP: SOP - Third-Party Requests (Reviewers)

Source: https://docs.google.com/document/d/1BnuvGZQ2FQjFb0-tOC2rgv-H1XNGzIjov4svYUKRndQ/edit?tab=t.0

======================================================================

Third Party Requests - Reviewers

Standard Operating Procedure

Document Control

Introduction

Reviewing third-party vendor requests is a critical part of XBTO’s governance and risk management framework. This Standard Operating Procedure (SOP) provides an overview for reviewers to ensure requests are assessed consistently, thoroughly, and in line with regulatory expectations.

It explains your responsibilities at each stage, how to document approvals or rejections, and the process for manually routing requests through Freshservice, while maintaining all supporting documentation in Google Drive.

Overview

All new vendor requests are submitted by the Relationship Manager (RM) through Freshservice. Requests may include IT/Non-IT vendors, outsourcing, or material outsourcing vendors.

Review sequence (manual routing):

Relationship Manager - request submission.

Risk – Vendor classification and risk oversight.

Compliance – AML - Sanctions screening.

Cybersecurity/IT – Review for security and resilience.

Legal – Contract review and confidentiality provisions.

Finance – Budget and cost validation (if cost is involved).

⚠️ Notes:

Freshservice is for workflow management only; all due diligence documents must be uploaded and maintained in Compliance & Risk Google Drive.

Risk will add a link to the related Google Drive folder in the Freshservice request for easy reference.

Each reviewer must manually pass the request to the next reviewer once their assessment is complete.

Reviewer Responsibilities & Steps

How to Complete Your Review

Open the ticket - Access via Freshservice dashboard or the email link you receive.

Start your review

On the right-hand side, click the ⋮ (three dots) icon → select “Execute Scenario” → choose the scenario for your role.

A commentary box will appear on the left-hand side.

Document your review

Click Edit, enter your review outcome in the commentary box, then click Update.

Save any supporting evidence in the vendor’s Google Drive folder (link provided by Risk in the first commentary box).

Pass to the next reviewer

On the right-hand side under Properties, update the Group and Agent fields.

Click Update to move the ticket forward in the workflow.

A. Risk (Initial)

Review vendor classification and confirm assigned type (Material Outsourcing, Outsourcing, IT Tier, Non-IT).

Ensure the vendor is appropriately flagged before passing to Compliance.

Add a link to the vendor’s Google Drive folder containing all submitted documentation.

Manually route request to Compliance.

B. Compliance Review

Review due diligence based on vendor type:

Enhanced Screening: Material Outsourcing / Outsourcing (Adverse media / sanctions screening / PEPs for legal entity + key individuals)

Standard Screening: Non-outsourcing vendors (Adverse media / sanctions screening for legal entity only)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Populate the following fields:

Compliance Commentary – summary of due diligence (adverse media / sanctions screening / PEP) findings

Compliance Approval (Y/N)

Y: Manually route request to Cybersecurity

N: Populate Rationale for Rejection, notify RM, stop workflow until resubmission

C. Cybersecurity Review

Review vendor’s cybersecurity and resilience controls (if applicable).

Ensure that for all IT vendors the Tier field is correctly populated (Edit the initial request to add the Tier)

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

Cybersecurity Commentary – include conditions for approval if needed

Cybersecurity Approval (Y/N)

Y: Manually route to IT (if IT-related) or Legal

N: Populate Rationale for Rejection, notify RM

D. IT Review

Review IT-specific functionality or infrastructure services (if IT vendor).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Complete the following fields:

IT Commentary – include conditions for approval if needed

IT Approval (Y/N)

Y: Manually route to Legal

N: Populate Rationale for Rejection, notify RM

E. Legal Review

Review vendor contracts and documentation (MSA, SoW, T&Cs, Order Forms etc.).

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Provide commentary relevant to compliance, contract terms, Finance considerations etc. (where applicable).

Complete Legal Approval of Vendor (Y/N)

Y: Forward to Finance (if cost applies) or back to Risk for final review

N: Populate Rationale for Rejection and notify RM

Contract discussions or amendments may occur offline, but the final documentation must be uploaded to Google Drive.

F. Finance Review (If Cost Applies)

Review cost/budget information.

Upload supporting documentation / evidence into respective Google Drive folder provided by Risk in Step A

Use the budget approval matrix to determine approvers.

Complete:

Financial Commentary – optional notes on budget or approvals

Financial Approval (Y/N)

Y: Proceed to Risk Final Review

N: Populate Rationale for Rejection, notify RM

G. Risk Review (Final)

Confirm all approvals (Compliance, Cybersecurity, IT, Legal, Finance) are complete.

Stamp request with Completion Date if approved.

If any step is rejected, stamp with Rejection Date.

If RM wishes to continue with a rejected vendor, they may request an exception via the Risk Committee.

======================================================================

SOP: SOP - Account Closures

Source: https://docs.google.com/document/d/1Dwk7Yvr5zgT0IF27IUOVR1Smb7wrOEym6141HkzxOB0/edit?tab=t.0

======================================================================

Account Closures

Standard Operating Procedure

Document Control

Introduction

This Account Closure standard operating procedure (“SOP”) outlines the processing of closing accounts at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Account Closures.

Overview

An account closure consists of disabling a customer’s profile, account(s), and access credentials, in order to prevent further access and activity. Account closures can occur for three main reasons:

Customer Request - The customer has indicated that they no longer wish to have an account with

Account Inactivity - It has been determined that a customer’s account(s) have had no activity in the 6 months prior to review.

ML-TF Concerns - As the result of a review of the customer and their account activity, Compliance has determined that:

The customer’s activity presents significant money laundering, terrorist financing, and/or financial crime related concerns, or,

The continued servicing of the customer’s account(s) is no longer within the Company’s risk appetite or tolerance.

In either case, when the customer's account is disabled, a status of either ‘Closed’ or ‘Terminated’ is applied.

The ‘Closed’ status is applied for accounts that were disabled by Customer Request;

The ‘Terminated’ status is applied for accounts that were disabled due to Account Inactivity or ML-TF Concerns.

Disabling an account ensures that customer data is retained, in accordance with the record-keeping obligations under the Proceeds of Crime Regulations.

An account closure is considered to be complete when:

The customer’s account(s) are at a zero balance, and,

All levels of the customer’s profile are disabled.

Account Closure by Customer Request

Step 1: Determine account balance(s)

Before a customer account can be closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 1

Step 2: Disable Customer

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 2

Request: Full account closure

If the customer has requested a full closure of all accounts, Client Services can facilitate this by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 3

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure.

Screenshot 4

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Request: Single account closure

If the customer has requested a closure of a specific account only, Client Services can facilitate this by using the search function under the Accounts level, identifying the specific account, and clicking ‘Disable Account’ under “Actions”.

Screenshot 5

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 6

As the account(s) are being closed by the customer’s request, the operator should select ‘Closed by Customer’ for the Termination Type. The description of the reason for the account closure should include a reference to the customer’s closure request, such as a support ticket number.

Step 3: Quorum Approval

Using the ‘Disable Organization’ and ‘Disable Account’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 7

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to Account Inactivity

Step 1: Determine account balance(s)

If the inactive account(s) to be closed have a positive balance, Client Services should attempt to contact the client, arrange transfer of any remaining assets from the platform account(s) before continuing with the account closure.

Screenshot 8

Step 2: Disable Customer’s Profile

The customer profile consists of three levels:

Organization - Contains KYC Data, Risk Values, and technical data pertaining to the customer;

Accounts - Contains the specific accounts created for the customer, and data related to their activity;

Users - Contains the user login credentials associated with the customer and their accounts.

Screenshot 9

Client Services can initiate an inactive customer account closure by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”. This will automatically disable the associated Accounts and Users associated with the customer, and prevent further deposits and trades.

Screenshot 10

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 11

As the account(s) are being closed due to inactivity, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reference the customer’s inactivity.

Step 3: Quorum Approval

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 12

Once the Quorum is approved, the customer’s account(s) will be disabled.

Account Closure due to ML-TF Concerns

Step 1: Consider ML-TF Risks

The procedure for Account Closures due to ML-TF Concerns, is informed by the determination of Compliance as to whether the ML-TF concern(s) are Potentially Reportable or Not Potentially Reportable:

Potentially Reportable - Compliance has observed, or has received internal reports of, unusual or suspicious customer activity;

Not Potentially Reportable - Compliance has determined that no unusual or suspicious customer activity has been observed.

If the ML-TF Concerns are Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues with Steps 2 & 3 only, as described below, and ends with the SAR (Suspicious Activity Reporting) Procedure.

If the ML-TF Concerns are Not Potentially Reportable, the Account Closure due to ML-TF Concerns procedure continues, with Steps 2-4, as described below.

Step 2: Disable Customer Profile

In the event that Compliance determines that a customer and their associated accounts should be closed due to ML-TF Concerns, they should immediately disable the customer’s access to the account(s), regardless of the balance held.

This can be achieved by using the search function under the Organizations level, identifying the customer’s profile, and clicking ‘Disable Organization’ under “Actions”.

Screenshot 13

Doing so will require the operator to select the appropriate “Termination Type” from a drop-down and describe the reason for the account closure in the Comment field.

Screenshot 14

As the account(s) are being closed due to ML/TF/FC concerns, the operator should select ‘Terminated by Stablehouse’ for the Termination Type. The description of the reason for the account closure should reflect the decision by Compliance.

Using the ‘Disable Organization’ operation described in the previous step will require a Quorum approval by Compliance, or another authorized member of staff, in order to take effect.

Screenshot 15

Once the Quorum is approved, the customer’s account(s) will be disabled. The customer will no longer be able to deposit and trade.

Step 3: Edit User Permissions

In order to prevent the customer from withdrawing funds from their account(s), Compliance should edit the user permissions for the customer’s profile.

To achieve this, navigate to the User level for the customer by using the search function. Then, under “Accounts” click ‘Edit User Role’ for an account, . This will open the Permissions screen, .

Screenshot 16

Screenshot 17

Under “Withdrawals” change the values for ‘Can Withdraw Crypto’ and ‘Can Withdraw Fiat’ to “No”, using the drop-down selection, as .

Screenshot 18

Under “Transfer Fiat and Crypto” change all values for to “No”, using the drop-down selection, ..

Screenshot 19

Repeat this step for each account associated with the customer.

Step 4: Determine account balance(s)

Before a customer account can be considered closed, the total balance should be cleared. Client Services can determine the account balance via the Stablehouse Admin portal, and should ensure that all accounts have a zero balance.

If the account(s) to be closed have a positive balance (as shown in , Client Services should contact the client to arrange transfer of any remaining assets from the platform account(s).

Screenshot 20

Compliance must apply sanctions screening measures on the intended destination of any customer assets, before transferring, or allowing the transfer, of said assets off the platform.

======================================================================

SOP: SOP - Fiat / Sanctions Processing

Source: https://docs.google.com/document/d/1mpQdqTH8zqZpHwEVFOgw9sUnNeAeD9-p7OajGsMAKCU/edit?tab=t.0

======================================================================

Fiat /Sanctions Processing Escalations

Standard Operating Procedure

Document Control

Introduction

This Escalation by Fiance to Compliance standard operating procedure (“SOP”) outlines the process of escalating the transactions to compliance for sanctions screening at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to escalation of transactions by Finance to Compliance.

Overview

Finance must escalate cases of fiat deposits and withdrawals to compliance for sanctions screening in situations where the parties involved have not been previously screened and are not set up for ongoing sanctions screening. Compliance is responsible for conducting the sanctions screening of the parties involved in the transaction and configuring them for ongoing screening, based on the scenarios outlined below.

Escalation Notification

Escalation should be through dedicated slack channel notification, Team-fiat-escalation-screening

Escalation Scenarios

Fiat Received from non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a fiat deposit is received from a bank not on the whitelist, Finance will escalate the case to Compliance via the Slack channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat Received from third party:

According to the user agreement between XBTO and the client, fiat deposits can only be accepted from the user's own bank account.

If a fiat deposit is received from a third-party bank account, Finance must escalate the case to Compliance for sanctions screening.

Compliance will conduct a sanctions screening of the Originator's Name using ComplyAdvantage.

If no match is found, Compliance will instruct Finance to return the funds to the originator. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to third party:

As per the user agreement between XBTO and the client, fiat withdrawals can only be processed to the user's own bank account.

If a withdrawal request is made to a third-party bank account, Finance must escalate the case to Compliance for sanctions screening via the Slack channel.

Compliance will perform a sanctions screening of the Beneficiary's name using ComplyAdvantage.

If no match is found, Compliance will direct Finance to reject the request. If a match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

Fiat withdrawal to non whitelisted bank:

Whitelisted Banks are those included in this list, having been previously screened against sanctions lists and confirmed as not being sanctioned. After this initial screening, they are set up for ongoing screening.

If a request is received for withdrawal to non whitelisted banks,Finance must escalate the case to Compliance for sanctions screening through Slack Channel.

Compliance will perform a sanctions screening of the bank’s name and configure it for ongoing monitoring in ComplyAdvantage.

If no positive match is found with the bank’s name, Compliance will notify Finance to proceed with the transaction.

If a positive match is found, Compliance will initiate the SAR (Suspicious Activity Reporting) process.

======================================================================

SOP: SOP - Sanctions Screening for Travel Rule

Source: https://docs.google.com/document/d/1cCau7mFxHp_Fsv3tohc6GMqJ7OGu4Y1SlvtK07ZvtCs/edit?tab=t.0

======================================================================

Sanctions Screening for Travel Rule (ComplyAdvantage)

Standard Operating Procedure

Document Control

Introduction

This standard operating procedure (“SOP”) outlines the processing of screening against sanctions lists as part of travel rule processing at XBTO. It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to screening for travel rule.

Overview:

Originator and Beneficiary name must be screened in accordance with Travel Rule regulatory requirements to ensure that XBTO as an organisation does not interact with any sanctioned individual or entity.

For this purpose XBTO has implemented this SOP and will be using screening solution ComplyAdvantage to meet the requirements. ComplyAdvantage is integrated with Notabene and screening alerts can be accessed through Notabene platform but will be handled in ComplyAdvantage.

Following will be subjected to screening through ComplyAdvantage.

Outgoing transfers (withdrawals) names of the Beneficiary of withdrawal

Incoming transfers (deposits) name of the originator of deposit

Step 1: Notification

If the screening results in the generation of alerts, these alerts could be notified by Slack Channel ( Name to be inserted once slack channel is ready).

Alternatively the alert can also be seen in Notabene

Path: Transfers—->Out Box or In Box-> Click on icon “i”

Once clicked on icon “i” the following screen appears, click on tab Counter Party Address Sanctioned

Step 2: Access Alert

The alert can be accessed following two ways:

From Notabene: Click on the counter party screening alert as shown in step 1 from Notabene.

From Comply Advantage: Log into ComplyAdvantage using .

Step 3: Handle Alert

Handle the alert in ComplyAdvantage using following steps:

Step 3.1: Assigning the alert

Compliance Officer/MLRO assigns the alert to self or any staff of the compliance department using ComplyAdvantage under tab Case Management—> Click on Case Name as shown below.

Then by selecting the name of the staff to be assigned with the responsibility of handling alert as shown below

Step 3.2: Investigation

The Officer will investigate the alert comparing the details of the screened person/entity with the details on the list. If needed the officer will obtain further information from SumSub, KYC/KYB Questionnaire

Step 3.3: Resolve match

Post investigation in step 3.2 , Review and Dispose alerts as follows.

Match Status: Select one of the Status from the dropdown list based on the outcome of review.

Unknown

False Positive

Potential Match

True Positive

Step 4: Escalation and Reporting

If the Match is True Positive on the list, escalation to MLRO for further investigation and reporting to local authorities as per regulatory requirements is needed.

======================================================================

SOP: Travel Rule Procedure

Source: https://docs.google.com/document/d/1uJTkJMjmjE1n7FZMm6ddPw-f1nch8g5B8tSfdBWQdp8/edit?tab=t.0

======================================================================

Travel Rule

Standard Operating Procedure

Document Control

Introduction

This Travel Rule standard operating procedure (“SOP”) outlines the processing of travel rule messages at XBTO.

It should be read in conjunction with ‘related documents’ listed in the section

This SOP is effective from the date of approval as noted in the Document Control section and supersedes all previous SOP documentation in relation to Travel Rule.

Procedure Objective

The purpose and objective of this procedure is to provide the operational guidance in relation to how travel rule messages are processed using the . It is highly recommended that the reader references the for visuals and additional context.

Scope

Blockchain wallet screening

Although Notabene does have the functionality to initiate the wallet screening (using Chainalysis) the configuration currently adopted places the initiation of wallet screening outside of Notabene. The rationale behind this decision is based upon the fact that Notabene only facilitates the initiation of the pre-screen and not the subsequent registration using KYT. Thus, the wallet screening process occurs immediately after receiving (travel rule message) status update from Notabene.

Background

Travel Rule processing does not necessarily result with (additional) manual processing. This manual processing will only be required when either key information is missing from the message or that beneficiaries (for withdrawals) or originators (from deposits) have name matches identified during the sanction screening process.

It is vitally important to understand and be aware that travel rule messages and blockchain settlement are independent of each other and that for deposits Stablehouse/XBOTI is at the mercy of the originating VASP.

Transfer Status

All travel rule messages carry a particular status. It is important to recognise and understand that message statuses differ depending on which perspective it is being viewed.

Transfer statuses are located within the “TRANSFERS” tab on the Notabene Platform

Outgoing Messages (withdrawals)

Incoming Messages (deposits)

Message Processing

Travel Rule message processing is based upon a rules based environment, which are

Sanctions lists based rules

Risk appetite rules, which fundamentally are based upon risk appetite.

A Slack Channel has been configured which notifies channel members when there is a travel rule message that requires attention. The channel is titled [platform_travel-rule-alerts]. It is a private channel, thereby requiring invitation to join.

The purpose of the channel is to notify the relevant persons within compliance that a message requires attention.

It is vitally important that all stakeholders understand that blockchain settlement, in the case of withdrawals, and credit of virtual assets to the customer account, in the case of deposits will not occur until the travel rule message has been dealt with.

Withdrawals

The alerts in relation to withdrawals have little if any external dependencies, thereby allowing the dispositioning to be completed in a timely manner.

The following scenarios will result in a Slack notification indicating that a particular travel rule message requires dispositioning.

Sanctions-based screening alerts

The sanctions screening of the beneficiary to the withdrawal is initiated with API integration from Notabene into ComplyAdvantage.

From the Notabene Dashboard

Under the Outgoing Menu

Select Outbox

Locate the travel rule message

Click on ℹ️ which opens transaction details

The transaction details by default required decryption

Scrolling down the screen will take the user to the Blockchain Transaction Information where hyperlinks when selected will take the user to ComplyAdvantage where the sanctions alert must be dispositioned.

Dispositioning of alert in Complyadvantage:

With the sanctions screening alert dispositioned in ComplyAdvantage the user must return to the Notabene Dashboard and disposition the travel rule message, which has one of two outcome per table below

Risk appetite based rules

The risk based rules are configured to ensure that Stablehouse/ XBTOI only engages with ‘trusted VASPs’

Currently there are five outgoing rule configurations.

Waiting for data alerts

For withdrawals any alert under this section are highlighting that Stablehouse/XBTOI has not correctly configured the travel rule message as key information is missing

Deposits

Processing travel rule alerts in relation to deposits, when compared to withdrawals, is more challenging for the simple fact that blockchain settlement, i.e. the deposit into the customers wallet and receipt of travel rule message is independent of each other.

As with the withdrawals alerts are notified through the Slack channel.

With deposits it will be possible that one deposit into customers wallet will generate two types of alerts, as follows

, and

and

Missing data

This scenario will only occur when there has been a deposit into the customers wallet and there is no accompanying travel rule message. At this point of processing Stablehouse/XBOTI has no information on who the originating VASP and originating sender is, thus rendering it impossible to conduct sanctions screening rules and the risk appetite based rules.

From the Notabene dashboard

Under Incoming Menu

Select Waiting for Data

Identify which transfer is to be processed by double clicking on the ℹ️ icon

Double click on DECRYPT to read the data

Upon double clicking, the user is able to read the Personal Identifiable Information, in relation to who the beneficiary is, i.e. the Stablehouse/XBTOI customer.

For illustration purposes, located above the beneficiary personal information is the originator personal information, in this example we can see that all information is blank

In order to conduct sanctions screening and the risk appetite based rules, this information is needed and the only method available is to contact the customer. Until the customer provides the missing information the deposited funds cannot be made available to the customer.

Contacting the customer

Up on receipt of the manual review alert in the slack channel #travel-rule-customer-requests) for transactions without travel rule message, Compliance will send an email using the below template to request to the client through HubSpot.

Once the response is received from the client, Compliance updates the travel rule message manually in Notabene using the following procedure.

Updating the travel rule message

With the missing information obtained from the customer, the travel rule message is updated directly in the Notabene Platform

Edit Transaction

From the Notabene Dashboard

Under the TRANSFERS Menu

Select Waiting for Data either Outbox/Inbox depending on whether the transaction is Deposit or Withdrawal

Locate the travel rule message

Click on icon “Edit Transaction”

Fill in the missing details with details obtained from the client as shown below:

Counter Party Type:

Enter the name of the counter party VASP or Select Non Custodial Originator Wallet depending on the response received from the client.

Originator PII:

Select either Natural Person or Legal Person and enter the PII details of the Originator in the following screen.

Natural Person: If the originator is an Individual.

Legal Person: If the originator is an entity or a company.

Save Changes:

Once the above details are filled in, click on save changes as shown below.

Sanction screening and risk appetite based rules

With all originator information correctly populating the travel rule message transfer, it is now possible to conduct the fundamental controls relating to travel rule, which is the sanctions screening and risk appetite based rules.

The same logic applied for withdrawals applies to deposits, the only difference being that once the alerts have been dispositioned, the virtual assets can be made available to the customer.

Manual Travel Rule Message

If transaction takes place without API integration of Notabene, Manual Travel Rule Message could be created as follows:

From Notabene Dash Board Navigate to

Out Box for creating a Travel Rule Message for withdrawals

In Box for creating a Travel Rule Message for deposits

and then click on Create Transfer.

Upon clicking of Create Transfer, following screen appears requiring following details to be filled in:

Details of Transfer

Counter Party

Originator

Beneficiary

Details of Transfer:

Enter the transfer (transaction) information as shown below.

Counter Party Details:

Enter the name of the counter party VASP or select Non Custodial Beneficiary Wallet if it is a transfer to self hosted wallet.

Originator Information:

Select the Originator either as a Natural Person OR Legal Person based on the transfer and enter the required details as shown below.

Natural Person as Originator:

Legal Person as Originator:

Beneficiary Information:

Select the Beneficiary either as Natural Person OR Legal Person and enter the required details as shown below:

Natural Person as beneficiary:

Legal Person as beneficiary:

Once all details ( Transfer, Counter Party, Originator and Beneficiary) are entered , click on Create a Transfer.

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
