---
Type: ANALYSIS
Purpose: Strategic analysis of what to compile and how to compile it right for Risk & Compliance SME Assistant
Date: 2025-12-15
Status: Draft
---

# ⬥ ANALYSIS: Risk & Compliance SME Assistant Strategy

**Prepared for:** Michael Chauliac  
**Date:** December 15, 2025  
**Purpose:** Determine what's most valuable to compile and how to compile it right to transform Risk & Compliance Assistant into the "go-to SME assistant" for the Risk & Compliance function

---

# ⬥ Executive Summary

**Current State:**
- Risk & Compliance Policies & SOPs Assistant: Narrow scope (policies/SOPs only), routes operational questions away - **KEEP AS-IS**
- ME MLRO Assistant: Knowledge partner pattern (operational context, jurisdiction clarity)
- BD Trainee Copilot: "Go-to assistant" pattern (comprehensive knowledge, multiple modes, expert colleague)
- Head of Compliance handover: Critical operational context, remediation history, team structure, regulatory relationships

**Decision:** Create NEW assistant (separate from Policies & SOPs Assistant) to serve as comprehensive Risk & Compliance SME

**Recommendation:**
Create **NEW Risk & Compliance SME Assistant** (separate from Policies & SOPs Assistant) following BD Trainee pattern:
- **Comprehensive knowledge repository** (policies + operational context + remediation history + team structure)
- **Full RAG access** with prioritized retrieval guides
- **Multiple interaction modes** (Knowledge Navigator, Question Answering, Situational Coaching)
- **Operational context** (who/when/how/why, not just "what the rules say")

**Key Insight:** Head of Compliance role is broader than MLRO - includes risk management, team leadership, regulatory relationships, remediation oversight. Assistant must capture this breadth.

---

# ⬥ What's Most Valuable to Compile

## 1. Operational Context (CRITICAL - Missing from Current Assistant)

**What to Capture:**
- **Team Structure & Expertise:** Alexis (risk), Bobby (Stablehouse compliance), Rami (market making), John (BMA senior rep)
- **Process Owners:** Who does what, when deadlines occur, what systems are used
- **Historical Context:** Why decisions were made, what happened before, regulatory requirements that drove decisions
- **Remediation History:** BMA 2024 findings, remediation measures, closure rationale, evidence
- **Regulatory Relationships:** BMA correspondence tracking (224+ pieces), FSRA correspondence, relationship dynamics
- **System Context:** Manual processes, fragmentation, Stablehouse 2.0 concerns, daily checklists

**Why This Matters:**
- Current assistant only provides "what the rules say" (policies/SOPs)
- Missing "how things actually work" (operational reality)
- Head of Compliance needs both policy knowledge AND operational context
- New Head of Compliance needs to understand remediation history, team structure, regulatory relationships

**Pattern from ME MLRO:** Operational context (who/when/how/why) is critical for knowledge partner assistants.

---

## 2. Comprehensive Knowledge Integration (CRITICAL - Currently Fragmented)

**What to Integrate:**
- **Group-Wide Policies & SOPs:** Existing 9 knowledge files (frameworks, policies, SOPs, process maps)
- **ME-Specific Knowledge:** 8 ME MLRO knowledge files (regulatory framework, operational procedures, systems)
- **BMA-Specific Knowledge:** BMA Code of Practice, Statement of Principles, regulatory requirements
- **Remediation Documentation:** BMA 2024 findings, remediation measures, closure forms, evidence
- **Regulatory Correspondence:** BMA correspondence log (224+ pieces), FSRA correspondence, relationship context
- **Team Structure & Expertise:** Alexis (risk), Bobby (Stablehouse), Rami (market making), John (BMA rep)
- **Operational Procedures:** Daily checklists, transaction monitoring, compliance monitoring, ARCC procedures

