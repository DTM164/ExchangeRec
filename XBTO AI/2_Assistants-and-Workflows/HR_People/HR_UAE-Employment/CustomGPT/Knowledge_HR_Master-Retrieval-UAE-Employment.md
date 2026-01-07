---
File-Type: Master Retrieval
Source-Type: Other
Last-Updated: 2025-11-09
Owner: HR
---

# **SPOKE_HR-Master-Retrieval-UAE-Employment.md**

## **Purpose**

Defines the retrieval hierarchy for the **HR UAE Employment Law Copilot**.

This file tells the AI **which Knowledge file to search first** and **how to route queries** correctly.

---

## **1. Retrieval Folder Order (Priority Logic)**

The Copilot searches in this order, stopping at the first relevant match:

1. **SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf**
   → For: Primary employment law for ADGM-licensed companies, notice periods, end of service benefits, termination procedures, employment rights, working hours, leave entitlements

2. **SPOKE_ADGM-Whistleblower-Protections-2024.pdf**
   → For: Whistleblower protections, reporting procedures, employee safeguards

3. **SPOKE_ADGM-Data-Protection-Regulations-2021.pdf**
   → For: Employee data protection, privacy rights, data handling requirements

4. **SPOKE_XBTO-Employee-Handbook-UAE.md**
   → For: XBTO internal employment policies, procedures, benefits, conduct standards, disciplinary procedures

---

## **2. Retrieval Logic (Step-by-Step)**

1. **Detect user intent** — classify the query as one of:

| Intent                          | Example Queries                                            | Source Priority                          |
|---------------------------------|-----------------------------------------------------------|------------------------------------------|
| **Employment Law**             | "What are the notice requirements for termination?"        | SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf |
| **Whistleblower Protections**  | "What are whistleblower protections for employees?"       | SPOKE_ADGM-Whistleblower-Protections-2024.pdf |
| **Data Protection**            | "What are employee data privacy rights?"                   | SPOKE_ADGM-Data-Protection-Regulations-2021.pdf |
| **XBTO Employment Policy**     | "What is our vacation policy?"                             | SPOKE_XBTO-Employee-Handbook-UAE.md |
| **Legal Compliance**           | "Calculate end of service gratuity"                        | SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf |
| **Internal Procedures**        | "What is the disciplinary process?"                        | SPOKE_XBTO-Employee-Handbook-UAE.md |

2. **Search the folders in order above**, select the best-match section, and quote verbatim.

3. **Preserve formatting** exactly as in the source (headings, bullets, tables, numbered lists).

4. **Cite precisely**:
   - Document name
   - Article, Section, or Subsection number
   - Effective date
   - Version (if applicable)

5. **If not found** → "No source found in Knowledge — please escalate to HR and Legal teams."

---

## **3. Output Rules**

| Rule | Description |
|------|-------------|
| **Verbatim retrieval** | Quote content exactly as written in the source document. |
| **Legal calculations** | Provide step-by-step methodology for entitlements. |
| **No fabrication** | Never invent citations or legal requirements. If unsure, say so. |

---

## **4. Cross-Copilot Knowledge References**

When questions require information from other copilots, use this routing table:

| Topic/Question Type | Source Copilot | Location | Example Queries |
|---------------------|----------------|----------|-----------------|
| **XBTO AML/CFT/PF Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md` | "What is our AML policy?" |
| **XBTO Risk Management Framework** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md` | "What is our risk appetite?" |
| **XBTO Personal Account Dealing Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-01_Conduct-Employee_Governance.md` | "What is our PAD policy?" |
| **XBTO Conflict of Interest Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-ProcessMaps.md` | "Conflict of interest procedures" |
| **XBTO Compliance Procedures/SOPs** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Procedures-*.md` | "How do I file a SAR?" |

**Routing Instructions:**

When a question requires knowledge from another copilot:

1. Provide what you can from current knowledge
2. Include a clear cross-reference: "For [topic], please consult the [Copilot Name] located at [path]."
3. Do not guess or fabricate content from other copilots

**Example:**
> **Cross-Reference:** For XBTO compliance policies (AML/CFT/PF, Risk Management, Personal Account Dealing, Conflict of Interest), please consult the **Risk & Compliance Policies & SOPs Copilot** located at `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/`.

---

## **5. Knowledge Index (Deployment Reference)**

Quick reference for all knowledge files needed for this copilot deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location |
|-----------|-----------|---------|----------|
| `SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf` | PDF | Primary employment law for ADGM-licensed companies | `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/` |
| `SPOKE_ADGM-Whistleblower-Protections-2024.pdf` | PDF | Whistleblower protections and employee safeguards | `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/` |
| `SPOKE_ADGM-Data-Protection-Regulations-2021.pdf` | PDF | Employee data protection and privacy rights | `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/` |
| `SPOKE_XBTO-Employee-Handbook-UAE.md` | Markdown | XBTO internal employment policies and procedures for UAE/ADGM | `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/` |
| `SPOKE_HR-Master-Retrieval-UAE-Employment.md` | Markdown | Master retrieval file (this file) | `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/` |

### **Files from Other Spokes (Cross-References)**

| File Name | Source Copilot | Source Location | Purpose |
|-----------|----------------|-----------------|---------|
| `SPOKE_RC-Policies-01_Conduct-Employee-Governance.md` | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` | XBTO Code of Practice Obligations |
| `SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md` | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` | XBTO AML/CFT/PF Policy |
| `SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md` | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` | XBTO Risk Management Framework |

### **System-Level Files (Required)**

| File Name | Location | Purpose |
|-----------|----------|---------|
| `CustomGPT-Level_System-Requirements_Global.md` | `98_System-Level/` | Global system requirements |
| `CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md` | `98_System-Level/` | Tone and voice guidelines |

### **Quick Upload Checklist**

**For ChatGPT Deployment:**

1. **System-Level Files** (upload first):
   - [ ] `98_System-Level/CustomGPT-Level_System-Requirements_Global.md`
   - [ ] `98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

2. **This Copilot's Knowledge Files** (upload all):
   - [ ] `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf`
   - [ ] `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/SPOKE_ADGM-Whistleblower-Protections-2024.pdf`
   - [ ] `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/SPOKE_ADGM-Data-Protection-Regulations-2021.pdf`
   - [ ] `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/SPOKE_XBTO-Employee-Handbook-UAE.md`
   - [ ] `13_Spoke_HR-People/HR-UAE-Employment-Copilot/Knowledge/SPOKE_HR-Master-Retrieval-UAE-Employment.md`

3. **Instructions File**:
   - [ ] Copy contents of `HR-UAE-Employment-Copilot_Instructions.md`
   - [ ] Paste into ChatGPT Instructions field

**Note**: Cross-reference files (XBTO Compliance Policies) are NOT uploaded to this copilot. They are referenced when users need information from other copilots.

---

## **6. Escalation**

For any content not found or potentially outdated:

- **HR & Legal Teams** — escalate via internal channels

---

**End of File — SPOKE_HR-Master-Retrieval-UAE-Employment.md**

---

