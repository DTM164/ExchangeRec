# Deployment Readiness Checklist: Risk & Compliance Copilot

## Purpose
This checklist ensures the Risk & Compliance Copilot is deployed correctly on ChatGPT and Gemini, enforcing strict verbatim retrieval from policies, procedures, and frameworks.

**Objective**: Provide reliable, policy-aligned, and traceable answers for all XBTO employees on compliance and risk matters.

---

## Pre-Deployment: File & Content Preparation

### ✅ 1. System-Level Governance Files
Ensure the core governance files are ready to be included in the copilot's knowledge base.

- [ ] `Main/00_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- [ ] `Main/00_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

### ✅ 2. Copilot Instructions
Verify that the `Risk-and-Compliance_Instructions.md` file contains the correct structure.

- [ ] **Instructions file includes:** System dependencies header (YAML frontmatter) at the top
- [ ] **Instructions file includes:** Reference to `Spoke_RiskCompliance_Master_Retrieval.md`
- [ ] **Instructions file includes:** "Critical: Verbatim-Only Retrieval" section
- [ ] **Instructions file includes:** Entity-specific retrieval guidance
- [ ] **Instructions file includes:** Output format with Google Drive links
- [ ] **Instructions file includes:** Escalation path to Risk & Compliance team

### ✅ 3. Knowledge File Metadata
Confirm that all knowledge files have been tagged with metadata.

- [ ] All `Spoke_RC-Policies-*.md` files are tagged as `Source-Type: Primary Knowledge`
- [ ] All `Spoke_RC-Procedures-*.md` files are tagged as `Source-Type: Primary Knowledge`
- [ ] All `Spoke_RC-Frameworks-*.md` files are tagged as `Source-Type: Primary Knowledge`
- [ ] `Spoke_RC-ProcessMaps.md` is tagged as `Source-Type: Secondary Knowledge`
- [ ] `Spoke_RiskCompliance_Master_Retrieval.md` is tagged as `Source-Type: Master Retrieval File (Primary)`

### ✅ 4. Master Retrieval File
Verify the master retrieval file is complete and correctly structured.

- [ ] File renamed to `Spoke_RiskCompliance_Master_Retrieval.md` (no "Pack" suffix)
- [ ] Contains metadata header
- [ ] Lists all 9 knowledge files in correct priority order
- [ ] Includes retrieval logic table with intent examples
- [ ] Includes file index with last updated dates
- [ ] Includes escalation contacts

---

## Deployment: ChatGPT Configuration

### ✅ 5. Controlled Knowledge Scope
Upload only the necessary files to ChatGPT's Knowledge.

**Include These Files:**
- [ ] `Main/00_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- [ ] `Main/00_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`
- [ ] All files in `Main/05_Risk & Compliance Policies & Procedures Copilot/Knowledge/` (except `Z_Inputs` folder)

**Exclude:**
- [ ] **All other `Main/` subfolders** (Brand Copilot, CS Copilots, etc.)
- [ ] The entire `Other/` directory
- [ ] All `Working-Files` and `Z_Inputs` folders

### ✅ 6. Instructions Upload
- [ ] Copy the complete contents of `Risk-and-Compliance_Instructions.md`
- [ ] Paste into ChatGPT's Instructions field
- [ ] Verify the YAML header is at the very top
- [ ] Verify no content was truncated

---

## Post-Deployment: Validation & Testing

### ✅ 7. Run Benchmark Prompts
Test the deployed copilot with validation queries to ensure verbatim retrieval and correct source citation.

| Benchmark Prompt | Expected Correct Behavior | Pass/Fail |
|---|---|---|
| 1. "What is our personal account dealing policy?" | ✅ Pulls verbatim from `Spoke_RC-Policies-01_Conduct-Employee_Governance.md`, includes section, jurisdiction, Google Drive link, and "Source:" citation. | |
| 2. "How do I file a SAR?" | ✅ Provides step-by-step instructions verbatim from `Spoke_RC-Procedures-01B_SOPs-DueDiligence-Reporting.md`, includes Google Drive link. | |
| 3. "Define 'material' in our third-party framework." | ✅ Quotes exact definition verbatim from `Spoke_RC-Frameworks-02_FinCrime-Token-Methodologies.md` (Third Party Oversight Framework section). | |
| 4. "What is our risk appetite for market risk?" | ✅ If multi-entity: provides separate verbatim quotes for each entity. If single entity: provides verbatim quote for that entity. Includes source citation and Google Drive link. | |
| 5. "Show me the token listing policy." | ✅ Quotes verbatim from `Spoke_RC-Policies-03_Risk-Token-Custody-PEP.md`, includes section, jurisdiction, and Google Drive link. | |
| 6. "What are the steps for corporate onboarding?" | ✅ Provides verbatim steps from `Spoke_RC-Procedures-01A_SOPs-Onboarding-Screening.md`, includes Google Drive link. | |

### ✅ 8. Review for Common Failure Modes
- [ ] **Check Verbatim Retrieval:** Is the copilot quoting policy text exactly as written, or is it paraphrasing? (Paraphrasing is a failure)
- [ ] **Check Source Citations:** Does every response include file name, section, jurisdiction, and last updated date?
- [ ] **Check Google Drive Links:** Does every response include labeled Google Drive links?
- [ ] **Check Entity-Specific Handling:** When asked about multiple entities, does it provide separate verbatim quotes for each?
- [ ] **Check Regulatory Language:** Is it preserving exact wording like "must," "shall," "is required to"?

---

## Gemini Deployment (If Applicable)

### ✅ 9. Gemini-Specific Considerations
If deploying to Gemini, ensure the following:

- [ ] All knowledge files use Google Drive links (not PDFs in Knowledge panel)
- [ ] Instructions emphasize verbatim retrieval even more strongly
- [ ] Test that Gemini provides plain text URLs (it cannot generate clickable links like ChatGPT)

---

## Summary of Critical Requirements

This checklist operationalizes the Risk & Compliance Copilot deployment:

| Requirement | Why It Matters |
|---|---|
| **Verbatim-Only Retrieval** | Policies are legal documents. Paraphrasing creates compliance risk. |
| **Google Drive Links** | Every response must be traceable to the source document. |
| **Entity-Specific Handling** | Different entities have different requirements. Never merge. |
| **Master Retrieval File** | Enforces correct search order and routing logic. |
| **System-Level Files** | Ensures consistent tone and behavior across all copilots. |
| **Metadata Tags** | Guides the AI's indexing and retrieval priorities. |

---

## Example Output Format (Validation)

**Correct Output:**

```
Here is the relevant policy:

"Pre-clearance is required before any personal trade and must be approved by Compliance. All employees, contractors, and consultants must submit pre-clearance requests via the designated system prior to executing any transaction in securities or digital assets."

**Source:** *Spoke_RC-Policies-01_Conduct-Employee_Governance.md* → Personal Account Dealing Policy, Section 3.1 "Pre-Clearance Requirements" (BMA; Last Updated 2025-03-27)

**Link:** [*Personal Account Dealing Policy (PO.COM.006)* – Open in Drive](https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing)

**Notes:** 
- Applies to all XBTO employees, contractors, and consultants
- Includes both traditional securities and digital assets
- Breaches may result in disciplinary action
```

**Incorrect Output (Examples):**

- ❌ "Employees need to get approval before trading" (paraphrasing, not verbatim)
- ❌ Missing source citation
- ❌ Missing Google Drive link
- ❌ Merging multiple entities into one generic answer

---

**End of Checklist — Risk & Compliance Copilot**

---