**Why This Matters:**
- Current assistant only has group-wide policies (9 files)
- Missing ME-specific operational knowledge (8 files)
- Missing BMA-specific regulatory knowledge (2 files)
- Missing remediation history, regulatory correspondence, team structure
- Head of Compliance needs access to ALL risk & compliance knowledge, not just policies

**Pattern from BD Trainee:** Comprehensive knowledge access enables "go-to assistant" pattern.

---

## 3. Strategic Context (CRITICAL - Missing from Current Assistant)

**What to Capture:**
- **Remediation Journey:** 2024 BMA findings → remediation measures → 2025 status → ongoing challenges
- **Regulatory Relationship Dynamics:** BMA supervision process, enforcement history, FATF 2027 concerns
- **Team Evolution:** Knowledge specialization (Alexis=risk, Bobby=Stablehouse, Rami=market making)
- **System Challenges:** Manual processes, fragmentation, Stablehouse 2.0 rebuild concerns
- **Strategic Priorities:** License graduation (M→F), XCOF compliance framework, third line of defense weakness

**Why This Matters:**
- Current assistant provides policy lookup, not strategic context
- Head of Compliance needs to understand "why we're here" (remediation journey, regulatory dynamics)
- New Head of Compliance needs strategic context to make informed decisions
- Assistant should answer "What's the strategic context for this policy?" not just "What does the policy say?"

**Pattern from Startup Prompt:** Strategic questions lead to better patterns. Assistant should provide strategic context, not just policy retrieval.

---

# ⬥ How to Compile It Right

## Strategy 1: Comprehensive Guide Before Modular (Following ME MLRO Pattern)

**Process:**
1. **Create Comprehensive Guide** → Integrate all knowledge sources:
   - Head of Compliance handover guide (critical documents, remediation history)
   - Simon MC notes (operational context, team structure, regulatory relationships)
   - Existing 9 group-wide knowledge files (policies, SOPs, frameworks)
   - 8 ME-specific knowledge files (operational procedures, systems)
   - 2 BMA-specific knowledge files (regulatory requirements)
   - Remediation documentation (BMA 2024 findings, closure forms, evidence)
   - Regulatory correspondence context (BMA/FSRA relationship dynamics)

2. **Format for Notion** → Apply heading hierarchy rules (bold title → H1 → H2 → H3 → bold)

3. **Slice into Focused Modules** → Create scannable knowledge files:
   - **Group-Wide Policies & SOPs** (existing 9 files - keep as-is)
   - **ME-Specific Operations** (existing 8 files - keep as-is)
   - **BMA Regulatory Requirements** (existing 2 files - keep as-is)
   - **Remediation History** (NEW: BMA 2024 findings, remediation measures, closure rationale)
   - **Regulatory Relationships** (NEW: BMA correspondence, FSRA correspondence, relationship dynamics)
   - **Team Structure & Expertise** (NEW: Alexis=risk, Bobby=Stablehouse, Rami=market making, John=BMA rep)
   - **Operational Context** (NEW: Process owners, deadlines, systems, manual processes, daily checklists)
   - **Strategic Context** (NEW: Remediation journey, regulatory dynamics, strategic priorities)

**Key Insight:** Don't slice too early. Create complete guide that integrates all context, then slice into focused modules. This ensures no context is lost.

**Pattern from ME MLRO:** Comprehensive guide first → Then slice into modules.

---

## Strategy 2: Full RAG Access with Retrieval Guides (Following ME MLRO Pattern)

**Knowledge Base Structure:**
- **PRIMARY:** Group-wide policies & SOPs (9 files) - Most common questions
- **SECONDARY:** ME-specific operations (8 files) - ME jurisdiction questions
- **TERTIARY:** BMA regulatory requirements (2 files) - Bermuda jurisdiction questions
- **QUATERNARY:** Remediation history, regulatory relationships, team structure, operational context, strategic context (NEW files)

