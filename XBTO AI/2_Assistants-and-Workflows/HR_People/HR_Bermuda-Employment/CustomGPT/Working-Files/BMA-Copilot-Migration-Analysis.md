---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-08
Owner: MC
---

# BMA Copilot Migration Analysis (UPDATED)

**Current Location**: `Other/BMA Copilot/`  
**Target Location**: `Main/16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`  
**Roadmap Status**: Marked "Done" but needs migration to current standards

**IMPORTANT CHANGE**: XBTO internal policies (files 7-12) are already covered in the Risk-Compliance-Policies-SOPs copilot, so they should NOT be included in the BMA copilot.

---

## Current State Assessment

### What Exists in BMA Folder
```
Other/BMA Copilot/Knowledge/
├── FILES TO MIGRATE (BMA Government Regulations - 7 files):
│   ├── 1 BMA Digital Asset Business Act 2018.pdf
│   ├── 2 BMA DIGITAL ASSET BUSINESS ACT 2018 CODE OF PRACTICE.pdf
│   ├── 3 BMA Digital Asset Business (Custody of Client Asset) Rules 2025.pdf
│   ├── 4 BMA DIGITAL ASSET BUSINESS CUSTODY CODE OF PRACTICE.pdf
│   ├── 5 BMA STATEMENT OF PRINCIPLES.pdf
│   ├── 6 BMA Digital Asset Business Operational Cyber Risk Management Code of Practice.pdf
│   ├── 13 BMA INVESTMENT BUSINESS ACT 2003.pdf
│   └── XBTO BMA Compliance Index.pdf (reference)
│
└── FILES TO SKIP (Already in Risk-Compliance-Policies-SOPs - 6 files):
    ├── 7 XBTO Anti-Money Laundering (AML), CFT and PF Policy.pdf ❌
    ├── 8 XBTO Risk Management Framework.pdf ❌
    ├── 9 XBTO Information Security Policy.pdf ❌
    ├── 10 XBTO Marketing Compliance Policy & SOP.pdf ❌
    ├── 11 XBTO Code of Practice Obligations.pdf ❌
    └── 12 XBTO BMA Compliance Counsel Index.pdf ❌
```

---

## Target Structure

```
16_Spoke_Risk-Compliance/
├── Risk-Compliance-Policies-SOPs/        # ✅ EXISTS (Spoke copilot)
│   └── Knowledge/
│       ├── Spoke_RC-Policies-*.md (covers XBTO policies)
│       ├── Spoke_RC-Procedures-*.md
│       ├── Spoke_RC-Frameworks-*.md
│       └── Spoke_RiskCompliance_Master_Retrieval.md
│
└── Regulatory-BMA-Copilot/               # 🆕 TO CREATE
    ├── Regulatory-BMA-Copilot_Instructions.md
    ├── Knowledge/
    │   ├── Spoke_Master_Retrieval_BMA.md
    │   ├── Spoke_BMA-Digital-Asset-Business-Act.pdf       # File 1
    │   ├── Spoke_BMA-Code-of-Practice.pdf                 # File 2
    │   ├── Spoke_BMA-Custody-Rules.pdf                    # File 3
    │   ├── Spoke_BMA-Custody-Code-of-Practice.pdf         # File 4
    │   ├── Spoke_BMA-Statement-of-Principles.pdf          # File 5
    │   ├── Spoke_BMA-Cyber-Risk-Management.pdf            # File 6
    │   ├── Spoke_BMA-Investment-Business-Act.pdf          # File 13
    │   ├── Spoke_XBTO-BMA-Compliance-Index.pdf            # Reference
    │   └── Z_Inputs/ (original files)
    └── Deployment-Readiness-Checklist.md
```

---

## Changes from Original Plan

### What Changed

✅ **Risk-Compliance-Policies-SOPs is now a SPOKE copilot** (not Hub)
- Moved from `00_Hub_Company-Wide/03_Policies/` to `16_Spoke_Risk-Compliance/`
- All files renamed from `Hub_RC-*` to `Spoke_RC-*`
- Covers XBTO internal policies, procedures, and frameworks

❌ **XBTO Policies NOT needed in BMA Copilot**
- Files 7-12 are already in Risk-Compliance-Policies-SOPs
- BMA copilot should ONLY contain BMA government regulations
- No duplication needed

---

## Simplified Scope

