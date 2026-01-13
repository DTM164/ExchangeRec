# XBTO AI Initiative Update
## November 2025

---

## Executive Summary

**Status**: Production systems deployed. Development framework operational.

**Live Copilots**: 5 in production (4 announced, 1 in final vetting)
**Framework**: Systematic creation process with proven formulas
**Infrastructure**: Version-controlled workspace with complete documentation

**Key Achievement**: Transitioned from experimental builds to scalable production system.

---

## What We've Built: The Complete Picture

### 1. Production Copilots (Live)

**Brand Copilot**
- **Function**: Retrieval-based brand asset and messaging system
- **Users**: Marketing, Design, All staff
- **Platform**: ChatGPT + Gemini
- **Knowledge Base**: 9 structured files covering messaging, visual identity, tone, assets
- **Impact**: Single source of truth for brand materials, zero manual PDF updates

**CS Onboarding Copilot**
- **Function**: Step-by-step onboarding guidance (Individual + Corporate)
- **Users**: Client Services team
- **Platform**: ChatGPT
- **Knowledge Base**: 90+ files covering jurisdictions, entity types, checklists
- **Impact**: Reduced onboarding errors, faster client processing

**CS Client Servicing Copilot**
- **Function**: Account maintenance, deposits, withdrawals, redemptions
- **Users**: Client Services team
- **Platform**: ChatGPT
- **Knowledge Base**: Structured procedures and escalation protocols
- **Impact**: Faster resolution of routine client queries

**Next Actions Copilot**
- **Function**: Executive workflow management with Notion, Gmail, Calendar integration
- **Users**: Executive team
- **Platform**: ChatGPT
- **Actions**: Notion API, Gmail API, Google Calendar API
- **Impact**: Automated task management and briefing

---

**Risk & Compliance Policies & Procedures Copilot**
- **Function**: Policy, procedure, and framework retrieval system
- **Users**: All staff (compliance, risk, operations, CS)
- **Platform**: ChatGPT (Gemini-ready)
- **Knowledge Base**: 9 comprehensive files covering:
  - Policies (conduct, AML, sanctions, risk, custody, tokens, PEPs)
  - Procedures (onboarding, screening, due diligence, reporting)
  - Process Maps (16 end-to-end workflows)
  - Frameworks (compliance, risk, FinCrime methodologies)
- **Critical Design Principle**: Verbatim-only retrieval (policies are legal documents)
- **Status**: Live, in final vetting with Compliance team
- **Impact**: 24/7 policy access, standardized auditable responses, reduced routine query volume

---

## The System: How We Build Copilots

### Framework Overview

**From**: Ad-hoc ChatGPT experiments
**To**: Systematic, version-controlled production system

**Core Components**:
1. **Formulas** — proven patterns for different copilot types
2. **Workflow** — step-by-step creation process
3. **Templates** — reusable structures and checklists
4. **Version Control** — Git-based workspace with full history

---

### The Four Formulas

**Formula 1: Simple Retrieval-Based**
- **Use Case**: Brand materials, FAQs, simple reference
- **Example**: Brand Copilot
- **Characteristics**: Small knowledge base, verbatim retrieval, no actions

**Formula 2: Complex Retrieval-Based**
- **Use Case**: Multi-step procedures, jurisdictional rules, compliance
- **Example**: CS Onboarding, CS Servicing, Risk & Compliance
- **Characteristics**: Large knowledge base, structured hierarchy, master retrieval file

**Formula 3: Action-Based**
- **Use Case**: Task automation, data manipulation, API integrations
- **Example**: Next Actions Copilot
- **Characteristics**: API schemas, automated workflows, external system integrations

**Formula 4: Hybrid (Retrieval + Actions)**
- **Use Case**: Complex workflows requiring both knowledge retrieval and automation
- **Example**: Future CS copilots with CRM integration
- **Characteristics**: Combined knowledge base and API actions

---

### System-Level Governance

**Three Global Files** (inherited by all copilots):
1. **System Requirements** — behavioral rules, formatting standards, execution principles
2. **Tone of Voice** — brand voice, communication style, sentence structure
3. **Tone Override** — hard enforcement layer that overrides AI defaults

**Result**: Consistent behavior and output quality across all copilots.

---

### Development Workflow

**Phase 0: Knowledge Capture**
- Identify sources
- Categorize content (Hub vs. Spoke)
- Validate accuracy
- Structure for retrieval

**Phase 1: Formula Selection**
- Match use case to formula
- Identify baseline to adapt from
- Plan customizations

**Phase 2: Instructions File**
- Define role and scope
- Set retrieval rules
- Configure output format
- Add system dependencies

**Phase 3: Knowledge Base**
- Create structured knowledge files
- Add metadata tags
- Build master retrieval file (if complex)
- Include system-level files