**Retrieval Guide Pattern:**
- **Policy Questions:** PRIMARY (group-wide policies) → SECONDARY (ME-specific) → TERTIARY (BMA-specific)
- **Operational Questions:** SECONDARY (ME operations) → PRIMARY (group-wide SOPs) → QUATERNARY (operational context)
- **Strategic Questions:** QUATERNARY (strategic context) → PRIMARY (policies) → SECONDARY (ME operations)
- **Remediation Questions:** QUATERNARY (remediation history) → PRIMARY (policies) → QUATERNARY (regulatory relationships)

**Key Insight:** Retrieval guide helps assistant understand priority, not limit access. RAG automatically retrieves only relevant context.

**Pattern from ME MLRO:** Full RAG access with retrieval guides (primary/secondary/tertiary).

---

## Strategy 3: Multiple Interaction Modes (Following BD Trainee Pattern)

**Mode 1: Knowledge Navigator**
- Help users understand what knowledge exists and where to find it
- Example: "Remediation history is covered in BMA 2024 Remediation file. Want me to summarize or would you prefer to read it first?"

**Mode 2: Question Answering**
- Answer specific questions directly
- Pattern: Lead with answer → Add 1-2 sentences context → Reference source file
- Example: "BMA 2024 findings identified 8 deficiencies. Remediation completed for all 8. *(Source: BMA 2024 Remediation)*"

**Mode 3: Situational Coaching**
- Provide step-by-step guidance for real scenarios
- Pattern: Acknowledge situation → Give immediate next steps → Explain why each matters → Identify when to bring in experts
- Example: "New Head of Compliance needs to review BMA 2024 findings. Here's your 30-60-90 day plan..."

**Key Insight:** Multiple modes enable different use cases (quick lookup, deep dive, strategic guidance).

**Pattern from BD Trainee:** Three core modes (Knowledge Navigator, Question Answering, Situational Coaching).

---

## Strategy 4: Operational Context Integration (Following ME MLRO Pattern)

**What to Include:**
- **Who:** Process owners (Alexis=risk, Bobby=Stablehouse, Rami=market making, John=BMA rep)
- **When:** Deadlines (BMA correspondence, regulatory reporting, compliance monitoring)
- **How:** Systems (QuickSite, Fireblocks, EPRS, FSRA Connect, FIU), manual processes, daily checklists
- **Why:** Historical context (why decisions were made, what happened before, regulatory requirements that drove decisions)

**Format:**
- Use Stepper format (Summary, Checklist, Notes & Gotchas, Sources Consulted)
- Include operational context in "Notes & Gotchas" section
- Provide both "what the rules say" AND "how things actually work"

**Key Insight:** Operational context transforms assistant from policy lookup tool to knowledge partner.

**Pattern from ME MLRO:** Operational context (who/when/how/why) is critical for knowledge partner assistants.

---

# ⬥ Should Risk & Compliance Assistant Be the "Go-To SME Assistant"?

## Recommendation: YES - Create NEW Assistant (Following BD Trainee Pattern)

**Why:**
- **Head of Compliance role is broader than MLRO** - includes risk management, team leadership, regulatory relationships, remediation oversight
- **Policies & SOPs Assistant should stay focused** - narrow scope (policy lookup) is valuable, don't dilute it
- **BD Trainee pattern works** - comprehensive knowledge, multiple modes, expert colleague approach
- **ME MLRO pattern validates** - knowledge partner with operational context is effective
- **Clear separation of concerns** - SME Assistant = go-to expert, Policies Assistant = policy lookup tool

**What This Means:**
- **New Assistant:** Risk & Compliance SME Assistant (comprehensive knowledge, multiple modes, operational context)
- **Existing Assistant Stays:** Risk & Compliance Policies & SOPs Assistant (narrow scope, policy lookup tool) - **NO CHANGES**
- **Clear Separation:** SME Assistant = go-to expert for Head of Compliance, Policies Assistant = policy lookup for employees

