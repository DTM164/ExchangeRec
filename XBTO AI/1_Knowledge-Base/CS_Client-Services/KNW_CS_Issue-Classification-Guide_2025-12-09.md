# KNW_CS_Issue-Classification-Guide_2025-12-09.md

Last edited: December 9, 2025 3:36 PM
Last edited by: MC

**File-Type**: Knowledge

**Department**: CS

**Topic**: Issue Classification Guide

**Description**: Defines all 25 issue categories, keyword detection rules, priority classification criteria, and edge case handling for CS email classification.

**Last-Updated**: 2025-12-09

---

# CS Issue Classification Guide

**Purpose:** Provides comprehensive definitions for all 25 issue categories, keyword detection rules, priority classification criteria, and edge case handling for automated email classification.

---

## 1. Issue Categories Overview

**Total Categories:** 25

**Grouped by Type:**

- **Onboarding & Compliance:** 3 categories
- **Account Management:** 6 categories
- **Transactions:** 8 categories
- **Platform & Technical:** 4 categories
- **Funds & Products:** 2 categories
- **General:** 2 categories

---

## 2. Category Definitions & Keywords

### **Group 1: Onboarding & Compliance**

---

### **1. KYC / Onboarding**

**Definition:** Client has completed KYC documentation and/or onboarding process. Requires compliance review and account approval.

**Keywords (Primary):**

- "KYC complete"
- "onboarding complete"
- "submitted documents"
- "identity verification"
- "account approval"
- "waiting for approval"

**Keywords (Secondary):**

- "passport"
- "driver's license"
- "proof of address"
- "utility bill"
- "bank statement"
- "identity document"

**Priority:** Medium

