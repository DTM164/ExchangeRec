---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-08
Owner: MC
---

# BMA Regulatory Sounding Board Copilot - Summary

## Copilot Overview

**Name**: BMA Regulatory Sounding Board Copilot  
**Location**: `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`  
**Formula**: Light Retrieval (Spoke-level)  
**Platform**: ChatGPT  
**Status**: ✅ Ready for deployment

---

## Goal

Provide practical, department-specific compliance guidance aligned to Bermuda Monetary Authority (BMA) requirements by retrieving BMA regulations verbatim and helping users understand what it means for their role.

---

## Files Included (10 total)

### Core Files (3):
1. **Regulatory-BMA-Copilot_Instructions.md** - Main instructions
2. **Knowledge/Spoke_Master_Retrieval_BMA.md** - Master retrieval file (replaces old index)
3. **Deployment-Readiness-Checklist.md** - Deployment guide

### BMA Government Regulations (7 PDFs):
1. **Spoke_BMA-Digital-Asset-Business-Act.pdf** - Primary legislation
2. **Spoke_BMA-Code-of-Practice.pdf** - Principles-based guidance
3. **Spoke_BMA-Custody-Rules.pdf** - Custody requirements
4. **Spoke_BMA-Custody-Code-of-Practice.pdf** - Custody operations
5. **Spoke_BMA-Statement-of-Principles.pdf** - Regulatory approach
6. **Spoke_BMA-Cyber-Risk-Management.pdf** - Cyber risk requirements
7. **Spoke_BMA-Investment-Business-Act.pdf** - Investment framework

### XBTO Policies (2 PDFs):
8. **Spoke_XBTO-Information-Security-Policy.pdf** - Information security (not in Risk-Compliance copilot)
9. **Spoke_XBTO-Marketing-Compliance-Policy.pdf** - Marketing compliance (not in Risk-Compliance copilot)

---

## Files REMOVED (Already Covered)

Deleted from BMA copilot because they're already in Risk-Compliance-Policies-SOPs copilot:
- ❌ File 7: XBTO AML/CFT/PF Policy (in `Spoke_RC-Policies-02`)
- ❌ File 8: XBTO Risk Management Framework (in `Spoke_RC-Frameworks-01`)
- ❌ File 11: XBTO Code of Practice Obligations (in `Spoke_RC-Policies-01`)
- ❌ File 12: Old BMA Compliance Index (replaced by new Master Retrieval)

---

## Key Features

✅ **Verbatim Retrieval**: Never paraphrases BMA regulations  
✅ **Department Routing**: Detects user department, provides tailored guidance  
✅ **What This Means**: Practical guidance after verbatim quote  
✅ **Required Actions**: Checklist format for compliance steps  
✅ **Controls to Evidence**: Guidance on what to document  
✅ **Safety Disclaimers**: "Not legal advice" footer required  
✅ **Related Copilots**: Refers to Risk-Compliance-Policies-SOPs for XBTO policies

---

## Relationship with Other Copilots

**BMA Regulatory Copilot**: BMA government regulations only  
**Risk-Compliance-Policies-SOPs Copilot**: XBTO internal policies, procedures, frameworks

Users should be referred between copilots as needed:
- BMA regulation questions → BMA copilot
- XBTO policy questions → Risk-Compliance-Policies-SOPs copilot

---

## Next Steps

1. **Deploy to ChatGPT**:
   - Upload Instructions file
   - Upload all 9 Knowledge PDFs
   - Upload Master Retrieval MD
   - Upload System-Level files

2. **Test with benchmark queries** (see Deployment Checklist)

3. **Validate**:
   - Department routing
   - Verbatim retrieval
   - Disclaimers
   - Cross-copilot referrals

---

**Deployment Ready**: ✅ Yes  
**Last Updated**: 2025-11-08  
**Owner**: Risk & Compliance / MC

