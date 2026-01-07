---
Type: ANALYSIS
Purpose: Define requirements and structure for developing CS Email Acknowledgment and Resolution Template knowledge files
Date: 2025-12-12
Status: For Review
---

# Template Files Development Requirements

## Context

**Goal:** Create two comprehensive template knowledge files that serve as "strong anchors" for known/recurring situations, while enabling the CS Assistant to draft ANY email in ANY context.

**Files to Create:**
1. `KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md` (for Workflow 1 - automated acknowledgments)
2. `KNW_CS_Email-Resolution-Templates_2025-12-09.md` (for Workflow 2 - CS Assistant drafts)

**Current State:** Both files exist as placeholders, awaiting Chloe's email examples.

---

## Core Principle: Templates as Anchors, Not Constraints

**Key Insight:**
- Templates provide structure and consistency for known/recurring situations
- CS Assistant must be able to draft emails for ANY context (even if no template exists)
- Templates are starting points, not rigid requirements
- Personalization and context-specific details always override template structure

**How Templates Work:**
1. **For Known Situations:** Use appropriate template as foundation, personalize with specific details
2. **For Unknown Situations:** Use CS Communication Style Guide principles, create email from scratch
3. **For Edge Cases:** Adapt nearest template, modify as needed

---

## What I Need to Develop These Files

### 1. Input Requirements (From Chloe)

**File 1: KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md**

**What I need:**
- 2-3 actual acknowledgment emails sent from support@xbto.com
- Full email text (subject, body, signature)
- Issue type (complaint, withdrawal inquiry, deposit inquiry, KYC, account maintenance, etc.)
- Date sent (approximate is fine)
- Anonymized personal/client-specific details

**Where to find:**
- Gmail Support account
- HubSpot email templates (if available)
- Recent sent emails from support@xbto.com

**What I'll create:**
- Template library organized by issue type (25 categories)
- Generic acknowledgment template (for Workflow 1 automation)
- Issue-specific templates (complaints, withdrawals, deposits, KYC, account maintenance, etc.)
- Regulatory compliance notes (48 hours BMA, 7 days FSRA)
- Tone/style matching CS Communication Style Guide
- Structure: greeting → acknowledgment → action confirmation → next steps → closing

---

**File 2: KNW_CS_Email-Resolution-Templates_2025-12-09.md**

**What I need:**
- 2-3 actual resolution emails sent from support@xbto.com or chloe.depolla@xbto.com
- Full email text (subject, body, signature)
- Issue type (withdrawal completed, deposit confirmed, KYC approved, complaint resolved, account issue fixed, etc.)
- Outcome (positive resolution, partial resolution, declined request)
- Date sent (approximate is fine)
- Anonymized personal/client-specific details

**Where to find:**
- Gmail Support account
- HubSpot email templates (if available)
- Recent sent emails from support@xbto.com or chloe.depolla@xbto.com

