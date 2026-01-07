---
Type: KNW
Department: FO_FinOps
Entity: Stablehouse
Topic: Compliance Onboarding Operations
Description: Comprehensive guide to Stablehouse customer onboarding process, including Sumsub integration, risk assessment, admin tool workflows, and compliance requirements
Last-Updated: 2025-12-22
Status: Active
---

**Stablehouse Compliance Onboarding Operations**

# ⬥ Overview

**Purpose:** Document the complete customer onboarding process for Stablehouse platform, including KYC/KYB verification, risk assessment, compliance workflows, and system integrations.

**Key Systems:**
- **Sumsub:** Third-party KYC/KYB verification service
- **Stablehouse Admin Tool:** Internal backend system for customer management
- **Typeform:** Initial customer intake form
- **Zendesk:** Customer support ticketing system
- **Jira:** Task management for DMM onboarding

**Core Principle:** Sumsub provides verification services, but **Stablehouse makes final approval/rejection decisions**. Sumsub is a tool, not the final authority.

---

# ⬥ Sumsub Integration & Architecture

## **Why Sumsub Was Chosen**

**Previous System:** Onfido (replaced due to limitations)

**Key Capabilities:**
- **ID Verification:** Verifies identity documents
- **Institutional Checks:** Validates company registration, ownership structure, directors, shareholders
- **Document Validation:** Checks if documents are valid, non-expired, match registration records
- **Sanity Checks:** Identifies missing UVOs (Ultimate Beneficial Owners), out-of-date documents, additional required persons
- **KYB Processing:** Runs background checks on company structure, beneficial owners, source of wealth, source of funds

**Key Limitation:** Sumsub does NOT start verification until ALL required documents are received. This creates bottlenecks.

**Workaround:** Stablehouse team proactively reviews uploaded documents before Sumsub completes verification to prevent delays.

---

## **Integration Gaps & Pain Points**

**Critical Issue: No Integration Between Systems**
- **Sumsub:** Standalone product (no API integration except link generation)
- **Admin Tool:** No connection to Sumsub
- **Zendesk:** No connection to Sumsub
- **Result:** Manual work required to track status across systems

**Current API Capabilities:**
- **Link Generation:** Typeform → Sumsub link creation (only integration)
- **Status Notifications:** Receives notifications when status changes (but NOT when documents uploaded without status change)
- **Missing:** Real-time document upload notifications, deadline tracking, automated email triggers

**Pain Points:**
1. **No deadline tracking:** Sumsub doesn't have deadlines, causing applications to sit indefinitely
2. **Status doesn't change until complete:** Status stays "Documents Requested" until ALL documents uploaded, even if some are already there
3. **Manual checking required:** Bobby and Aja must manually check Sumsub to see where applications are
4. **No document upload notifications:** Only get notified on status change, not when customer uploads new document
5. **KYB processing order:** Sumsub doesn't review company until ALL individuals and sub-companies are done (creates lag)

---

## **Sumsub Workflow & Status Management**

**Current Workflow:**
1. **Customer fills Typeform** → Initial intake information
2. **Sumsub link generated** → Customer receives verification link
3. **Customer uploads documents** → ID, selfie, proof of address, questionnaire
4. **Sumsub reviews** → Validates documents, runs checks (1-2 days typically)
5. **Status changes** → Pending → Approved/Rejected/Resubmission Required
6. **Stablehouse reviews** → Final approval decision (can override Sumsub)

**Status Types:**
- **Documents Requested:** Customer needs to upload documents
- **Pending:** Sumsub is reviewing
- **Approved:** Sumsub approved (Stablehouse still reviews)
- **Rejected:** Sumsub rejected (Stablehouse can override)
- **Resubmission Required:** Customer needs to fix/upload new documents
- **Requires Action:** Stablehouse team needs to review

**Key Insight:** Status only changes when Sumsub completes review. If customer uploads documents but Sumsub hasn't reviewed yet, status stays "Documents Requested" → No notification to Stablehouse team.

---

## **Proposed Improvements (Phase 1 Priorities)**

**Priority 1: Document Upload Notifications**
- **Request:** Get notification when customer uploads ANY document (not just status change)
- **Benefit:** Team can proactively review documents before Sumsub completes verification
- **Current State:** Must manually check Sumsub to see new uploads

**Priority 2: Status Change Notifications**
- **Request:** Get notifications for ALL status changes (not just final approval)
- **Benefit:** Real-time awareness of application progress
- **Current State:** Only get notifications for major status changes

**Priority 3: KYB Processing Order Change**
- **Request:** Allow company review before all individuals complete
- **Benefit:** Reduce lag time, start company verification earlier
- **Current State:** Must wait for all individuals and sub-companies before company review

**Priority 4: Deadline Tracking**
- **Request:** Add deadline functionality to Sumsub
- **Benefit:** Automatic reminders, priority flagging
- **Current State:** No deadlines, applications can sit indefinitely

**Priority 5: Automated Email Triggers**
- **Request:** Automate customer emails when documents rejected or resubmission required
- **Benefit:** Reduce manual email work, faster customer communication
- **Current State:** Manual email creation in Zendesk

---

# ⬥ Onboarding Workflow (Individual vs. Institutional)

## **Individual Onboarding Flow**

