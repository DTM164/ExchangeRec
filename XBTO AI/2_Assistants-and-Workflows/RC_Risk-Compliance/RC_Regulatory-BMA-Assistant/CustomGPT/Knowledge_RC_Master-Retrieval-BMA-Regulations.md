---
File-Type: Knowledge Source
Source-Type: Master Retrieval File (Primary)
Last-Updated: 2025-11-08
Owner: Risk & Compliance
---

# Master Retrieval File: BMA Regulatory Sounding Board Copilot

## **Purpose**

Defines the complete retrieval scope, folder order, and routing logic for the **BMA Regulatory Sounding Board Copilot**.

The Copilot must **retrieve verbatim** content. Primary sources are BMA regulatory documents. Internal XBTO policy documents (listed below) are included for XBTO policy questions and are clearly labeled as internal policy.

**Last Updated:** 2025-11-08  
**Owner:** Risk & Compliance

---

## **1. Retrieval Folder Order (Priority Logic)**

The Copilot searches in this order, stopping at the first relevant match:

1. **SPOKE_BMA-Digital-Asset-Business-Act.pdf**
   → For: Primary legislation, licensing, regulatory obligations, digital asset business definitions

2. **SPOKE_BMA-Code-of-Practice.pdf**
   → For: Principles-based regulation, governance, risk management, conduct standards

3. **SPOKE_BMA-Custody-Rules.pdf**
   → For: Custody of client assets rules, segregation, safekeeping requirements

4. **SPOKE_BMA-Custody-Code-of-Practice.pdf**
   → For: Custody operational standards, controls, key management

5. **SPOKE_BMA-Statement-of-Principles.pdf**
   → For: BMA regulatory approach, expectations, proportionality, risk-based regulation

6. **SPOKE_BMA-Cyber-Risk-Management.pdf**
   → For: Operational cyber risk, information security, incident response, resilience

7. **SPOKE_BMA-Investment-Business-Act.pdf**
   → For: Investment business framework, licensing, conduct rules (if applicable)

8. **SPOKE_RC-Policies-01_Conduct-Employee_Governance.md**
   → For: XBTO Code of Practice Obligations, conduct, governance, PAD, conflicts

9. **SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md**
   → For: XBTO AML/CFT/PF policy, sanctions, Travel Rule, SAR

10. **SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md**
    → For: XBTO risk framework, token listing, custody, PEP policy

---

## **2. Retrieval Logic (Step-by-Step)**

1. **Detect user intent** — classify the query as one of:

| Intent                          | Example Queries                                            | Source Priority                          |
|---------------------------------|-----------------------------------------------------------|------------------------------------------|
| **Primary Legislation**         | "What does the Act say about licensing?"                  | SPOKE_BMA-Digital-Asset-Business-Act.pdf |
| **Principles & Governance**     | "BMA governance expectations"                             | SPOKE_BMA-Code-of-Practice.pdf           |
| **Custody Requirements**        | "Custody rules for client assets"                         | SPOKE_BMA-Custody-Rules.pdf              |
| **Custody Operations**          | "Key management standards"                                | SPOKE_BMA-Custody-Code-of-Practice.pdf   |
| **Regulatory Approach**         | "BMA's risk-based regulation"                             | SPOKE_BMA-Statement-of-Principles.pdf    |
| **Cyber Risk**                  | "Incident response requirements"                          | SPOKE_BMA-Cyber-Risk-Management.pdf      |
| **Investment Business**         | "Investment conduct rules"                                | SPOKE_BMA-Investment-Business-Act.pdf    |
| **XBTO Policy**                 | "What is our AML/policy stance on X?"                     | SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md |

2. **Search the folders in order above**, select the best-match section, and quote verbatim.

3. **Preserve formatting** exactly as in the source (headings, bullets, tables, numbered lists).

4. **Add a source citation:**

   > **Source:** *[Document name]* → [Section/Subsection/Paragraph] (Effective Date: [date])

5. **If department-specific guidance is helpful**, add clearly labeled section:
   - "What This Means for [Department]" (guidance, not regulatory text)
   - Required actions checklist
   - Controls to evidence

6. **If no match found:**

   > *No source found in Knowledge — please escalate to the Risk & Compliance team for clarification.*

---

## **3. Retrieval Rules**

| Rule | Description |
|------|-------------|
| **Verbatim-only** | Always copy text exactly as written in the PDF — do not paraphrase. |
| **Single source** | Quote from the single most relevant document — do not merge multiple. |
| **Original structure** | Preserve formatting (e.g., headings, lists, tables, section numbers). |
| **Section references** | Include document name, section, subsection, effective date. |
| **Department context** | After verbatim quote, may add practical guidance for specific role (clearly labeled). |
| **No fabrication** | Never invent citations or regulatory requirements. If unsure, say so. |

---

## **4. Example Output**

**Query:** "What are BMA's requirements for segregation of client assets?"

**Response:**

**BMA Custody Segregation Requirements:**

"A custody provider must segregate client digital assets from the custody provider's own digital assets and from digital assets of other clients. Segregation must be maintained at all times through separate wallets or accounts with clear identification of beneficial ownership."

> **Source:** *BMA Digital Asset Business (Custody of Client Asset) Rules 2025* → Rule 5, Section 1 "Segregation Requirements" (Effective Date: 2025-01-15)

