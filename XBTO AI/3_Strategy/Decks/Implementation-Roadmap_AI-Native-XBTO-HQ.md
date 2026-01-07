---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-07
Owner: MC
---

# Implementation Roadmap: AI-Native XBTO HQ

**Version**: 1.0  
**Status**: Reference Document  
**Related**: [Brief_AI-Native-XBTO-HQ-Architecture.md](Brief_AI-Native-XBTO-HQ-Architecture.md)

---

## Overview

This document provides detailed implementation steps for building the AI-Native XBTO HQ architecture. For strategic context and architecture overview, see the main brief.

---

## Week 1-2: Knowledge Base Migration

**Owner**: MC  
**Timeline**: H2 2025

**Tasks**:
1. Create `XBTO Knowledge Base` Shared Drive in Google Drive
2. Set up Hub + 20 Spoke folder structure
3. Port existing knowledge files from Cursor workspace to Drive
4. Add metadata and ensure all links point to Drive
5. Grant read access to all staff, write access to knowledge owners

**Deliverables**:
- Structured Google Drive with Hub + 20 Spokes
- All existing knowledge migrated
- Access controls configured

---

## Week 3-4: Copilot Deployment

**Owner**: MC  
**Timeline**: H2 2025

**Tasks**:
1. Deploy 4 company-wide copilots on Gemini:
   - Brand Copilot (already live, update knowledge source)
   - About XBTO Copilot (new)
   - People & Benefits Copilot (new)
   - Risk & Compliance Copilot (already live, update knowledge source)
2. Confirm CS copilots and Next Actions on ChatGPT (already live)
3. Update all copilot instructions to reference Drive knowledge base
4. Test all copilots with benchmark queries

**Deliverables**:
- 7 live copilots (4 Gemini, 3 ChatGPT)
- All connected to Drive knowledge base
- Validated with test queries

---

## Week 5: XBTO HQ Redesign

**Owner**: MC + Daniela (for final review)  
**Timeline**: H2 2025

**Tasks**:
1. Rebuild HQ page with new structure (copilots first, not docs)
2. Add copilot links with deep links to Gemini and ChatGPT
3. Add "Knowledge Base" section with Drive link
4. Add "Coming Soon: Central Agent Hub" section
5. Preserve traditional wiki sections at bottom

**Deliverables**:
- Redesigned XBTO HQ page in Notion
- All copilot links working
- Traditional wiki content preserved

---

## Week 6: Announcement & Training

**Owner**: MC (execution) + Daniela (marketing support)  
**Timeline**: H2 2025

**Tasks**:
1. Announce via Slack (company-wide + department-specific)
2. Host "Copilot Office Hours" (live demo + Q&A)
3. Create feedback form and monitor adoption
4. Iterate based on user feedback

**Deliverables**:
- Company-wide announcement
- Office hours completed
- Feedback collected and prioritized

---

## Q1 2026: RAG Migration

**Owner**: MC + Tech team  
**Timeline**: Q1 2026

**Tasks**:
1. Deploy RAG infrastructure on GCP (extend existing CS POC)
2. Migrate Hub + Spoke knowledge to vector database
3. Switch copilots from Gemini/ChatGPT Knowledge to RAG backend
4. A/B test retrieval quality (old vs. new)
5. Roll out to all copilots

**Deliverables**:
- RAG infrastructure live
- All copilots using RAG
- No user-facing changes (seamless transition)

---

## H1 2026: Central Agent Hub

**Owner**: MC + Tech team  
**Timeline**: H1 2026

**Tasks**:
1. Design unified agent interface
2. Build agent orchestration layer (agent-to-agent communication)
3. Add workflow automation (triggers, alerts, actions)
4. Integrate with live systems (Notion, HubSpot, FundOps, HRIS)
5. Launch "XBTO AI" as single entry point

**Deliverables**:
- Central Agent Hub live
- Unified "XBTO AI" interface
- Workflow automation operational
- Full audit trail and compliance visibility

---

**End of Implementation Roadmap**