**Process:**
1. **Typeform:** Customer fills initial intake form
2. **Sumsub Link:** Customer receives verification link
3. **Document Upload:**
   - ID document (passport, driver's license)
   - Selfie (liveness check)
   - Proof of address
   - Questionnaire (source of funds, PEP status, income, etc.)
4. **Sumsub Review:** Typically 10 minutes for individuals (fast)
5. **Stablehouse Review:** Risk assessment, final approval
6. **Admin Tool Entry:** Manual creation of user account

**Key Characteristics:**
- **Fast Processing:** Individuals typically approved quickly by Sumsub
- **Low Complexity:** Minimal manual review required
- **Status Tracking:** Easy to track in Sumsub (clear status progression)

**Levels:**
- **Full KYC V2 Low Risk:** Direct customer, low risk jurisdiction
- **Full KYC V2 High Risk:** High risk jurisdiction, requires additional review
- **Individual Fund:** Requires certified ID (not currently requested on initial onboarding)

---

## **Institutional Onboarding Flow (KYB)**

**Process:**
1. **Typeform:** Company fills initial intake form
2. **Sumsub Link:** Company receives KYB verification link
3. **Company Documents:**
   - Company registration documents
   - Ownership structure
   - Directors list
   - Shareholders list
   - Beneficial owners (UVOs)
   - Source of wealth documentation
   - Source of funds documentation
4. **Individual KYC:** Each UVO, director, shareholder must complete individual KYC
5. **Sub-Company KYB:** If company has subsidiaries, each must complete KYB
6. **Sumsub Review:** Only reviews company AFTER all individuals and sub-companies complete (creates lag)
7. **Stablehouse Review:** Risk assessment, compliance checklist, final approval
8. **Admin Tool Entry:** Manual creation of organization and user accounts

**Key Characteristics:**
- **Slow Processing:** KYB takes 1-2 days (Sumsub runs extensive background checks)
- **High Complexity:** Multiple documents, multiple individuals, ownership structure validation
- **Sequential Dependencies:** Company review blocked until individuals complete

**Levels:**
- **Full KYB:** Standard institutional onboarding
- **KYB Trust:** Trust structure
- **KYB Publicly Traded:** Publicly traded company
- **KYB LLC:** Limited liability company
- **DMM:** Designated Market Making onboarding (separate flow)

**Key Documents Required:**
- Company registration certificate
- Articles of incorporation
- Ownership structure chart
- Director identification
- Shareholder identification
- Ultimate Beneficial Owner (UVO) identification
- Source of wealth documentation
- Source of funds documentation

---

## **Institutional Application Complexity (Detailed)**

**Why Institutional Applications Are Complex:**

**1. Multiple Layers of Understanding:**
- **Company Level:** Company registration, ownership structure
- **Individual Level:** Must drill down to natural person level for ownership and control
- **Sub-Company Level:** If company has subsidiaries, each must complete KYB
- **Result:** One application can branch into multiple linked profiles

**2. Ownership Structure Complexity:**
- **Example Scenario:** Company with 6 directors, some directors are also shareholders, some are also representatives, 2 share ultimate beneficial ownership
- **Result:** Multiple linked profiles, complex verification requirements
- **Challenge:** Customer must identify all relationships correctly

**3. Common Stalling Points:**
- **After UBO Identification:** Customers often stall after identifying ultimate beneficial owner
- **After Shareholder/Director Identification:** Customers stall before providing documentary evidence
- **At Questionnaire:** Customers stall at final questionnaire step

**4. Documentary Evidence Requirements:**
- **Shareholders Registry:** Must verify ownership percentages
- **Directors Registry:** Must verify all directors
- **Certification Requirements:** Documents must be true certified copies or authorized by appropriate third party
- **Key Rule:** Director cannot authorize director's registry if their name is on it
- **Exception:** Company secretary can authorize (separation of duties)
- **Authorized Parties:** Legal counsel, corporate service provider, registered agent, formation agent

**5. Document Certification Issues:**
- **Common Problem:** Documents not true certified copies or not authorized by appropriate third party
- **Regulatory Requirement:** Documents must be certified or authorized by third party (not self-certified)
- **Rejection Label:** "Document is not a true certified copy" or "Not authorized by appropriate third party"
- **Action:** Request properly certified documents from authorized third party

**6. Profile Linking & Duplication:**
- **Challenge:** Same individual may exist in multiple profiles (as director of one company, shareholder of another, UBO of third)
- **Sumsub Feature:** Can link profiles to show "This person exists in these 5 places"
- **Benefit:** Holistic view of customer relationships across platform
- **Risk Consideration:** If one person controls multiple institutional accounts → Flag for review (money laundering risk)

**7. Representative Authorization:**
- **Requirement:** If representative is not identified elsewhere (not director, not shareholder), must provide authorization document
- **Purpose:** Prove representative is authorized to act on behalf of company
- **Document:** Authorization letter or board resolution

**Key Principle:** Institutional applications require drilling down to natural person level for ownership and control verification. This creates complexity but is regulatory requirement.

---

## **DMM Onboarding Flow (Special Case)**

**Purpose:** Onboard token issuers for Designated Market Making services

**Key Difference:** DMM onboarding is **lower lift** than full KYB because:
- They're not coming on the platform (no trading account)
- They're not depositing significant funds
- Relationship is contract-based (service agreement, loan agreement, option agreement)

**Process:**
1. **Initial KYB:** If company already completed KYB for Stablehouse, can reuse company documents
2. **DMM-Specific Questionnaire:** Token information (market cap, holders, tokenomics, etc.)
3. **Token Due Diligence:** Separate due diligence process (not part of Sumsub)
4. **Risk Assessment:** Compliance review (transaction monitoring, wallet screening capabilities)
5. **Final Approval:** Multiple sign-offs required (compliance, legal, risk, regulatory, cyber)

**DMM Questionnaire Topics:**
- Token description
- Market cap
- Number of holders
- Target customer base
- Trading volume
- Current supply
- Circulating supply
- Supply controlled by issuer-related entities
- Tokenomics

**Key Principle:** DMM onboarding focuses on token due diligence, not full platform access verification.

---

# ⬥ Proof of Address Issues & Solutions

## **Common Proof of Address Rejection Reasons**

**Top 4 Rejection Categories (Most Common to Least Common):**

**1. Out-of-Date Documents (MOST COMMON)**
- **Requirement:** Documents must be no older than 3 months from date of submission
- **Current Language:** "Acceptable proof of address document should be no older than three months from the date of submission"
- **Problem:** Language may be confusing or customers don't read it
- **Proposed Improvement:** Restructure language: "A proof of address document is a bank statement, utility bill, lease agreement, tax return (in some cases). It must be dated within the past three months."
- **Proposed Enhancement:** Request Sumsub to ask customer for issue date when uploading document, then validate date automatically

**2. Screenshots/Image Editor Use (SECOND MOST COMMON)**
- **Rejection Label:** "Document is a screenshot" or "Image editor has been used"
- **Why Rejected:** Screenshots from phone or PDFs created with image editors (e.g., Adobe PDF) are flagged
- **Acceptable Use:** As long as information is verifiable (can verify company, address, name), Stablehouse can reverse this rejection
- **Verification Process:** Team can do quick Google search to verify company, Google image search to verify invoice format
- **Key Principle:** Proof of address is meant to verify identity and residential jurisdiction, not format perfection

**3. Address Mismatch (THIRD MOST COMMON)**
- **Problem:** Address provided by customer doesn't match address on document
- **Common Causes:**
  - Minor formatting differences (e.g., entire address on first street line vs. broken into multiple lines)
  - Unit number formatting (e.g., "Unit 71a" vs. "71a")
  - Customer doesn't copy address exactly from document
- **Action:** Team can reverse if address is acceptable after review
- **Key Principle:** Address must match exactly, but minor formatting differences can be acceptable after manual review

**4. Unacceptable Document Type (FOURTH MOST COMMON)**
- **Acceptable Documents:**
  - Bank statements (institutions need to verify physical address)
  - Utility bills (electric, gas, water - need to verify physical address)
  - Lease agreements
  - Tax returns (in some jurisdictions)
  - Government-issued documents
- **Unacceptable Documents:**
  - Mobile phone bills (cell phone company doesn't need to verify physical address, only billing address)
  - **Exception:** If mobile phone bill includes home internet charges, can be acceptable (team can reverse rejection)
- **Key Principle:** Document must be from institution that needs to verify physical address (not just billing address)

---

## **Rejection Label System**

**Two Categories of Rejection Labels:**

**1. Blue Labels (Resubmission Required):**
- **Meaning:** Customer can go back and try again
- **Examples:** Proof of address out of date, screenshot detected, address mismatch, unacceptable document type
- **Action:** Customer receives resubmission message, can upload new document
- **Language:** "Please go back and try again. Your proof of address is older than three months. Could you try this again?"

**2. Red Labels (Severe - Full Reject):**
- **Meaning:** Much more severe, typically full rejection
- **Examples:** 
  - True positive on watch list screening
  - DSA conviction (secrecy act, AML-related)
  - Forgery detected (document layout doesn't match expected format)
- **Action:** Full rejection, customer locked out
- **Language:** More severe rejection message

**Key Principle:** Blue labels allow resubmission, red labels are severe and typically result in full rejection.

---

## **Proof of Address Verification Process**

**What Stablehouse Needs from Proof of Address:**
1. **Name Match:** Name on document must match name on identity document (already verified)
2. **Date:** Document must be dated (issue date must be within 3 months)
3. **Address:** Address on document must match address customer provided
4. **Verification:** Team can verify document authenticity (Google search company, verify invoice format)

**What Stablehouse Does NOT Need:**
- **Financial Information:** If using bank statement for proof of address, customer can redact balance/line items (not using for financial verification)
- **Perfect Format:** Screenshot or image editor use is acceptable if information is verifiable

**Key Principle:** Proof of address is for identity and jurisdiction verification, not financial verification or format perfection.

---

## **Proposed Improvements for Proof of Address**

**Priority 1: Clearer Language**
- **Request:** Restructure language to be clearer: "A proof of address document is a bank statement, utility bill, lease agreement, tax return. It must be dated within the past three months. We do not accept mobile phone bills."
- **Benefit:** Reduces confusion, fewer rejections

**Priority 2: Issue Date Validation**
- **Request:** Sumsub asks customer for issue date when uploading document, then validates automatically
- **Benefit:** Catches out-of-date documents before submission, reduces resubmissions

**Priority 3: Address Format Normalization**
- **Request:** Sumsub normalizes address format before comparison (handles minor formatting differences)
- **Benefit:** Reduces false positives for address mismatches

**Priority 4: Document Type Clarification**
- **Request:** Clear list of acceptable vs. unacceptable document types upfront
- **Benefit:** Customers know what to upload, fewer rejections

---

# ⬥ Application Inactivity Management

## **30-Day Rule (3 Follow-Ups)**

**Policy:** If customer doesn't respond after 3 follow-ups (weekly intervals), application is marked as inactive.

**Process:**
1. **Week 1:** First follow-up email sent
2. **Week 2:** Second follow-up email sent (if no response)
3. **Week 3:** Third follow-up email sent (if no response)
4. **After 30 Days:** Application marked as inactive (not deleted)

**Key Principle:** 30 days or 3 follow-ups (whichever comes first) is considered "more than generous" for customer response time.

---

## **Inactive Profile Management**

**What Happens When Profile Marked Inactive:**
- **Status Change:** Profile status changes to "Inactive" in Sumsub
- **Checks Stopped:** Sumsub stops running checks (watch list, adverse media, ID expiry date checks)
- **Noise Reduction:** Reduces noise and avoids unnecessary charges
- **Profile Retained:** Profile is NOT deleted, all documents retained (regulatory requirement: 5-year retention)
- **Reactivation:** Can reactivate profile if customer returns

**Why Mark Inactive:**
- **Noise Reduction:** Reduces unnecessary checks and charges
- **Resource Management:** Focuses team on active applications
- **Regulatory Compliance:** Must retain profiles for 5 years, but don't need to run checks on inactive profiles

**Reactivation Process:**
- **If Customer Returns:** Can reactivate profile, all documents still there
- **Document Review:** If documents out of date, customer will need to upload new ones
- **Check Re-run:** Can selectively re-run checks (don't need to run all checks again)

**Key Principle:** Inactive profiles are retained but don't generate noise or charges.

---

## **Gentle Threat Email (Proposed)**

**Purpose:** Prompt inactive customers to respond before marking as inactive.

**Proposed Language:** "Your application is going to expire in two weeks. Please respond or you will have to resubmit everything all over again."

**Key Features:**
- **Not Empty Threat:** Sumsub has "Reset" button that can reset profile (all old documents retained but marked inactive)
- **Customer Impact:** If customer doesn't respond, must resubmit application (but old documents still available for comparison)
- **Timing:** Send 2 weeks before 30-day mark

**Alternative Language (Customer-Facing):**
- **Soft Delete:** "Your application will be paused. You can resume it later."
- **Hard Delete:** "Your application will expire. You must resubmit."
- **Key Principle:** Use customer-friendly language, but make it clear there are consequences

**Key Principle:** Gentle threat email prompts response without being too aggressive, but makes consequences clear.

---

## **Application Closure vs. Inactive Status**

**Inactive Status:**
- **When:** Customer hasn't responded after 30 days / 3 follow-ups
- **Action:** Mark as inactive, stop running checks
- **Retention:** Profile retained, documents retained
- **Reactivation:** Can reactivate if customer returns

**Application Closure:**
- **When:** Customer explicitly says they don't want to continue, or after extended inactivity (1+ years)
- **Action:** Close application, mark as "Dead" status
- **Retention:** Profile retained for regulatory compliance
- **Reactivation:** Can reactivate if customer returns

**Key Principle:** Inactive = temporary pause, Closure = explicit decision to stop.

---

# ⬥ Questionnaire Workflow Improvements

## **Current Questionnaire Placement**

**Problem:** Questionnaire appears at END of application flow (after all documents uploaded).

**Why This Is Problematic:**
- **Customer Fatigue:** Customers have already uploaded documents, filled forms, now face more questions
- **Stalling Point:** Customers often stall at questionnaire step
- **Information Not in Sumsub Fields:** Questions that aren't in Sumsub's built-in fields must go in questionnaire
- **Example:** Source of funds, balance sheet, income statement requests

**Current Workflow:**
1. Customer fills applicant data (name, DOB, address, etc.)
2. Customer uploads documents (ID, selfie, POA, company docs)
3. Customer identifies UVOs, directors, shareholders
4. **Questionnaire appears** (final step)
5. Customer completes questionnaire
6. Sumsub reviews

**Key Principle:** Questionnaire at end creates friction and stalling point.

---

## **Proposed Questionnaire Improvements**

**Priority 1: Move Questionnaire to Beginning**
- **Request:** Move questions that aren't in Sumsub's built-in fields to beginning of flow
- **Benefit:** Customers answer questions upfront, reduces stalling at end
- **Challenge:** Requires Sumsub custom data field or questionnaire at beginning

**Priority 2: Request Custom Data Fields from Sumsub**
- **Request:** Ask Sumsub to add custom data fields that can be used in applicant data section (not questionnaire)
- **Benefit:** Questions appear in logical flow, not at end
- **Example:** Source of funds, balance sheet, income statement fields

**Priority 3: Consolidate All Questions in One Bucket**
- **Request:** All questions (whether in built-in fields or custom) should be in one place, not scattered
- **Benefit:** Customers see all questions upfront, can plan accordingly
- **Current State:** Questions split between applicant data and questionnaire

**Priority 4: Make Questionnaire Required Field**
- **Request:** Make questionnaire required (can't proceed without completing)
- **Benefit:** Ensures all information collected before document upload
- **Current State:** Questionnaire can be skipped (creates gaps)

**Key Principle:** Questionnaire should be at beginning, not end, to reduce friction and stalling.

---

## **Questionnaire Content Requirements**

**Common Questions in Questionnaire:**
- **Source of Funds:** Where is money coming from?
- **Source of Wealth:** How did customer acquire wealth?
- **Financial Information:** Balance sheet, income statement (for institutional)
- **Business Information:** What does company do? How does it generate revenue?
- **PEP Status:** Are you a Politically Exposed Person?
- **Sanctions:** Are you on any sanctions lists?

**Document Upload Requirements:**
- **Questionnaire Allows File Uploads:** Can request documents via questionnaire (e.g., balance sheet, income statement)
- **Problem:** Some customers submit Word documents saying "We don't have financial information" instead of actual financial reports
- **Action:** Team must review and request proper documents if insufficient

**Key Principle:** Questionnaire collects information not available in Sumsub's built-in fields, but should be at beginning, not end.

---

# ⬥ Sumsub Advanced Features

## **Block List Feature**

**What It Is:** Sumsub feature that allows blocking a profile and sharing that block with other Sumsub customers.

**How It Works:**
- **Block Profile:** If Stablehouse determines customer is "up to no good," can block profile in Sumsub
- **Shared Block:** Sumsub remembers blocked profile and notifies other customers if same person tries to onboard
- **Analogy:** Like restaurants along an avenue sharing information about customers who don't pay bills
- **Terminology:** Sumsub calls it "Block List" (not "Blacklist" - careful terminology)

**Use Cases:**
- **Fraud Detection:** Customer commits fraud → Block profile → Other Sumsub customers notified
- **Compliance Violations:** Customer violates compliance requirements → Block profile
- **Risk Management:** High-risk customer that Stablehouse doesn't want → Block profile

**Key Principle:** Block list allows sharing negative customer information with other Sumsub customers (with careful terminology).

---

## **Whitelist Feature (Proposed)**

**Current State:** Stablehouse has whitelist for banks (trusted banks for fiat incoming).

**Proposed Extension:** Could extend whitelist concept to Sumsub for trusted customers or institutions.

**Key Principle:** Whitelist allows fast-tracking trusted entities.

---

## **Document Storage & Ownership**

**Current State:**
- **Sumsub Stores Documents:** All customer documents stored in Sumsub
- **Ownership:** Stablehouse owns documents (per service agreement)
- **Storage Charges:** Sumsub recently announced file storage charges (due to space constraints)
- **Download Capability:** If Stablehouse leaves Sumsub, can arrange download of all documents

**Key Considerations:**
- **Regulatory Requirement:** Must retain documents for 5 years
- **Ownership:** Documents belong to Stablehouse, not Sumsub
- **Access:** Stablehouse has access to all documents via Sumsub interface
- **Future:** May need to consider alternative storage if charges become prohibitive

**Key Principle:** Stablehouse owns all customer documents, Sumsub is storage provider.

---

# ⬥ Customer Communication Improvements

## **Application Submission Message**

**Current Problem:**
- **Current Message:** "Application submitted" (appears immediately after customer clicks submit)
- **Customer Behavior:** Customer sees "submitted" → Thinks they're done → Closes window → Doesn't see rejection message
- **Result:** Customer doesn't know they need to resubmit, application sits in limbo

**Proposed Solution:**
- **New Message:** "Please wait a moment. Your application is being reviewed."
- **Visual Indicator:** Spinning hourglass or progress bar
- **Benefit:** Keeps customer on page, they see rejection message if document rejected
- **Timing:** Message appears for few seconds while Sumsub processes

**Key Principle:** Keep customer on page until they see result (approval or resubmission required).

---

## **Resubmission Message Flow**

**Current Flow:**
1. Customer submits application
2. Sumsub reviews (4-11 minutes typically for individuals)
3. If rejection → Resubmission message appears
4. **Problem:** Customer may have already closed window

**Proposed Flow:**
1. Customer submits application
2. "Please wait" message appears
3. Sumsub reviews
4. If rejection → Resubmission message appears (customer still on page)
5. Customer sees message, can resubmit immediately

**Key Principle:** Resubmission messages should appear while customer is still on page, not after they've left.

---

## **Automated Email Templates**

**Current State:**
- **Manual Process:** Team must manually create emails in Zendesk for every rejection/resubmission
- **Templates Available:** Resubmission templates exist, but must be manually triggered
- **Gap:** No automated email triggers based on Sumsub status changes

**Proposed Automation:**
- **Trigger:** Sumsub rejects document → Automatically send resubmission email
- **Content:** Template email with rejection reason and resubmission link
- **Benefit:** Faster customer communication, reduces manual work

**Key Principle:** Automated emails reduce manual work and improve customer experience.

---

# ⬥ Risk Assessment Process

## **Manual Risk Assessment (Outside Sumsub)**

**Why Manual:** Risk ratings are NOT in Sumsub (would require API integration). Stablehouse maintains separate risk assessment spreadsheet.

**Purpose:** Determine customer risk level (high vs. low) to dictate:
- Review frequency (high risk = 6 months, low risk = 1 year)
- Additional information requirements
- Approval workflow (high risk requires secondary approval)

**Risk Assessment Components:**

**1. Jurisdiction Risk:**
- **Prohibited:** Cannot onboard (e.g., Afghanistan) - requires board exception
- **Restricted:** Requires exception approval
- **High Risk:** Additional due diligence required
- **Low Risk:** Standard onboarding

**2. Sanctions Screening:**
- **OFAC Checks:** Real-time sanctions screening (must be as close to real-time as possible)
- **Adverse Media:** Ongoing monitoring for negative news
- **PEP Status:** Politically Exposed Person identification

**3. Customer Classification:**
- **Individual:** High net worth, sophisticated, or does not meet criteria
- **Institutional:** Type of entity (trust, publicly traded, LLC, etc.)

**4. Product Risk:**
- **Trading:** Higher risk (more movement of funds)
- **Custody:** Lower risk (less movement of funds)
- **DMM:** Contract-based, different risk profile

**5. Volume & Income Consistency:**
- **Anticipated Volume:** Must align with annual income
- **Flag:** If volume inconsistent with income → Additional review required

**Risk Rating Scale:**
- **1-2:** Low risk (annual review)
- **3-5:** High risk (6-month review, secondary approval required)

**Key Principle:** Risk assessment feeds into review frequency and approval workflow, but is maintained separately from Sumsub.

---

## **Ongoing Monitoring Requirements**

**Sanctions Screening (Continuous):**
- **Real-Time Requirement:** Must be as close to real-time as possible (daily batch acceptable, weekly NOT acceptable)
- **Purpose:** Detect new sanctions hits, adverse media, address changes
- **Action:** If hit detected → Freeze account, review immediately
- **Current Gap:** No automated notification when Sumsub detects new sanctions hit

**Account Reviews:**
- **High Risk:** Every 6 months
- **Low Risk:** Every 1 year
- **Review Criteria:**
  - Are they within expected volumes?
  - Any new sanctions or adverse media?
  - Any red flags with account activity?
  - Have they logged in recently?
  - Have they used the platform?

**Account Closure:**
- **Criteria:** If customer hasn't logged in or used platform in 1+ years → Close account
- **Process:** Review account activity, confirm no usage, close account

**Key Gap:** No automated system to track review dates or flag accounts needing review.

---

# ⬥ Admin Tool Integration & Workflow

## **Current Admin Tool Capabilities**

**Prospects Tab:**
- **Current State:** Shows new prospects, basic info (name, email, country, status)
- **Limitations:**
  - No status tracking (can't see where they are in onboarding)
  - No Sumsub URL link (only customer-facing link, not admin review link)
  - No assignment capability
  - No audit trail (who reviewed, when)

**Compliance Tab (Historical):**
- **Previous State:** Used to show applications with recent changes, country scores, risk ratings
- **Current State:** Removed when moved from Onfido to Sumsub
- **Desired State:** Restore compliance tab with enhanced functionality

**Organization Creation:**
- **Current State:** Manual creation after Sumsub approval
- **Process:**
  1. Create organization in admin tool
  2. Create user accounts
  3. Fill in KYC information manually
  4. Set KYC tier
  5. Create accounts as needed
- **Gap:** No automatic feed from Sumsub → Must manually enter all information

---

## **Desired Admin Tool Enhancements**

**Priority 1: Status Tracking in Prospects Tab**
- **Request:** Add status field (Compliance RFI, Manual Review, Approved, Declined, etc.)
- **Benefit:** Single source of truth for application status
- **Current State:** Status only in Zendesk (not everyone understands Zendesk statuses)

**Status Buckets Needed:**
- **New:** Haven't started onboarding
- **In Progress:** Application in progress
- **Compliance RFI:** Request for information sent
- **Manual Review:** Under compliance review
- **Approved:** Approved and active
- **Declined:** Rejected
- **Dead:** Test accounts, duplicates, not moving forward

**Priority 2: Sumsub URL in Prospects Tab**
- **Request:** Show admin review URL (not customer-facing link)
- **Benefit:** Quick access to Sumsub review page
- **Current State:** Must copy ID from Prospects, paste into Sumsub search

**Priority 3: Assignment & Audit Trail**
- **Request:** Assign applications to reviewers, track who reviewed when
- **Benefit:** Clear ownership, audit trail for compliance
- **Current State:** Use tags in Sumsub (manual, not systematic)

**Priority 4: Risk Rating Integration**
- **Request:** Build risk assessment form into admin tool
- **Benefit:** Single system for all compliance data
- **Current State:** Manual spreadsheet (Google Docs)

**Priority 5: Automated Status Updates**
- **Request:** When email sent to customer (RFI, approval, etc.), automatically update status in admin tool
- **Benefit:** Status always current, no manual updates needed
- **Current State:** Manual status updates in Zendesk

**Priority 6: Duplicate Detection**
- **Request:** Flag duplicate prospects (same name, email)
- **Benefit:** Identify which application to work on
- **Current State:** Manual identification

**Priority 7: Test Account Auto-Flagging**
- **Request:** Automatically move "test" accounts to "Dead" status
- **Benefit:** Reduce noise, focus on real applications
- **Current State:** Manual identification and marking

---

# ⬥ Onboarding Checklist & Internal Review Process

## **Compliance Team Checklist**

**Purpose:** Sanity check to ensure all requirements met before approval

**Checklist Items:**
- **Jurisdiction:** Is exception required? (Prohibited/Restricted jurisdictions)
- **Risk Rating:** Does it align? (High vs. Low risk determination)
- **ID Document:** Verified by Sumsub
- **Selfie:** Verified by Sumsub
- **Proof of Address:** Verified by Sumsub
- **Customer PEP Screening:** Completed
- **Sanctions Screening:** No hits
- **Source of Wealth:** Documented
- **Source of Funds:** Documented
- **Questionnaire:** Completed
- **First Review:** Who completed initial review?
- **Secondary Approval:** Required for high risk? Who approved?
- **Start Date:** When did onboarding begin?
- **Email Sent:** When was decision email sent?
- **Final Decision:** Approve or Decline
- **Notes:** Any additional context

**Key Principle:** Checklist ensures nothing missed, provides QA audit trail.

---

## **Customer Risk Assessment Form**

**Required for Every Customer (Regulatory Requirement)**

**Form Components:**
1. **Sanctions Check:** Yes/No (if Yes → Details required)
2. **PEP Status:** Yes/No (if Yes → Type of PEP required)
3. **Adverse Media:** Yes/No (if Yes → Classification: Warnings, Financial, Terrorism, etc.)
4. **Jurisdiction:** Country of residence/incorporation
5. **Anticipated Volume:** Monthly transaction volume
6. **Annual Income:** Customer's annual income
7. **Volume-Income Consistency Check:** Flags if volume inconsistent with income
8. **Risk Score Calculation:** Automated calculation (1-5 scale)
9. **Risk Rating:** High (3+) or Low (<3)
10. **Review Frequency:** High risk = 6 months, Low risk = 1 year
11. **Additional Information Required:** Based on risk rating
12. **Exception Required:** For prohibited/restricted jurisdictions

**Key Principle:** Risk assessment determines review frequency and approval workflow.

---

## **Approval Workflow**

**Low Risk Customers:**
1. **Initial Review:** Compliance team member (Aja, Bobby, or Kelly)
2. **Checklist Completion:** Verify all items complete
3. **Risk Assessment:** Complete risk assessment form
4. **Final Decision:** Approve or Decline
5. **Admin Tool Update:** Update customer profile
6. **Customer Notification:** Send approval/decline email
7. **QA Review:** Send to QA department for quality check

**High Risk Customers:**
1. **Initial Review:** Compliance team member
2. **Checklist Completion:** Verify all items complete
3. **Risk Assessment:** Complete risk assessment form (will show high risk)
4. **Secondary Approval:** Escalate to Aja (or designated approver)
5. **Final Decision:** Approve or Decline (with secondary approval)
6. **Admin Tool Update:** Update customer profile
7. **Customer Notification:** Send approval/decline email
8. **QA Review:** Send to QA department

**Prohibited/Restricted Jurisdictions:**
1. **Exception Required:** Must get board exception
2. **Documentation:** Document exception approval
3. **Enhanced Due Diligence:** Additional review required
4. **Final Decision:** Approve or Decline (with exception documentation)

**Key Principle:** Approval workflow varies by risk level and jurisdiction.

---

# ⬥ Travel Rule Compliance

## **What is Travel Rule?**

**Definition:** Regulation requiring Virtual Asset Service Providers (VASPs) to send transaction information when transferring crypto between VASPs (similar to bank wire transfers).

**Regulatory Status:**
- **Implemented:** EU, UK, Amber (globally adopted)
- **Threshold:** Transactions over certain amount (currently $100-$1,000 USD)
- **Requirement:** Must send sender/receiver information with transaction

**Key Principle:** Travel Rule is for VASP-to-VASP transactions (not for customer deposits/withdrawals to unhosted wallets).

---

## **Travel Rule Workflow**

**Outgoing Transactions (Stablehouse → Another VASP):**
1. **Transaction Initiated:** Customer requests withdrawal to another VASP
2. **Travel Rule Data Collected:**
   - Sender name (account holder name)
   - Receiver name (destination VASP customer name)
   - Amount
   - Wallet address
   - Institution name (destination VASP)
   - Hosted vs. Unhosted wallet
3. **Travel Rule Message Sent:** Send information to destination VASP
4. **Destination VASP Response:** Must confirm receipt and validation
5. **Transaction Approved:** Only after destination VASP confirms
6. **Transaction Executed:** Funds sent

**Incoming Transactions (Another VASP → Stablehouse):**
1. **Travel Rule Message Received:** Destination VASP sends transaction information
2. **Validation Check:**
   - Does name match account holder?
   - Does amount match expected?
   - Is destination VASP compliant?
   - Any sanctions hits?
3. **Approval/Rejection:** Compliance reviews and approves or rejects
4. **Transaction Executed:** Funds received (if approved)

**Key Principle:** Travel Rule requires **waiting period** for VASP confirmation before transaction can proceed.

---

## **Travel Rule Error Scenarios**

**Common Flags:**
1. **Name Mismatch:** Account holder name doesn't match sender name
   - **Example:** Customer's account name is "John Doe" but transaction shows "Jane Doe"
   - **Action:** Reject transaction (only accept from account holder's name)

2. **Non-Compliant VASP:** Destination VASP not implementing Travel Rule
   - **Example:** VASP doesn't send Travel Rule information
   - **Action:** Flag for review, may need to reject if non-compliant

3. **Amount Mismatch:** Transaction amount doesn't match expected
   - **Example:** Customer requested $10,000 but Travel Rule shows $10,100
   - **Action:** Flag for review, investigate discrepancy

4. **Missing Information:** Required Travel Rule fields missing
   - **Example:** No sender name, no institution name
   - **Action:** Request missing information from sending VASP

**Key Principle:** Travel Rule errors require manual compliance review before transaction can proceed.

---

## **Travel Rule Implementation Status**

**Current State:**
- **Sumsub Product:** Sumsub just announced Travel Rule product
- **Stablehouse Status:** Building Travel Rule compliance in backend
- **Timeline:** Implementation in progress (not yet live)

**Future Requirements:**
- **Customer Experience:** Will need to collect additional information on deposits/withdrawals
   - Wallet address name
   - Institution name (if sending to exchange)
   - Hosted vs. Unhosted wallet
   - Exchange name (if applicable)
- **Backend Integration:** Must integrate Travel Rule checks into transaction flow
- **Compliance Review:** Manual review required for Travel Rule errors

**Key Principle:** Travel Rule adds compliance review step to transaction processing.

---

# ⬥ DMM Onboarding Process (Detailed)

## **DMM Due Diligence Workflow**

**Purpose:** Onboard token issuers for Designated Market Making services

**Key Documents:**
- **Location:** Google Drive → Legal Compliance Market Making → Project Token Issuer DD
- **Template:** Annex 12.1 (Digital Asset Related Due Diligence)
- **Sections:**
  1. Token Details (Mike Miller/Kristoff)
  2. Market Statistics (Mike Miller/Kristoff)
  3. Product Risk Profile (Howca - Risk)
  4. Compliance (Aja - AML/ATF, blockchain due diligence, KYC provider)
  5. Legal Review (Steph)
  6. Regulatory Review (Morgan)
  7. Cyber Risk (Benoit)
  8. Sign-Off Process (All parties via DocuSign)

**Key Principle:** DMM onboarding requires multi-party sign-off (compliance, legal, risk, regulatory, cyber).

---

## **DMM Due Diligence Sections**

**Section 1: Token Details (Mike Miller/Kristoff)**
- Token name, ticker, network
- Release date, approval date
- Website
- Token details (description, use case)

**Section 2: Market Statistics (Mike Miller/Kristoff)**
- Market cap (from CoinMarketCap)
- Number of holders (from issuer)
- Target customer base (from issuer)
- Trading volume (from issuer)
- Current supply, circulating supply (from issuer)
- Supply controlled by issuer-related entities (from issuer)
- Tokenomics (from issuer)

**Section 3: Product Risk Profile (Howca - Risk Assessment)**
- Risk of clients
- Risk assessment
- Reputational risk
- Potential conflicts of interest

**Section 4: Compliance (Aja)**
- AML/ATF considerations
- Blockchain due diligence (transaction monitoring, wallet screening capabilities)
- KYC provider analysis (Shane analysis)

**Section 5: Legal Review (Steph)**
- DMM legal agreement review
- Legal implications
- Regulatory compliance

**Section 6: Regulatory Review (Morgan)**
- Regulatory implications
- Jurisdiction considerations

**Section 7: Cyber Risk (Benoit)**
- Cybersecurity assessment
- Risk mitigation

**Section 8: Sign-Off Process**
- All parties sign via DocuSign
- Final approval before DMM launch

**Key Principle:** Each section can be completed in parallel once basic token information is provided.

---

## **DMM Onboarding Workflow Issues**

**Current Problems:**
1. **No Clear Process Owner:** Who creates due diligence doc? Who assigns sections?
2. **No Timeline Tracking:** No system to track goal dates or deadlines
3. **No Notification System:** Team members don't know when assigned or when deadlines approaching
4. **Manual Assignment:** Aja manually assigns sections, no systematic process
5. **Document Creation Timing:** Sometimes assigned before document created
6. **Sign-Off Process:** No clear process for final sign-off (varies by who's available)

**Proposed Solution (Jira Integration):**
- **Parent Ticket:** DMM onboarding ticket
- **Task List:** Automated task creation for each section
- **Assignment:** Automatic assignment to section owners
- **Notifications:** Email notifications when assigned
- **Status Tracking:** Progress tracking (to do → in progress → done)
- **Timeline:** Goal date tracking with reminders
- **Trigger Points:** Once basic token info complete → Assign all sections

**Key Principle:** DMM onboarding needs systematic workflow with clear ownership and timeline tracking.

---

# ⬥ Typeform Integration & Customer Classification

## **Current Typeform Questions**

**Purpose:** Initial customer intake before Sumsub verification

**Key Questions:**
- **US Resident or Other:** Determines data protection rules
- **Services Interested In:** Trading, Custody (multi-select available)
- **Customer Classification:** Individual, High Net Worth Individual, Sophisticated, Does Not Meet Criteria

**Current Limitations:**
- **No Entity Identification:** Doesn't ask which entity (XBTOI, Stablehouse, DMM, Fund)
- **No Product Mapping:** Doesn't map products to entities
- **No Customer Classification Upfront:** Should ask qualification status earlier

**Key Gap:** Team doesn't know which entity customer is onboarding for until halfway through process.

---

## **Proposed Typeform Enhancements**

**Priority 1: Entity Identification**
- **Request:** Ask "Which service are you interested in?" with entity mapping
- **Options:** 
  - Trading → XBTOI
  - Custody → Stablehouse
  - DMM → XBTOI DMM
  - Fund → XCOF
- **Benefit:** Team knows upfront which entity, can bucket applications accordingly

**Priority 2: Customer Classification Upfront**
- **Request:** Ask qualification status in Typeform (before Sumsub)
- **Options:** Qualified or Not Qualified
- **Benefit:** Don't waste time on unqualified customers

**Priority 3: Product Type Clarification**
- **Request:** Clarify product types (Trading vs. OTC Trading vs. CFD Trading)
- **Benefit:** Clear entity mapping, proper routing

**Priority 4: API Integration**
- **Request:** Typeform → Sumsub API integration (pre-fill Sumsub with Typeform data)
- **Benefit:** Reduce duplicate data entry, faster onboarding

**Key Principle:** Typeform should capture entity and qualification status upfront to enable proper routing and prioritization.

---

# ⬥ Email Automation & Customer Communication

## **Current Email Workflow**

**Manual Process:**
1. **Sumsub Rejection:** Sumsub rejects document (e.g., proof of address)
2. **Team Review:** Aja or Bobby reviews rejection reason
3. **Zendesk Email:** Create email in Zendesk with template
4. **Link Copy:** Copy Sumsub resubmission link
5. **Email Send:** Send to customer with instructions

**Templates Available:**
- Resubmission requests (POA, ID, etc.)
- Approval notifications
- Decline notifications

**Key Gap:** No automated email triggers. Must manually create and send every email.

---

## **Proposed Email Automation**

**Priority 1: Automated Resubmission Emails**
- **Trigger:** Sumsub rejects document → Automatically send resubmission email
- **Content:** Template email with rejection reason and resubmission link
- **Benefit:** Faster customer communication, reduce manual work

**Priority 2: Application Completion Reminders**
- **Trigger:** Customer hasn't moved forward in X days → Send reminder email
- **Content:** "Your application is not complete. Please complete it to continue."
- **Benefit:** Reduce manual follow-up, improve conversion rates

**Priority 3: Status Update Notifications**
- **Trigger:** Application status changes → Notify customer
- **Content:** "Your application status has changed to [Status]"
- **Benefit:** Keep customers informed, reduce support tickets

**Priority 4: Deadline Reminders**
- **Trigger:** Application approaching deadline → Send reminder
- **Content:** "Your application deadline is approaching. Please complete required items."
- **Benefit:** Improve on-time completion rates

**Key Principle:** Email automation reduces manual work and improves customer experience.

---

# ⬥ Key Contacts & Team Structure

## **Compliance Team**

**Primary Reviewers:**
- **Aja Heise:** First reviewer, DMM onboarding lead
- **Bobby:** Backup reviewer, secondary approval
- **Kelly:** Individual KYC reviewer

**Responsibilities:**
- **Aja:** DMM onboarding, high-risk reviews, secondary approvals
- **Bobby:** Standard onboarding, backup for Aja
- **Kelly:** Individual KYC reviews, high-risk flagging

**Assignment Process:**
- **Tags in Sumsub:** Use initials to assign (Aja = "A", Bobby = "B", Kelly = "K")
- **Manual Assignment:** Aja assigns based on workload and priority
- **Monday/Friday Reviews:** Team reviews Sumsub every Monday and Friday to identify priority applications

---

## **DMM Due Diligence Team**

**Section Owners:**
- **Mike Miller/Kristoff:** Token details, market statistics (sales)
- **Howca (Clarity Partners):** Risk assessment (interim CRO)
- **Aja:** Compliance (AML/ATF, blockchain due diligence)
- **Steph:** Legal review
- **Morgan:** Regulatory review
- **Benoit:** Cyber security assessment

**Workflow:**
1. **Kickoff:** Mike Miller provides token information (or Kristoff)
2. **Document Creation:** Create due diligence doc in Google Drive
3. **Section Assignment:** Assign sections to respective owners
4. **Parallel Completion:** All sections can be completed in parallel
5. **Sign-Off:** All parties sign via DocuSign
6. **Final Approval:** Before DMM launch

**Key Principle:** DMM onboarding requires coordination across multiple teams (sales, compliance, legal, risk, regulatory, cyber).

---

## **External Contacts**

**Sumsub:**
- **Primary Contact:** Carlos (relationship owner)
- **Access:** Aja provides admin access
- **API Documentation:** Available for integration review

**Admin Tool:**
- **Access Control:** Aja provides production access
- **Sandbox:** Available for testing

**Key Principle:** Maintain single point of contact for external systems to avoid confusion and wasted time.

---

# ⬥ Priority Improvements (Phase 1 vs. Phase 2)

## **Phase 1 Priorities (Quick Wins)**

**1. Typeform Enhancements:**
- Add entity identification question
- Add customer classification question
- Map products to entities

**2. Admin Tool Status Tracking:**
- Add status field to Prospects tab
- Manual status updates (Bobby and Aja can set manually)
- Status buckets: New, In Progress, Compliance RFI, Manual Review, Approved, Declined, Dead

**3. Sumsub Notifications:**
- Request document upload notifications
- Request status change notifications for all stages
- Request KYB processing order change

**4. Email Automation (Backend):**
- Automated resubmission emails
- Application completion reminders
- Status update notifications

**5. Prospects Tab Enhancements:**
- Add Sumsub admin URL
- Add create date
- Duplicate detection
- Test account auto-flagging

**Key Principle:** Phase 1 focuses on quick wins that don't require significant engineering time.

---

## **Phase 2 Priorities (Engineering Required)**

**1. Risk Assessment Integration:**
- Build risk assessment form into admin tool
- Automated risk score calculation
- Review frequency tracking

**2. Sumsub API Integration:**
- Typeform → Sumsub data pre-fill
- Sumsub → Admin Tool status sync
- Automated document transfer

**3. Compliance Tab Restoration:**
- Restore compliance tab in admin tool
- Application tracking with recent changes
- Country scores, risk ratings
- Priority flagging

**4. Assignment & Audit Trail:**
- Assign applications to reviewers
- Track who reviewed when
- Escalation workflow

**5. Travel Rule Integration:**
- Build Travel Rule compliance into transaction flow
- Customer information collection
- VASP validation workflow

**Key Principle:** Phase 2 requires significant engineering time and should be planned after Phase 1 completion.

---

# ⬥ Key Principles & Best Practices

## **Core Principles**

**1. Sumsub is a Tool, Not the Final Authority**
- **Principle:** Sumsub provides verification services, but Stablehouse makes final approval/rejection decisions
- **Application:** Can override Sumsub rejections if Stablehouse determines customer is acceptable
- **Key Insight:** Sumsub's decision is input, not final outcome

**2. Proactive Review Prevents Bottlenecks**
- **Principle:** Review documents as they're uploaded, don't wait for Sumsub to complete verification
- **Application:** Team proactively checks Sumsub for new uploads, starts review process early
- **Key Insight:** Prevents delays when Sumsub finally completes verification

**3. Risk Assessment Determines Workflow**
- **Principle:** Risk rating (high vs. low) determines review frequency and approval workflow
- **Application:** High risk = 6-month review, secondary approval required
- **Key Insight:** Risk assessment is regulatory requirement, must be completed for every customer

**4. Single Source of Truth (Goal)**
- **Principle:** Admin tool should be single source of truth for all onboarding data
- **Current State:** Data scattered across Sumsub, Zendesk, Admin Tool, Google Docs
- **Goal:** All data in Admin Tool, with links to external systems

**5. Automation Reduces Manual Work**
- **Principle:** Automate repetitive tasks (email sending, status updates, notifications)
- **Application:** Email automation, status sync, deadline reminders
- **Key Insight:** Manual work doesn't scale, automation enables growth

---

## **Best Practices**

**1. Always Verify Before Approving**
- **Check:** Does name match account? Does amount match expected? Any sanctions hits?
- **Action:** If uncertain → STOP, investigate before approving

**2. Document Everything**
- **Requirement:** Complete checklist, risk assessment, notes for every customer
- **Purpose:** Audit trail, QA review, regulatory compliance

**3. Prioritize Based on Business Need**
- **Method:** Use Zendesk priority, Brad's input, Monday/Friday reviews
- **Action:** Focus on high-priority applications first

**4. Communicate Status Clearly**
- **Requirement:** Update status in Admin Tool, Zendesk, notify stakeholders
- **Purpose:** Everyone knows where application is, reduces "where is this customer?" questions

**5. Don't Skip Steps**
- **Requirement:** Complete all checklist items, risk assessment, approvals before final decision
- **Purpose:** Ensure nothing missed, maintain compliance standards

---

# ⬥ Quick Reference: Common Workflows

## **Individual Onboarding Workflow**

1. Customer fills Typeform
2. Sumsub link generated
3. Customer uploads documents (ID, selfie, POA, questionnaire)
4. Sumsub reviews (typically 10 minutes)
5. Compliance team reviews (risk assessment, checklist)
6. Final decision (approve/decline)
7. Admin Tool: Create user account
8. Customer notification: Send approval/decline email

---

## **Institutional Onboarding Workflow (KYB)**

1. Customer fills Typeform
2. Sumsub link generated
3. Company uploads documents (registration, ownership, UVOs, etc.)
4. Individual KYCs: Each UVO/director/shareholder completes individual KYC
5. Sub-Company KYBs: If applicable, each subsidiary completes KYB
6. Sumsub reviews company (only after all individuals/sub-companies complete)
7. Compliance team reviews (risk assessment, checklist, manual review)
8. Final decision (approve/decline, may require secondary approval)
9. Admin Tool: Create organization, create user accounts
10. Customer notification: Send approval/decline email

---

## **DMM Onboarding Workflow**

1. Mike Miller/Kristoff provides token information
2. Create due diligence document in Google Drive
3. Fill basic token information (name, ticker, network, market stats)
4. Assign sections to team members (risk, compliance, legal, regulatory, cyber)
5. Parallel completion of all sections
6. Sign-off process (all parties via DocuSign)
7. Final approval before DMM launch

---

## **Resubmission Workflow**

1. Sumsub rejects document (e.g., POA invalid)
2. Compliance team reviews rejection reason
3. Create email in Zendesk with resubmission template
4. Copy Sumsub resubmission link
5. Send email to customer with instructions
6. Customer uploads new document
7. Sumsub reviews new document
8. Process continues

**Proposed Automation:** Steps 3-5 automated (Sumsub rejection → Auto-send email with link).

---

**Last Updated:** 2025-12-22
**Sources:**
- Compliance Onboarding Discussion (2024-04-11) - Diana Sung & Aja Heise
- Institutional Onboarding Discussion (2024-04-16) - Diana Sung & Bobby Desouza