**Escalation:** Compliance ([compliance@xbto.com](mailto:compliance@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: KYC Documents Submitted

Hi, I've submitted my KYC documents (passport and utility bill) for account approval. When can I expect my account to be approved?

javascript
Copy code

---

### **2. FATCA & CRS**

**Definition:** Client has completed FATCA and/or CRS tax forms. Requires compliance review.

**Keywords (Primary):**

- "FATCA"
- "CRS"
- "tax form"
- "W-9"
- "W-8BEN"
- "self-certification"

**Keywords (Secondary):**

- "tax residency"
- "US person"
- "foreign account"
- "tax reporting"

**Priority:** Medium

**Escalation:** Compliance ([compliance@xbto.com](mailto:compliance@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: FATCA Form Completed

Hello, I've completed the FATCA form. Do I need to submit any additional tax documents?

javascript
Copy code

---

### **3. Travel Rule**

**Definition:** Client inquiry or issue related to Travel Rule compliance, crypto transaction verification, or beneficiary information requirements.

**Keywords (Primary):**

- "travel rule"
- "beneficiary information"
- "originator information"
- "VASP"
- "compliance check"
- "transaction blocked"

**Keywords (Secondary):**

- "crypto compliance"
- "transaction verification"
- "additional information required"
- "KYT" (Know Your Transaction)

**Priority:** Medium

**Escalation:** Compliance ([compliance@xbto.com](mailto:compliance@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Crypto Withdrawal Blocked

My crypto withdrawal is blocked. I received a message about "Travel Rule compliance check." What does this mean?

javascript
Copy code

---

### **Group 2: Account Management**

---

### **4. 2FA Reset**

**Definition:** Client needs to reset Two-Factor Authentication (2FA) due to lost device, new phone, or authenticator app issues.

**Keywords (Primary):**

- "2FA reset"
- "two-factor authentication"
- "authenticator app"
- "Google Authenticator"
- "lost phone"
- "can't log in"

**Keywords (Secondary):**

- "2FA code"
- "authentication code"
- "6-digit code"
- "new device"

**Priority:** Medium

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (after reset, client needs to set up 2FA again)

**Example Email:**
Subject: 2FA Reset Request

Hi, I lost my phone and can't access my authenticator app. Can you reset my 2FA so I can log in?

javascript
Copy code

---

### **5. Login Issues**

**Definition:** Client cannot log in to their account due to password issues, account locked, or technical problems.

**Keywords (Primary):**

- "can't log in"
- "login issue"
- "password reset"
- "forgot password"
- "account locked"
- "invalid credentials"

**Keywords (Secondary):**

- "locked out"
- "access denied"
- "login error"
- "authentication failed"

**Priority:** Medium

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (after password reset or unlock)

**Example Email:**
Subject: Unable to Login

Hello, I can't log in to my account. I've tried resetting my password but I'm not receiving the reset email.

javascript
Copy code

---

### **6. Change Email**

**Definition:** Client wants to change the email address associated with their account.

**Keywords (Primary):**

- "change email"
- "update email"
- "new email address"
- "email change request"

**Keywords (Secondary):**

- "different email"
- "update contact information"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (verification required)

**Example Email:**
Subject: Change Email Address

Hi, I'd like to change my account email from [old@email.com](mailto:old@email.com) to [new@email.com](mailto:new@email.com). How do I do this?

javascript
Copy code

---

### **7. Account Upgrade**

**Definition:** Client wants to upgrade their account type or access additional features.

**Keywords (Primary):**

- "account upgrade"
- "upgrade account"
- "higher tier"
- "premium account"
- "institutional account"

**Keywords (Secondary):**

- "increase limits"
- "access more features"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action

**Example Email:**

Subject: Account Upgrade Request

Hello, I'd like to upgrade my account to access institutional features. What's the process?

javascript
Copy code

---

### **8. Change Address**

**Definition:** Client wants to update their residential address on file.

**Keywords (Primary):**

- "change address"
- "update address"
- "new address"
- "moved"
- "relocation"

**Keywords (Secondary):**

- "residential address"
- "mailing address"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (verification required)

**Example Email:**
Subject: Update Address

Hi, I've moved to a new address. How do I update my address on file?

javascript
Copy code

---

### **9. Account Deletion**

**Definition:** Client wants to close/delete their XBTO account.

**Keywords (Primary):**

- "close account"
- "delete account"
- "account closure"
- "deactivate account"
- "cancel account"

**Keywords (Secondary):**

- "remove account"
- "stop using"

**Priority:** Medium

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (verification + withdrawal of funds)

**Example Email:**
Subject: Close My Account

Hello, I'd like to close my XBTO account. What's the process?

javascript
Copy code

---

### **Group 3: Transactions**

---

### **10. Fiat Deposit**

**Definition:** Client inquiry about fiat deposit process, bank details, or deposit confirmation.

**Keywords (Primary):**

- "fiat deposit"
- "bank deposit"
- "wire transfer"
- "USD deposit"
- "EUR deposit"
- "how to deposit"

**Keywords (Secondary):**

- "bank details"
- "IBAN"
- "SWIFT"
- "wire instructions"

**Priority:** Low (if inquiry), High (if missing - see "Missing Deposit")

**Escalation:** CS (Chloe handles inquiries), Finance (if missing deposit)

**Resolution Status:** Pending client Action (if inquiry)

**Example Email:**
Subject: Fiat Deposit Instructions

Hi, I'd like to deposit USD via wire transfer. Can you provide the bank details?

javascript
Copy code

---

### **11. Missing Deposit**

**Definition:** Client reports a fiat or crypto deposit that hasn't appeared in their account.

**Keywords (Primary):**

- "missing deposit"
- "deposit not received"
- "deposit not showing"
- "sent deposit"
- "where is my deposit"

**Keywords (Secondary):**

- "transferred funds"
- "sent money"
- "deposit pending"

**Priority:** High

**Escalation:**

- **Fiat:** Finance ([shane.patten@xbto.com](mailto:shane.patten@xbto.com))
- **Crypto:** Compliance ([compliance@xbto.com](mailto:compliance@xbto.com)) + Engineering ([engineering@xbto.com](mailto:engineering@xbto.com)) - check Admin platform for Travel Rule status

**Resolution Status:** Escalated

**Fiat or Crypto:** Detect from email content (USD/EUR/GBP = Fiat, BTC/ETH/USDT = Crypto)

**Example Email (Fiat):**
Subject: Missing USD Deposit

Hello, I sent a $50,000 USD wire transfer 5 days ago but it's not showing in my account. Reference: WR-2025-12-04-001.

javascript
Copy code

**Example Email (Crypto):**
Subject: Missing BTC Deposit

Hi, I sent 2 BTC to my XBTO wallet 3 days ago but it's not showing. Transaction hash: 0x123abc...

javascript
Copy code

---

### **12. Crypto Deposit**

**Definition:** Client inquiry about crypto deposit process, wallet addresses, or deposit confirmation (not missing).

**Keywords (Primary):**

- "crypto deposit"
- "bitcoin deposit"
- "ethereum deposit"
- "wallet address"
- "deposit address"
- "how to deposit crypto"

**Keywords (Secondary):**

- "BTC address"
- "ETH address"
- "USDT deposit"
- "crypto wallet"

**Priority:** Low (if inquiry), High (if missing - see "Missing Deposit")

**Escalation:** CS (Chloe handles inquiries)

**Resolution Status:** Pending client Action (if inquiry)

**Example Email:**
Subject: BTC Deposit Address

Hi, what's my BTC deposit address? I'd like to transfer Bitcoin to my XBTO account.

javascript
Copy code

---

### **13. Fiat Withdrawal**

**Definition:** Client inquiry about fiat withdrawal process, timelines, or withdrawal confirmation.

**Keywords (Primary):**

- "fiat withdrawal"
- "withdraw USD"
- "withdraw EUR"
- "bank withdrawal"
- "wire withdrawal"
- "how to withdraw"

**Keywords (Secondary):**

- "send to bank"
- "withdrawal process"
- "withdrawal timeline"

**Priority:** Low (if inquiry), High (if missing - see below)

**Escalation:** CS (Chloe handles inquiries), Finance (if missing withdrawal)

**Resolution Status:** Pending client Action (if inquiry)

**Example Email:**
Subject: Fiat Withdrawal Process

Hi, I'd like to withdraw $25,000 USD to my bank account. What's the process and timeline?

javascript
Copy code

---

### **14. Crypto Withdrawal**

**Definition:** Client inquiry about crypto withdrawal process, fees, or withdrawal confirmation (not missing).

**Keywords (Primary):**

- "crypto withdrawal"
- "withdraw bitcoin"
- "withdraw ethereum"
- "send crypto"
- "withdrawal address"
- "how to withdraw crypto"

**Keywords (Secondary):**

- "BTC withdrawal"
- "ETH withdrawal"
- "USDT withdrawal"
- "withdrawal fee"

**Priority:** Low (if inquiry), High (if missing - see "Missing Deposit" logic)

**Escalation:** CS (Chloe handles inquiries)

**Resolution Status:** Pending client Action (if inquiry)

**Example Email:**
Subject: BTC Withdrawal

Hi, I'd like to withdraw 1 BTC to my external wallet. What's the withdrawal fee and timeline?

javascript
Copy code

---

### **15. Settlement Issues**

**Definition:** Issues related to fund subscription/redemption settlement, NAV confirmation, or transaction reconciliation.

**Keywords (Primary):**

- "settlement"
- "NAV"
- "fund subscription"
- "fund redemption"
- "settlement delay"
- "reconciliation"

**Keywords (Secondary):**

- "fund transaction"
- "subscription confirmation"
- "redemption confirmation"

**Priority:** Medium

**Escalation:** Operations ([paul.choufani@xbto.com](mailto:paul.choufani@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Fund Redemption Settlement

Hello, I requested a redemption from the XBTO Multi-Strat Fund 10 days ago but haven't received NAV confirmation. Can you check the status?

javascript
Copy code

---

### **16. Trading Execution Issues**

**Definition:** Issues with trade execution, order placement, or trade confirmation.

**Keywords (Primary):**

- "trade execution"
- "order not filled"
- "trade failed"
- "execution error"
- "order issue"

**Keywords (Secondary):**

- "buy order"
- "sell order"
- "trade not executed"

**Priority:** High

**Escalation:** Engineering ([engineering@xbto.com](mailto:engineering@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Trade Execution Failed

Hi, my buy order for 10 ETH failed with error "Insufficient liquidity." Can you help?

javascript
Copy code

---

### **Group 4: Platform & Technical**

---

### **17. Platform Bug**

**Definition:** Client reports a technical bug, error message, or platform malfunction.

**Keywords (Primary):**

- "bug"
- "error"
- "not working"
- "broken"
- "glitch"
- "technical issue"

**Keywords (Secondary):**

- "error message"
- "page not loading"
- "feature not working"
- "system error"

**Priority:** High

**Escalation:** Engineering ([engineering@xbto.com](mailto:engineering@xbto.com), tag [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Platform Bug - Unable to Access Dashboard

Hello, I'm getting an error message when I try to access my dashboard: "Error 500 - Internal Server Error." Can you help?

javascript
Copy code

---

### **18. Price/Slippage Discrepancy**

**Definition:** Client reports unexpected price execution, slippage, or pricing discrepancy.

**Keywords (Primary):**

- "price discrepancy"
- "slippage"
- "wrong price"
- "execution price"
- "price difference"

**Keywords (Secondary):**

- "expected price"
- "market price"
- "pricing error"

**Priority:** Medium

**Escalation:** Engineering ([engineering@xbto.com](mailto:engineering@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Price Slippage Issue

Hi, I placed a buy order for BTC at $95,000 but it executed at $95,500. Why was there such high slippage?

javascript
Copy code

---

### **19. Vulnerabilities Report**

**Definition:** Client reports a security vulnerability or potential security issue.

**Keywords (Primary):**

- "vulnerability"
- "security issue"
- "security bug"
- "exploit"
- "security concern"

**Keywords (Secondary):**

- "potential vulnerability"
- "security flaw"

**Priority:** Urgent

**Escalation:** Engineering ([engineering@xbto.com](mailto:engineering@xbto.com), tag [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Security Vulnerability Report

Hello, I've discovered a potential security vulnerability in the login process. I'd like to report it responsibly.

javascript
Copy code

---

### **Group 5: Funds & Products**

---

### **20. Funds Inquiry**

**Definition:** Client inquiry about XBTO funds (Multi-Strat, Trend, Diamond Hands), performance, or subscription process.

**Keywords (Primary):**

- "fund inquiry"
- "fund performance"
- "fund subscription"
- "Multi-Strat"
- "Trend Fund"
- "Diamond Hands"

**Keywords (Secondary):**

- "fund details"
- "investment fund"
- "fund returns"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action

**Example Email:**
Subject: Multi-Strat Fund Performance

Hi, can you provide the latest performance update for the XBTO Multi-Strat Fund?

javascript
Copy code

---

### **21. Bonds**

**Definition:** Client inquiry about XBTO bond products or bond-related transactions.

**Keywords (Primary):**

- "bonds"
- "bond product"
- "bond investment"
- "fixed income"

**Keywords (Secondary):**

- "bond purchase"
- "bond redemption"

**Priority:** Medium

**Escalation:** Operations ([paul.choufani@xbto.com](mailto:paul.choufani@xbto.com))

**Resolution Status:** Escalated

**Example Email:**
Subject: Bond Product Inquiry

Hello, I'm interested in XBTO's bond products. Can you provide more information?

javascript
Copy code

---

### **Group 6: General**

---

### **22. Vendor / Service Offers**

**Definition:** External vendor or service provider reaching out with offers, partnerships, or services.

**Keywords (Primary):**

- "partnership"
- "service offer"
- "collaboration"
- "vendor"
- "marketing services"
- "PR services"

**Keywords (Secondary):**

- "Trustpilot"
- "review platform"
- "advertising"
- "promotion"

**Priority:** Low

**Escalation:** CS (Chloe handles - close if spam, decline if legitimate)

**Resolution Status:** Resolved (close ticket)

**Example Email (Spam):**

Subject: Boost Your Trustpilot Reviews!

Hi, we can help you get more 5-star reviews on Trustpilot. Interested?

javascript
Copy code

**Example Email (Legitimate):**
Subject: Partnership Opportunity

Hello, we're a blockchain analytics company and would like to discuss a potential partnership with XBTO.

javascript
Copy code

---

### **23. Opportunities**

**Definition:** Business opportunities, investment opportunities, or partnership inquiries from legitimate sources.

**Keywords (Primary):**

- "opportunity"
- "investment opportunity"
- "business opportunity"
- "partnership inquiry"

**Keywords (Secondary):**

- "collaboration opportunity"
- "strategic partnership"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action

**Example Email:**
Subject: Investment Opportunity

Hello, we're a family office interested in investing in XBTO funds. Can we schedule a call?

javascript
Copy code

---

### **24. General Inquiries**

**Definition:** General questions about XBTO, products, services, or account features that don't fit other categories.

**Keywords (Primary):**

- "general question"
- "inquiry"
- "information"
- "how does"
- "what is"

**Keywords (Secondary):**

- "can you explain"
- "I have a question"

**Priority:** Low

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action

**Example Email:**
Subject: General Question

Hi, what's the difference between your custody service and your trading platform?

javascript
Copy code

---

### **25. Refunds**

**Definition:** Client requests a refund for fees, erroneous charges, or other account credits.

**Keywords (Primary):**

- "refund"
- "refund request"
- "credit"
- "charge error"
- "incorrect fee"

**Keywords (Secondary):**

- "overcharged"
- "fee refund"

**Priority:** Medium

**Escalation:** CS (Chloe handles directly)

**Resolution Status:** Pending client Action (verification required)

**Example Email:**
Subject: Refund Request

Hello, I was charged a $50 withdrawal fee but my withdrawal was cancelled. Can I get a refund?

javascript
Copy code

---

## 3. Priority Classification Rules

### **Urgent (Immediate Action Required)**

- Vulnerabilities Report
- Platform bugs affecting account access or funds

**Timeline:** Response within 4 hours

---

### **High (Action Required Within 24 Hours)**

- Missing Deposit (Fiat or Crypto)
- Fiat Withdrawal (missing)
- Crypto Withdrawal (missing)
- Platform Bug
- Trading Execution Issues

**Timeline:** Response within 24 hours

---

### **Medium (Action Required Within 24-48 Hours)**

- KYC / Onboarding
- FATCA & CRS
- Travel Rule
- 2FA Reset
- Login Issues
- Account Deletion
- Settlement Issues
- Price/Slippage Discrepancy
- Bonds
- Refunds

**Timeline:** Response within 24-48 hours

---

### **Low (Action Required Within 48-72 Hours)**

- Change Email
- Account Upgrade
- Change Address
- Fiat Deposit (inquiry, not missing)
- Crypto Deposit (inquiry, not missing)
- Fiat Withdrawal (inquiry, not missing)
- Crypto Withdrawal (inquiry, not missing)
- Funds Inquiry
- Vendor / Service Offers
- Opportunities
- General Inquiries

**Timeline:** Response within 48-72 hours

---

## 4. Escalation Team Mapping

| **Issue Category** | **Escalation Team** | **Email Address** |
| --- | --- | --- |
| KYC / Onboarding | Compliance | [compliance@xbto.com](mailto:compliance@xbto.com) |
| FATCA & CRS | Compliance | [compliance@xbto.com](mailto:compliance@xbto.com) |
| Travel Rule | Compliance | [compliance@xbto.com](mailto:compliance@xbto.com) |
| Missing Deposit (Fiat) | Finance | [shane.patten@xbto.com](mailto:shane.patten@xbto.com) |
| Missing Deposit (Crypto) | Compliance + Engineering | [compliance@xbto.com](mailto:compliance@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Fiat Withdrawal (missing) | Finance | [shane.patten@xbto.com](mailto:shane.patten@xbto.com) |
| Crypto Withdrawal (missing) | Compliance + Engineering | [compliance@xbto.com](mailto:compliance@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Settlement Issues | Operations | [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com) |
| Trading Execution Issues | Engineering | [engineering@xbto.com](mailto:engineering@xbto.com) |
| Platform Bug | Engineering | [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Price/Slippage Discrepancy | Engineering | [engineering@xbto.com](mailto:engineering@xbto.com) |
| Vulnerabilities Report | Engineering | [raphael.atallah@xbto.com](mailto:raphael.atallah@xbto.com) + [engineering@xbto.com](mailto:engineering@xbto.com) |
| Bonds | Operations | [paul.choufani@xbto.com](mailto:paul.choufani@xbto.com) |
| All Others | CS (Chloe) | N/A (handled directly) |

---

## 5. Edge Cases & Special Handling

### **Edge Case 1: Crypto Deposit/Withdrawal - Travel Rule vs. Technical**

**Challenge:** Can't determine from email alone if it's a Travel Rule issue or technical issue.

**Solution:**

- **Automatic classification:** Flag as "Crypto Deposit/Withdrawal - Requires Admin Platform Check"
- **Escalation:** Send notification to BOTH Compliance and Engineering
- **Email notification text:** "Check Admin platform to determine if Travel Rule or technical issue"
- **CS action:** Chloe checks Admin platform, then routes to correct team

**Example Email:**
Subject: Crypto Withdrawal Not Processed

Hi, my 5 BTC withdrawal has been pending for 3 days. Can you check the status?

javascript
Copy code

**Classification:**

- Issue Type: "Crypto Withdrawal"
- Priority: High
- Escalation: Compliance + Engineering (both notified)
- Note: "Check Admin platform for Travel Rule status"

---

### **Edge Case 2: Multiple Issues in One Email**

**Challenge:** Client mentions multiple issues in one email.

**Solution:**

- **Primary issue:** Classify based on highest priority issue
- **Secondary issues:** Note in classification JSON

**Example Email:**
Subject: Multiple Issues

Hi, I have three issues:

My $50,000 USD deposit is missing (sent 5 days ago)
I need to reset my 2FA
Can you provide the latest fund performance for Multi-Strat?
javascript
Copy code

**Classification:**

- Primary Issue Type: "Missing Deposit" (highest priority - High)
- Secondary Issues: "2FA Reset" (Medium), "Funds Inquiry" (Low)
- Priority: High (based on primary issue)
- Escalation: Finance (for missing deposit)
- Note: "Client also mentioned 2FA reset and fund inquiry - address in follow-up"

---

### **Edge Case 3: Ambiguous Issue Type**

**Challenge:** Email doesn't clearly fit any category.

**Solution:**

- **Default classification:** "General Inquiries"
- **Priority:** Low
- **Escalation:** CS (Chloe reviews manually)

**Example Email:**

Subject: Question

Hi, I have a question about my account.

javascript
Copy code

**Classification:**

- Issue Type: "General Inquiries"
- Priority: Low
- Escalation: CS (Chloe handles directly)
- Note: "Ambiguous - requires manual review"

---

### **Edge Case 4: Vendor Spam vs. Legitimate Vendor**

**Challenge:** Determining if vendor email is spam or legitimate.

**Spam Indicators:**

- Generic greeting ("Dear Sir/Madam")
- Mass email format
- Trustpilot, review platforms, SEO services, PR agencies
- No specific mention of XBTO or personalization

**Legitimate Indicators:**

- Personalized greeting (mentions specific person or department)
- References XBTO specifically
- Professional tone
- Relevant service (blockchain analytics, compliance tools, financial services)

**Solution:**

- **If spam:** Close ticket, no response
- **If legitimate:** Use vendor decline template

---

## 6. Fiat or Crypto Detection

**For transaction-related issues, detect asset type:**

### **Fiat Indicators:**

- USD, EUR, GBP, AED (currency codes)
- "wire transfer"
- "bank deposit"
- "bank withdrawal"
- "SWIFT"
- "IBAN"

### **Crypto Indicators:**

- BTC, ETH, USDT, USDC, SOL (crypto tickers)
- "bitcoin"
- "ethereum"
- "crypto"
- "wallet address"
- "transaction hash"
- "0x..." (Ethereum address)
- "bc1..." (Bitcoin address)

**Classification:**

- If Fiat indicators → Set "Fiat or Crypto" = "Fiat"
- If Crypto indicators → Set "Fiat or Crypto" = "Crypto"
- If both or neither → Set "Fiat or Crypto" = "Unknown"

---

## 7. Currency Detection

**Extract currency from email content:**

**Fiat Currencies:**

- USD, EUR, GBP, AED
- "$" (USD), "€" (EUR), "£" (GBP)

**Crypto Currencies:**

- BTC, ETH, USDT, USDC, SOL, etc.

**Example:**

- "I sent $50,000 USD" → Currency: "USD"
- "My 2 BTC deposit is missing" → Currency: "BTC"
- "I transferred 1000 USDT" → Currency: "USDT"

---

## 8. Classification Output Format (JSON)

**All classifications should return structured JSON:**

```json
{
  "issue_type": "Fiat Deposit Missing",
  "priority": "High",
  "resolution_status": "Escalated",
  "escalation_needed": true,
  "internal_email_to": "shane.patten@xbto.com",
  "fiat_or_crypto": "Fiat",
  "currencies": "USD",
  "transaction_details": "Missing $50,000 USD deposit from 5 days ago",
  "client_name": "John Smith",
  "client_email": "john.smith@example.com",
  "confidence_score": 0.95,
  "notes": "Client mentioned transfer reference WR-2025-12-04-001"
}
Field Definitions:

issue_type: One of 25 categories (exact match from list above)
priority: Urgent / High / Medium / Low
resolution_status: Resolved / Escalated / Pending client Action
escalation_needed: true / false
internal_email_to: Email address(es) for escalation (comma-separated if multiple)
fiat_or_crypto: Fiat / Crypto / Unknown
currencies: Currency code(s) detected (comma-separated if multiple)
transaction_details: Brief summary of transaction (amount, date, reference)
client_name: Client's name (from email)
client_email: Client's email address
confidence_score: 0.0 to 1.0 (classification confidence)
notes: Additional context or edge case notes
9. Validation Checklist
Before finalizing classification, verify:

✅ Issue type matches one of 25 categories exactly
✅ Priority aligns with issue type (per priority rules above)
✅ Escalation team is correct (per escalation mapping above)
✅ Fiat or Crypto detected (if transaction-related)
✅ Currency extracted (if mentioned in email)
✅ Transaction details captured (amount, date, reference if available)
✅ Confidence score is reasonable (>0.7 for clear issues, <0.7 for ambiguous)
✅ Notes capture edge cases or ambiguities
Last Updated: 2025-12-09
```