**Phase 4: Schemas (Action-Based Only)**
- Design API interactions
- Configure authentication
- Test endpoints

**Phase 5: Testing & Validation**
- Run benchmark prompts
- Check for failure modes
- Validate source citations

**Phase 6: Deployment**
- Follow deployment checklist
- Upload to ChatGPT/Gemini
- Verify functionality

---

## Key Architectural Decisions

### 1. External Links Over Static Files

**Old Approach**: Upload PDF files to copilot knowledge base
**New Approach**: Link to Google Drive, Notion, Google Slides

**Why**:
- Marketing/Compliance updates docs in one place
- Copilot automatically serves latest version
- No manual re-uploads required
- Works on both ChatGPT and Gemini

**Example**: Brand Copilot now links to live Google Slides instead of static PDF brand guidelines.

---

### 2. Version Control for Everything

**Workspace**: `XBTO Copilots` (Git repository)
**Structure**:
```
Main/
├── 00_System-Level/          # Global governance
├── 01_Next Actions Copilot/
├── 02_Brand-Copilot/
├── 03_CS Onboarding Copilot/
├── 04_CS Client Servicing Copilot/
├── 05_Risk & Compliance Copilot/
├── 90_Strategy/              # AI initiative docs
└── 99_Templates/             # Formulas, workflows, checklists
```

**Benefits**:
- Full history of all changes
- Easy rollback if needed
- Collaboration-ready
- Audit trail for compliance

---

### 3. Formulas as Starting Points, Not Templates

**Philosophy**: Every copilot has unique requirements. Formulas provide proven patterns, but customization is expected.

**In Practice**:
- Start with the closest formula
- Adapt routing logic as needed
- Customize output formats
- Extend beyond baseline when required

**Result**: Faster creation without sacrificing quality or flexibility.

---

## Knowledge We've Built

### Development Know-How

1. **Formula Library** — 4 proven patterns with detailed specs
2. **Creation Workflow** — systematic 7-phase process
3. **Master Retrieval Architecture** — routing logic for complex copilots
4. **Metadata System** — file tagging for AI indexing control
5. **Deployment Checklists** — validation and testing protocols
6. **Cross-Platform Strategy** — ChatGPT + Gemini deployment patterns

### Institutional Knowledge Captured

**Brand Knowledge Base** — 9 files
- Messaging framework, tone of voice, visual identity, executive bios
- Links to all brand assets and templates

**CS Knowledge Base** — 90+ files
- Onboarding checklists (Individual, Corporate)
- Account maintenance procedures
- Entity-specific rules (Stablehouse, XBTO ME, XBTO International)
- Jurisdictional requirements (BMA, FSRA, ADGM)

**Risk & Compliance Knowledge Base** — 9 comprehensive files
- 13 policies (AML, sanctions, KYC, PAD, Travel Rule, custody, tokens, PEPs, risk management)
- 8 SOPs (onboarding, screening, EDD, monitoring, SAR filing, third-party oversight)
- 16 process maps (workflows, escalation paths, control checkpoints)
- 8 frameworks (compliance, risk, FinCrime methodologies, token due diligence)

---

## Platform: ChatGPT vs. Gemini

### Current State

**ChatGPT**:
- All 4 production copilots deployed
- Strong retrieval accuracy
- Supports actions (API integrations)
- Generates clickable file links

**Gemini**:
- Brand Copilot deployed (pilot)
- Free for all staff (Google Workspace)
- Cannot generate clickable links (workaround: provide plain text URLs)
- More explicit instructions required

### Strategy

**Primary Platform**: ChatGPT (Team/Enterprise)
- More mature action support
- Better retrieval consistency
- Superior developer experience

**Secondary Platform**: Gemini
- Simple retrieval-based copilots only
- Company-wide access (Google Workspace)
- Good for broad brand/policy reference

---

## Impact: What This Enables

### For The Business

**Speed**:
- CS queries resolved in seconds vs. minutes/hours
- Brand materials accessible instantly
- Compliance questions answered 24/7

**Quality**:
- Consistent, policy-aligned answers
- Reduced interpretation errors
- Traceable to source documents

**Scalability**:
- Systematic copilot creation (days, not weeks)
- Proven formulas reduce development risk
- Version control enables collaboration

**Cost Efficiency**:
- Reduced dependency on specialists for routine queries
- Self-service for common questions
- Institutional knowledge accessible to all

---

### For Teams

**Client Services**:
- Faster onboarding and servicing
- Reduced errors from manual checklist interpretation
- Consistent handling across team members

**Marketing & Design**:
- Self-service brand asset access
- No more "where's the logo?" Slack messages
- Always-current brand materials

**Compliance & Risk**:
- 24/7 policy reference for all staff
- Reduced routine query volume
- Standardized, auditable responses

