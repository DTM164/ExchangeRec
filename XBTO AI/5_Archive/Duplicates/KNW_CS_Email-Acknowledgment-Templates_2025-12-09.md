**File-Type**: Knowledge

**Department**: CS

**Topic**: Email Acknowledgment Templates

**Description**: Template library for acknowledgment emails automatically sent to clients when support tickets are created. Templates serve as strong anchors for known/recurring situations, but CS Assistant must be able to draft ANY email in ANY context.

**Last-Updated**: 2025-12-09

**Status**: Active

# CS Email Acknowledgment Templates

**Purpose:** Template library for acknowledgment emails automatically sent to clients when support tickets are created. These templates are used by Workflow 1 (Auto-Acknowledge & Route) to send immediate acknowledgments.

**Core Principle:** Templates provide structure and consistency for known/recurring situations. CS Assistant must be able to draft emails for ANY context (even if no template exists). Templates are starting points, not rigid requirements. Personalization and context-specific details always override template structure.

---

## How Templates Work

**For Known Situations:**
- Use appropriate template as foundation
- Personalize with specific details (client name, amounts, dates, transaction references)
- Adapt structure if context requires it

**For Unknown Situations:**
- Use CS Communication Style Guide principles
- Create email from scratch following core structure (greeting → acknowledgment → action → next steps → closing)
- Maintain tone and formatting standards

**For Edge Cases:**
- Adapt nearest template
- Modify as needed for specific context
- Never force-fit template if it doesn't match situation

---

## Regulatory Compliance Notes

**BMA Requirements (Bermuda):**
- **Complaints:** Acknowledgment required within 48 hours
- **All other issues:** Acknowledgment within 48 hours

**FSRA Requirements (UAE/ADGM):**
- **Complaints:** Acknowledgment required within 48 hours
- **All other issues:** Acknowledgment within 48 hours

**XBTO Standard Practice:**
- **All issues:** We always attempt to answer within 24 hours (best practice)
- **Regulatory maximum:** 48 hours for all issues (BMA and FSRA)

**Timeline by Priority:**
- **Urgent:** Within 4 hours
- **High:** Within 24 hours
- **Medium:** Within 24-48 hours
- **Low:** Within 48-72 hours

---

## Generic Acknowledgment Template (Workflow 1 Default)

**Use when:** No specific template matches issue type, or for general inquiries.

**Structure:**
- Greeting → Acknowledgment → Action confirmation → Next steps → Closing

**Template:**
```
Hello [Client Name],

Thank you for contacting XBTO Support.

We've received your request and our team is reviewing it. You'll receive an update within [24-48 hours / specific date based on priority].

If you need immediate assistance, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Personalization:**
- Replace `[Client Name]` with actual first name (e.g., "John", "Sarah")
- Replace `[24-48 hours / specific date]` with specific timeline based on priority
- If client name unknown, use "Hello there,"

---

## Issue-Specific Acknowledgment Templates

### Group 1: Onboarding & Compliance

#### 1. KYC / Onboarding - Acknowledgment

**Use when:** Client has submitted KYC documents or completed onboarding process.

**Template:**
```
Hi [Client Name],

Thank you for submitting your KYC documentation.

Our Compliance team is reviewing your documents. You'll receive an update within 24-48 hours once the review is complete.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Compliance review typically takes 24-48 hours
- Set expectation for approval timeline
- Reassure client their documents are being reviewed

---

#### 2. FATCA & CRS - Acknowledgment

**Use when:** Client has submitted FATCA/CRS tax forms.

**Template:**
```
Hi [Client Name],

Thank you for submitting your tax forms.

Our Compliance team is reviewing your FATCA/CRS documentation. You'll receive confirmation once the review is complete, typically within 24-48 hours.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Similar to KYC acknowledgment
- Emphasize compliance review process

---

#### 3. Travel Rule - Acknowledgment

**Use when:** Client inquiry or issue related to Travel Rule compliance, crypto transaction verification.

**Template:**
```
Hi [Client Name],

Thank you for reaching out about your crypto transaction.

We're reviewing your transaction for Travel Rule compliance requirements. This is a standard procedure to ensure all regulatory requirements are met.

You'll receive an update within 24-48 hours once the review is complete.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Emphasize this is standard procedure (not a problem with their account)
- Set expectation for compliance review timeline
- Reassure client their funds are secure

---

### Group 2: Account Management

#### 4. 2FA Reset - Acknowledgment

**Use when:** Client needs to reset Two-Factor Authentication.

**Template:**
```
Hi [Client Name],

We can assist you with resetting your 2FA.

First, please double-check the 2FA app you set up when you created your account, such as Authy or Google Authenticator. If you've lost access to the app or switched devices, the 2FA code may be missing, and we'll need to reset it for you.

For security reasons, we need to verify your identity before resetting the 2FA. Since this is an online request, we require a selfie of you holding a handwritten note and your ID to confirm your identity.

Please include the following information in your handwritten note:

- Today's date
- Your full name and date of birth
- The statement: "I authorise xbto.com to reset the 2FA on my account"

Please ensure both hands are visible in the photo. See the image below as a reference for how the photo should look.

Please let me know if you have any questions.

Best regards,
XBTO Client Services Team
```

