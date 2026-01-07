---
File-Type: Knowledge
Source-Type: Other
Last-Updated: 2025-11-10
Owner: Marketing
---

# Master Retrieval — PR & Newsjacking Copilot

## Purpose

This file defines the retrieval logic and knowledge base structure for the PR & Newsjacking Copilot.
Use this file to route user queries to the appropriate knowledge sources.

---

## Retrieval Routing

### Journalist Research

**When**: User asks to find journalists, research outlets, identify contacts

**Retrieve From**:
1. **Hub_Journalist-Database.md** — top-tier journalists, beats, outlets, contact preferences
2. **Hub_PR-Best-Practices.md** — journalist preferences, pitch styles, response patterns

**Output**: Journalist details, contact information, pitch recommendations

---

### Pitch Content

**When**: User asks for pitch content, messaging, story angles

**Retrieve From**:
1. **Hub_XBTO-Positioning-and-Messaging.md** — current positioning, differentiation claims, messaging framework
2. **Hub_XBTO-Products-and-Features.md** — product catalog, features, benefits (for story angles)
3. **Hub_PR-Best-Practices.md** — pitch templates, best practices

**Output**: Personalized pitch with XBTO messaging, story angles, pitch templates

---

### Newsjacking Opportunities

**When**: User asks about trending topics, newsjacking opportunities, timely angles

**Retrieve From**:
1. **Hub_Newsjacking-Opportunities.md** — newsjacking framework, trending topics, opportunity identification
2. **Hub_XBTO-Positioning-and-Messaging.md** — XBTO angles for trending topics
3. **Hub_Journalist-Database.md** — relevant journalists for trending topics

**Output**: Trending topic analysis, XBTO angle, recommended journalists, pitch draft

---

### Best Practices

**When**: User asks about PR best practices, outreach strategies, relationship management

**Retrieve From**:
1. **Hub_PR-Best-Practices.md** — PR outreach best practices, pitch templates, journalist preferences
2. **Hub_Journalist-Database.md** — journalist preferences and response patterns

**Output**: Best practices, templates, recommendations

---

## Knowledge Index

### Internal Files

1. **Hub_XBTO-Positioning-and-Messaging.md** — XBTO messaging and positioning (for pitch content)
2. **Hub_XBTO-Products-and-Features.md** — XBTO products and features (for story angles)
3. **Hub_PR-Best-Practices.md** — PR best practices and pitch templates
4. **Hub_Journalist-Database.md** — journalist database with contact information
5. **Hub_Newsjacking-Opportunities.md** — newsjacking framework and opportunities

### System-Level Files

1. **CustomGPT-Level_System-Requirements_Global.md** — system requirements and behavioral rules
2. **CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md** — tone and voice guidelines
3. **CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md** — tone override rules

---

## Quick Upload Checklist

### Required Files

- [ ] Hub_XBTO-Positioning-and-Messaging.md
- [ ] Hub_XBTO-Products-and-Features.md
- [ ] Hub_PR-Best-Practices.md
- [ ] Hub_Journalist-Database.md
- [ ] Hub_Newsjacking-Opportunities.md
- [ ] CustomGPT-Level_System-Requirements_Global.md
- [ ] CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md
- [ ] CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md

### Optional Files

- [ ] Additional journalist databases
- [ ] Industry trend reports
- [ ] Media outlet guidelines

---

## Escalation

If knowledge base doesn't contain required information, escalate to PR team lead.
If journalist contact information is outdated, escalate to PR team for validation.
If pitch content needs approval, escalate to marketing leadership.

---

**Last Updated**: 2025-11-10  
**Owner**: Marketing Team

