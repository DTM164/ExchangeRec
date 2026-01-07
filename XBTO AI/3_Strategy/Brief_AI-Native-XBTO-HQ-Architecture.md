---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-07
Owner: MC
---

# AI-Native XBTO HQ Architecture

**Version**: 3.1  
**Status**: Approved for Implementation  
**Audience**: XBTO Leadership + Engineering Team (Central Agent Hub)

---

## Vision: The XBTO AI Operating Model

**Build an AI-native operating model that makes XBTO faster, leaner, and more compliant — by design.**

Most companies treat AI as a tool, not a system. They layer AI on top of legacy processes, creating faster manual work — not smarter workflows. The result: pockets of wins, but no scalable change.

**XBTO's approach is different.**

We're systematically capturing institutional knowledge, codifying it into copilots, and automating workflows across every function. This isn't about AI-assisted work. It's about building **AI-executed operations** where knowledge, execution, and compliance are systematic and scalable.

**Four Building Blocks of AI-Native Operations**

Every organization has four categories of knowledge and workflows that must be rethought in an AI-native way:

**1. Company-Wide Knowledge & Guidance**
Must-know information that sets expectations for all staff: company mission/values, how we work, policies, benefits, brand standards, compliance frameworks. **Delivered via**: 4 company-wide copilots (Gemini) — Brand, About XBTO, People & Benefits, Risk & Compliance.

**2. Departmental Workflows & Tasks**
Core tasks and recurring workflows specific to each function: client onboarding (CS), content creation (Marketing), DDQ drafting (Legal), launch new strategies (Asset Management) etc. **Delivered via**: Specialized department copilots (ChatGPT) — one or more per department based on function needs.

**3. Departmental New Hire Induction & Training**
Systematic onboarding for each department: fundamentals, tools, processes, best practices. **Delivered via**: [Department] Trainee Copilot (mandatory for all 20 departments) — ensures every new hire gets instant access to institutional knowledge from day 1.

**4. Individual & Team Productivity**
Workflow automation for personal and team efficiency: task management, project tracking, cross-functional coordination, automated briefings. **Delivered via**: Next Actions Copilot (individual), AI Project Manager Copilot (team) — both with API integrations (Notion, Gmail, Calendar, etc.).

**Three Principles**:
1. **Solve core operational pain points** — automate manual, compliance-heavy work that slows scale
2. **Codify expertise once, reuse everywhere** — shared copilots and knowledge bases standardize how work gets done
3. **Build AI fluency** — enable every team member to confidently work with AI

**The path**: Knowledge → Copilot → Automation → Unified Access

---

## What We've Learned: The Foundation

After several months of exploration and implementation, we've proven the model works.

**What's live**: From CS Onboarding & Subscription to Client Servicing, the entire Marketing function is on copilots, Risk & Compliance is now fully codified, and XBTO HQ is being redeployed in an AI-native environment.

**The impact**: Where we've properly deployed AI, we've cut staff and reduced resource needs. Marketing/Design has been reduced by half yet output has increased. CS can now operate with 0.5 FTE vs. 1 FTE under pressure to hire more. Tool costs dropped 10× ($30K → $2-3K annually).

**The acceleration**: We now have formulas across all copilot types. We can deploy focused, reliable copilots at 10× speed compared to what we've done until now. What took weeks now takes days.

**The core insight**: The real issue isn't AI adoption — it's workflow design. How data is captured, structured, executed, and accessed determines whether AI creates scalable change or just faster manual work.

**What works**:
- Capture data systematically — record workflows, SOPs, and decisions to build institutional knowledge
- Codify knowledge into structured, reusable bases — zero knowledge loss
- Deploy copilots that guide daily execution directly within existing tools and processes
- Automate workflows through APIs and connected systems
- Unify access — provide a shared Copilot Console for visibility, auditability, and collaboration

**The XBTO transformation**:

**From**: Knowledge scattered across people and documents. High-friction, slow execution. Compliance depends on human follow-through.

