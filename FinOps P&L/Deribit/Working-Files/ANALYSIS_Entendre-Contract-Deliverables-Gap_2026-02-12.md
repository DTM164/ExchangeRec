---
Type: ANALYSIS
Purpose: Contract and deliverables gap analysis for Entendre engagement—supporting argument for contract exit
Date: 2026-02-12
Status: Draft
---

**Entendre Contract & Deliverables Gap Analysis**

# ❯ Executive Summary

This analysis maps the original Entendre proposal and service agreement against actual delivery across Deribit, Binance, Coinbase, and Bitmex. The purpose is to document material gaps between promised scope and delivered outcomes to support an argument for contract exit.

---

# ❯ Contracted Scope (from Order Form & Agreement)

## Order Form – Package Includes

| Item | Contracted |
|------|------------|
| General Ledger Integration | Xero, Netsuite, QBO, etc. |
| Exchange connections | Up to 15 |
| Legal entities | Up to 3 |
| Transactions | Unlimited |
| Fiscal years back | Up to 2 full years |
| Audit Logs | Yes |
| SSO Login | Yes |

## Implementation (Section 2 – Enterprise Terms)

- Establish chart of accounts for digital assets
- Automate blockchain transactions accounting
- Integrate with accounting/financial 3rd party systems
- Training, best practices, community resources

## Implementation Fee ($26,250 one-time)

- White-glove implementation
- Weekly implementation calls
- 1 custom integration
- 24-hour SLA for bug or blocking requests during implementation

## Support SLAs (Section 3)

- **3.1** Support inquiries: response within 24 hours
- **3.2** Degraded performance / bugs: fixed within 14 days of confirmation
- **3.3** Outages / severe bugs (data loss, incorrect data): resolved within 72 hours
- **3.4** Multiple non-compliance incidents in a billing period: discount at Entendre’s discretion

## Termination for Breach (Section 9.1)

Either party may terminate for material breach after:
1. Written notice of the breach
2. 30-day cure period
3. If not cured, further written notice of termination

---

# ❯ Gap Analysis: Contracted vs. Delivered

## 1. General Ledger Integration (Xero)

**Contracted:** General Ledger Integration (Xero, Netsuite, QBO, etc.) – explicit in Order Form.

**Delivered:** Nothing has been uploaded to Xero. Account-level view was delivered only after repeated requests. Initial upload categories were defined but the process was difficult and not operational.

**Gap:** Core contracted deliverable not met. No functional Xero integration.

---

## 2. Quantity Walks & Reconciliation

**Contracted:** Implied by “automate blockchain transactions accounting” and “integrate with accounting/financial 3rd party systems.” Quantity walks became necessary because the system lacked an equivalent reconciliation view.

**Delivered:**
- Quantity walks not available in the dashboard; work remained in spreadsheets
- Balance-based reconciliation approach had to be taught to Entendre (customer acting as SME, not vendor)
- Outputs did not tie out consistently; material errors required repeated corrections
- Reconciliation was left to the customer despite Entendre having comparison files and feedback that the customer lacked time
- One month being correct did not imply consistency across the year; figures changed after approval, undermining trust

**Gap:** Reconciliation was not automated or reliable. Customer continued to perform manual reconciliation and could not trust figures without independent review.

---

## 3. Exchange Expertise & Implementation

**Contracted:** White-glove implementation, 1 custom integration, 24-hour SLA for blocking issues during implementation.

**Delivered:**
- Binance: Presented as previously supported; in practice, started from square one when faced with Binance report structure, causing significant time drain
- Initial Excel/output formats were not workable; extensive back-and-forth to explain requirements (e.g., pivot-table logic, accounting structure)
- API key management and rotation were never designed into the system despite known client pain; not addressed in system design

**Gap:** Implementation did not meet “white-glove” or expert expectations. Customer educated vendor on exchange reconciliation rather than receiving expert-led delivery.