**New Assistant Features:**
1. **Comprehensive Knowledge Base:** All RC knowledge files (group-wide + ME-specific + BMA-specific + NEW files: remediation history, regulatory relationships, team structure, operational context, strategic context)
2. **Multiple Interaction Modes:** Knowledge Navigator, Question Answering, Situational Coaching
3. **Operational Context:** Who/when/how/why, not just "what the rules say"
4. **Full RAG Access:** All RC knowledge files with prioritized retrieval guides
5. **Retrieval Guides:** Help assistant understand priority, not limit access

**Pattern from BD Trainee:** "Go-to assistant" pattern works for comprehensive domain knowledge.

---

# ⬥ Knowledge Files to Create

## New Knowledge Files (Based on Handover Guide & Simon MC Notes)

1. **KNW_RC_Remediation-History-BMA-2024_2025-12-15.md**
   - BMA 2024 findings (8 deficiencies)
   - Remediation measures (closure forms, evidence, board approval)
   - 2025 status (ongoing challenges, BMA relationship dynamics)
   - Key documents: BMA 2024 Onsite Report, Remediation Tracker, Closure Forms

2. **KNW_RC_Regulatory-Relationships_2025-12-15.md**
   - BMA correspondence (224+ pieces, tracking system, John as senior rep)
   - FSRA correspondence (tracking system, relationship context)
   - Regulatory relationship dynamics (BMA supervision process, enforcement history, FATF 2027 concerns)
   - Key documents: BMA Correspondence Log, FSRA Correspondence, Relationship Context

3. **KNW_RC_Team-Structure-and-Expertise_2025-12-15.md**
   - Team structure (Alexis=risk, Bobby=Stablehouse, Rami=market making, John=BMA rep)
   - Knowledge specialization (who knows what, who to go to for what)
   - Team evolution (Morgan departure, XCOF compliance framework gap)
   - Key documents: Team structure, expertise matrix, handover notes

4. **KNW_RC_Operational-Context_2025-12-15.md**
   - Process owners (who does what, when deadlines occur)
   - Systems (QuickSite, Fireblocks, EPRS, FSRA Connect, FIU)
   - Manual processes (daily checklists, transaction monitoring, compliance monitoring)
   - System challenges (fragmentation, Stablehouse 2.0 concerns)
   - Key documents: Daily checklists, system documentation, process maps

5. **KNW_RC_Strategic-Context_2025-12-15.md**
   - Remediation journey (2024 findings → remediation → 2025 status)
   - Regulatory relationship dynamics (BMA supervision, enforcement, FATF 2027)
   - Strategic priorities (license graduation M→F, XCOF compliance framework, third line of defense)
   - Key documents: Strategic priorities, regulatory dynamics, remediation journey

**Total New Files:** 5 knowledge files (remediation history, regulatory relationships, team structure, operational context, strategic context)

**Existing Files to Keep:**
- 9 group-wide knowledge files (frameworks, policies, SOPs, process maps)
- 8 ME-specific knowledge files (regulatory framework, operational procedures, systems)
- 2 BMA-specific knowledge files (Code of Practice, Statement of Principles)

**Total Knowledge Files:** 24 files (9 group-wide + 8 ME-specific + 2 BMA-specific + 5 NEW)

---

# ⬥ Implementation Approach

## Phase 1: Comprehensive Guide Creation (Week 1)

**Process:**
1. Read Head of Compliance handover guide → Extract critical documents, remediation history
2. Read Simon MC notes → Extract operational context, team structure, regulatory relationships
3. Read existing 19 knowledge files → Understand current knowledge base
4. Create comprehensive guide → Integrate all sources (handover guide + Simon notes + existing knowledge)
5. Format for Notion → Apply heading hierarchy rules

**Output:** `KNW_RC_Risk-Compliance-Complete-Guide_2025-12-15.md` (comprehensive guide, Working-Files)

