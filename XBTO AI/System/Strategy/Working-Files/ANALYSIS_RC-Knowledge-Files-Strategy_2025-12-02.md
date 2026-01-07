---
Type: ANALYSIS
Purpose: Analyze all RC knowledge files to determine optimal strategy for regulatory compliance across all assistants
Date: 2025-12-02
Status: For Review
---

# RC Knowledge Files Strategy Analysis

## Current Knowledge Files Inventory

### Policies (3 files)
1. **KNW_RC_Policies-AML-Sanctions-TravelRule_2025-11-20.md** (550 lines)
   - AML/CFT/PF Policy
   - CRS and FATCA Policy
   - Sanctions Policy
   - SAR Policy
   - Travel Rule Policy

2. **KNW_RC_Policies-Conduct-Employee-Governance_2025-11-20.md** (529 lines)
   - Code of Practice Obligations
   - Complaints Handling Policy
   - Dual Hatting Policy
   - Personal Account Dealing Policy
   - KYC Policy

3. **KNW_RC_Policies-Risk-Token-Custody-PEP_2025-11-20.md** (388 lines)
   - Risk Identification, Escalation, Monitoring & Reporting Policy
   - Custody Policy
   - Token Listing Policy
   - PEP Policy

### Frameworks (2 files)
4. **KNW_RC_Frameworks-Compliance-Risk-Core_2025-11-20.md** (654 lines)
   - Compliance Framework
   - Risk Management Framework
   - Risk Management Operationalization
   - Management of Internal Controls
   - KRI Framework

5. **KNW_RC_Frameworks-FinCrime-Token-Methodologies_2025-11-20.md** (815 lines)
   - AML Risk Assessment Methodology
   - DMM Framework
   - Platform Token Due Diligence Guidance Notes
   - Customer Risk Scoring Tool Analysis

### Process Maps (1 file)
6. **KNW_RC_Process-Maps_2025-11-20.md** (190 lines)
   - 16 end-to-end process maps (references to Google Drive folders)

### SOPs (3 files)
7. **KNW_RC_SOPs-Onboarding-Screening_2025-11-20.md** (1,787 lines)
   - Corporate Onboarding SOP
   - Individual Onboarding SOP
   - Screening procedures (ComplyAdvantage, SumSub, Chainalysis, Employee Screening)

8. **KNW_RC_SOPs-DueDiligence-Reporting_2025-11-20.md** (1,159 lines)
   - Enhanced Due Diligence SOP
   - Behaviour Based Transaction Monitoring Procedure
   - Customer Risk Scoring SOP
   - Risk Reporting SOP
   - Suspicious Activity Reporting SOP
   - BMA Monthly Reporting SOP
   - Dual Hatting Control Framework

9. **KNW_RC_SOPs-ThirdParty-TravelRule_2025-11-20.md** (902 lines)
   - Third-Party Requests SOPs
   - Account Closures SOP
   - Fiat/Sanctions Processing SOP
   - Sanctions Screening for Travel Rule SOP
   - Travel Rule Procedure

**Total:** 9 files, ~6,174 lines of content

---

## Analysis: What Do Assistants Actually Need?

### Universal Regulatory Compliance Requirements (100% of assistants)

**Core Question from Dynamic Questions Analysis:**
"Are there any regulatory considerations or compliance factors that the assistant should be aware of when [action]?"

**What assistants need to answer this:**
1. **Jurisdictional Context:** XBTO operates in Bermuda, Abu Dhabi, New York (multi-jurisdictional)
2. **Core Regulatory Obligations:** AML/CFT, Sanctions, Travel Rule (universal)
3. **Compliance Boundaries:** What assistants CANNOT do (Never Invent rule)
4. **Escalation Paths:** When to route to Compliance/MLRO

### What Assistants DON'T Need

**Operational Detail (SOPs):**
- Step-by-step onboarding procedures
- Specific tool usage (SumSub, ComplyAdvantage workflows)
- Process maps and detailed workflows
- Technical implementation details

**Why:** Assistants don't execute these procedures - they need to know when to route, not how to do it.

**Framework Details:**
- Risk scoring methodologies
- Control effectiveness matrices
- KRI frameworks
- Detailed assessment processes

**Why:** These are for Compliance team use, not assistant decision-making.

**Policy Full Text:**
- Complete policy documents with all sections
- Detailed definitions and annexes
- Full regulatory citations

**Why:** Assistants need principles and boundaries, not full policy text.

