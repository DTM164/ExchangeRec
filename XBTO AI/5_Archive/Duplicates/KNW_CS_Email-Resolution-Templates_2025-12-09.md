**File-Type**: Knowledge

**Department**: CS

**Topic**: Email Resolution Templates

**Description**: Template library for resolution emails drafted by CS Assistant when issues are resolved. Templates serve as strong anchors for known/recurring situations, but CS Assistant must be able to draft ANY email in ANY context.

**Last-Updated**: 2025-12-09

**Status**: Active

# CS Email Resolution Templates

**Purpose:** Template library for resolution emails drafted by CS Assistant when issues are resolved. These templates are used by Workflow 2 (Draft Resolution Email) to generate personalized resolution emails.

**Core Principle:** Templates provide structure and consistency for known/recurring situations. CS Assistant must be able to draft emails for ANY context (even if no template exists). Templates are starting points, not rigid requirements. Personalization and context-specific details always override template structure.

---

## How Templates Work

**For Known Situations:**
- Use appropriate template as foundation
- Personalize with specific details (client name, amounts, dates, transaction references, resolution details)
- Adapt structure if context requires it

**For Unknown Situations:**
- Use CS Communication Style Guide principles
- Create email from scratch following core structure (greeting → resolution statement → details → next steps → closing)
- Maintain tone and formatting standards

**For Edge Cases:**
- Adapt nearest template
- Modify as needed for specific context
- Never force-fit template if it doesn't match situation

---

## Regulatory Compliance Notes

**BMA Requirements (Bermuda):**
- **Complaints:** Resolution required within 48 hours (or provide timeline if longer)
- **Data Deletion Requests:** Response within 45 days per PIPA
- **All other issues:** Resolution timeline varies by issue type

**FSRA Requirements (UAE/ADGM):**
- **Complaints:** Resolution required within 48 hours (or provide timeline if longer)
- **All other issues:** Resolution timeline varies by issue type

**XBTO Standard Practice:**
- **All issues:** We always attempt to resolve within 24 hours (best practice)
- **Regulatory maximum:** 48 hours for complaints (BMA and FSRA)

**Documentation Requirements:**
- All complaint resolutions must be documented
- All data deletion confirmations must be documented
- Regulatory compliance language must be included when applicable

---

## Positive Resolution Templates (Issue Resolved Successfully)

### Group 1: Account Management

#### 1. 2FA Reset - Complete

**Use when:** 2FA has been successfully reset.

**Template:**
```
Hi [Client Name],

Your 2FA has been reset.

You can now set up 2FA again by logging into your account and going to Settings > Security > Two-Factor Authentication.

Steps to set up 2FA:

- Log in to your XBTO account
- Go to Settings > Security
- Click "Enable Two-Factor Authentication"
- Scan the QR code with your authenticator app
- Enter the 6-digit code to confirm

If you have any issues setting up 2FA, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Step-by-step instructions for next action
- Helpful, efficient tone

---

#### 2. Login Issues - Resolved

**Use when:** Login issue has been fixed (password reset, account unlocked).

**Template:**
```
Hi [Client Name],

Your login issue has been resolved.

[If password reset:] I've reset your password. You can now log in using the password reset link sent to your email.

[If account unlocked:] I've unlocked your account. You can now log in using your existing credentials.

If you don't receive the password reset email within 10 minutes, please check your spam folder or reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific action taken
- Next steps or troubleshooting if needed

---

#### 3. Change Email - Complete

**Use when:** Email address has been successfully changed.

**Template:**
```
Hi [Client Name],

Your email address has been updated.

Your account email is now [new email address]. You'll receive all future communications at this address.

Please log in using your new email address to confirm the change.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Confirm what was changed
- Provide new email address
- Next steps (log in to confirm)

---

#### 4. Change Address - Complete

**Use when:** Address has been successfully updated.

**Template:**
```
Hi [Client Name],

Your address has been updated.

Your account address is now [new address]. This change will be reflected in all future communications and documents.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Confirm what was changed
- Provide new address
- Confirm impact (future communications)

---

#### 5. Account Deletion - Complete

**Use when:** Account has been successfully closed.

