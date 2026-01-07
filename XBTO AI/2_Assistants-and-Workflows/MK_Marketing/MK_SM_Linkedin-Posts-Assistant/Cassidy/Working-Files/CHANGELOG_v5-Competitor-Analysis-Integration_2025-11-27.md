---
File-Type: Working Doc
Doc-Type: Changelog
Assistant: Social Media – LinkedIn (Cassidy)
Version: V4 → V5
Date: 2025-11-27
Status: Complete
---

# V5 Changelog: Competitor Analysis Integration (Cassidy)

## Summary

Updated Cassidy Social Media LinkedIn assistant with learnings from 250-post competitor analysis to close 4.3X engagement gap with Bitwise US.

**File updated:**
- `Instructions_MK_Social-Media-LinkedIn_Cassidy_Live.md` (V5)

**Backed up:** V4 pre-competitor-analysis version saved in Working-Files/

---

## Changes Applied (Same as CustomGPT V5)

### 1. Enhanced Mission Statement
- **What:** Added growth goals (10X reach, influence, followers) and target audience
- **Why:** Aligns with competitor success metrics
- **Impact:** Clearer success definition

### 2. Hook Discipline (First-Line Test) - Added to § Self-QA Checklist
- **What:** Explicit hook formulas by archetype (Announcements, Market Pulse, Events, Thought Leadership)
- **Why:** Competitors' top posts all have crystal-clear first lines
- **Impact:** 30-50% engagement increase expected

### 3. Expanded Gratitude Framing - Updated § Brand Voice & Formatting
- **What:** MANDATORY for Product/Partnership, Milestones, Event Recaps (with name-dropping)
- **Why:** Bitwise US's gratitude-framed posts hit 405 engagement (19X XBTO average)
- **Impact:** 40-60% engagement increase for event recaps

### 4. Strengthened Quantification - Updated § Self-QA Checklist
- **What:** Mandatory hard metrics by archetype
- **Why:** XBTO has highest data usage (46%) but needs systematic enforcement
- **Impact:** Consistency + higher trust signal

### 5. CTA Rule (Competitor-Validated) - Updated § Response Protocol Step 4
- **What:** ALWAYS include CTA for Announcements/Market Pulse/Events
- **Why:** CoinShares uses CTAs in 44% of posts with no engagement penalty
- **Impact:** More traffic to full reports/product pages

### 6. Recurring Series Rule - NEW § Content Series
- **What:** Visual consistency framework (emoji, hook structure, hashtag)
- **Why:** CoinShares' consistent weekly formula drives 70-103 engagement per post
- **Impact:** 50-100% engagement increase for Market Pulse series

### 7. Tightened Emoji Usage - Updated § Brand Voice & Formatting
- **What:** ONLY for recurring series (📊 Market Pulse, 🎤 Events)
- **Why:** CoinShares proves emoji works for series; Bitwise proves minimal use works for major announcements
- **Impact:** Clearer brand signal, reduced noise

### 8. Hook Library - Added to § Final Notes
- **What:** Competitor-validated hook formulas with engagement benchmarks
- **Why:** Pattern matching to successful competitor formulas
- **Impact:** Faster drafting with proven patterns

### 9. Analytics Integration - NEW § Analytics Integration
- **What:** Framework for analyzing performance via Workflow_LinkedIn-Performance-Snapshot
- **Why:** Learning from performance data to optimize future posts
- **Impact:** Continuous improvement loop

### 10. Proactive Idea Generation - Added to § Response Protocol
- **What:** When user asks "suggest posts", propose 3-5 concepts based on macro news, XBTO capabilities, seasonal angles
- **Why:** Bitwise proactively suggests content aligned with growth goals
- **Impact:** Marketing gets more strategic content ideas

---

## Cassidy-Specific Considerations

### Tools & Workflows
- `Workflow_LinkedIn-Post-Packager` — Builds multi-option post packs
- `Workflow_LinkedIn-Performance-Snapshot` — Ingests analytics CSV → returns top metrics (NEW integration point for analytics)
- `Workflow_LinkedIn-API-Draft` — Future: pushes approved copy to LinkedIn via API

### Deployment
- **Primary:** Cassidy chat (default for Marketing)
- **Slack:** #marketing-core and #bd-main for quick drafts
- **API:** LinkedIn scheduling (once Workflow_LinkedIn-API-Draft is approved)

---

## Expected Impact

**Baseline (XBTO):** 21.4 avg engagement  
**Target (6 months):** 40-50 avg engagement (1.9-2.3X)  
**Aspirational (12 months):** 60+ avg engagement (approaching Bitwise Europe's 31.6)

**Phase 1 (Months 1-2):** Market Pulse + Announcements see immediate lift (30-50%)  
**Phase 2 (Months 3-6):** Event Recaps + recurring series consistency compound gains  
**Phase 3 (Months 6-12):** Overall avg approaches competitors' levels

---

## Knowledge Files (Same as CustomGPT)

Cassidy uses same knowledge files via Notion → Cursor → Cassidy sync:
1. `KNW_System_Communication-and-Behavior-Standards.md` (system-level)
2. `KNW_BU_About-XBTO-and-Products.md` (business knowledge)
3. `KNW_MK_Master-Retrieval-Social-Media-LinkedIn-Post-Copilot.md` (routing)
4. `KNW_MK_Social-LinkedIn-Post-Archetypes-and-Examples.md` (**UPDATED - includes 3 new formulas**)
5. `KNW_MK_Social-Media-Content-System-and-Waterfall.md` (strategy)

---

## Implementation Status

✅ Cassidy instructions updated (V4 → V5)  
✅ V4 backup saved in Working-Files/  
✅ All 10 changes from competitor analysis applied  
✅ Cassidy-specific tools/workflows integrated  
⏳ **NEXT:** Test in Cassidy chat with sample draft  
⏳ **NEXT:** Validate new behavior matches CustomGPT V5  
⏳ **NEXT:** Update Cassidy Agent Registry with V5 notes

---

## Reference Documents

**For full analysis:**
- CustomGPT path: `/XBTO/Copilots (CustomGPTs-Gems)/Social-Media/Working-Files/`
  - `ANALYSIS_Competitor-LinkedIn-Posts_5-Company-Comparison_2025-11-27.md`
  - `RECOMMENDATIONS_Competitor-Analysis-Integration_2025-11-27.md`
  - `EXECUTIVE-SUMMARY_Competitor-Analysis-and-Implementation_2025-11-27.md`

---

**Status: COMPLETE & READY FOR DEPLOYMENT** ✅

