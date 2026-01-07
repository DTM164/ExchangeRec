---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-08
Owner: MC
---

# XBTO AI — EOY 2025 Deliverables & Q1 2026 Plan

**Purpose**: Master reference document articulating what we're shipping this month, what goes live in the next 8 weeks, and what Engineering will build in Q1 2026.

---

## Deliverables

### What's Shipping Now (This Month)

- **Company-wide copilots (Gemini)**: About XBTO, People & Benefits, Brand, Key Policies & Procedures
- **XBTO HQ (live MVP)**: One Notion page routing to all copilots (Gemini + ChatGPT)

### What's Shipping Soon (Next 8 Weeks)

- **Department SME & Trainer copilots (mandatory)**: 1 per department to standardize onboarding and expectations
- **Core workflow copilots**: Finish CS (live), then Marketing, HR-Legal, BD, Asset Management
- **Goal**: All listed copilots live by EOY; measure adoption and speed/quality gains

### What's to Ship in Q1 (Requires Engineering)

- **Central Agent Hub**: Unified interface ("XBTO AI"), agent orchestration, and RAG migration
- **Workflow automation**: Triggers, actions, and system integrations (Notion, HubSpot, FundOps, HRIS)

---

## Deployment & Customer Experience

We have four categories of knowledge and workflows rethought in an AI-native way:

### 1. Company-Wide Knowledge & Guidance

**Scope**

- Must-know information that sets expectations for all staff: company mission/values, how we work, policies, benefits, brand standards, compliance frameworks.

**Delivered via**

- About XBTO Copilot — concise company overview, business lines, offices, and team structure
- People & Benefits Copilot — benefits, time off, travel/expense, onboarding, IT support
- Brand Copilot — approved messaging, visual identity, bios, and asset locations
- Key Policies & Procedures Copilot — company-wide policies including Risk & Compliance and IT/Cybersecurity

**Access**

- Gemini-powered copilots shared company-wide and accessible via XBTO HQ (Notion)
- Authentication via @xbto.com Google login

### 2. Departmental SME & Trainer

**Scope**

- Departmental SME & Trainer Copilot that ensures every new hire is trained on day 1 with knowledge and clear expectations
- Over time, this SME becomes a de facto team member for everyday documentation and answers
- Coverage includes:
  - Fundamentals & best practices
  - Tools & processes
  - Departmental documentation

**Delivered via**

- [Department] SME & Trainer Copilot (one per department)

**Access**

- ChatGPT-powered copilots shared via departmental or individual ChatGPT logins
- Sharing controlled by the department lead in ChatGPT

### 3. Departmental Workflows & Tasks

**Scope**

- Top 5–10 tasks and recurring workflows per function that should be executed via copilots rather than manually
- Examples: client onboarding & fund subscription (CS), content creation (Marketing), DDQ drafting (Legal), launching new strategies (Asset Management)

**Delivered via**

- Specialized departmental copilots (ChatGPT) — one or more per department based on function needs

**Access**

- ChatGPT-powered copilots shared via departmental or individual ChatGPT logins
- Sharing controlled by the department lead

### 4. Individual & Team Productivity

**Scope**

- Workflow automation for personal and team efficiency:
  - Track personal Next Actions, goals, and waiting-on items
  - Draft in your voice and style (emails, documents, reports)
  - Manage project deliverables tracking and cross-functional coordination

**Delivered via**

- Personal Organizer Copilot (Individual)
- Personal Writer Copilot (Individual)
- AI Project Manager Copilot (Team coordination)

**Access**

- Individuals: ChatGPT-powered copilots in a dedicated ChatGPT account
- Teams: ChatGPT copilots retrievable in Slack and Notion

---

## Detailed Copilots Scope