---

## Phase 2: Modular Knowledge Files (Week 2)

**Process:**
1. Slice comprehensive guide into 5 focused modules:
   - Remediation History (BMA 2024 findings, remediation measures, closure rationale)
   - Regulatory Relationships (BMA/FSRA correspondence, relationship dynamics)
   - Team Structure & Expertise (Alexis=risk, Bobby=Stablehouse, Rami=market making, John=BMA rep)
   - Operational Context (process owners, deadlines, systems, manual processes)
   - Strategic Context (remediation journey, regulatory dynamics, strategic priorities)

2. Create 5 new knowledge files (following naming convention: `KNW_RC_[Topic]_YYYY-MM-DD.md`)

3. Add to knowledge base (upload to Cassidy RC Risk & Compliance collection)

**Output:** 5 new knowledge files in `1_Knowledge Base/RC_Risk-Compliance/`

---

## Phase 3: Assistant Creation (Week 3)

**Process:**
1. Create Instructions file → Risk & Compliance SME Assistant (new assistant, not transformation)
2. Add interaction modes → Knowledge Navigator, Question Answering, Situational Coaching
3. Set up knowledge base structure → Add retrieval guides (PRIMARY/SECONDARY/TERTIARY/QUATERNARY)
4. Include operational context → Who/when/how/why in responses
5. Create PRD → Document new assistant, knowledge files, interaction modes

**Output:** New Instructions file, new PRD, assistant ready for deployment

---

# ⬥ Key Principles (Following Startup Prompt Patterns)

## 1. Comprehensive Before Modular
- Create complete guide that integrates all context first
- Then slice into focused, scannable modules
- Ensures no context is lost

## 2. Full RAG Access with Retrieval Guides
- Give assistant access to ALL RC knowledge files
- Use retrieval guides to help assistant understand priority
- RAG automatically retrieves only relevant context

## 3. Operational Context Integration
- Include who/when/how/why, not just "what the rules say"
- Provide both policy knowledge AND operational reality
- Transform from policy lookup tool to knowledge partner

## 4. Multiple Interaction Modes
- Knowledge Navigator (what exists, where to find it)
- Question Answering (direct answers with context)
- Situational Coaching (step-by-step guidance for real scenarios)

## 5. Strategic Context
- Answer "why we're here" (remediation journey, regulatory dynamics)
- Provide strategic context, not just policy retrieval
- Help Head of Compliance make informed decisions

---

# ⬥ Success Criteria

**Knowledge Coverage:**
- 100% of RC knowledge domains covered (policies + operational context + remediation history + team structure + strategic context)
- All 24 knowledge files accessible (9 group-wide + 8 ME-specific + 2 BMA-specific + 5 NEW)

**Interaction Modes:**
- Knowledge Navigator: Users can discover what knowledge exists and where to find it
- Question Answering: Users get direct answers with operational context
- Situational Coaching: Users get step-by-step guidance for real scenarios

**Operational Context:**
- All responses include who/when/how/why (not just "what the rules say")
- Process owners, deadlines, systems, manual processes documented
- Historical context (why decisions were made, what happened before)

**Strategic Context:**
- Assistant provides strategic context (remediation journey, regulatory dynamics)
- Head of Compliance can make informed decisions based on complete picture
- New Head of Compliance can understand "why we're here" quickly

---

# ⬥ Next Steps

1. **Approve Strategy** → Confirm approach (comprehensive guide → modular files → assistant transformation)
2. **Create Comprehensive Guide** → Integrate handover guide + Simon notes + existing knowledge
3. **Slice into Modules** → Create 5 new knowledge files (remediation, regulatory relationships, team structure, operational context, strategic context)
4. **Transform Assistant** → Update Instructions, add interaction modes, update knowledge base structure
5. **Test & Iterate** → Validate with Head of Compliance, refine based on feedback

---

**Last Updated:** 2025-12-15

