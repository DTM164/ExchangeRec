---
File-Type: Knowledge Source
Source-Type: Master Retrieval File (Primary)
Last-Updated: 2025-11-09
Owner: HR
---

# Master Retrieval File: HR Bermuda Employment Copilot

## **Purpose**

Defines the complete retrieval scope, folder order, and routing logic for the **HR Bermuda Employment Copilot**.

The Copilot must **retrieve verbatim** content from Bermuda employment law and XBTO employment policies only — it must never generate, reword, or interpret language.

**Last Updated:** 2025-11-09  
**Owner:** HR

---

## **1. Retrieval Folder Order (Priority Logic)**

The Copilot searches in this order, stopping at the first relevant match:

1. **SPOKE_BMA-Bermuda-Employment-Act-2000.pdf**
   → For: Primary employment law, notice periods, severance, termination procedures, employment rights

2. **SPOKE_XBTO-Employee-Handbook-Bermuda.pdf**
   → For: XBTO internal employment policies, procedures, benefits, conduct standards, disciplinary procedures

---

## **2. Retrieval Logic (Step-by-Step)**

1. **Detect user intent** — classify the query as one of:

| Intent                          | Example Queries                                            | Source Priority                          |
|---------------------------------|-----------------------------------------------------------|------------------------------------------|
| **Employment Law**             | "What are the notice requirements for termination?"        | SPOKE_BMA-Bermuda-Employment-Act-2000.pdf |
| **XBTO Employment Policy**     | "What is our vacation policy?"                             | SPOKE_XBTO-Employee-Handbook-Bermuda.pdf |
| **Legal Compliance**           | "Calculate severance for 3 years employment"              | SPOKE_BMA-Bermuda-Employment-Act-2000.pdf |
| **Internal Procedures**        | "What is the disciplinary process?"                        | SPOKE_XBTO-Employee-Handbook-Bermuda.pdf |

2. **Search the folders in order above**, select the best-match section, and quote verbatim.

3. **Preserve formatting** exactly as in the source (headings, bullets, tables, numbered lists).

4. **Add a source citation:**

   > **Source:** *[Document name]* → [Section/Subsection/Paragraph] (Effective Date: [date])

5. **Apply Critical Analysis Framework**:
   - Legal Compliance Check (with calculation)
   - Regulatory Assessment (if BMA-notified person)
   - Internal Policy Review (verify applicability)
   - Risk Evaluation (distinguish facts from inferences)

6. **If no match found:**

   > *No source found in Knowledge — please escalate to HR and Legal teams for clarification.*

---

## **3. Retrieval Rules**

| Rule | Description |
|------|-------------|
| **Verbatim-only** | Always copy text exactly as written in the PDF — do not paraphrase. |
| **Single source** | Quote from the single most relevant document — do not merge multiple. |
| **Original structure** | Preserve formatting (e.g., headings, lists, tables, section numbers). |
| **Section references** | Include document name, section, subsection, effective date. |
| **Legal calculations** | Provide step-by-step methodology for entitlements. |
| **No fabrication** | Never invent citations or legal requirements. If unsure, say so. |

---

## **4. Cross-Copilot Knowledge References**

When questions require information from other copilots, use this routing table:

| Topic/Question Type | Source Copilot | Location | Example Queries |
|---------------------|----------------|----------|-----------------|
| **BMA Statement of Principles** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Statement-of-Principles.pdf` | "BMA's risk-based regulation approach" / "Fitness and propriety requirements" |
| **BMA Code of Practice** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Code-of-Practice.pdf` | "BMA governance expectations" / "Material change notification" |
| **BMA Digital Asset Business Act** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Digital-Asset-Business-Act.pdf` | "What does the Digital Asset Business Act say about licensing?" |
| **BMA Cyber Risk Management** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Cyber-Risk-Management.pdf` | "BMA cyber risk requirements" |
| **BMA Custody Rules** | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Custody-Rules.pdf` | "BMA custody requirements" |
| **XBTO Code of Practice Obligations** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-01_Conduct-Employee-Governance.md` | "Code of practice requirements" |
| **XBTO AML/CFT/PF Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md` | "What is our AML policy?" |
| **XBTO Risk Management Framework** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md` | "What is our risk appetite?" |
| **XBTO Personal Account Dealing Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-01_Conduct-Employee-Governance.md` | "What is our PAD policy?" |
| **XBTO Conflict of Interest Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-ProcessMaps.md` | "Conflict of interest procedures" |
| **XBTO Compliance Procedures/SOPs** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Procedures-*.md` | "How do I file a SAR?" |

**Routing Instructions:**

When a question requires knowledge from another copilot:

1. **Identify the topic** from the table above
2. **Provide verbatim answer** from this copilot's knowledge (if applicable)
3. **Add cross-reference** with this format:

> **Cross-Reference:** For [topic], please consult the **[Copilot Name]** located at `[Spoke Location]`.

**Example:**
> **Cross-Reference:** For BMA regulatory requirements (Statement of Principles, Code of Practice, Cyber Risk Management), please consult the **BMA Regulatory Sounding Board Copilot** located at `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`.

---

## **5. Knowledge Index (Deployment Reference)**

Quick reference for all knowledge files needed for this copilot deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location |
|-----------|-----------|---------|----------|
| `SPOKE_BMA-Bermuda-Employment-Act-2000.pdf` | PDF | Primary employment law for Bermuda | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` |
| `SPOKE_XBTO-Employee-Handbook-Bermuda.pdf` | PDF | XBTO internal employment policies and procedures | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` |
| `SPOKE_HR-Master-Retrieval-Bermuda-Employment.md` | Markdown | Master retrieval file (this file) | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` |

### **Files from Other Spokes (Cross-References)**

| File Name | Source Copilot | Source Location | Purpose |
|-----------|----------------|-----------------|---------|
| `SPOKE_BMA-Statement-of-Principles.pdf` | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` | BMA regulatory approach (for BMA-notified persons) |
| `SPOKE_BMA-Code-of-Practice.pdf` | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` | BMA principles-based guidance (for BMA-notified persons) |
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
   - [ ] `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/SPOKE_BMA-Bermuda-Employment-Act-2000.pdf`
   - [ ] `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/SPOKE_XBTO-Employee-Handbook-Bermuda.pdf`
   - [ ] `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/SPOKE_HR-Master-Retrieval-Bermuda-Employment.md`

3. **Instructions File**:
   - [ ] Copy contents of `HR-Bermuda-Employment-Copilot_Instructions.md`
   - [ ] Paste into ChatGPT Instructions field

**Note**: Cross-reference files (BMA Statement of Principles, Code of Practice, XBTO Compliance Policies) are NOT uploaded to this copilot. They are referenced when users need information from other copilots.

---

## **6. Escalation**

For questions requiring:
- **Legal interpretation** → XBTO Legal team
- **Formal legal determination** → External legal counsel
- **BMA regulatory requirements** → BMA Regulatory Sounding Board copilot
- **XBTO compliance policies** → Risk & Compliance Policies & SOPs copilot
- **HR policy clarification** → HR team

---

**End of File — Spoke_Master_Retrieval_HR-Bermuda-Employment.md**

---