[Detailed Copilots Scope](https://www.notion.so/2a49a0d59e4980098ae9e0e4b8d2b3de?pvs=21)

**Total Copilots**: 46 copilots across 4 categories

- **Company-Wide**: 4 copilots (Gemini)
- **Department Trainee**: 19 copilots (ChatGPT, mandatory)
- **Department Workflows**: 20 copilots (ChatGPT, specialized)
- **Individual & Team**: 3 copilots (ChatGPT, productivity)

---

## Copilot Formulas

We've built four copilot formulas that cover any use case. Each formula is optimized for specific data types and deployment speed.

### 1. Light Retrieval Copilot

- Use case: small knowledge bases (~10 files), simple Q&A, brand materials, FAQs
- Example: Brand Copilot (messaging, visuals, assets)
- Platform: Gemini (10-file limit, free for all staff)
- Deployment: ~1 day
- Key feature: verbatim retrieval, minimal complexity

### 2. Large Retrieval Copilot

- Use case: complex knowledge bases (20–200+ files), multi-step workflows, jurisdictional rules, compliance
- Example: CS Onboarding Copilot (90+ files, 40+ steps, multiple entities/jurisdictions)
- Platform: ChatGPT (higher file limits, supports complex routing)
- Deployment: ~1 week
- Key feature: master retrieval file with hierarchical routing; verbatim-only policy content

### 3. Action-Based Copilot

- Use case: workflow automation, API integrations, task management, data manipulation
- Example: Next Actions Copilot (Notion, Gmail, Calendar APIs)
- Platform: ChatGPT (API support required)
- Deployment: weeks (includes API setup and testing)
- Key feature: automated actions, not just Q&A

### 4. Hybrid Copilot (Action + Retrieval)

- Use case: combines knowledge retrieval with automated actions
- Example: Product Marketing Copilot (competitive intelligence + Notion database updates)
- Platform: ChatGPT (API support + knowledge base)
- Deployment: weeks (includes API setup, knowledge base, and testing)
- Key feature: research → analyze → store → act workflow

**The advantage**: We can ingest any data type, establish the right formula, and deploy a focused, reliable copilot very fast. No custom engineering required — systematic knowledge capture, formula selection, and deployment.

---

## Knowledge Base Core Architecture: Hub & Spoke

### Hub (Company-Wide Knowledge)

Central knowledge base covering:

- **About XBTO Hub**: mission, values, business lines, offices, team structure
- **Brand Hub**: messaging, visuals, bios, assets, tone of voice
- **People Hub**: handbooks, benefits, onboarding, IT support, travel/expense
- **Policies Hub**: company-wide policies, Risk & Compliance frameworks, IT/Cybersecurity policies

**Platform**: Gemini (10-file limit per copilot, free for all staff)

**Consumption**: Company-wide copilots pull from Hub knowledge sources

### Spokes (Department-Specific Knowledge)

Department-specific knowledge bases feeding specialized copilots.

- All departments get a [Department] Trainee Copilot (mandatory)
- All individuals get access to individual productivity copilots
- All departments can use the Project Manager Copilot formula (one per project)

**Platform**: ChatGPT (higher file limits, supports API integrations)

**Departments** (19 total):

1. Asset Management
2. Capital Markets
3. XBTO Hub (Product)
4. Eng - XTS
5. Eng - Rust
6. Eng - MOBO / Alva / Oracles
7. Eng - XBTO Hub
8. Eng - Cybersecurity
9. Eng - Infra
10. BD & CS
11. Marketing
12. Design & UX
13. Finance
14. FinOps
15. Business Analytics
16. HR / People
17. Legal
18. Compliance
19. Risk

---

## Centralized Access: XBTO HQ (The Router)

Until the Central Agent Hub (Phase 3) connects all copilots under one unified interface powered by RAG, XBTO HQ serves as the live MVP — a single Notion page that routes people to the right copilot.

**What it is**

- Organized directory providing unified access to all copilots (company-wide and department-specific) in one place

**What it's not**

- Not a repository of document links; copilots are the primary interface, documents are secondary

**Structure**

- Company-wide Copilots (Gemini) — top section
- Department Copilots (ChatGPT) — organized by department
- Knowledge Base link — Google Drive access
- Traditional wiki — preserved at bottom

**The connection**

- XBTO HQ is the interim solution showing unified access
- Central Agent Hub will replace XBTO HQ with a true unified interface: single "XBTO AI" entry point, natural language routing, agent orchestration, workflow automation

---

## Knowledge Base Structure (Google Drive)

Scalable structure supporting 46+ copilots with clear separation between Hub (company-wide) and Spokes (department-specific).

```
XBTO Knowledge Base (Shared Drive)
│
├── 00_Hub_Company-Wide/
│   ├── 00_About-XBTO/
│   │   ├── Company-Overview/
│   │   ├── Business-Lines/
│   │   ├── Offices-Locations/
│   │   └── Team-Structure/
│   │
│   ├── 01_Brand/
│   │   ├── Messaging-Framework/
│   │   ├── Visual-Identity/
│   │   ├── Executive-Bios/
│   │   ├── Tone-of-Voice/
│   │   └── Assets-Templates/
│   │
│   ├── 02_People/
│   │   ├── Benefits/
│   │   ├── Time-Off-Travel/
│   │   ├── Onboarding/
│   │   ├── IT-Support/
│   │   └── Employee-Handbook/
│   │
│   └── 03_Policies/
│       ├── Risk-Compliance-Frameworks/
│       ├── IT-Cybersecurity/
│       ├── Code-of-Conduct/
│       └── Governance/
│
├── 10_Spoke_Business-Development/
│   ├── BD-Trainee/
│   ├── Sales-Development/
│   ├── Relationship-Management/
│   └── Fact-Sheets/
│
├── 11_Spoke_Client-Services/
│   ├── CS-Trainee/
│   ├── Onboarding-Subscription/
│   ├── Client-Servicing/
│   └── Workflows/
│
├── 12_Spoke_Marketing/
│   ├── Marketing-Trainee/
│   ├── Social-Media/
│   ├── Copywriting/
│   ├── Wire-Press-Releases/
│   ├── SEO/
│   ├── Product-Marketing/
│   └── PR-Newsjacking/
│
├── 13_Spoke_HR-People/
│   ├── HR-Trainee/
│   ├── Hiring/
│   ├── New-Hire-Onboarding/
│   ├── Benefits-Management/
│   └── Country-Specific/
│
├── 14_Spoke_Asset-Management/
│   ├── AM-Trainee/
│   ├── IMA-Builder/
│   ├── DDQ/
│   └── New-Strategy/
│
├── 15_Spoke_Legal/
│   ├── Legal-Trainee/
│   ├── Contracts/
│   ├── Regulatory/
│   └── Compliance-Cross-Reference/
│
├── 16_Spoke_Risk-Compliance/
│   ├── Risk-Trainee/
│   ├── Compliance-Trainee/
│   ├── Policies-Procedures/
│   ├── Regulatory-BMA/
│   └── Frameworks/
│
├── 17_Spoke_Finance/
│   ├── Finance-Trainee/
│   ├── Accounting/
│   ├── Reporting/
│   └── Legal-Cross-Reference/
│
├── 18_Spoke_FinOps/
│   ├── FinOps-Trainee/
│   ├── Operations/
│   └── Platform-Cross-Reference/
│
├── 19_Spoke_Product-Platform/
│   ├── Product-Trainee/
│   ├── Platform-Docs/
│   └── Cross-Functional/
│
├── 20_Spoke_Engineering-General/
│   ├── Engineering-Fundamentals/
│   ├── Tools-Processes/
│   └── Best-Practices/
│
├── 21_Spoke_Eng-XTS/
│   ├── XTS-Trainee/
│   ├── XTS-Specific/
│   └── Engineering-General-Cross-Reference/
│
├── 22_Spoke_Eng-Rust/
│   ├── Rust-Trainee/
│   ├── Rust-Specific/
│   ├── Mobo-Cross-Reference/
│   └── Engineering-General-Cross-Reference/
│
├── 23_Spoke_Eng-MOBO-Alva-Oracles/
│   ├── Mobo-Trainee/
│   ├── Mobo-Specific/
│   ├── Alva-Oracles/
│   └── Engineering-General-Cross-Reference/
│
├── 24_Spoke_Eng-XBTO-Hub/
│   ├── XBTO-Hub-Trainee/
│   ├── Platform-Specific/
│   └── Engineering-General-Cross-Reference/
│
├── 25_Spoke_Eng-Cybersecurity/
│   ├── Cybersecurity-Trainee/
│   ├── Security-Policies/
│   ├── Threat-Intelligence/
│   └── Engineering-General-Cross-Reference/
│
├── 26_Spoke_Eng-Infrastructure/
│   ├── Infra-Trainee/
│   ├── Infrastructure-Docs/
│   └── Engineering-General-Cross-Reference/
│
├── 27_Spoke_Design-UX/
│   ├── Design-Trainee/
│   ├── Design-System/
│   └── Platform-Cross-Reference/
│
├── 28_Spoke_Capital-Markets/
│   ├── Capital-Markets-Trainee/
│   └── Trading-Operations/
│
└── 29_Spoke_Business-Analytics/
    ├── Analytics-Trainee/
    └── Reporting-Dashboards/
```

**Key Features**

- **Hub (00_)**: Company-wide knowledge consumed by Gemini copilots (4 Hub folders)
- **Spokes (10-29_)**: Department-specific knowledge consumed by ChatGPT copilots (20 Spoke folders)
- **Cross-References**: Spokes can reference Hub knowledge and other Spokes (e.g., Engineering teams reference Engineering-General)
- **Scalable**: Numbering allows insertion of new departments without renumbering
- **Clear Ownership**: Each Spoke folder maps to a department owner
- **Version Control**: All files live in Google Drive with version history

**Knowledge Source Mapping**

Based on copilot analysis, knowledge sources map as follows:

- **Hub Sources**: About XBTO Hub, Brand Hub, People Hub, Policies Hub
- **Spoke Sources**: BDCS Spoke, Mktg Spoke, HR Spoke, AM Spoke, Legal Spoke, Risk&Compl Spoke, Platform Spoke, Eng. Spoke, XTS Spoke, Rust Spoke, Mobo Spoke, Cyber Spoke, Infra Spoke, Design Spoke, FinOps Spoke, Finance Spoke

**Cross-Reference Patterns**

- Engineering teams (XTS, Rust, Mobo, Cybersecurity, Infra, XBTO Hub) reference Engineering-General Spoke
- Product, FinOps, Design reference Platform Spoke
- Legal, Finance reference each other
- HR Country-Specific references Risk&Compl Spoke
- Fact Sheets (BD) references AM Spoke

---

## Timing & Deliverables

### By End of Year (8 Weeks): Foundation Building

**This Month**

- Deploy all 4 company-wide copilots on Gemini (Brand, About XBTO, People & Benefits, Risk & Compliance)

**Next 8 Weeks**

- Deploy high-leverage departmental copilots, prioritizing:
  - Department Trainee Copilots (mandatory for all 19 departments) — systematic onboarding at scale
  - Core workflow copilots — CS Onboarding & Servicing (already live), Marketing (7 copilots), HR-Legal (5 copilots), BD (4 copilots), Asset Management (4 copilots)

**What We Build**

- Google Drive Knowledge Base (Hub + 20 Spokes)
- 4 company-wide copilots on Gemini
- Department copilots on ChatGPT (target: all 46 copilots live by end of year)
- XBTO HQ (live MVP router to all copilots)
- Copilot Builder framework (systematic creation process)

**Deliverables**

- Structured knowledge base accessible to all staff
- Live copilots serving multiple departments
- XBTO HQ as unified access point (MVP until Central Agent Hub)

### Q1 2026: Automation & Engineering

**Central Agent Hub Build** (requires Engineering)

- Unified agent interface (single "XBTO AI" entry point)
- Agent orchestration layer (agent-to-agent communication, routing logic)
- RAG infrastructure migration (Hub + Spoke knowledge to vector database on GCP)
- Semantic search across all knowledge; Gemini file limit removed
- Integration layer (Notion, HubSpot, FundOps, HRIS, Gmail, Calendar)
- Authentication and permissions (role-based access, audit trail)

**Workflow Automation**

- Workflow automation engine (triggers, alerts, actions across systems)
- Connect copilots to live data and tools
- Automated actions, not just Q&A

**User Experience**

- Single "XBTO AI" interface replaces XBTO HQ MVP
- Natural language router (e.g., "I need to onboard a client" → CS Onboarding agent)
- Agents can call other agents (e.g., CS agent calls R&C agent for policy check)
- Full workflow console with visibility and audit trail

**Benefits**

- Single unified interface (not 46+ separate copilots)
- Cross-functional reasoning (agents work together)
- Workflow automation (not just Q&A)
- Full auditability and compliance

---

**Last Updated**: 2025-11-08  
**Owner**: MC  
**Status**: Master Reference Document