**Template:**
```
Hi [Client Name],

Your account has been closed.

[If data deletion requested:] I acknowledge your request dated [date] for deletion or erasure of your personal information used by [XBTO/Stablehouse].

Pursuant to the Personal Information Protection Act 2016 ("PIPA"), [XBTO/Stablehouse] will erase or delete any personal information at your request, save that it is permitted to retain information which remains relevant for the purposes of its use, for example where it is required in order to comply with a legal or regulatory obligation to which [XBTO/Stablehouse] is subject. Where [XBTO/Stablehouse] is not able to comply with your request, we will explain in our final response (see below) why this is the case.

Please note that PIPA generally allows 45 days for [XBTO/Stablehouse] to respond to your request.

[XBTO/Stablehouse] will request that any third parties to whom we have passed your personal data (in accordance with our Privacy Policy) also delete your personal information pursuant to your request.

We will write to you to provide a further update on your request in accordance with the timeline set out above.

[If transaction history provided:] We have attached a CSV file containing your full transaction history. Please be aware that official account statements were not produced during the period your account was active, so the CSV serves as the complete record available.

Closed Account Details:

- Beneficiary: [Client Name]
- Email registered: [email address]
- Account ID: [account ID]

Yours sincerely,
Chloé Depolla
Investment & Client Services Analyst
xbto.com
```

**Notes:**
- Formal, regulatory language for data deletion
- PIPA compliance language (45 days)
- Account closure confirmation
- Transaction history attachment (if applicable)
- Use "Yours sincerely" for formal closing

---

### Group 2: Transactions

#### 6. Fiat Deposit - Resolved

**Use when:** Missing fiat deposit has been credited to account.

**Template:**
```
Hi [Client Name],

Your deposit has been credited to your account.

Your $[Amount] [Currency] deposit has been successfully credited. [If delay reason known:] The delay was due to [specific reason, e.g., "a bank reference mismatch"], which has now been corrected.

Transaction details:

- Amount: $[Amount] [Currency]
- Bank: [Bank Name]
- Reference: [Reference Number]
- Credited: [Date]

Your account balance now reflects this deposit.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific transaction details
- Explanation if delay occurred
- Confirm account balance updated

---

#### 7. Crypto Deposit - Resolved

**Use when:** Missing crypto deposit has been credited to account.

**Template:**
```
Hi [Client Name],

Your crypto deposit has been credited to your account.

Your [Amount] [Asset] deposit has been successfully credited. [If delay reason known:] The delay was due to [specific reason, e.g., "Travel Rule compliance review"], which has now been completed.

Transaction details:

- Amount: [Amount] [Asset]
- Transaction Hash: [Hash]
- Network: [Network]
- Credited: [Date]

Your account balance now reflects this deposit.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific transaction details (hash, network)
- Explanation if delay occurred (Travel Rule, technical issue)
- Confirm account balance updated

---

#### 8. Fiat Withdrawal - Processed

**Use when:** Fiat withdrawal has been sent to client's bank account.

**Template:**
```
Hi [Client Name],

Your withdrawal has been processed.

Your $[Amount] [Currency] withdrawal was sent to your bank account on [Date]. You should see the funds in your account within 1-3 business days depending on your bank's processing time.

Transaction details:

- Amount: $[Amount] [Currency]
- Bank: [Bank Name]
- Reference: [Reference Number]
- Sent: [Date]

If you don't see the funds within 3 business days, please reply to this email and we'll investigate.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific transaction details
- Realistic timeline expectation (1-3 business days)
- What to do if issue persists

---

#### 9. Crypto Withdrawal - Processed

**Use when:** Crypto withdrawal has been sent to client's external wallet.

**Template:**
```
Hi [Client Name],

Your crypto withdrawal has been processed.

Your [Amount] [Asset] withdrawal has been sent to your external wallet. [If Travel Rule was involved:] Your withdrawal required additional compliance review to ensure all regulatory requirements were met. This review is now complete, and your withdrawal has been processed.

Transaction details:

- Amount: [Amount] [Asset]
- Destination: [Wallet Address]
- Transaction Hash: [Hash]
- Network: [Network]
- Status: Confirmed ([X] confirmations)

