---
File-Type: Checklist
Source-Type: Other
Last-Updated: 2025-11-09
Owner: HR
---

# Deployment Readiness Checklist: HR UAE Employment Copilot

## **Pre-Deployment**

### **1. Knowledge Base Files**
- [ ] `SPOKE_UAE-Federal-Labor-Law.pdf` — UAE Federal Decree-Law No. 33 of 2021
- [ ] `SPOKE_UAE-Free-Zone-Regulations.pdf` — DIFC/ADGM/Other free zone regulations (if applicable)
- [ ] `SPOKE_XBTO-Employee-Handbook-UAE.pdf` — XBTO Employee Handbook for UAE
- [ ] `SPOKE_HR-Master-Retrieval-UAE-Employment.md` — Master retrieval file
- [ ] All files follow `SPOKE_HR-` naming convention
- [ ] All files are up-to-date (check effective dates)

### **2. System-Level Files**
- [ ] `CustomGPT-Level_System-Requirements_Global.md`
- [ ] `CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`
- [ ] `CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md` (referenced in Instructions)

### **3. Instructions File**
- [ ] `HR-UAE-Employment-Copilot_Instructions.md` is complete
- [ ] References to Master Retrieval file are correct
- [ ] System dependencies are listed in YAML frontmatter
- [ ] Cross-copilot references are accurate
- [ ] Output format examples are clear

### **4. Master Retrieval File**
- [ ] Document hierarchy is clear and numbered
- [ ] Retrieval logic matches Instructions file
- [ ] Knowledge Index is complete with all file names and locations
- [ ] Cross-copilot references table is accurate
- [ ] Quick Upload Checklist is ready

---

## **ChatGPT Deployment**

### **5. Upload Files**
- [ ] Upload system-level files first
- [ ] Upload all Knowledge files in order:
  - [ ] `SPOKE_UAE-Federal-Labor-Law.pdf`
  - [ ] `SPOKE_UAE-Free-Zone-Regulations.pdf`
  - [ ] `SPOKE_XBTO-Employee-Handbook-UAE.pdf`
  - [ ] `SPOKE_HR-Master-Retrieval-UAE-Employment.md`

### **6. Configure Instructions**
- [ ] Copy entire `HR-UAE-Employment-Copilot_Instructions.md` content
- [ ] Paste into ChatGPT Instructions field
- [ ] Verify no formatting errors

### **7. Test Copilot**
- [ ] Test: "What are the notice requirements for termination in UAE?"
- [ ] Test: "Calculate end of service gratuity for 3 years employment"
- [ ] Test: "What is our vacation policy for UAE employees?"
- [ ] Verify verbatim retrieval (exact quotes, citations)
- [ ] Verify confidence levels are provided
- [ ] Verify cross-copilot references work correctly

---

## **Post-Deployment Validation**

### **8. Quality Checks**
- [ ] Retrieval hierarchy is followed correctly (UAE Federal Law → Free Zone → XBTO Handbook)
- [ ] Verbatim quotes are accurate (no paraphrasing)
- [ ] Citations include article numbers and effective dates
- [ ] Confidence levels are specified (HIGH/MEDIUM/LOW)
- [ ] Cross-references to other copilots are clear
- [ ] "No source found" message appears when appropriate

### **9. Edge Cases**
- [ ] Test queries outside knowledge scope (should escalate)
- [ ] Test queries requiring compliance policies (should cross-reference)
- [ ] Test queries about free zones (should use correct regulation source)
- [ ] Test calculations (should show step-by-step methodology)

### **10. Metadata & Documentation**
- [ ] YAML frontmatter is complete in all files
- [ ] File naming follows `SPOKE_HR-` convention
- [ ] Knowledge Index in Master Retrieval is accurate
- [ ] Deployment notes are documented

---

## **Sign-Off**

- [ ] HR Lead approval
- [ ] Legal team review (employment law accuracy)
- [ ] Compliance team review (cross-references accurate)
- [ ] Test users completed validation
- [ ] Deployment date: __________

---

**Status**: ⚠️ **Awaiting Knowledge Files**

**Next Steps**:
1. Obtain UAE Federal Labor Law (Federal Decree-Law No. 33 of 2021)
2. Obtain Free Zone Regulations (DIFC/ADGM if applicable)
3. Obtain XBTO Employee Handbook (UAE)
4. Upload files to Knowledge folder
5. Complete deployment checklist

---

**Last Updated**: 2025-11-09  
**Owner**: HR