**To**: Institutional knowledge codified in copilots and Knowledge Bases (consistent, searchable, reusable). Visualized, connected workflows with copilots driving execution across systems. Embedded compliance — processes are systematic, predictable, and fully auditable by design.

**Result**: Access information instantly, reduce dependencies, accelerate onboarding. Eliminate steps, shorten turnaround, scale without headcount. Build regulatory confidence, reach operational trust, maintain continuous audit readiness.

---

## Copilot Framework: Three Proven Formulas

We've built three copilot formulas that cover any use case. Each formula is optimized for specific data types and deployment speed.

**1. Light Retrieval Copilot**
- **Use case**: Small knowledge bases (5-10 files), simple Q&A, brand materials, FAQs
- **Example**: Brand Copilot (messaging, visuals, assets)
- **Platform**: Gemini (10-file limit, free for all staff)
- **Deployment**: Hours to days
- **Key feature**: Verbatim retrieval, minimal complexity

**2. Large Retrieval Copilot**
- **Use case**: Complex knowledge bases (50-200+ files), multi-step workflows, jurisdictional rules, compliance
- **Example**: CS Onboarding Copilot (90+ files, 40+ steps, multiple entities/jurisdictions)
- **Platform**: ChatGPT (no file limits, supports complex routing)
- **Deployment**: Days to weeks
- **Key feature**: Master retrieval file with hierarchical routing, verbatim-only policy content

**3. Action-Based Copilot**
- **Use case**: Workflow automation, API integrations, task management, data manipulation
- **Example**: Next Actions Copilot (Notion, Gmail, Calendar APIs)
- **Platform**: ChatGPT (API support required)
- **Deployment**: Weeks (includes API setup and testing)
- **Key feature**: Automated actions, not just Q&A

**The advantage**: We can ingest any data type, establish the right formula, and deploy a focused, reliable copilot very fast. No custom engineering required — just systematic knowledge capture, formula selection, and deployment.

---

## Core Architecture: Hub & Spoke

**Architecture**: Hub & Spoke model — company-wide knowledge (Hub) feeds 4 core copilots available to all staff via Gemini, department-specific knowledge (Spokes) feeds specialized copilots across all 20 departments via ChatGPT, all accessible via a redesigned AI-native XBTO HQ.

**Current State**:
- 5 copilots live (Brand, CS Onboarding, CS Servicing, Next Actions, Risk & Compliance)
- Proven in Client Services (2× faster onboarding)
- Proven in Marketing (2× output, 10× cheaper, team size cut by half)
- RAG POC live on GCP (CS)
- Copilot Builder framework operational (80× faster copilot creation)

**What This Achieves**:
- **Faster**: Execution speed doubled through AI-powered workflows and automation
- **Leaner**: Reduced tool cost and headcount (e.g., Marketing 2× output with 1.5 FTE vs. 3 FTE)
- **More Compliant**: Workflows become systematic, predictable, and regulator-ready by design

---

### **Hub (Company-Wide Knowledge)**

Central knowledge base covering:
- About XBTO (mission, values, business lines, offices, team)
- Brand (messaging, visuals, bios, assets, tone)
- People & Benefits (handbooks, policies, onboarding, IT)
- Risk & Compliance (policies, SOPs, frameworks)

**Feeds**: 4 company-wide copilots (**Gemini** — free for all staff, 10-file limit per copilot)

---

### **Spokes (Department-Specific Knowledge)**

Department knowledge bases covering all 20 XBTO departments. **Every department requires a Trainee Copilot** for systematic onboarding.

**Platform**: **ChatGPT** (no file limits, supports API integrations)

**Departments** (20 total):
1. Executive Team
2. Asset Management
3. Capital Markets
4. XBTO Hub - Product
5. Eng - XTS
6. Eng - Rust
7. Eng - MOBO / Alva / Oracles
8. Eng - XBTO Hub
9. Eng - Cybersecurity
10. Eng - Infra
11. BD & CS
12. Marketing
13. Design & UX
14. Finance
15. FinOps
16. Business Analytics
17. HR / People
18. Legal
19. Compliance
20. Risk