You should see the funds in your external wallet within 30-60 minutes.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific transaction details (hash, network, confirmations)
- Travel Rule explanation if applicable (emphasize it's standard procedure, not a problem)
- Realistic timeline expectation (30-60 minutes for crypto)

---

### Group 3: Compliance & Onboarding

#### 10. KYC / Onboarding - Approved

**Use when:** KYC documentation has been approved, account is active.

**Template:**
```
Hi [Client Name],

Your account has been approved.

Our Compliance team has reviewed and approved your KYC documentation. Your account is now active and you can begin using all XBTO services.

What you can do now:

- Deposit funds (fiat or crypto)
- Trade on the platform
- Subscribe to XBTO funds
- Access all account features

If you have any questions about getting started, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear approval statement
- What client can do now (actionable next steps)
- Helpful, welcoming tone

---

#### 11. FATCA & CRS - Approved

**Use when:** FATCA/CRS tax forms have been approved.

**Template:**
```
Hi [Client Name],

Your tax forms have been approved.

Our Compliance team has reviewed and approved your FATCA/CRS documentation. Your account is now fully compliant with tax reporting requirements.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Clear approval statement
- Confirm compliance status

---

#### 12. Travel Rule - Approved

**Use when:** Travel Rule compliance review is complete, transaction approved.

**Template:**
```
Hi [Client Name],

Your transaction has been approved.

Our Compliance team has completed the Travel Rule compliance review. Your [deposit/withdrawal] has been processed and is now complete.

[If deposit:] Your [Amount] [Asset] has been credited to your account.

[If withdrawal:] Your [Amount] [Asset] has been sent to your external wallet.

This compliance review is a standard procedure to ensure all regulatory requirements are met. It is not a problem with your account.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear approval statement
- Emphasize this is standard procedure (not a problem)
- Reassure client their account is secure

---

### Group 4: Platform & Technical

#### 13. Platform Bug - Fixed

**Use when:** Platform bug has been resolved.

**Template:**
```
Hi [Client Name],

The platform bug has been fixed.

Our Engineering team has resolved the [specific issue, e.g., "dashboard error"] you reported. You should now be able to [specific action, e.g., "access your dashboard"] without any issues.

What was fixed:

- [Specific issue description]
- Issue affected [number/description] of users
- Fixed on [Date], [Time]

Please try [specific action] again. If you still experience any issues, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- What was fixed (specific details)
- When it was fixed
- How to verify it's working
- What to do if issue persists

---

#### 14. Trading Execution Issues - Resolved

**Use when:** Trade execution issue has been resolved.

**Template:**
```
Hi [Client Name],

Your trade execution issue has been resolved.

[If trade executed:] Your [buy/sell] order for [Amount] [Asset] has been executed at [Price]. The trade is now complete.

[If trade cancelled and refunded:] Your [buy/sell] order has been cancelled and the funds have been refunded to your account.

Transaction details:

- Order Type: [Buy/Sell]
- Asset: [Asset]
- Amount: [Amount]
- Price: [Price]
- Status: [Executed/Cancelled]

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Clear resolution statement
- Specific transaction details
- Confirm outcome (executed or cancelled)

---

### Group 5: General

#### 15. Refund - Processed

**Use when:** Refund has been credited to account.

**Template:**
```
Hi [Client Name],

Your refund has been processed.

The $[Amount] [Currency] [reason, e.g., "withdrawal fee"] has been credited back to your account. [If reason known:] Since [reason, e.g., "your withdrawal was cancelled"], the fee has been refunded.

Refund details:

- Amount: $[Amount] [Currency]
- Reason: [Reason]
- Credited: [Date]

Your account balance now reflects this refund.

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear resolution statement
- Specific refund details (amount, reason, date)
- Confirm account balance updated

---

## Partial Resolution Templates (Still Working On It)

### 16. Delay in Resolution - Update

**Use when:** Issue is taking longer than expected, need to extend timeline.

**Template:**
```
Hi [Client Name],

Thank you for your patience.

We're still working to resolve your [issue type] issue. The resolution is taking longer than expected due to [specific reason, e.g., "coordination with our banking partner to trace the transaction"].

Updated timeline:

- [Team name] is actively working on this
- You'll receive an update by [specific date]
- If further delays occur, we'll notify you immediately

We appreciate your patience and apologize for the delay.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Acknowledge delay
- Explain specific reason (not vague)
- Provide updated timeline
- Brief apology (not excessive)
- Maintain professional, transparent tone

---

### 17. Need Client Action - Information Request

**Use when:** Issue partially resolved but requires client to provide information or take action.

**Template:**
```
Hi [Client Name],

Your [issue type] has been partially resolved.

[What was done:] I've [specific action taken, e.g., "reset your password and unlocked your account"]. You can now [specific action, e.g., "log in using the password reset link sent to your email"].

Next steps:

- [Action 1]
- [Action 2]
- [Action 3]

[If information needed:] To complete the resolution, we need the following information:

- [Information 1]
- [Information 2]

Please reply to this email with [requested information/action].

If you have any questions, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Explain what was resolved
- Explain what client needs to do
- Clear step-by-step instructions
- Make it easy for client to respond

---

## Declined Request Templates (Cannot Process)

### 18. Request Declined - Policy Restriction

**Use when:** Request cannot be fulfilled due to policy restriction.

**Template:**
```
Hi [Client Name],

Thank you for your [request type].

Unfortunately, we're unable to [specific action] due to [specific policy/regulation, e.g., "per our user agreement, withdrawals can only be sent to bank accounts in your name"].

Your options:

- [Option 1]
- [Option 2]

If you have questions about this policy, please reply to this email.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Clear, direct (not apologetic or defensive)
- Explain specific reason (policy, regulation, technical)
- Provide alternative options (if any)
- Maintain professional tone

---

### 19. Request Declined - Regulatory Requirement

**Use when:** Request cannot be fulfilled due to regulatory requirement.

**Template:**
```
Hi [Client Name],

Thank you for your [request type].

Unfortunately, we're unable to [specific action] due to regulatory requirements. [Specific regulation/requirement, e.g., "Per PIPA, we are required to retain certain information for compliance purposes"].

[If applicable:] Where [XBTO/Stablehouse] is not able to comply with your request, we will explain in our final response why this is the case.

If you have questions about this requirement, please reply to this email.

Best regards,
Chloé Depolla
Investment & Client Services Analyst
xbto.com
```

**Notes:**
- Formal, regulatory language
- Explain specific regulatory requirement
- Use formal closing ("Yours sincerely") for regulatory matters

---

### 20. Vendor Decline - Not Interested

**Use when:** Declining vendor/service offer.

**Template:**
```
Hi [Vendor Name],

Thank you for your message.

We're not exploring new partnerships or services at this time, but we appreciate you reaching out.

Best regards,
Chloé Depolla
XBTO Client Services
```

**Notes:**
- Brief, polite
- Direct decline without explanation
- Professional, appreciative tone
- No need to elaborate

---

## Template Usage Guidelines

**For CS Assistant (Resolution Emails):**

1. **Select Appropriate Template:**
   - Identify issue type (from Issue Classification Guide)
   - Identify outcome (Positive, Partial, Declined)
   - Select matching template

2. **Personalize Template:**
   - Replace all placeholders with actual values
   - Add specific details from ticket (amounts, dates, references, resolution details)
   - Remove any irrelevant sections
   - Adapt structure if context requires it

3. **Apply CS Communication Style:**
   - Ensure scannable structure (max 3 sentences per paragraph)
   - Use whitespace aggressively
   - Bold key information (amounts, dates, timelines)
   - Include "What happens next" section (if applicable)

4. **Handle Edge Cases:**
   - If no template matches → Use CS Communication Style Guide principles, create from scratch
   - If multiple issues → Address all issues, use clear sections
   - If partial resolution → Use partial resolution template, explain what's done and what's pending

---

## Signature Standards

**Standard Closing (Most Emails):**
```
Best regards,
Chloe
XBTO Client Services
```

**Formal Closing (Regulatory/Compliance Matters):**
```
Yours sincerely,
Chloé Depolla
Investment & Client Services Analyst
xbto.com
```

**Team Closing (Generic Responses):**
```
Best regards,
XBTO Client Services Team
```

**Note:** Always use `support@xbto.com` or `chloe.depolla@xbto.com` as the sender email address, depending on who is signing. Signature may vary based on formality level.

---

## Final Notes

**Templates are anchors, not constraints:**
- Use templates for known/recurring situations
- Adapt freely for edge cases
- Create from scratch if no template matches
- Always personalize with specific details
- Maintain CS Communication Style Guide standards (tone, formatting, structure)

**Remember:** CS Assistant must be able to draft ANY email in ANY context, always from support@xbto.com. Templates provide structure and consistency, but flexibility is essential.

**Key Principles from MC Style Guide (Adapted for CS):**
- **Clear, Succinct, Helpful:** Get straight to the point, no corporate fluff
- **Scannable Structure:** Max 3 sentences per paragraph, aggressive whitespace
- **Bold Anchors:** Use bolding to direct the eye (amounts, dates, timelines)
- **Forward Motion:** Every email drives toward a specific outcome or next step
- **Human Touch:** Use client's name, acknowledge their concern, be warm but efficient

---

**Last Updated:** 2025-12-09