**What I'll create:**
- Template library organized by issue type and outcome (25 categories × 3 outcomes = 75 potential templates, but we'll create ~25-30 most common)
- Positive resolution templates (withdrawal completed, deposit confirmed, KYC approved, etc.)
- Partial resolution templates (still working on it, timeline extended)
- Declined request templates (cannot process, policy restriction)
- Regulatory compliance notes (48 hours BMA, 7 days FSRA)
- Tone/style matching CS Communication Style Guide
- Structure: greeting → resolution statement → details → next steps (if any) → follow-up offer → closing

---

### 2. Knowledge Base Structure Requirements

**Files I Need to Reference:**

1. **KNW_CS_Communication-Style-Guide_2025-12-09.md** (PRIMARY)
   - CS voice, tone, formatting rules
   - Structural patterns (greeting → acknowledgment → action → next steps → closing)
   - Vocabulary & phrasing (Do vs. Don't)
   - Scannable structure rules (max 3 sentences per paragraph, whitespace, bold key info)
   - Tone by issue type (high-priority, medium-priority, low-priority)

2. **KNW_CS_Issue-Classification-Guide_2025-12-09.md** (PRIMARY)
   - All 25 issue categories with definitions
   - Priority classification (Urgent, High, Medium, Low)
   - Escalation team mapping
   - Fiat or Crypto detection rules
   - Currency detection rules

3. **KNW_CS_Escalation-Writing-Rules_2025-12-09.md** (REFERENCE)
   - Escalation scenario types (Delay, Need More Info, Compliance Review, Decline Request)
   - Tone guidelines by escalation type
   - Common mistakes to avoid

4. **KNW_CS_Account-Maintenance_2025-11-25.md** (REFERENCE)
   - Complaint handling procedures (48 hours BMA, 7 days FSRA)
   - Client communication tone for complaints
   - Regulatory compliance requirements

5. **Instructions_Cassidy_CS_Client-Services_Assistant_v1_2025-12-09.md** (REFERENCE)
   - CS Assistant's role (drafts resolution emails, not acknowledgments)
   - Response protocol (Step 1: Understand Context, Step 2: Select Template, Step 3: Personalize, etc.)
   - Special handling scenarios (Travel Rule, Multiple Issues, Partial Resolution, Decline Request)
   - Output format requirements

---

### 3. Template File Structure Requirements

**Both Files Should Follow This Structure:**

**Frontmatter:**
- File-Type: Knowledge
- Department: CS
- Topic: Email [Acknowledgment/Resolution] Templates
- Description: [Purpose statement]
- Last-Updated: 2025-12-09 (or date when populated)
- Status: Active (once populated)

**Main Document Title:**
- Bold text: **CS Email [Acknowledgment/Resolution] Templates** (NOT H1)
- First content section: H1 (`# Purpose`)

**Content Structure:**
- H1: Purpose (what these templates are for, how they're used)
- H1: How Templates Work (templates as anchors, not constraints)
- H1: Regulatory Compliance Notes (48 hours BMA, 7 days FSRA)
- H1: Template Library (organized by issue type)
  - H2: Group 1: Onboarding & Compliance (3 categories)
  - H2: Group 2: Account Management (6 categories)
  - H2: Group 3: Transactions (8 categories)
  - H2: Group 4: Platform & Technical (4 categories)
  - H2: Group 5: Funds & Products (2 categories)
  - H2: Group 6: General (2 categories)
- H1: Generic Templates (for unknown situations)
- H1: Template Usage Guidelines (how CS Assistant uses templates)

**Template Format Within Each Category:**
- H3: [Issue Type] - [Outcome Type] (e.g., "Fiat Deposit Missing - Acknowledgment")
- Template structure (with placeholders):
  - Subject line
  - Greeting
  - Body (with placeholders: [Client Name], [Amount], [Date], [Transaction Reference], etc.)
  - Closing
- Notes (regulatory compliance, special handling, tone considerations)

---

### 4. Template Content Requirements

**Acknowledgment Templates Must Include:**

1. **Generic Template (Workflow 1 Default)**
   - Works for any issue type
   - Includes regulatory compliance timeline (48 hours BMA, 7 days FSRA)
   - Matches CS Communication Style Guide structure

2. **Issue-Specific Templates (25 Categories)**
   - One template per issue type (or grouped by priority)
   - Includes issue-specific acknowledgment language
   - Includes appropriate timeline based on priority
   - Includes escalation note (if applicable)

3. **Regulatory Compliance Notes**
   - BMA: 48 hours acknowledgment requirement
   - FSRA: 7 days acknowledgment requirement
   - How to handle complaints (special acknowledgment requirements)

**Resolution Templates Must Include:**

1. **Positive Resolution Templates (25 Categories)**
   - Issue resolved successfully
   - Includes specific details section (amounts, dates, references)
   - Includes next steps (if any)
   - Includes follow-up offer

2. **Partial Resolution Templates (Common Scenarios)**
   - Still working on it (timeline extended)
   - Need client action (information request)
   - Compliance review in progress

3. **Declined Request Templates (Common Scenarios)**
   - Cannot process (policy restriction)
   - Cannot process (regulatory requirement)
   - Cannot process (technical limitation)

4. **Regulatory Compliance Notes**
   - BMA: 48 hours resolution requirement (for complaints)
   - FSRA: 7 days resolution requirement (for complaints)
   - How to handle complaint resolutions (special requirements)

---

### 5. Template Personalization Requirements

**Placeholders to Include:**

- `[Client Name]` - Use actual client name (first name only in greeting)
- `[Amount]` - Use actual amount (e.g., "$50,000 USD", "5 BTC")
- `[Currency]` - Use actual currency (USD, EUR, BTC, ETH, etc.)
- `[Date]` - Use actual dates (e.g., "December 9, 2025")
- `[Transaction Reference]` - Use actual reference numbers, hashes, etc.
- `[Bank Name]` - Use actual bank name (if applicable)
- `[Timeline]` - Use actual timeline (e.g., "1-3 business days", "within 24 hours")
- `[Issue Type]` - Use specific issue type (e.g., "withdrawal", "deposit", "KYC approval")
- `[Team Name]` - Use specific team (e.g., "Finance team", "Compliance team", "Engineering team")

**Personalization Rules:**
- Always replace ALL placeholders with actual values
- Never leave placeholders in final email
- If information is missing, use generic language (e.g., "your transaction" instead of "[Transaction Reference]")

---

### 6. Template Organization Requirements

**Acknowledgment Templates:**

**Option 1: By Issue Type (25 Templates)**
- One template per issue category
- Most specific, but may be redundant

**Option 2: By Priority (4 Templates)**
- Urgent, High, Medium, Low
- Less specific, but more efficient

**Option 3: Hybrid (Recommended)**
- Generic template (for Workflow 1 default)
- Priority-based templates (Urgent, High, Medium, Low)
- Issue-specific templates for common scenarios (Complaints, Missing Deposits, KYC, etc.)

**Resolution Templates:**

**Option 1: By Issue Type × Outcome (75 Templates)**
- 25 issue types × 3 outcomes (Positive, Partial, Declined)
- Too many, not practical

**Option 2: By Outcome Type (3 Templates)**
- Positive Resolution, Partial Resolution, Declined Request
- Too generic, loses specificity

**Option 3: Hybrid (Recommended)**
- Positive Resolution templates (one per issue type, ~25 templates)
- Partial Resolution templates (common scenarios, ~5-10 templates)
- Declined Request templates (common scenarios, ~5-10 templates)
- Total: ~35-45 templates (manageable, comprehensive)

---

### 7. Regulatory Compliance Integration

**BMA Requirements (Bermuda):**
- **Acknowledgment:** 48 hours for complaints
- **Resolution:** 48 hours for complaints (or provide timeline if longer)
- **Documentation:** All complaint communications must be documented

**FSRA Requirements (UAE/ADGM):**
- **Acknowledgment:** 7 days for complaints
- **Resolution:** 7 days for complaints (or provide timeline if longer)
- **Documentation:** All complaint communications must be documented

**How to Integrate:**
- Add regulatory compliance notes section to both template files
- Include timeline requirements in acknowledgment templates
- Include resolution timeline requirements in resolution templates
- Add complaint-specific templates with regulatory language

---

### 8. Tone & Style Consistency

**Must Match CS Communication Style Guide:**

1. **Professional Reassurance**
   - Acknowledge issue immediately
   - Confirm action is being taken
   - Client feels heard and confident

2. **Efficient Clarity**
   - Get straight to the point
   - No corporate fluff
   - Clear structure, clear next steps, clear timeline

3. **Transparent Communication**
   - Set realistic expectations
   - Never overpromise
   - Explain what's happening and when

4. **Human Touch**
   - Use client's name
   - Acknowledge their concern
   - Thank them for their patience

5. **Scannable Structure**
   - Max 3 sentences per paragraph
   - Use whitespace aggressively
   - Bold key information (amounts, dates, timelines)
   - Use "What happens next" sections

---

### 9. Template Usage Guidelines

**For CS Assistant (Resolution Emails):**

1. **Select Appropriate Template:**
   - Identify issue type (from Issue Classification Guide)
   - Identify outcome (Positive, Partial, Declined)
   - Select matching template

2. **Personalize Template:**
   - Replace all placeholders with actual values
   - Add specific details from ticket
   - Remove any irrelevant sections

3. **Apply CS Communication Style:**
   - Ensure scannable structure (max 3 sentences per paragraph)
   - Use whitespace aggressively
   - Bold key information
   - Include "What happens next" section (if applicable)

4. **Handle Edge Cases:**
   - If no template matches → Use CS Communication Style Guide principles, create from scratch
   - If multiple issues → Address all issues, use clear sections
   - If partial resolution → Use partial resolution template, explain what's done and what's pending

**For Workflow 1 (Acknowledgment Emails):**

1. **Select Appropriate Template:**
   - Identify issue type (from classification)
   - Identify priority (from classification)
   - Select matching template (or use generic if no match)

2. **Personalize Template:**
   - Replace placeholders with actual values
   - Include appropriate timeline based on priority

3. **Send Automatically:**
   - No human review needed (fully automated)
   - Must be sent within 1 minute of ticket creation

---

### 10. Quality Assurance Requirements

**Before Finalizing Templates:**

1. **Validation Checklist:**
   - [ ] All 25 issue categories have at least one template (acknowledgment or resolution)
   - [ ] Regulatory compliance notes included (BMA 48 hours, FSRA 7 days)
   - [ ] Tone matches CS Communication Style Guide
   - [ ] Structure matches CS Communication Style Guide (scannable, whitespace, bold key info)
   - [ ] All placeholders are clearly defined
   - [ ] Template usage guidelines are clear
   - [ ] Generic templates included for unknown situations

2. **Testing Requirements:**
   - Test with 5-10 real email examples (once Chloe provides)
   - Verify templates can be personalized effectively
   - Verify templates match actual email tone/style
   - Verify regulatory compliance requirements are met

---

## Next Steps

**Once Chloe Provides Email Examples:**

1. **Analyze Examples:**
   - Extract structure, tone, language patterns
   - Identify common phrases and patterns
   - Note regulatory compliance language
   - Note issue-specific variations

2. **Create Template Library:**
   - Build comprehensive template library (35-45 templates total)
   - Organize by issue type and outcome
   - Include regulatory compliance notes
   - Include usage guidelines

3. **Update Knowledge Files:**
   - Replace placeholder content with actual templates
   - Update status from "Placeholder" to "Active"
   - Update last-updated date

4. **Update CS Assistant Instructions:**
   - Reference new template files
   - Update response protocol to include template selection
   - Add template usage examples

5. **Test with CS Assistant:**
   - Test template selection logic
   - Test personalization process
   - Test edge case handling (no template match)

---

## Expected Output

**File 1: KNW_CS_Email-Acknowledgment-Templates_2025-12-09.md**
- ~50-70 pages (comprehensive template library)
- Generic template + 25 issue-specific templates
- Regulatory compliance notes
- Usage guidelines

**File 2: KNW_CS_Email-Resolution-Templates_2025-12-09.md**
- ~70-100 pages (comprehensive template library)
- ~35-45 templates (positive, partial, declined)
- Regulatory compliance notes
- Usage guidelines

**Both Files:**
- Scannable structure (H1 → H2 → H3 → Bold hierarchy)
- Clear placeholders and personalization rules
- Tone/style matching CS Communication Style Guide
- Ready for CS Assistant to use as "strong anchors"

---

**Last Updated:** 2025-12-12

