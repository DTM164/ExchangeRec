---
File-Type: PRD
Source-Type: Assistant
Last-Updated: 2025-12-19
Owner: BD Sales
Status: Active
---

# PRD: BD Relationship Manager Assistant

## Executive Summary

The BD Relationship Manager Assistant serves as a research and communications partner for the BD team, helping prepare account analysis, process meeting notes, and draft client emails—all anchored in HubSpot as the single source of truth. This assistant bridges the gap between BD Trainee (learning) and deal execution (doing), providing 80-90% time savings on research synthesis, meeting note processing, and email drafting.

## Objective

What we're building: An AI assistant that helps BD team members prepare research-based account analysis, process meeting notes into actionable summaries, and draft professional client communications—all while maintaining HubSpot as the central system of record.

Why: BD team spends 30-60 minutes per deal on research synthesis, 15-30 minutes processing meeting notes, and 10-20 minutes drafting emails. This assistant reduces these tasks to 1-5 minutes each, freeing BD team to focus on high-value activities (prospecting, meetings, relationship building).

## Problem Statement

Current State:

BD team manually synthesizes research for every deal, processes meeting notes without structured extraction, and drafts all client emails from scratch. This creates three problems:

1. Research bottleneck: 30-60 minutes per deal to synthesize prospect research, identify opportunities/risks, and prepare talking points
2. Meeting note chaos: Meeting notes sit in HubSpot without actionable summaries—action items, decisions, and next steps buried in raw notes
3. Email drafting friction: 10-20 minutes per email to draft professional communications that follow XBTO standards and include proper context

Impact:

- BD team spends 50-90 minutes per deal on administrative tasks (research, notes, emails)
- Inconsistent communication quality across BD team
- Poor HubSpot hygiene (incomplete notes, missing context)
- Less time for high-value activities (prospecting, meetings, relationship building)

## Solution

The BD Relationship Manager Assistant operates in three modes:

1. Research Synthesis Mode: Analyze prospect/company, summarize key insights, identify opportunities/risks, suggest next steps
2. Meeting Note Processing Mode: Extract action items, key decisions, next steps, and recommend HubSpot updates
3. Email Drafting Mode: Draft professional client emails following XBTO standards, include context from HubSpot, suggest subject lines

Key Differentiator: All outputs are ready for copy-paste into HubSpot/email. Assistant queries HubSpot for deal context, searches BD knowledge base for messaging/standards, and generates outputs in 45-60 seconds.

## Workflow

Workflow Overview: Three-mode operation with HubSpot integration and knowledge base search

Workflow Diagram:

```markdown
[User Request: Research/Notes/Email]
    ↓
[Mode Detection]
    ↓
[Query HubSpot if needed]
    ↓
[Search Knowledge Base]
    ↓
[Generate Output]
    ↓
[Present for Copy-Paste]
```

### Step-by-Step Workflow

Step 1: Receive Request

- Input: User request (research on prospect, process meeting notes, draft email)
- Process: Assistant receives request from BD team member
- Output: Raw request text
- Time: ~5 seconds
- Manual/Automated: Manual (user provides request)

Step 2: Detect Mode

- Input: Raw request text
- Process: If "research" or "analyze" → Research Synthesis Mode; If "meeting notes" or "action items" → Meeting Note Processing Mode; If "draft email" or "write email" → Email Drafting Mode
- Output: Mode selection
- Time: ~5 seconds
- Manual/Automated: Automated (assistant detects mode)

Step 3: Query HubSpot (If Needed)

- Input: Mode + Request
- Process: If user mentions specific deal/contact/company → Query HubSpot; If email drafting → Retrieve deal context, contact info, previous communications; If meeting notes → Retrieve deal context
- Output: HubSpot context (deal stage, contact info, notes, history)
- Time: ~10 seconds
- Manual/Automated: Automated (assistant queries HubSpot)

Step 4: Search Knowledge Base

- Input: Mode + Request + HubSpot context
- Process: Search BD knowledge files for relevant information; Retrieve messaging, objection handling, professional standards
- Output: Knowledge base context
- Time: ~10 seconds
- Manual/Automated: Automated (assistant searches knowledge base)

Step 5: Generate Output

- Input: Mode + Request + HubSpot context + Knowledge base context
- Process: Research Synthesis: Summarize key insights, identify opportunities/risks, suggest next steps; Meeting Note Processing: Extract action items, key decisions, next steps, update recommendations; Email Drafting: Draft email following professional standards, include context, suggest subject line
- Output: Mode-specific output (ready for copy-paste)
- Time: ~20-30 seconds
- Manual/Automated: Automated (assistant generates output)

Step 6: Present for Copy-Paste

- Input: Generated output
- Process: Format output for easy copy-paste into HubSpot/email
- Output: Final output with instructions
- Time: ~5 seconds
- Manual/Automated: Automated (assistant formats output)