---

## Recommendation: Create Dedicated "Regulatory Compliance Essentials" File

### Approach: Single Consolidated File

**File Name:** `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`

**Purpose:** Provide all assistants with essential regulatory compliance knowledge to:
- Answer "regulatory considerations" questions automatically
- Know when to route to Compliance
- Understand compliance boundaries
- Never invent regulatory information

**Content Structure:**

1. **Jurisdictional Context** (1 page)
   - XBTO operates in: Bermuda (BMA), Abu Dhabi (FSRA), New York
   - Multi-jurisdictional compliance requirements
   - Key regulatory bodies

2. **Universal Compliance Obligations** (2 pages)
   - **AML/CFT/PF:** All employees must report suspicion; MLRO oversight; SAR filing
   - **Sanctions:** OFSI, OFAC, EU, UNSC lists; no services to sanctioned parties
   - **Travel Rule:** Required for all virtual asset transfers; sanctions screening mandatory
   - **KYC/CDD:** Risk-based approach; EDD for high-risk customers
   - **PEP:** Enhanced due diligence required; MLRO approval needed

3. **Compliance Boundaries for Assistants** (1 page)
   - **Never Invent Rule:** Never make up regulatory requirements
   - **Route to Compliance:** When to escalate (sanctions, PEP, suspicious activity)
   - **Cannot Override:** Assistants cannot approve exceptions to policies
   - **Cannot Interpret:** Assistants cannot provide legal/regulatory advice

4. **Escalation Paths** (1 page)
   - **Sanctions Match:** → MLRO immediately
   - **PEP Identification:** → MLRO for approval
   - **Suspicious Activity:** → MLRO via ISAR Form
   - **Regulatory Questions:** → Compliance team
   - **Policy Exceptions:** → MLRO (no exceptions without approval)

5. **Key Regulatory Principles** (1 page)
   - Risk-based approach (RBA)
   - Three Lines of Defence (1LoD, 2LoD, 3LoD)
   - Record keeping (minimum 5 years)
   - Ongoing monitoring requirements
   - Board accountability

**Total Length:** ~6 pages (vs. 6,174 lines in 9 files)

---

## Why This Approach?

### ✅ Benefits

1. **Always Available:** Single file attached to all assistants
2. **No Overload:** Essential information only (6 pages vs. 6,174 lines)
3. **Consistent Answers:** All assistants reference same source
4. **No Stumping:** Assistants always know compliance boundaries
5. **Maintainable:** One file to update when regulations change
6. **Fast Retrieval:** Small file = faster knowledge base searches

### ❌ Why NOT Other Approaches?

**Attach All 9 Files:**
- ❌ Overkill: 6,174 lines of operational detail assistants don't need
- ❌ Slow: Large knowledge base = slower retrieval
- ❌ Confusing: Assistants might cite wrong sections
- ❌ Maintenance: 9 files to keep updated

**Attach 4 Policy Files Only:**
- ❌ Still too much: 1,467 lines of full policy text
- ❌ Missing context: No jurisdictional info, escalation paths
- ❌ Operational detail: Includes SOP-level information

**No Regulatory Knowledge:**
- ❌ Stumping: Assistants can't answer regulatory questions
- ❌ Inconsistent: Each assistant might answer differently
- ❌ Risk: Assistants might invent regulatory requirements

---

## Implementation Strategy

### Step 1: Create Consolidated File
- Extract essential information from all 9 files
- Focus on principles, boundaries, escalation paths
- Remove operational detail (SOPs, process maps)
- Target: 6-8 pages maximum

### Step 2: Update KAB Instructions
- Add `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` to mandatory knowledge files for ALL assistants
- Update Step 4.5 to extract regulatory context from this file

### Step 3: Update Existing Assistants
- Add this file to all existing assistants' knowledge bases
- Remove individual RC files if they were added

### Step 4: Document in PRD Template
- Add to PRD template: "All assistants must include `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`"

---

## Content Outline for Consolidated File