**Leadership**:
- Workflow automation (Next Actions)
- Visibility into common questions and confusion points
- Data for process improvement

---

## Metrics: Development Velocity

### October → November Progress

**Copilots Created**: 1 (Risk & Compliance — live, in final vetting)
**Copilots Upgraded**: 2 (Brand, Next Actions)
**Time to Build R&C Copilot**: ~4 hours (down from ~2 weeks in June)
**Development Velocity Improvement**: 80× faster copilot creation

**Framework Improvements**:
- Created systematic workflow (7 phases)
- Documented 4 formulas with examples
- Built template library (8 reusable documents)
- Established deployment checklists

**Knowledge Captured**:
- Brand: 9 files
- CS: 90+ files
- Risk & Compliance: 9 comprehensive files
- Total: ~100,000 words of institutional knowledge codified

---

## Next Steps

### Immediate (Next 2 Weeks)

1. **Complete Risk & Compliance Rollout**
   - Finalize vetting with Compliance team
   - Announce to all staff
   - Measure adoption and impact

2. **Measure Impact Across All Copilots**
   - Track query volume and types
   - Collect user feedback
   - Identify knowledge base gaps

3. **Start Next Pipeline Copilots**
   - Begin knowledge capture for next priority copilot
   - Apply proven workflow

---

### Short-Term (Next 1-3 Months)

**Marketing & Front Office (from October roadmap):**

| Department         | Copilot                       | Purpose                                             | Outcome                                   |
| ------------------ | ----------------------------- | --------------------------------------------------- | ----------------------------------------- |
| Marketing          | **PR/Newsjacking Copilot**    | Draft PR pitches tied to market news                | Quicker turnaround, leaner ops            |
| Marketing          | **Product Marketing Copilot** | Monitor competitors and summarize positioning       | Real-time insights, less manual research  |
| BD                 | **Fact Sheets Copilot**       | Auto-create commentaries and fund sheets            | Faster delivery, fewer resources          |
| Asset Mgmt / Legal | **IMA Builder Copilot**       | Codify legal reviews, pre-populate terms            | Quicker drafting, standardized compliance |

**Scaling Firm-Wide (from October roadmap):**

| Department        | Copilot                           | Purpose                                             | Outcome                                 |
| ----------------- | --------------------------------- | --------------------------------------------------- | --------------------------------------- |
| Legal / FinOps    | **DDQ Copilot**                   | Train on past DDQs to fast-track new ones           | Faster turnaround, consistent output    |
| HR / People Ops   | **Employee Handbook Copilot**     | Instant HR and location-specific answers            | Faster support, consistent guidance     |
| HR / People Ops   | **HR–Legal Copilot**              | Automate onboarding, terminations, vendor reviews   | Fewer manual reviews, legal consistency |

**Infrastructure**:
- Formal training program for copilot creation
- Analytics dashboard for usage tracking
- Regular knowledge base updates

---

### Long-Term (3-6 Months)

**Strategic Goals**:
1. **Capture**: Codify all critical operational knowledge
2. **Codify**: Build copilot for every major function
3. **Automate**: Shift from retrieval to action-based copilots

**Vision**: AI-augmented operations where every team member has instant access to institutional knowledge and automated workflows.

---

## Alignment with AI Operating Model Framework

**Capture → Codify → Automate**

**Capture** (In Progress):
- ✅ Brand knowledge base
- ✅ CS procedures
- ✅ Risk & Compliance policies
- 🔄 Marketing (PR, Product), Legal (DDQ, IMA), HR (handbook, legal)

**Codify** (Active):
- ✅ 5 production copilots live
- ✅ Systematic creation framework (80× faster)
- ✅ Version-controlled workspace
- 🔄 Pipeline: 7 copilots (from October roadmap)

**Automate** (Beginning):
- ✅ Next Actions (workflow automation)
- 🔄 API integrations for CS copilots
- 🔄 Agent-based research and data population

**Current Phase**: Deep in "Codify" with foundations for "Automate" established.

---

## Summary

**What We've Built**:
- 5 production copilots (4 announced, 1 in final vetting)
  - Brand, CS Onboarding, CS Servicing, Next Actions, Risk & Compliance
- Systematic creation framework with proven formulas
- 100,000+ words of institutional knowledge codified
- 80× improvement in copilot creation speed

**How We Build**:
- Version-controlled workspace
- 4 proven formulas (Simple/Complex Retrieval, Action-Based, Hybrid)
- 7-phase creation workflow
- System-level governance for consistency

**What This Enables**:
- Faster queries, higher quality answers
- Self-service access to institutional knowledge
- Scalable copilot creation
- Foundation for workflow automation

**Next**: Deploy Risk & Compliance, measure impact, expand to new functions.

---

**End of Update — November 2025**

