---
File-Type: Analysis
Source-Type: Other
Last-Updated: 2025-11-08
Owner: MC
---

# BMA Folder Files: Coverage Analysis

## Files from Other/BMA Copilot/Knowledge/

### BMA Government Regulations (7 files) - KEEP IN BMA COPILOT ✅
These are official BMA regulations and should stay in the BMA copilot:

1. **BMA Digital Asset Business Act 2018.pdf** ✅ KEEP
2. **BMA DIGITAL ASSET BUSINESS ACT 2018 CODE OF PRACTICE.pdf** ✅ KEEP
3. **BMA Digital Asset Business (Custody of Client Asset) Rules 2025.pdf** ✅ KEEP
4. **BMA DIGITAL ASSET BUSINESS CUSTODY CODE OF PRACTICE.pdf** ✅ KEEP
5. **BMA STATEMENT OF PRINCIPLES.pdf** ✅ KEEP
6. **BMA Digital Asset Business Operational Cyber Risk Management Code of Practice.pdf** ✅ KEEP
13. **BMA INVESTMENT BUSINESS ACT 2003.pdf** ✅ KEEP

---

### XBTO Internal Policies (6 files) - Analysis

#### 7. XBTO Anti-Money Laundering (AML), CFT and PF Policy.pdf
**Status**: ✅ **100% COVERED** in Risk-Compliance-Policies-SOPs

**Location**: `Spoke_RC-Policies-02_AML-Sanctions-TravelRule.md`

**Evidence**:
- File includes: "Anti-Money Laundering (AML), Combatting the Financing of Terrorism (CFT) and Proliferation Financing (PF) Policy"
- Full policy text included (552 lines)
- Link to Google Doc: https://docs.google.com/document/d/1tB0I7fdDrqYjDZUw0a7KMVsiD6p5r_4PVWVCr75l5t4/edit

**Recommendation**: ❌ **DO NOT INCLUDE** in BMA copilot (already covered)

---

#### 8. XBTO Risk Management Framework.pdf
**Status**: ✅ **100% COVERED** in Risk-Compliance-Policies-SOPs

**Location**: `Spoke_RC-Policies-03_Risk-Token-Custody-PEP.md`

**Evidence**:
- File includes: "Risk Identification, Escalation, Monitoring & Reporting Policy"
- Full policy framework included (331 lines)
- Link to Google Doc: https://docs.google.com/document/d/1mH4sEdhc4pP2eDeXA44shQY1tcWfKkTaQ0FFoR5oKmE/edit

**Recommendation**: ❌ **DO NOT INCLUDE** in BMA copilot (already covered)

---

#### 9. XBTO Information Security Policy.pdf
**Status**: ⚠️ **PARTIALLY COVERED** (cybersecurity mentions only)

**Location**: Referenced in `Spoke_RC-Frameworks-01_Compliance-Risk-Core.md`

**Evidence**:
- Mentioned in framework: "Cybersecurity & Operational Resilience - Align with DAB Operational Cyber Risk Management Code of Practice"
- Also mentioned in Third-Party SOPs: "Cybersecurity/IT – Review for security and resilience"

**BUT**: No full Information Security Policy text included

**Recommendation**: ⚠️ **CONSIDER INCLUDING** in BMA copilot OR create separate IT Security copilot

**Alternative**: Information Security Policy might belong in a different spoke (Cybersecurity/IT), not Risk & Compliance

---

#### 10. XBTO Marketing Compliance Policy & SOP.pdf
**Status**: ❌ **NOT COVERED** in Risk-Compliance-Policies-SOPs

**Evidence Searched**:
- Grep search for "Marketing Compliance" across all Risk-Compliance files: 0 results
- No Marketing-specific policies found

**Recommendation**: ⚠️ **CONSIDER INCLUDING** in BMA copilot OR 
- Better option: Move to Marketing Spoke (12_Spoke_Marketing/)
- Marketing Compliance should likely be with Marketing team, not Risk & Compliance

---

#### 11. XBTO Code of Practice Obligations.pdf
**Status**: ✅ **100% COVERED** in Risk-Compliance-Policies-SOPs

**Location**: `Spoke_RC-Policies-01_Conduct-Employee_Governance.md`

**Evidence**:
- File includes: "Code of Practice Obligations"
- Full policy text included (starting line 28)
- Link to Google Doc: https://docs.google.com/document/d/1c-5HVvVC8HcE8odmksmnmamwBfjnho85PbSw24VQ7A8/edit

**Recommendation**: ❌ **DO NOT INCLUDE** in BMA copilot (already covered)

---

#### 12. XBTO BMA Compliance Counsel Index.pdf / XBTO BMA Compliance Index.pdf
**Status**: ✅ **KEEP IN BMA COPILOT** (reference mapping)

**Purpose**: Maps BMA requirements to XBTO policies

**Recommendation**: ✅ **INCLUDE** in BMA copilot as reference document

---

## Summary

### 100% Confirmed Already Covered (DO NOT DUPLICATE):
1. ✅ **File 7**: XBTO AML/CFT/PF Policy - in `Spoke_RC-Policies-02_AML-Sanctions-TravelRule.md`
2. ✅ **File 8**: XBTO Risk Management Framework - in `Spoke_RC-Policies-03_Risk-Token-Custody-PEP.md`
3. ✅ **File 11**: XBTO Code of Practice Obligations - in `Spoke_RC-Policies-01_Conduct-Employee_Governance.md`

### NOT Covered in Risk-Compliance (Decision Needed):
1. ⚠️ **File 9**: XBTO Information Security Policy - **NOT fully covered**
   - Option A: Include in BMA copilot
   - Option B: Create separate Cybersecurity/IT Security copilot
   - Option C: Move to Product/Platform or Infrastructure Spoke

2. ⚠️ **File 10**: XBTO Marketing Compliance Policy - **NOT covered at all**
   - Option A: Include in BMA copilot
   - Option B: Move to 12_Spoke_Marketing/ (recommended - belongs with Marketing)

### Keep in BMA Copilot:
1. ✅ All 7 BMA government regulation PDFs
2. ✅ XBTO BMA Compliance Index (reference mapping)

---

## Recommendation

**Minimum BMA Copilot (8 files):**
- 7 BMA regulation PDFs
- 1 XBTO BMA Compliance Index

**If including uncovered policies (10 files):**
- 7 BMA regulation PDFs
- 1 XBTO BMA Compliance Index
- 1 XBTO Information Security Policy (if not moved to IT/Cyber spoke)
- 1 XBTO Marketing Compliance Policy (if not moved to Marketing spoke)

**Best Practice Recommendation:**
- BMA Copilot: 8 files (BMA regs + Index only)
- Marketing Compliance Policy → Move to `12_Spoke_Marketing/`
- Information Security Policy → Move to appropriate IT/Cyber spoke or create separate copilot

---

**Last Updated**: 2025-11-08  
**Owner**: MC

