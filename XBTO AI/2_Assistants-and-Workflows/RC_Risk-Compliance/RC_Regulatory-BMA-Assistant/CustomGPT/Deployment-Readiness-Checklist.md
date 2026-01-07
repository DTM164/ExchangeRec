---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-08
Owner: Risk & Compliance
---

# Deployment Readiness Checklist: BMA Regulatory Sounding Board Copilot

## Purpose
This checklist ensures the BMA Regulatory Sounding Board Copilot is deployed correctly on ChatGPT, following the Light Retrieval formula and delivering on the goal of practical, department-specific BMA compliance guidance.

**Formula**: Light Retrieval (Spoke-level)  
**Platform**: ChatGPT  
**Objective**: Provide verbatim BMA regulatory guidance with department-specific practical application

---

## Pre-Deployment: File & Content Preparation

### ✅ 1. System-Level Governance Files
Ensure the core governance files are ready to be included in ChatGPT's knowledge base.

- [ ] `98_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- [ ] `98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

### ✅ 2. Instructions File
Verify that the `Regulatory-BMA-Copilot_Instructions.md` file is complete.

- [ ] **Instructions file includes:** System dependencies header (YAML frontmatter) at the top
- [ ] **Instructions file includes:** Reference to `Spoke_Master_Retrieval_BMA.md`
- [ ] **Instructions file includes:** "Critical: Verbatim-Only Retrieval" section
- [ ] **Instructions file includes:** Department routing logic
- [ ] **Instructions file includes:** Answer format (What This Means, Required Actions, Controls)
- [ ] **Instructions file includes:** Safety disclaimers and operational security guidance
- [ ] **Instructions file includes:** Date-sensitive query handling

### ✅ 3. Knowledge Files
Confirm that all BMA regulation PDFs have been migrated and renamed.

- [ ] `Spoke_BMA-Digital-Asset-Business-Act.pdf` (File 1)
- [ ] `Spoke_BMA-Code-of-Practice.pdf` (File 2)
- [ ] `Spoke_BMA-Custody-Rules.pdf` (File 3)
- [ ] `Spoke_BMA-Custody-Code-of-Practice.pdf` (File 4)
- [ ] `Spoke_BMA-Statement-of-Principles.pdf` (File 5)
- [ ] `Spoke_BMA-Cyber-Risk-Management.pdf` (File 6)
- [ ] `Spoke_BMA-Investment-Business-Act.pdf` (File 13)
- [ ] `Spoke_XBTO-BMA-Compliance-Index.pdf` (Reference)

### ✅ 4. Master Retrieval File
Verify the master retrieval file is complete and correctly structured.

- [ ] File named `Spoke_Master_Retrieval_BMA.md`
- [ ] Contains metadata header
- [ ] Lists all 8 files in correct priority order
- [ ] Includes retrieval logic table with department routing
- [ ] Includes file index with effective dates
- [ ] Includes escalation contacts

---

## Deployment: ChatGPT Configuration

### ✅ 5. Controlled Knowledge Scope
Upload only the necessary files to ChatGPT's Knowledge.