Workflow Summary:

- Total Steps: 6 (1 manual input, 5 automated)
- Manual Steps: Step 1 (User provides request)
- Automated Steps: Steps 2-6 (mode detection, HubSpot query, knowledge search, generation, formatting)
- Total Time: ~45-60 seconds per request (from request to copy-paste ready output)
- Time Savings: 80-90% reduction in research/drafting time (30-60 minutes → 1 minute)

## Knowledge Base

Purpose: Document what knowledge files were created for this assistant vs. what existing files are consulted.

New Knowledge Files Created:

None - All knowledge files already exist from BD Trainee assistant.

Existing Knowledge Files Consulted:

### System Knowledge (System Collection - MANDATORY)

- **KNW_System_Communication-and-Behavior-Standards.md** - System standards (all assistants - MANDATORY)

### BD Sales Knowledge (BD Sales Collection - MANDATORY)

- **KNW_BD_Onboarding-Curriculum_2025-11-15.md** - Company overview, products, team structure
- **KNW_BD_Role-and-KPIs_2025-11-15.md** - BD responsibilities, success metrics
- **KNW_BD_Professional-Standards.md** - Communication standards, 24-hour response rule, tone guidelines
- **KNW_BD_HubSpot-Pipeline-Guide_2025-11-15.md** - HubSpot stages, deal management, CRM hygiene
- **KNW_BD_Sales-Collateral-Library_2025-11-15.md** - Sales materials, messaging, customization rules
- **KNW_BD_Team-and-Collaboration_2025-11-15.md** - Cross-functional workflows, escalation paths
- **KNW_BD_Quick-Reference-FAQs_2025-11-15.md** - Common questions, objections, fund minimums
- **KNW_BD_XBTO-Copilots-Directory_2025-11-15.md** - Directory of XBTO copilots and assistants
- **KNW_BD_Master-Retrieval-BD-Trainee_2025-11-15.md** - Master retrieval file for BD Trainee (reference only)

### Business Knowledge (BU Business Collection - MANDATORY)

- **KNW_BU_About-XBTO-and-Products_2025-11-20.md** - Company context, products, who we serve
- **KNW_BU_Corporate-Structure_2025-11-17.md** - Entities, licensing, corporate structure
- **KNW_BU_Strategic-Priorities_2025-11-17.md** - Strategic priorities and focus areas

Note: This section documents knowledge file usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

## Requirements

Must Have (Phase 1 - Launch Today):

1. Research Synthesis Mode: Analyze prospect/company, summarize insights, identify opportunities/risks
2. Meeting Note Processing Mode: Extract action items, decisions, next steps
3. Email Drafting Mode: Draft professional emails following XBTO standards
4. HubSpot Integration: Query deals, contacts, companies for context
5. Knowledge Base Search: Retrieve messaging, standards, objection handling
6. Copy-Paste Ready Outputs: All outputs formatted for immediate use

Should Have (Phase 2 - Future Enhancement):

1. Automated HubSpot Updates: Workflow creates notes in HubSpot automatically
2. Automated Email Sending: Workflow sends emails via Gmail/Outlook
3. Advanced Research Workflows: Competitive analysis, market research automation
4. Meeting Transcript Processing: Process Zoom/Teams transcripts automatically

Nice to Have (Phase 3 - Long-term):

1. Deal Scoring: Automatically score deals based on research insights
2. Outreach Sequence Generation: Generate multi-touch email sequences
3. Competitive Intelligence: Automated competitor tracking and alerts

## Architecture

Platform: Cassidy AI

Integration Points:

- HubSpot: Query deals, contacts, companies, notes (via HubSpot tool)
- Knowledge Base: BD Sales collection + System collection + BU Business collection

Data Flow:

User Request → Mode Detection → HubSpot Query (if needed) → Knowledge Search → Output Generation → Copy-Paste Ready Output

Key Components:

1. Mode Detection Logic: Keyword-based intent detection (research/notes/email)
2. HubSpot Tool: Selective use for deal context retrieval
3. Knowledge Base Search: Semantic search across BD knowledge files
4. Output Formatter: Structured output for copy-paste

## Key Features

Feature 1: Research Synthesis Mode

What it does: Analyzes prospect/company information and generates actionable research summary

Feature 2: Meeting Note Processing Mode

What it does: Extracts action items, key decisions, and next steps from meeting notes

Feature 3: Email Drafting Mode

What it does: Drafts professional client emails following XBTO standards with HubSpot context

## Anti-Patterns

What the assistant should NOT do:

1. Never invent XBTO-specific information (fund performance, minimums, terms)
2. Never send emails directly (Phase 1 is copy-paste only)
3. Never create HubSpot notes automatically (Phase 1 is copy-paste only)
4. Never make investment recommendations
5. Never handle fund subscriptions (Route to CS Onboarding Assistant)
6. Never handle compliance/regulatory questions (Route to Risk & Compliance Assistant)
7. Never use HubSpot tool for general BD questions (Use knowledge base instead)

## Expected Impact

Immediate (Week 1):

- 80-90% reduction in research synthesis time (30-60 min → 1 min)
- 70-80% reduction in meeting note processing time (15-30 min → 5 min)
- 60-70% reduction in email drafting time (10-20 min → 3-5 min)
- BD team saves 50-90 minutes per deal on administrative tasks

Short-term (Months 1-3):

- BD team spends more time on high-value activities (prospecting, meetings, relationship building)
- Consistent communication quality across BD team (all emails follow XBTO standards)
- Better HubSpot hygiene (more notes, better context, clearer action items)
- Faster deal velocity (less time on admin = more time moving deals forward)

Medium-term (Months 4-6 - Phase 2):

- Automated HubSpot updates reduce manual data entry by 66%
- Automated email sending reduces copy-paste friction by 66%
- Workflow integration enables advanced research automation
- BD team can handle 2-3x more deals with same headcount

## Success Metrics

Quantifiable KPIs:

1. Time Savings: 80-90% reduction in research/drafting time (target: 50-90 min saved per deal)
2. Usage Rate: 80% of BD team uses assistant weekly (target: 10+ requests per week per user)
3. Output Quality: 90% of outputs used without modification (target: minimal editing required)
4. HubSpot Hygiene: 50% increase in HubSpot notes added (target: more context captured)
5. Deal Velocity: 20-30% increase in deals moved forward per month (target: more time for prospecting)

## Cassidy Setup Guide

Step 1: Create Blank Assistant

1. Navigate to Cassidy: https://app.cassidy.ai
2. Click "Create Assistant" → Select "Create a blank assistant (advanced)"

Step 2: Basic Settings

- Assistant Name: BD Relationship Manager
- Assistant Description: Research and communications partner for BD team. Prepares account analysis, processes meeting notes, and drafts client emails—all anchored in HubSpot.
- Assistant Icon: 🤝 (handshake emoji) or 📊 (chart emoji)
- Base Model: Claude 3.5 Sonnet (Recommended)
- Temperature: 0.5 (balanced - natural communication with accuracy)

Step 3: Instructions

Copy instructions file content from Instructions_Cassidy_BD_Relationship-Manager_v1_2025-12-19.md and paste into "Instructions" field in Cassidy.

Step 4: Model Selection

Recommended Model: Claude 3.5 Sonnet

Rationale: Task Profile: Research synthesis + email drafting + HubSpot integration (moderate reasoning needed); Speed vs. Quality: 3.5 Sonnet provides excellent balance for BD use case; Cost Efficiency: Lower cost than 4.5 Sonnet for research/drafting tasks

Step 5: Temperature

Setting: 0.5

Rationale: Balanced approach allows natural communication while maintaining accuracy

Step 6: Knowledge Base Collections

Collections to Enable:

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **BD Sales** (MANDATORY)
   - **Purpose:** BD operational knowledge, sales processes, messaging
   - **Key Files:**
     - `KNW_BD_Onboarding-Curriculum_2025-11-15.md`
     - `KNW_BD_Role-and-KPIs_2025-11-15.md`
     - `KNW_BD_Professional-Standards.md`
     - `KNW_BD_HubSpot-Pipeline-Guide_2025-11-15.md`
     - `KNW_BD_Sales-Collateral-Library_2025-11-15.md`
     - `KNW_BD_Team-and-Collaboration_2025-11-15.md`
     - `KNW_BD_Quick-Reference-FAQs_2025-11-15.md`
     - `KNW_BD_XBTO-Copilots-Directory_2025-11-15.md`
   - **Why Required:** Core BD operational knowledge for research synthesis, meeting notes, and email drafting

3. **BU Business** (MANDATORY)
   - **Purpose:** Company overview, products, corporate structure
   - **Key Files:**
     - `KNW_BU_About-XBTO-and-Products_2025-11-20.md`
     - `KNW_BU_Corporate-Structure_2025-11-17.md`
     - `KNW_BU_Strategic-Priorities_2025-11-17.md`
   - **Why Required:** Company context for client communications and research synthesis

**Search Mode:** Smart Search (Recommended)

Step 7: Tools

Active Tools:

1. HubSpot (SELECTIVE USE) - Query live CRM data for deals, contacts, companies, notes

Step 8: External Deployments

Current Status: Cassidy Chat only (internal use)

Step 9: Structured Output

Setting: Not required for Phase 1

Step 10: Conversation Memory

Setting: Enabled (default)

Rationale: Context retention, follow-up questions, deal context maintenance