**In-Scope Copilots** (examples — this scales to all departments):

**Client Services** (2 copilots — LIVE)
- CS Trainee Copilot
- CS Onboarding Copilot (LIVE)
- CS Client Servicing Copilot (LIVE)

**Marketing** (7 copilots — PIPELINE)
- Marketing Trainee Copilot
- Social Copilot
- Copywriter Copilot
- Wire Copilot
- SEO Copilot
- Product Marketing Copilot
- PR / Newsjacking Copilot

**HR-Legal** (5 copilots — PIPELINE)
- HR Trainee Copilot
- Hiring Copilot
- New Hire Onboarding Copilot
- Benefits Management Copilot
- HR Country-Specific Copilot (US / UK / FR / BDA / UAE)

**BD** (4 copilots — PIPELINE)
- BD Trainee Copilot
- Sales Development Copilot
- Relationship Manager Copilot
- Fact Sheets Copilot

**XBTO Hub** (1 copilot — PIPELINE)
- Product Trainee Copilot

**Asset Management** (4 copilots — PIPELINE)
- AM Trainee Copilot
- IMA Builder Copilot
- DDQ Copilot
- New Strategy Copilot

**Leadership / Productivity** (2 copilots — 1 LIVE)
- Next Actions Copilot (LIVE) — Individual productivity (Notion, Gmail, Calendar)
- AI Project Manager Copilot (PIPELINE) — Team productivity (project tracking, cross-functional coordination, workflow automation)

**Note**: This architecture scales to all 20 departments. Each department will have:
- [Department] Trainee Copilot (mandatory)
- Additional specialized copilots based on function-specific needs

---

### **XBTO HQ (The Router — Live MVP)**

Until we launch the Central Agent Hub (Phase 3) connecting all copilots under one unified interface powered by RAG, XBTO HQ serves as the live MVP — a single Notion page that routes people to the right copilot.

**What it is**: An organized directory of AI assistants that provides unified access to all copilots (company-wide and department-specific) in one place.

**What it's not**: A repository of document links. Copilots are the primary interface; documents are secondary.

**Structure**:
- Company-Wide Copilots (Gemini) — top section
- Department Copilots (ChatGPT) — organized by department
- Knowledge Base link — Google Drive access
- Traditional wiki — preserved at bottom

**The connection**: XBTO HQ is the interim solution that demonstrates unified access. When Phase 3 launches, the Central Agent Hub will replace XBTO HQ with a true unified interface — single "XBTO AI" entry point, natural language routing, agent orchestration, and full workflow automation. Until then, XBTO HQ is the live MVP proving the concept.

---

## Knowledge Base Structure (Google Drive)

```
XBTO Knowledge Base (Shared Drive)
│
├── 00_Hub_Company-Wide/
│   ├── About-XBTO/
│   ├── Brand/
│   ├── People-Policies/
│   └── Risk-Compliance/
│
├── 01_Spoke_Executive-Team/
├── 02_Spoke_Asset-Management/
├── 03_Spoke_Capital-Markets/
├── 04_Spoke_XBTO-Hub-Product/
├── 05_Spoke_Eng-XTS/
├── 06_Spoke_Eng-Rust/
├── 07_Spoke_Eng-MOBO-Alva-Oracles/
├── 08_Spoke_Eng-XBTO-Hub/
├── 09_Spoke_Eng-Cybersecurity/
├── 10_Spoke_Eng-Infra/
├── 11_Spoke_BD-CS/
├── 12_Spoke_Marketing/
├── 13_Spoke_Design-UX/
├── 14_Spoke_Finance/
├── 15_Spoke_FinOps/
├── 16_Spoke_Business-Analytics/
├── 17_Spoke_HR-People/
├── 18_Spoke_Legal/
├── 19_Spoke_Compliance/
└── 20_Spoke_Risk/
```