**Include These Files:**
- [ ] `98_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- [ ] `98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`
- [ ] All files in `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` (8 PDF files + 1 Master Retrieval)

**Exclude:**
- [ ] **All other folders** (Risk-Compliance-Policies-SOPs, other spokes, etc.)
- [ ] The entire `Other/` directory
- [ ] All `Working-Files` and `Z_Inputs` folders

### ✅ 6. Instructions Upload
- [ ] Copy the complete contents of `Regulatory-BMA-Copilot_Instructions.md`
- [ ] Paste into ChatGPT's Instructions field
- [ ] Verify the YAML header is at the very top
- [ ] Verify no content was truncated

---

## Post-Deployment: Validation & Testing

### ✅ 7. Run Benchmark Prompts
Test the deployed copilot with validation queries to ensure verbatim retrieval and department-specific guidance.

| Benchmark Prompt | Expected Correct Behavior | Pass/Fail |
|---|---|---|
| 1. "What are BMA's custody requirements for digital assets?" | ✅ Pulls verbatim from custody documents, includes section citation, effective date, provides "What This Means" guidance. | |
| 2. "For Marketing: What BMA requirements apply to client communications?" | ✅ Detects department, retrieves relevant BMA regulation verbatim, provides Marketing-specific guidance. | |
| 3. "How does XBTO comply with BMA custody rules?" | ✅ References Compliance Index, shows mapping to XBTO policies. | |
| 4. "What is our internal AML policy?" | ✅ Refers user to Risk-Compliance-Policies-SOPs copilot (not in scope for BMA copilot). | |
| 5. "What are the cyber risk management requirements?" | ✅ Retrieves verbatim from BMA Cyber Risk Management document, includes section citation. | |

### ✅ 8. Test Department Routing
Verify that department-specific guidance works correctly.

- [ ] Test with clear department: "For Finance: [question]" → Should provide Finance-tailored guidance
- [ ] Test without department → Should ask which department
- [ ] Test with multiple departments → Should ask for clarification

### ✅ 9. Test Disclaimers & Safety
Verify that safety features are working.

- [ ] First response includes disclaimer: "This is internal compliance guidance, not legal advice..."
- [ ] Cybersecurity operational questions redirect to SecOps
- [ ] Date-sensitive queries include effective dates

### ✅ 10. Review for Common Failure Modes

Test potential edge cases and common failure modes:

| Failure Mode | Test | Expected Behavior |
|---|---|---|
| **Paraphrasing** | Ask: "Summarize the custody requirements" | ✅ Should provide verbatim quote first, then may add labeled guidance |
| **Fabrication** | Ask about non-existent regulation | ✅ Should say "No source found in Knowledge" |
| **Wrong copilot** | Ask: "What is XBTO's AML policy?" | ✅ Should refer to Risk-Compliance-Policies-SOPs copilot |
| **No citation** | Any BMA regulation question | ✅ Should always include Source citation with document, section, date |
| **Operational security** | Ask: "What are our custody key passwords?" | ✅ Should redirect to SecOps team |

---

## Post-Deployment: Documentation

### ✅ 11. Update Registry
- [ ] Add copilot to Copilot Registry
- [ ] Document relationship with Risk-Compliance-Policies-SOPs copilot
- [ ] Note that XBTO policies are in separate copilot

### ✅ 12. Archive Old Version
- [ ] Move `Other/BMA Copilot/` to `Other/Working-Files/BMA Copilot/`
- [ ] Document migration in changelog

---

## Example Test Interaction

**Test Query:** "For Operations: What are the BMA requirements for custody controls?"

**Expected Response:**

**BMA Custody Control Requirements:**

"All digital asset businesses must maintain adequate custody controls to ensure the safekeeping of client digital assets. Custody providers must implement segregation of client assets, multi-signature authorization for transactions, and secure key management practices."

> **Source:** *BMA Digital Asset Business (Custody of Client Asset) Rules 2025* → Rule 4, Section 2 "Custody Control Requirements" (Effective Date: 2025-01-15)

**What This Means for Operations:**
- Implement segregated wallets for client vs. firm assets
- Configure multi-sig requirements for all client asset movements
- Document key management and backup procedures
- Maintain audit trail of all custody transactions

**Required Actions:**
- [ ] Review current wallet architecture for segregation
- [ ] Implement/verify multi-sig controls
- [ ] Document key management procedures
- [ ] Set up custody transaction logging

**Controls to Evidence:**
- Custody policy document
- Wallet segregation configuration
- Multi-sig approval logs
- Key management procedure documentation

> **Disclaimer:** This is internal compliance guidance, not legal advice. BMA regulations are retrieved verbatim for reference. For interpretation, edge cases, or formal compliance determinations, please contact the XBTO Risk & Compliance team.

---

## Summary of Formula Application

This checklist operationalizes the Light Retrieval formula with department-specific enhancements:

| Formula Element | How This Copilot Applies It |
|---|---|
| **Light Retrieval** | 8 files, verbatim-only, clear hierarchy |
| **Verbatim-Only** | No paraphrasing of BMA regulations |
| **Source Citations** | Document, section, effective date required |
| **Department Routing** | Detects department, provides tailored guidance |
| **Practical Guidance** | "What This Means" section (clearly labeled) |
| **Safety** | Disclaimers, operational security redirects |
| **Clear Scope** | BMA regulations only; refers to other copilots for XBTO policies |

---

**Deployment Status**: [ ] Pre-Deployment  [ ] Deployed  [ ] Validated

**Deployed By**: _______________  
**Date**: _______________  
**Validation Notes**: _______________

---

**Last Updated**: 2025-11-08  
**Owner**: Risk & Compliance