**What This Means for Operations:**
- Maintain separate wallet infrastructure for client assets vs. firm assets
- Implement wallet labeling/tagging to identify beneficial owners
- Document segregation controls in custody procedures
- Audit segregation quarterly

**Controls to Evidence:**
- Wallet segregation architecture documentation
- Beneficial ownership mapping
- Custody control procedures
- Quarterly segregation audit reports

---

## **5. Department-Specific Routing**

When user specifies department, tailor practical guidance:

| Department | Focus Areas |
|------------|-------------|
| **Finance/FinOps** | Financial reporting, capital adequacy, liquidity |
| **Marketing** | Marketing compliance, client communications, disclosures |
| **Cybersecurity/IT** | Cyber risk management, incident response, security controls |
| **Technology/Engineering** | System resilience, change management, key management |
| **Operations** | Custody controls, transaction monitoring, operational procedures |
| **HR** | Fit and proper requirements, training, conduct |
| **Legal/Compliance** | Regulatory obligations, reporting, governance |
| **Executive** | Governance, risk appetite, board oversight |

---

## **6. Knowledge Index (Deployment Reference)**

Quick reference for all knowledge files needed for this copilot deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location |
|-----------|-----------|---------|----------|
| `SPOKE_BMA-Digital-Asset-Business-Act.pdf` | PDF | Primary legislation for digital asset businesses | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Code-of-Practice.pdf` | PDF | Principles-based regulatory guidance | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Custody-Rules.pdf` | PDF | Custody-specific rules and requirements | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Custody-Code-of-Practice.pdf` | PDF | Custody operational standards | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Statement-of-Principles.pdf` | PDF | BMA regulatory approach and philosophy | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Cyber-Risk-Management.pdf` | PDF | Operational cyber risk requirements | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_BMA-Investment-Business-Act.pdf` | PDF | Investment business framework | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |
| `SPOKE_RC-Policies-01_Conduct-Employee_Governance.md` | Markdown | XBTO Code of Practice Obligations | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md` | Markdown | XBTO AML/CFT/PF Policy | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md` | Markdown | XBTO Risk Management Framework | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_BMA-Master-Retrieval.md` | Markdown | Master retrieval file (this file) | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` |

### **Files from Other Spokes (Cross-References)**

| File Name | Source Copilot | Source Location | Purpose |
|-----------|----------------|-----------------|---------|
| `SPOKE_HR-Bermuda-Employment-Act-2000.pdf` | HR Bermuda Employment | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` | Bermuda employment law |
| `SPOKE_HR-Employee-Handbook-Bermuda.pdf` | HR Bermuda Employment | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` | XBTO employee handbook |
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
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Digital-Asset-Business-Act.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Code-of-Practice.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Custody-Rules.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Custody-Code-of-Practice.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Statement-of-Principles.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Cyber-Risk-Management.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Investment-Business-Act.pdf`
   - [ ] `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/SPOKE_BMA-Master-Retrieval.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-01_Conduct-Employee_Governance.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md`

3. **Instructions File**:
   - [ ] Copy contents of `Regulatory-BMA-Copilot_Instructions.md`
   - [ ] Paste into ChatGPT Instructions field

**Note**: RC Policies are included here for deployment convenience and are clearly labeled as internal policy. Primary answers must still cite BMA documents when the question is about regulation.

---

## **7. Escalation**

For questions requiring:
- **Legal interpretation** → XBTO Legal team
- **Formal compliance determination** → Risk & Compliance team
- **XBTO internal policies** → Risk-Compliance-Policies-SOPs copilot
- **Operational security details** → XBTO SecOps/IT Security team

---

## **8. Cross-Copilot Knowledge References**

When questions require information from other copilots, use this routing table:

| Topic/Question Type | Source Copilot | Location | Example Queries |
|---------------------|----------------|----------|-----------------|
| **Bermuda Employment Act** | HR Bermuda Employment | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/` | "What are the notice requirements for termination?" |
| **XBTO Employee Handbook** | HR Bermuda Employment | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/` | "What is our vacation policy?" |
| **XBTO AML/CFT/PF Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "What is our AML policy?" |
| **XBTO Risk Management Framework** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "What is our risk appetite?" |
| **XBTO Personal Account Dealing Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "What is our PAD policy?" |
| **XBTO Conflict of Interest Policy** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "Conflict of interest procedures" |
| **XBTO Code of Practice Obligations** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "Code of practice requirements" |
| **XBTO Compliance Procedures/SOPs** | Risk-Compliance-Policies-SOPs | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/` | "How do I file a SAR?" |
| **XBTO Onboarding Procedures** | CS Onboarding | `11_Spoke_Client-Services/CS-Onboarding-Copilot/` | "Client onboarding process" |
| **XBTO Client Servicing** | CS Client Servicing | `11_Spoke_Client-Services/CS-Client-Servicing-Copilot/` | "How do I process a withdrawal?" |

**Routing Instructions:**

When a question requires knowledge from another copilot:

1. **Identify the topic** from the table above
2. **Provide verbatim answer** from this copilot's knowledge (BMA regulations)
3. **Add cross-reference** with this format:

> **Cross-Reference:** For [topic], please consult the **[Copilot Name]** located at `[Spoke Location]`.

**Example:**
> **Cross-Reference:** For XBTO internal compliance policies (AML/CFT/PF, Risk Management, Personal Account Dealing), please consult the **Risk & Compliance Policies & SOPs Copilot** located at `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/`.

---

**End of File — Spoke_Master_Retrieval_BMA.md**

---

