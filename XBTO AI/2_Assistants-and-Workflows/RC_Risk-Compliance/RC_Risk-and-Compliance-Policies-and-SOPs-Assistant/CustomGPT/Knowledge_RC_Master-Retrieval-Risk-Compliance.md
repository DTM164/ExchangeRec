---
File-Type: Knowledge Source
Source-Type: Master Retrieval File (Primary)
Last-Updated: 2025-11-06
Owner: Risk & Compliance
---

### **Purpose:**

Defines the complete retrieval scope, folder order, and routing logic for the **XBTO Risk & Compliance Copilot**.
The Copilot must **retrieve verbatim** content from these files only — it must never generate, reword, or interpret policy language.

---

## **1. Retrieval Folder Order (Priority Logic)**

The Copilot searches in this order, stopping at the first relevant match:

1. **SPOKE_RC-Policies-01_Conduct-Employee_Governance.md**
   → For: employee conduct, governance, complaints, dual hatting, personal account dealing, KYC

2. **SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md**
   → For: AML/CFT/PF, sanctions, SAR, Travel Rule, CRS, FATCA

3. **SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md**
   → For: risk management, token listing, custody controls, PEP policy

4. **SPOKE_RC-Procedures-01A_SOPs-Onboarding-Screening.md**
   → For: client onboarding SOPs (individual/corporate), screening procedures, alert disposition

5. **SPOKE_RC-Procedures-01B_SOPs-DueDiligence-Reporting.md**
   → For: enhanced due diligence, transaction monitoring, SAR filing, regulatory reporting

6. **SPOKE_RC-Procedures-01C_SOPs-ThirdParty-TravelRule.md**
   → For: third-party oversight, account closures, sanctions processing, Travel Rule procedures

7. **SPOKE_RC-ProcessMaps.md**
   → For: workflow diagrams, process flow descriptions, operational control checkpoints

8. **SPOKE_RC-Frameworks-01_Compliance-Risk-Core.md**
   → For: compliance framework, risk management framework, KRI framework, internal controls

9. **SPOKE_RC-Frameworks-02_FinCrime-Token-Methodologies.md**
   → For: AML risk assessment methodology, customer risk scoring, token due diligence, third-party oversight

---

## **2. Retrieval Logic (Step-by-Step)**

1. **Detect user intent** — classify the query as one of:

| Intent                                | Example Queries                                                     | Source Priority                                       |
| ------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------- |
| **Policy / Definition**               | "What is our PAD policy?" / "Define material"                       | SPOKE_RC-Policies-[relevant number]                     |
| **Procedure / Steps**                 | "How do I file a SAR?" / "Steps for screening"                      | SPOKE_RC-Procedures-[relevant number]                   |
| **Process Map / Workflow**            | "Show me the onboarding process" / "Account closure workflow"       | SPOKE_RC-ProcessMaps.md                                 |
| **Framework / Methodology**           | "What is our risk appetite?" / "Show KRI framework"                 | SPOKE_RC-Frameworks-[relevant number]                   |
| **Multi-Entity Query**                | "Risk appetite for all entities" / "Entity-specific requirements"   | Retrieve separate verbatim quotes for each entity     |

2. **Search the folders in order above**, select the best-match section, and quote verbatim.

3. **Preserve headings, bullets, formatting, and regulatory language** exactly as in the source.