---

## 4. Operational Relief & Time Savings

**Contracted:** Implied time savings and automation of accounting work.

**Delivered:**
- Same manual work continues internally
- No meaningful time savings; any improvement came from the customer’s own solution, not Entendre’s
- Dashboard/database was expected; delivery remained spreadsheet-based
- System was not built to support multiple views or accommodate varied reporting needs

**Gap:** Core value proposition (operational relief, reduced manual effort) was not delivered.

---

## 5. Product Development vs. Service Delivery

**Contracted:** Service delivery to XBTO.

**Observed:** Engagement effectively functioned as product development for Entendre. The solution is applicable to other industry participants; Entendre will benefit from the work. XBTO received a product improvement exercise rather than a reliable, trustable service.

**Gap:** Primary beneficiary of the engagement appears to be Entendre’s product roadmap, not XBTO’s operations.

---

# ❯ Contract Clauses Supporting Breach / Exit

## Material Breach (Section 9.1)

The documented gaps support an argument that Entendre materially breached the agreement by:
- Failing to deliver General Ledger Integration (Xero) – explicit Order Form deliverable
- Failing to deliver reliable, automated reconciliation – core to “automate blockchain transactions accounting”
- Failing to provide expert-led implementation – “white-glove” and exchange expertise were not delivered

## Support SLA Non-Compliance (Section 3.4)

- Repeated material errors in outputs (more than can be counted)
- Requests for fixes/changes made multiple times (Slack trail available)
- If multiple incidents of non-compliance with 3.1, 3.2, or 3.3 occurred in a billing period, Section 3.4 allows for a discount; pattern of issues also supports breach.

## Severe Bugs (Section 3.3)

- “Integration of incorrect data” is explicitly called out as a severe bug requiring resolution within 72 hours
- Persistent incorrect figures and lack of consistency across months align with “incorrect data” and ongoing failure to resolve

---

# ❯ Summary: Five Bullets for Contract Exit Argument

1. **General Ledger Integration (Xero) was never delivered.** The Order Form explicitly included Xero integration. No data has been uploaded to Xero; the account-level view required repeated requests and remained difficult to use.

2. **Reconciliation was not automated or trustworthy.** Quantity walks were not available in the dashboard; work stayed in spreadsheets. Outputs did not tie out consistently, material errors were frequent, and the customer had to teach Entendre balance-based reconciliation. Despite having comparison files, Entendre did not perform reconciliation; the customer was forced to do it. One month’s correctness did not imply year-long consistency—figures changed after approval.

3. **Exchange expertise and implementation did not meet contracted expectations.** Binance was presented as supported but was built from scratch. Initial formats were not workable, requiring extensive back-and-forth. API key management was never designed into the system. The customer acted as the SME; Entendre did not deliver expert-led, white-glove implementation.

4. **No operational relief or time savings was delivered.** The same manual work continues internally. The solution remained spreadsheet-based rather than dashboard/database. The system did not support multiple views. Any improvement came from the customer’s own approach, not Entendre’s.

5. **The engagement functioned as product development for Entendre, not service delivery for XBTO.** Entendre will benefit from a more robust product applicable to other clients. XBTO cannot trust the figures without independent review and continues to perform reconciliation by hand.

---

# ❯ Recommended Next Steps

1. **Document evidence:** Pull Slack threads showing repeated requests, errors, and feedback (e.g., “I don’t have time to do reconciliation; you have everything you need”).
2. **Legal review:** Have counsel review Section 9.1 (termination for breach) and assess whether the documented gaps constitute material breach sufficient to support termination.
3. **Cure notice:** If proceeding with breach-based exit, issue written notice of breach per Section 9.1, specifying the gaps above, and allow the 30-day cure period.
4. **Arbitration:** Note Section 18.2 – disputes are subject to binding AAA arbitration in London (or agreed location). Any formal dispute will follow that process.