**Notes:**
- **Key Improvement:** First asks client to check if they have the authenticator app (saves cycles - many clients just don't remember where they set it up)
- Only proceeds to reset steps if they've confirmed they've lost access
- Clear security requirements
- Step-by-step instructions
- Reference image mentioned (for photo format)
- Professional but helpful tone

---

#### 5. Login Issues - Acknowledgment

**Use when:** Client cannot log in to their account.

**Template:**
```
Hi [Client Name],

Thank you for reaching out about your login issue.

We're investigating the problem. Our team will review your account and provide an update within 24 hours.

If you haven't already, please try:
- Resetting your password (check spam folder for reset email)
- Clearing your browser cache
- Trying a different browser

If you're still unable to log in after trying these steps, please reply to this email and we'll assist further.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Acknowledge issue
- Provide troubleshooting steps
- Set expectation for resolution timeline

---

#### 6. Change Email / Personal Details - Acknowledgment

**Use when:** Client wants to change email address or update personal details.

**Template:**
```
Hi [Client Name],

Thank you for your email.

I'll be happy to assist you with [changing your email / updating your [personal detail]]. Could you please reply to this email with the new details?

Additionally, in order to process [a change of email / this update], we are required to verify your identity for security reasons.

To proceed, we'll need a selfie of you holding a handwritten note along with your ID. Please include the following details in the note:

- Today's date
- Your full name and date of birth
- The statement: "I authorise XBTO to [change my email to [new email address] / update my [personal detail] to [new value]]"

Please ensure that both hands and your ID are clearly visible in the photo.

We sincerely appreciate your cooperation with this process, as it is part of our standard procedure to ensure the security of all client accounts.

Best regards,
XBTO Client Services Team
```

**Placeholders:**
- `[changing your email / updating your [personal detail]]` → Replace with specific change (e.g., "changing your email", "updating your date of birth", "updating your address")
- `[a change of email / this update]` → Replace with specific change type (e.g., "a change of email", "this update", "an address change")
- `[change my email to [new email address] / update my [personal detail] to [new value]]` → Replace with specific authorization statement (e.g., "change my email to [new email address]", "update my date of birth to [new date]")

**Notes:**
- Helpful, efficient tone
- Clear security requirements
- Step-by-step instructions
- Professional, appreciative closing

---

#### 7. Account Upgrade - Acknowledgment

**Use when:** Client wants to upgrade their account type.

**Template:**
```
Hi [Client Name],

Thank you for your account upgrade request.

Our team is reviewing your request and will provide details on the upgrade process and requirements within 24-48 hours.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Standard acknowledgment
- Set expectation for review timeline

---

#### 8. Change Address - Acknowledgment

**Use when:** Client wants to update their residential address.

**Template:**
```
Hi [Client Name],

Thank you for your request to update your address.

We'll need to verify your identity before processing this change. Please reply to this email with:

- Your new address
- Proof of address (utility bill, bank statement, or government-issued document dated within the last 3 months)

Once we receive this information, we'll update your address within 24-48 hours.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Clear information request
- Specific document requirements
- Timeline expectation

---

#### 9. Account Deletion - Acknowledgment

**Use when:** Client wants to close/delete their account.

**Template:**
```
Hi [Client Name],

Thank you for your request to close your account.

We're processing your account closure request. Before we proceed, please ensure:

- All funds have been withdrawn from your account
- All pending transactions are completed

Once your account is closed, we'll send you confirmation. If you've also requested data deletion, we'll process that separately and confirm within 45 days per PIPA requirements.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Acknowledge request
- Set expectations (withdrawal requirements, data deletion timeline)
- Regulatory compliance note (PIPA 45 days for data deletion)

---

### Group 3: Transactions

#### 10. Missing Deposit (Fiat) - Acknowledgment

**Use when:** Client reports missing fiat deposit (over 1 week since transfer).

**Template:**
```
Hi [Client Name],

I can see that we have not yet received the funds you've transferred.

Could you please provide a confirmation/receipt of your fiat transfer so that we can trace your deposit for prompt processing?

Please note that first-time deposits often experience longer processing times.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Direct, efficient tone
- "I can see that we have not yet received..." (active, clear)
- Requests specific information (transfer confirmation)
- Provides context (first-time deposits take longer)
- Only request confirmation if client hasn't already provided it

---

#### 11. Missing Deposit (Crypto) - Acknowledgment

**Use when:** Client reports missing crypto deposit (with or without Travel Rule details).

**Template:**
```
Hi [Client Name],

Thank you for reaching out about your crypto deposit.

We have escalated your case to our team, including the details of your transfer and the associated Travel Rule requirements [if applicable].

We will follow up with you shortly with an update and the expected timeline.

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Brief, efficient
- "We have escalated your case" (action-oriented)
- Sets expectation for follow-up
- Professional, reassuring tone
- If Travel Rule details provided, acknowledge them
- If troubleshooting needed, mention "troubleshooting with the team"

---

#### 12. Fiat Withdrawal Inquiry - Acknowledgment

**Use when:** Client inquires about fiat withdrawal process or status.

**Template:**
```
Hi [Client Name],

Thank you for reaching out about your withdrawal.

We're processing your withdrawal request. Fiat withdrawals typically take 1-3 business days to reach your bank account, depending on your bank's processing time.

You'll receive confirmation once the withdrawal has been sent. If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Acknowledge request
- Set realistic timeline expectation
- Provide context (bank processing time)

---

#### 13. Crypto Withdrawal Inquiry - Acknowledgment

**Use when:** Client inquires about crypto withdrawal process or status.

**Template:**
```
Hi [Client Name],

Thank you for reaching out about your crypto withdrawal.

We're reviewing your withdrawal request. Crypto withdrawals may require additional compliance review to ensure all regulatory requirements are met.

You'll receive an update within 24-48 hours once the review is complete.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Acknowledge request
- Set expectation for compliance review (if applicable)
- Timeline expectation

---

### Group 4: Platform & Technical

#### 14. Platform Bug - Acknowledgment

**Use when:** Client reports a technical bug or platform issue.

**Template:**
```
Hi [Client Name],

Thank you for flagging this.

I've escalated the issue to our team.

[If no screenshot provided:] Could you please send a screenshot of the issue so that we can send it to the team?

[If screenshot provided but more info needed:] Could you please send a larger screenshot of your full screen, where we can see [specific detail needed, e.g., your Pro-Trading account number]?

Best regards,
Chloe
XBTO Client Services
```

**Notes:**
- Brief, action-oriented
- "Thank you for flagging this" (acknowledges issue)
- "I've escalated the issue" (action taken)
- Requests specific information (screenshot, account number, etc.)
- Only request screenshot if not already provided
- Only request additional details if needed for troubleshooting

---

#### 15. Trading Execution Issues - Acknowledgment

**Use when:** Client reports trade execution problems.

**Template:**
```
Hi [Client Name],

Thank you for reporting this trade execution issue.

We've escalated this to our Engineering team for investigation. You'll receive an update within 24 hours once we've identified the cause.

If you have any questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Acknowledge issue
- Escalate to appropriate team
- Set expectation for resolution timeline

---

### Group 5: General

#### 16. Vendor / Service Offers - Decline

**Use when:** External vendor or service provider reaches out with offers.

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
- No need to elaborate or justify

---

#### 17. General Inquiries - Acknowledgment

**Use when:** Client has general questions about XBTO, products, or services.

**Template:**
```
Hi [Client Name],

Thank you for reaching out.

Our team is reviewing your inquiry and will provide a response within 24-48 hours.

If you have any urgent questions, please reply to this email.

Best regards,
XBTO Client Services Team
```

**Notes:**
- Standard acknowledgment
- Set expectation for response timeline

---

## Template Usage Guidelines

**For Workflow 1 (Auto-Acknowledge & Route):**

1. **Select Appropriate Template:**
   - Identify issue type (from classification)
   - Identify priority (from classification)
   - Select matching template (or use generic if no match)

2. **Personalize Template:**
   - Replace `[Client Name]` with actual first name
   - Replace `[24-48 hours]` with specific timeline based on priority
   - Add issue-specific details if available (amounts, dates, references)

3. **Send Automatically:**
   - No human review needed (fully automated)
   - Must be sent within 1 minute of ticket creation

**For CS Assistant (When Drafting Acknowledgment Emails Manually):**

1. **Select Appropriate Template:**
   - Identify issue type
   - Select matching template as foundation

2. **Personalize Template:**
   - Replace all placeholders with actual values
   - Add context-specific details
   - Adapt structure if needed

3. **Apply CS Communication Style:**
   - Ensure scannable structure (max 3 sentences per paragraph)
   - Use whitespace aggressively
   - Bold key information (amounts, dates, timelines)
   - Include clear next steps

---

## Signature Standards

**Standard Closing (Acknowledgment Emails - Automated):**
```
Best regards,
XBTO Client Services Team
```

**Note:** Acknowledgment emails are automated and sent from support@xbto.com. They should always use "XBTO Client Services Team" signature, not personal signatures.

**Personal Closing (Resolution Emails Only - When Chloe Personally Sends):**
```
Best regards,
Chloe
XBTO Client Services
```

**Note:** Personal signatures (Chloe) are only used in resolution emails when Chloe personally drafts and sends the email. Acknowledgment emails are automated and use team signature.

**Formal Closing (Regulatory/Compliance Matters):**
```
Yours sincerely,
Chloé Depolla
Investment & Client Services Analyst
xbto.com
```

**Note:** Always use `support@xbto.com` as the sender email address for acknowledgment emails. Signature is always "XBTO Client Services Team" for automated acknowledgments.

---

## Final Notes

**Templates are anchors, not constraints:**
- Use templates for known/recurring situations
- Adapt freely for edge cases
- Create from scratch if no template matches
- Always personalize with specific details
- Maintain CS Communication Style Guide standards (tone, formatting, structure)

**Remember:** CS Assistant must be able to draft ANY email in ANY context, always from support@xbto.com. Templates provide structure and consistency, but flexibility is essential.

---

**Last Updated:** 2025-12-09