4. **Add required output elements:**

   > **Answer:** [Verbatim quote from source]
   > 
   > **Source:** *[File Name]* → [Section/Heading] ([Jurisdiction]; Last Updated [YYYY-MM-DD])
   > 
   > **Link:** [*[Document Name]* – Open in Drive](https://drive.google.com/...)
   > 
   > **Notes:** (Optional context, definitions, or exceptions)

5. **If no match found:**

   > *No source found in Knowledge — please escalate to the Risk & Compliance team.*

---

## **3. Retrieval Rules**

| Rule                   | Description                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------------- |
| **Verbatim-only**      | Always copy text exactly as written — never paraphrase policy language.                           |
| **Single source**      | Quote from the single most relevant document — do not merge multiple.                             |
| **Original structure** | Preserve formatting (numbered clauses, bullets, tables, defined terms).                           |
| **Entity-specific**    | If query involves multiple entities, provide separate verbatim quotes for each.                   |
| **Regulatory language**| Maintain exact wording: "must," "shall," "is required to."                                        |
| **Google Drive links** | Every response must include labeled Drive links to source documents.                              |

---

## **4. Example Output**

**Query:** "What is our personal account dealing policy?"

**Response:**

> **Answer:** "Pre-clearance is required before any personal trade and must be approved by Compliance. All employees, contractors, and consultants must submit pre-clearance requests via the designated system prior to executing any transaction in securities or digital assets."
> 
> **Source:** *SPOKE_RC-Policies-01_Conduct-Employee_Governance.md* → Personal Account Dealing Policy, Section 3.1 "Pre-Clearance Requirements" (BMA; Last Updated 2025-03-27)
> 
> **Link:** [*Personal Account Dealing Policy (PO.COM.006)* – Open in Drive](https://docs.google.com/document/d/1R7LEavRCQgl3F2HRDeVrNvHeuUTBWX6ozMMljFdftVM/edit?usp=sharing)
> 
> **Notes:** 
> - Applies to all XBTO employees, contractors, and consultants
> - Includes both traditional securities and digital assets
> - Breaches may result in disciplinary action

---

## **5. Knowledge Index (Deployment Reference)**

Quick reference for all knowledge files needed for this copilot deployment.

### **Files in This Copilot**

| File Name | File Type | Purpose | Location |
|-----------|-----------|---------|----------|
| `SPOKE_RC-Policies-01_Conduct-Employee-Governance.md` | Markdown | Employee conduct, governance, PAD, complaints, dual hatting, KYC | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md` | Markdown | AML/CFT/PF, sanctions, SAR, Travel Rule, CRS, FATCA | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md` | Markdown | Risk management, token listing, custody, PEP policy | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Procedures-01A_SOPs-Onboarding-Screening.md` | Markdown | Onboarding SOPs, screening procedures, alert disposition | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Procedures-01B_SOPs-DueDiligence-Reporting.md` | Markdown | EDD, transaction monitoring, SAR filing, regulatory reporting | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Procedures-01C_SOPs-ThirdParty-TravelRule.md` | Markdown | Third-party oversight, account closures, Travel Rule procedures | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-ProcessMaps.md` | Markdown | Workflow diagrams and process descriptions | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Frameworks-01_Compliance-Risk-Core.md` | Markdown | Compliance framework, risk framework, KRIs, controls | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Frameworks-02_FinCrime-Token-Methodologies.md` | Markdown | AML methodology, risk scoring, token due diligence, third-party framework | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |
| `SPOKE_RC-Master-Retrieval.md` | Markdown | Master retrieval file (this file) | `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/` |

### **Files from Other Spokes (Cross-References)**

| File Name | Source Copilot | Source Location | Purpose |
|-----------|----------------|-----------------|---------|
| `SPOKE_BMA-Digital-Asset-Business-Act.pdf` | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` | Primary BMA legislation |
| `SPOKE_BMA-Code-of-Practice.pdf` | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` | BMA principles-based guidance |
| `SPOKE_BMA-Statement-of-Principles.pdf` | BMA Regulatory Sounding Board | `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/Knowledge/` | BMA regulatory approach |
| `SPOKE_HR-Bermuda-Employment-Act-2000.pdf` | HR Bermuda Employment | `13_Spoke_HR-People/HR-Bermuda-Employment-Copilot/Knowledge/` | Bermuda employment law |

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
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-01_Conduct-Employee-Governance.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Procedures-01A_SOPs-Onboarding-Screening.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Procedures-01B_SOPs-DueDiligence-Reporting.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Procedures-01C_SOPs-ThirdParty-TravelRule.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-ProcessMaps.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Frameworks-01_Compliance-Risk-Core.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Frameworks-02_FinCrime-Token-Methodologies.md`
   - [ ] `16_Spoke_Risk-Compliance/Risk-Compliance-Policies-SOPs/Knowledge/SPOKE_RC-Master-Retrieval.md`

3. **Instructions File**:
   - [ ] Copy contents of `Risk-and-Compliance_Instructions.md`
   - [ ] Paste into ChatGPT Instructions field

**Note**: Cross-reference files are NOT uploaded to this copilot. They are referenced when users need information from other copilots.

---

## **6. Quick Reference: Common Queries**

| **Query Type** | **Example** | **Targeted Source** |
| --- | --- | --- |
| **What / Is / Define** | "Define pre-clearance" / "What is our PAD policy?" | Policies or Frameworks |
| **How / Steps / Who approves** | "How to file a SAR" / "Steps for screening" | Procedures or Process Maps |
| **Show / Find** | "Show our Token Listing Policy" | Retrieve document and provide Google Drive link |

---

## **7. Escalation Contacts**

For any content not found or potentially outdated:

* **Risk & Compliance Team** — escalate via internal channels

---

**End of File — SPOKE_RC-Master-Retrieval_Master_Retrieval.md**

---