**Key Features**:
- All files live in Google Drive (single source of truth)
- Hub files = company-wide (max 10 per copilot due to Gemini limit)
- Spoke files = department-specific (no limit on ChatGPT)
- Shared links or actual files (both work)
- Version-controlled via Drive history

---

## Phased Approach

**By End of Year (8 Weeks): Foundation Building**

**This Month**: Deploy all 4 company-wide copilots on Gemini (Brand, About XBTO, People & Benefits, Risk & Compliance).

**Next 8 Weeks**: Deploy high-leverage departmental copilots, prioritizing:
- **Department Trainee Copilots** (mandatory for all departments) — systematic onboarding at scale
- **Core workflow copilots** — CS Onboarding & Servicing (already live), Marketing (7 copilots), HR-Legal (5 copilots), BD (4 copilots), Asset Management (4 copilots)

**What We Build**:
- Google Drive Knowledge Base (Hub + 20 Spokes)
- 4 company-wide copilots on Gemini
- Department copilots on ChatGPT (target: all listed copilots live by end of year)
- Redesigned XBTO HQ (live MVP router to all copilots)
- Copilot Builder framework (systematic creation process)

**Deliverables**:
- Structured knowledge base accessible to all staff
- Live copilots serving multiple departments
- XBTO HQ as unified access point (MVP until Central Agent Hub)

---

**Q1 2026: Automation & Engineering**

**Central Agent Hub Build** (Requires Engineering):
- Unified agent interface (single "XBTO AI" entry point)
- Agent orchestration layer (agent-to-agent communication, routing logic)
- RAG infrastructure migration (Hub + Spoke knowledge to vector database on GCP)
- Remove Gemini 10-file limit, enable semantic search
- Integration layer (Notion, HubSpot, FundOps, HRIS, Gmail, Calendar)
- Authentication and permissions (role-based access, audit trail)

**Workflow Automation**:
- Workflow automation engine (triggers, alerts, actions across systems)
- Connect copilots to live data and tools
- Automated actions, not just Q&A

**User Experience**:
- Single "XBTO AI" interface replaces XBTO HQ MVP
- Natural language router: "I need to onboard a client" → CS Onboarding agent
- Agents can call other agents (e.g., CS agent calls R&C agent for policy check)
- Full workflow console with visibility and audit trail

**Benefits**:
- Single unified interface (not 20+ separate copilots)
- Cross-functional reasoning (agents work together)
- Workflow automation (not just Q&A)
- Full auditability and compliance

---

## Key Principles (SIMPLE, PREDICTABLE, PRODUCT-LIKE)

### **1. SIMPLE**
- **One Drive, clear structure**: Hub (company-wide) + Spokes (departments)
- **One HQ page**: Router to all copilots, no deep nesting
- **One copilot per scope**: Brand, About XBTO, People, R&C (not mega-copilots)
- **One question → one answer**: Natural language interface, no multi-step navigation

### **2. PREDICTABLE**
- **File naming convention**: `Hub_CategoryName_SpecificTopic.md` or `Spoke_Department_SpecificTopic.md`
- **Copilot naming convention**: `[Department] Trainee Copilot` (mandatory), then specialized copilots
- **Folder structure matches copilot structure**: Easy to find knowledge for any copilot
- **Consistent output format**: Every copilot uses same citation style, tone, structure

### **3. PRODUCT-LIKE**
- **Cohesive branding**: All copilots use same visual language (icons, naming, tone)
- **Consistent UX**: Every copilot has same structure (Welcome → What I do → Example queries)
- **Progressive enhancement**: Phase 2 (Gemini) → Phase 3 (RAG + Central Hub) = no breaking changes
- **User-centric**: Built for discovery, not documentation

---

**For detailed implementation steps, see**: [Implementation Roadmap](Implementation-Roadmap_AI-Native-XBTO-HQ.md)

---

**End of Brief**