```markdown
# Regulatory Compliance Essentials for XBTO Assistants

## 1. Jurisdictional Context
- XBTO operates in: Bermuda (BMA), Abu Dhabi (FSRA), New York
- Multi-jurisdictional compliance requirements
- Key regulatory bodies and their expectations

## 2. Universal Compliance Obligations

### AML/CFT/PF
- All employees must report suspicion/knowledge to MLRO
- MLRO assesses and files SARs/STRs when appropriate
- Risk-based approach (RBA) applies
- No services to prohibited customers (sanctioned, shell companies, etc.)

### Sanctions
- Lists: HM Treasury OFSI, OFAC, EU, UNSC
- No services to listed parties, owned/controlled entities, sanctioned jurisdictions
- Immediate escalation to MLRO for confirmed matches
- Reporting obligations for confirmed matches

### Travel Rule
- Required for all virtual asset transfers (any value)
- Collect and verify originator/beneficiary details
- Sanctions screening mandatory before processing
- Secure transmission to receiving VASP

### KYC/CDD
- Risk-based approach: CDD for most, EDD for high-risk
- No Simplified Due Diligence (SDD) for digital assets
- Periodic reviews: High (12 months), Medium (24 months), Low (36 months)
- Source of funds/wealth required for high-risk customers

### PEP (Politically Exposed Persons)
- Enhanced due diligence required
- MLRO approval required for relationships
- Maintain PEP register
- Ongoing monitoring at increased frequency

## 3. Compliance Boundaries for Assistants

### Never Invent Rule
- **NEVER** make up regulatory requirements
- **NEVER** provide legal/regulatory advice
- **NEVER** interpret regulations beyond stated policies
- **ALWAYS** route to Compliance when uncertain

### Cannot Override
- Assistants cannot approve exceptions to policies
- Assistants cannot bypass compliance controls
- Assistants cannot make risk decisions (MLRO/Compliance only)

### Cannot Interpret
- Assistants cannot provide legal interpretations
- Assistants cannot advise on regulatory compliance
- Assistants cannot make compliance judgments

## 4. Escalation Paths

### Sanctions Match
- **Action:** Escalate to MLRO immediately
- **Do NOT:** Process transaction, inform customer, continue onboarding
- **MLRO will:** Investigate, file SAR if needed, report to authorities

### PEP Identification
- **Action:** Escalate to MLRO for approval
- **Do NOT:** Approve relationship, proceed without EDD
- **MLRO will:** Review, approve/reject, apply EDD measures

### Suspicious Activity
- **Action:** Route to MLRO via ISAR Form
- **Do NOT:** Inform customer (tipping off prohibition)
- **MLRO will:** Investigate, file SAR/STR if needed

### Regulatory Questions
- **Action:** Route to Compliance team
- **Do NOT:** Provide regulatory advice
- **Compliance will:** Provide guidance or route to appropriate expert

### Policy Exceptions
- **Action:** Route to MLRO (no exceptions without approval)
- **Do NOT:** Approve exceptions
- **MLRO will:** Review, escalate to Board if needed

## 5. Key Regulatory Principles

### Risk-Based Approach (RBA)
- Not unduly permissive
- Evidence-based decision making
- Target risks of ML/TF/PF
- Controls reflect degree of risk

### Three Lines of Defence
- **1LoD:** Business & Operations (own risks, embed controls)
- **2LoD:** Risk & Compliance (develop frameworks, monitor, challenge)
- **3LoD:** Internal Audit (independent assurance)

### Record Keeping
- Minimum 5 years retention
- Adequate records for audit trails
- Available to regulators upon request

### Ongoing Monitoring
- Transaction monitoring
- Ongoing screening (sanctions, PEP, adverse media)
- Periodic reviews based on risk rating
- Event-driven reviews when triggers occur

### Board Accountability
- Board ultimately responsible for compliance
- Board approves policies and risk appetite
- Board receives regular compliance reports
```

---

## Next Steps

1. ✅ Analyze all RC files (complete)
2. ⏳ Create consolidated `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md`
3. ⏳ Update KAB instructions to include this file as mandatory
4. ⏳ Update PRD template to document this requirement
5. ⏳ Add to all existing assistants' knowledge bases

---

## Validation Questions

**Q: Will this file answer the regulatory compliance question?**
A: Yes - provides jurisdictional context, core obligations, boundaries, and escalation paths.

**Q: Will assistants still need to route to Compliance?**
A: Yes - file explicitly states when to route and what assistants cannot do.

**Q: Is this maintainable?**
A: Yes - single file, ~6 pages, updated when regulations change.

**Q: Will this prevent assistants from inventing regulatory requirements?**
A: Yes - explicit "Never Invent Rule" and "Cannot Override" sections.

**Q: Is this enough detail?**
A: Yes - assistants need principles and boundaries, not operational procedures.