### BMA Copilot Will Contain:

**Only 8 files** (down from 14):
1. Spoke_BMA-Digital-Asset-Business-Act.pdf
2. Spoke_BMA-Code-of-Practice.pdf
3. Spoke_BMA-Custody-Rules.pdf
4. Spoke_BMA-Custody-Code-of-Practice.pdf
5. Spoke_BMA-Statement-of-Principles.pdf
6. Spoke_BMA-Cyber-Risk-Management.pdf
7. Spoke_BMA-Investment-Business-Act.pdf
8. Spoke_XBTO-BMA-Compliance-Index.pdf (reference mapping)

**Purpose**: Regulatory sounding board for BMA government regulations only

---

## Required Actions

### 1. Create Instructions File
**File**: `Regulatory-BMA-Copilot_Instructions.md`

**Key Points**:
- Light Retrieval formula (like Brand Copilot)
- BMA government regulations only
- Verbatim retrieval with citations
- For XBTO policy questions → refer to Risk-Compliance-Policies-SOPs copilot

**System Dependencies**:
```yaml
System Dependencies:
  - ../../../98_System-Level/CustomGPT-Level_System-Requirements_Global.md
  - ../../../98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md
  - ../../../98_System-Level/CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md
```

**Routing Logic**:
- BMA regulation questions → This copilot
- XBTO policy questions → Risk-Compliance-Policies-SOPs copilot
- Combined questions → Refer to both copilots

### 2. Create Master Retrieval File
**File**: `Spoke_Master_Retrieval_BMA.md`

**Retrieval Folder Order**:
1. BMA Digital Asset Business Act
2. BMA Code of Practice
3. BMA Custody Rules
4. BMA Custody Code of Practice
5. BMA Statement of Principles
6. BMA Cyber Risk Management
7. BMA Investment Business Act
8. XBTO BMA Compliance Index (reference)

### 3. Migrate PDF Files
**Action**: Rename and move (keep as PDFs)

```bash
# From Other/BMA Copilot/Knowledge/
1 BMA Digital Asset Business Act 2018.pdf
  → Spoke_BMA-Digital-Asset-Business-Act.pdf

5 BMA STATEMENT OF PRINCIPLES.pdf
  → Spoke_BMA-Statement-of-Principles.pdf

... etc.
```

### 4. Skip XBTO Policies
**Files 7-12**: Do NOT migrate (already covered)

---

## Updated Migration Steps

### Phase 1: Setup (20 mins)
1. Create folder: `16_Spoke_Risk-Compliance/Regulatory-BMA-Copilot/`
2. Create Instructions file (Light Retrieval formula)
3. Create Master Retrieval file (8 files only)
4. Create Deployment Checklist

### Phase 2: Knowledge Migration (30 mins)
1. Copy BMA regulation PDFs (files 1-6, 13) from Other folder
2. Copy BMA Compliance Index PDF
3. Rename with descriptive `Spoke_BMA-` prefix
4. Move originals to Z_Inputs/
5. **Skip** files 7-12 (XBTO policies)

### Phase 3: Testing (20 mins)
1. Upload to ChatGPT
2. Test BMA regulation queries
3. Test that XBTO policy queries are handled appropriately
4. Verify source citations

### Phase 4: Cleanup
1. Archive old BMA folder
2. Update Copilot Registry
3. Document relationship between BMA and Risk-Compliance copilots

---

## Key Benefits of This Approach

✓ **No Duplication**
- XBTO policies stay in one place (Risk-Compliance-Policies-SOPs)
- BMA copilot focused on BMA regulations only

✓ **Clear Separation**
- BMA government regulations → BMA copilot
- XBTO internal policies → Risk-Compliance-Policies-SOPs copilot

✓ **Simpler Maintenance**
- Update XBTO policies in one place
- Update BMA regulations in dedicated copilot

✓ **Faster Migration**
- Only 8 files to migrate (not 14)
- No conversion needed (keep as PDFs)

---

## Summary

**Scope Change**: 14 files → 8 files (BMA regulations only)  
**Effort**: 70 mins total (down from 2-3 hours)  
**Formula**: Light Retrieval (Spoke-level, department-specific)  
**Platform**: ChatGPT  
**Related Copilot**: Risk-Compliance-Policies-SOPs (for XBTO policies)  

---

**Last Updated**: 2025-11-08  
**Owner**: MC

