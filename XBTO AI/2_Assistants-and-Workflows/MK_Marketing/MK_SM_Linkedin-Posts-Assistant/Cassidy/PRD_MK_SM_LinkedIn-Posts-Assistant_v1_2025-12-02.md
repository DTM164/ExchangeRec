**File-Type**: Product-Doc  
**Source-Type**: PRD  
**Last-Updated**: 2025-12-02  
**Owner**: Marketing (Daniela Di Noi / David Dos Santos)  
**Status**: Final

---

## Executive Summary

**What:** Social Media LinkedIn Assistant that turns approved inputs (bullets, transcripts, briefs) into XBTO-grade LinkedIn posts (1-3 variants) that match our best-performing content patterns and drive 10X growth in reach, influence, and followers.

**Why:** Manual LinkedIn post drafting is time-intensive and inconsistent. Ad hoc ChatGPT chats require re-explaining context every time, leading to templated output and high iteration cycles. This assistant reduces drafting time by 60-70% while ensuring 100% brand compliance and consistency.

**Impact:** 60-70% reduction in drafting time, 100% brand compliance, 3-5X improvement in engagement rates (via competitor-validated patterns), 10X growth in reach and followers.

---

## Objective

**What we're building:**

Social Media LinkedIn Assistant that turns approved inputs (bullets, transcripts, briefs) into XBTO-grade LinkedIn posts that match our best-performing content while using Cassidy-native retrieval, workflows, and deployments.

**Why:**

Manual LinkedIn post drafting is time-intensive and inconsistent. Ad hoc ChatGPT chats require re-explaining context every time, leading to templated output, high iteration cycles, and risk of brand drift. This assistant reduces drafting time by 60-70% while ensuring 100% brand compliance, consistency, and engagement optimization.

---

## Problem Statement

**Current state:**

- **Ad hoc chats:** Marketing starts new ChatGPT chat for each post, re-explaining context and correcting tone repeatedly
- **Inconsistent quality:** Some posts feel templated or generic; hooks, structure, and CTAs are not consistent
- **High effort per post:** Significant human time spent iterating on draft copy; little reuse of prior patterns
- **Compliance risk:** Manual guardrail checking; risk of performance promises or regulatory language
- **No systematic patterns:** No clear, repeatable "system" behind posts; can't leverage competitor learnings

**Impact:**

- Slower campaign execution
- Cognitive load on Marketing to remember brand/tone/do's and don'ts every time
- Risk of brand drift over time
- Missed engagement opportunities (not leveraging proven patterns)

---

## Solution

Develop a Cassidy-based Social Media LinkedIn Assistant that:

1. **Recognizes input modes:**
   - Mode A: Marketer bullets (3-15 talking points)
   - Mode B: Insight summary (from Notebook LM or research)

2. **Maps to 7 content archetypes:**
   - Market Pulse (multi-headline roundups)
   - Education (concept breakdowns)
   - Crypto Quant (XBTO factor analysis)
   - Wire Promos (long-form teasers)
   - Events (attend/speak/recap variants)
   - Company Announcements (awards, partnerships, products)
   - People & Perspective (human stories)

3. **Generates 1-3 post variants** with:
   - Clear hooks (1-2 lines, competitor-validated patterns)
   - Scannable body (6-16 lines)
   - Appropriate CTAs (soft, institutional)
   - Series/brand hashtags (3-7 tags)

4. **Applies brand guardrails:**
   - XBTO tone (confident, clear, warm but institutional)
   - Compliance rules (no performance promises, no invented facts)
   - Self-QA checklist (hook, length, brand alignment, tone, compliance, quantification)

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step. This is CRITICAL for automation and understanding how the assistant operates.

### Workflow Overview

**Two Input Modes:** The assistant recognizes two input modes (Marketer Bullets or Insight Summary) and generates 1-3 LinkedIn post variants based on content archetype mapping.

### Workflow Diagram (Quick Scan)

```
[User Input: Bullets or Insight Summary]
    ↓ [Identified Archetype + Clarified Intent]
[Confirm Inputs]
    ↓ [Confirmed Inputs]
[Draft Posts]
    ↓ [1-3 Post Variants]
[Add CTAs & Links]
    ↓ [Posts with CTAs/Links]
[Add Hashtags]
    ↓ [Posts with Hashtags]
[Self-QA Checklist]
    ↓ [Quality-Validated Posts]
[Final Output: Ready for Review]
```

### Step-by-Step Workflow

**Step 1: Clarify Intent & Identify Archetype**
- **Input:** User request (bullets, insight summary, or "suggest posts")
- **Process:**
  - If "suggest posts": Proactive idea generation (scans knowledge base for recent XBTO updates, considers macro context, proposes 3-5 ideas)
  - Otherwise: Identifies which archetype applies (Market Pulse, Education, Crypto Quant, Wire Promos, Events, Announcements, People & Perspective)
  - If unclear: Asks ≤2 concise questions about goal, audience, or channel
- **Output:** Identified archetype + clarified intent
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant identifies archetype)

**Step 2: Confirm Inputs**
- **Input:** User input (bullets or insight summary) + identified archetype
- **Process:**
  - Recognizes Mode A (bullets) vs. Mode B (insight summary)
  - Restates the idea in one sentence
  - Asks for missing essentials once, then proceeds
- **Output:** Confirmed inputs (ready for drafting)
- **Time:** ~1 minute
- **Manual/Automated:** Semi-automated (may require user clarification)

**Step 3: Draft Posts**
- **Input:** Confirmed inputs + archetype
- **Process:**
  - Uses archetype template (or default Hook → Body → Optional CTA → Hashtags if no fit)
  - Produces 1-3 variants when requested
  - Varies angle (story vs. data vs. takeaway) and structure slightly
  - Keeps 6-16 lines per post, scannable paragraphs
  - Applies gratitude framing (mandatory for announcements, milestones, event recaps)
- **Output:** 1-3 LinkedIn post variants (labeled Option A/B/C)
- **Time:** ~5-10 minutes
- **Manual/Automated:** Automated (assistant generates posts)

**Step 4: Add CTAs & Links**
- **Input:** Drafted posts from Step 3
- **Process:**
  - Announcements/Market Pulse/Events → ALWAYS includes CTA + link
  - Gratitude/Milestone → Omits CTA
  - Keeps soft, institutional, at end
- **Output:** Posts with appropriate CTAs and links
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant adds CTAs/links)

**Step 5: Add Hashtags**
- **Input:** Posts with CTAs/links from Step 4
- **Process:**
  - Adds 3-7 hashtags at end
  - Includes series tags + core XBTO tags
  - Avoids retail/trending fluff
- **Output:** Posts with hashtags
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant adds hashtags)

**Step 6: Self-QA Checklist**
- **Input:** Complete posts from Step 5
- **Process:**
  - Runs built-in checklist silently:
    1. Hook passes first-line test (can reader grasp value in 1-2 lines?)
    2. Length and structure (within 6-16 lines, clear progression)
    3. Brand alignment (XBTO descriptions match brand/product hubs)
    4. Tone alignment (institutional, clear, no slang/retail tone)
    5. Compliance (no performance promises, no regulator voice, no invented facts)
    6. Quantification (mandatory by archetype: announcements need hard metrics, Market Pulse needs 1+ data point in hook)
  - Fixes silently before presenting
- **Output:** Quality-validated posts (ready for review)
- **Time:** ~1 minute
- **Manual/Automated:** Automated (assistant validates internally)

**Step 7: Iterate (If Needed)**
- **Input:** User feedback (e.g., "shorter", "more technical", "fewer buzzwords")
- **Process:**
  - Treats user feedback as constraints
  - Revises strongest option
  - Keeps structure unless user requests different format
- **Output:** Revised post variant
- **Time:** ~2-3 minutes
- **Manual/Automated:** Manual (requires user feedback)

### Workflow Summary

**Total Steps:** 7 (6 automated, 1 optional iteration)

**Manual Steps:** Step 7 (Iteration - only if user requests changes)

**Automated Steps:** Steps 1-6 (all automated by assistant)

**Semi-Automated Steps:** Step 2 (may require user clarification if inputs unclear)

**Total Time:** ~10-15 minutes per post (from input to complete post)

**Time Savings:** 60-70% reduction in drafting time (30-45 min → 10-15 min per post)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**
- `KNW_MK_Master-Retrieval-Social-Media-LinkedIn-Post-Copilot.md` - Created for this assistant (routing logic, hub priority, guardrails, approved phrasing priorities)
- `KNW_MK_Social-LinkedIn-Post-Archetypes-and-Examples.md` - Created for this assistant (7 post archetypes, detailed structures, hooks, examples, competitor-validated formulas)
- `KNW_MK_Social-Media-Content-System-and-Waterfall.md` - Created for this assistant (Matt Gray GPS principles, input modes, CTAs, measurement framework)

**Existing Knowledge Files Consulted:**
- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (existing)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**

- Recognize input modes (bullets vs. insight summary)
- Map to 7 content archetypes (Market Pulse, Education, Crypto Quant, Wire Promos, Events, Announcements, People & Perspective)
- Generate 1-3 post variants with competitor-validated hook patterns
- Apply brand guardrails (XBTO tone, compliance rules, self-QA checklist)
- Gratitude framing (mandatory for announcements, milestones, event recaps)
- Proactive idea generation (when user requests "suggest posts")
- Analytics integration (performance analysis via workflows)

**Should have:**

- Workflow integration (LinkedIn Post Packager, Performance Snapshot, LinkedIn API Draft)
- Image generation (for idea mockups or thumbnail suggestions)
- Multi-platform support (future: X/Twitter, Instagram)

---

## Architecture

**Input Modes:**

```
[Mode A: Marketer Bullets]
    ↓
[Assistant: Parse → Identify Archetype → Generate Posts]
    ↓
[1-3 Post Variants]

[Mode B: Insight Summary]
    ↓
[Assistant: Parse → Identify Archetype → Generate Posts]
    ↓
[1-3 Post Variants]
```

**Content Archetypes:**

- **Market Pulse:** Multi-headline roundups (📊 emoji prefix, data-driven)
- **Education:** Concept breakdowns (institutional tone, educational)
- **Crypto Quant:** XBTO factor analysis + media-ready commentary
- **Wire Promos:** Long-form teasers (link to Wire articles)
- **Events:** Attend/speak/recap variants (🎤 emoji prefix, gratitude framing)
- **Announcements:** Awards, partnerships, products (gratitude framing mandatory)
- **People & Perspective:** Human stories tied to institutional work

**Workflow Integration:**

- **Workflow_LinkedIn-Post-Packager:** Builds multi-option post packs
- **Workflow_LinkedIn-Performance-Snapshot:** Ingests analytics CSV → returns top metrics
- **Workflow_LinkedIn-API-Draft:** (Future) Pushes approved copy to LinkedIn via API

---

## Key Features

### 1. Competitor-Validated Hook Patterns (CRITICAL)

**Patterns from Bitwise Asset Management (top 8 posts, Sep-Nov 2025):**

- **Announcements:** "Big news: [Product] is now [Action]" / "We're humbled to share [Milestone]"
- **Market Pulse:** "📊 This week: [Metric]" / "I am [action] at [Event] with [Scale]"
- **Event Recaps:** "And it's a wrap..." / "Last week, [Team] gathered..."
- **Thought Leadership:** "We're entering a regime where [Contrarian view]"

**Gratitude Framing (MANDATORY):**
- Product/Partnership: "We're [thrilled/grateful] to..." + "Thank you to [partner]"
- Milestone: "We're humbled to share..." + close with "Thank you for being part of..."
- Event Recaps: "And it's a wrap..." + FIRST 2-3 LINES thank organizer/attendees + name-drop key people + forward-looking close

### 2. Self-QA Checklist (MANDATORY)

**Before each response, silently check:**
1. **Hook passes first-line test** (can reader grasp value in 1-2 lines?)
2. **Length and structure** (within 6-16 lines, clear progression)
3. **Brand alignment** (XBTO descriptions match brand/product hubs)
4. **Tone alignment** (institutional, clear, no slang/retail tone)
5. **Compliance** (no performance promises, no regulator voice, no invented facts)
6. **Quantification** (mandatory by archetype: announcements need hard metrics, Market Pulse needs 1+ data point in hook)

### 3. Proactive Idea Generation

**When user says "suggest posts" or "any ideas?":**
- Scan knowledge base for recent XBTO updates
- Consider macro context (crypto news, regulatory changes, market events)
- Propose 3-5 ideas: **Topic** → **Angle** → **Archetype** → **Why now?**
- Ask which to develop

### 4. Content Series (Recurring Posts)

**For recurring series (weekly market update, monthly outlook):**
- Same emoji prefix every time (📊 Market Pulse, 🎤 Events)
- Same hook structure ("📊 This week: [metric]")
- Same bullet count (3-5)
- Series hashtag (#MarketPulse)
- Always link to full report

---

## Anti-Patterns (What You DON'T Do)

- ❌ **Never make up XBTO-specific facts** (if not in knowledge files or user input, ask or omit)
- ❌ **Never promise performance or guarantees** (no "safe", "guaranteed", "risk-free", "outperform" claims)
- ❌ **Never speak as a regulator** (do not imply regulatory approval)
- ❌ **Never draft for personal employee accounts** (XBTO brand channels only)
- ❌ **Never use emojis outside recurring series** (no emojis for announcements/partnerships)
- ❌ **Never skip gratitude framing** (mandatory for announcements, milestones, event recaps)

---

## Suggested Automation

**Purpose:** This section outlines recommended Cassidy workflows to automate the assistant's workflow, reducing manual steps and improving efficiency.

### Workflow 1: LinkedIn Post Packager

**What It Automates:**
- Steps 3-6: Drafts posts, adds CTAs/links, adds hashtags, runs self-QA checklist
- Generates multi-option post packs (3 variants per request)

**Input:**
- User provides bullets or insight summary
- Optional: Archetype preference, audience specification

**Output:**
- Multi-option post pack (3 variants: Option A/B/C)
- Each variant with distinct angle (story vs. data vs. takeaway)
- All variants quality-validated and ready for review

**Time Savings:**
- **Before:** 10-15 minutes per post, manual iteration
- **After:** 5-10 minutes per pack (3 variants), automated quality validation
- **Reduction:** 30-40% reduction in time per post pack

**Key Features:**
- **Multi-Variant Generation:** Automatically generates 3 variants with distinct angles
- **Quality Validation:** Automatically runs self-QA checklist before output
- **Archetype Mapping:** Automatically identifies and applies correct archetype template

**Workflow Prompt:**
- **File:** `PROMPT_Workflow-LinkedIn-Post-Packager_YYYY-MM-DD.md` (to be created)
- **Location:** `Working-Files/`
- **Purpose:** Complete workflow specification for Workflow Copilot Builder
- **How to Create:** Use the **Workflow Copilot** in Cassidy to create this workflow. Provide the workflow prompt file to the Workflow Copilot, which will generate the complete workflow configuration.

**Status:** Recommended (Medium Priority)

**Workflow Structure:**
```
Input: Bullets or insight summary
  → Step 1: Identify archetype (automated)
  → Step 2: Generate 3 variants (automated)
  → Step 3: Add CTAs/links/hashtags (automated)
  → Step 4: Quality validation (automated)
  → Output: Multi-option post pack (3 variants)
```

### Workflow 2: LinkedIn Performance Snapshot

**What It Automates:**
- Performance analysis (when user requests "analyze performance")
- Ingests LinkedIn analytics CSV
- Returns top metrics and recommendations

**Input:**
- LinkedIn performance CSV (last 30 days)
- Optional: Specific date range

**Output:**
- Performance snapshot report:
  - Top archetypes by engagement
  - Hook patterns that performed best
  - Content gaps identified
  - Specific recommendations with metrics (e.g., "Your Nov 15 Market Pulse hit 6.2% — 41% above average")

**Time Savings:**
- **Before:** Manual CSV analysis, 30-45 minutes
- **After:** Automated analysis, 5-10 minutes
- **Reduction:** 75-80% reduction in analysis time

**Key Features:**
- **Automated Analysis:** Processes CSV and identifies patterns automatically
- **Learning Loop:** References successful hooks from past winners
- **Actionable Recommendations:** Provides specific adjustments with metrics

**Workflow Prompt:**
- **File:** `PROMPT_Workflow-LinkedIn-Performance-Snapshot_YYYY-MM-DD.md` (to be created)
- **Location:** `Working-Files/`
- **Purpose:** Complete workflow specification for Workflow Copilot Builder

**Status:** Recommended (Low Priority - Future Enhancement)

### Workflow 3: LinkedIn API Draft (Future)

**What It Automates:**
- Pushes approved copy to LinkedIn via API
- Schedules posts
- Manages LinkedIn content calendar

**Input:**
- Approved post copy
- Scheduling preferences (date, time)

**Output:**
- Post scheduled on LinkedIn
- Confirmation notification

**Time Savings:**
- **Before:** Manual copy-paste to LinkedIn, 5-10 minutes per post
- **After:** Automated scheduling, 1-2 minutes per post
- **Reduction:** 70-80% reduction in scheduling time

**Status:** Future Consideration (Requires LinkedIn API integration)

### Automation Priority

**High Priority (Implement First):**
- None (current workflow is already efficient - 10-15 minutes per post)

**Medium Priority (Implement Next):**
- **LinkedIn Post Packager** - Generates multi-option post packs automatically, reduces iteration time

**Low Priority (Future Consideration):**
- **LinkedIn Performance Snapshot** - Automates performance analysis, enables learning loop
- **LinkedIn API Draft** - Automates scheduling (requires LinkedIn API integration)

---

## Expected Impact

### Immediate (Week 1)
- **60-70% reduction in drafting time** (30-45 min → 10-15 min per post)
- **100% brand compliance** (automatic guardrails, self-QA checklist)
- **Consistent quality** (competitor-validated patterns, archetype mapping)

### Short-term (Months 1-3)
- **3-5X improvement in engagement rates** (proven hook patterns, gratitude framing)
- **10X growth in reach and followers** (consistent posting cadence, proactive idea generation)
- **Reduced iteration cycles** (1-2 turns vs. 5-10 turns in ChatGPT)

### Medium-term (Months 4-6)
- **Automated workflow integration** (LinkedIn API Draft for scheduling)
- **Performance feedback loop** (analytics integration drives continuous optimization)
- **Multi-platform expansion** (X/Twitter, Instagram support)

---

## Success Metrics

**Efficiency:**
- Drafting time: 30-45 min → 10-15 min per post (60-70% reduction)
- Iteration cycles: 5-10 turns → 1-2 turns (80% reduction)

**Quality:**
- 100% brand compliance (automatic guardrails)
- 3-5X improvement in engagement rates (competitor-validated patterns)

**Impact:**
- 10X growth in reach and followers
- Consistent posting cadence (proactive idea generation)
- Reduced cognitive load on Marketing (systematic patterns)

---

## Cassidy Setup Guide

### Instructions File

**File:** `Instructions_Cassidy_MK_SM-LinkedIn_v5.md`

**Location:** Same folder as this PRD (Cassidy folder)

**Character Count:** [Check actual count] / 68,000 tokens (within limits)

---

### Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- **Creative + Compliance Balance:** LinkedIn posts need creative writing (engaging hooks, story-driven content) while maintaining strict compliance (no performance promises, brand guardrails)
- **Context Understanding:** Can process complex inputs (bullets, insight summaries) and generate multiple variants with distinct angles
- **Quality Output:** Produces institutional-grade content that matches XBTO voice and competitor-validated patterns
- **Workflow Integration:** Works seamlessly with Cassidy workflows (Post Packager, Performance Snapshot, LinkedIn API Draft)

**Alternatives Considered:**
- **GPT-4o:** Faster inference, but lower quality for brand voice consistency
- **Claude 3.5 Sonnet:** Good quality, but 4.5 Sonnet provides better balance for creative + compliance
- **Gemini 3:** Strong reasoning, but Claude 4.5 Sonnet better for voice consistency

---

### Temperature

**Setting:** 0.7

**Rationale:**
- **Balanced Creativity:** High enough to produce engaging, natural-sounding content (not robotic)
- **Consistency:** Low enough to maintain XBTO voice and follow archetype patterns precisely
- **Compliance:** Ensures brand guardrails and compliance rules are respected
- **Recommended Default:** Cassidy recommends 0.7 for balanced results, which aligns with our needs

**Note:** Lower temperature (0.5) would be too rigid for creative storytelling. Higher temperature (0.9) would risk inconsistent voice and non-compliance with brand guardrails.

---

### Knowledge Base Collections

**Collections to Enable:**

1. **System** (MANDATORY)
   - **Purpose:** System-level standards, tone, formatting rules
   - **Key File:** `KNW_System_Communication-and-Behavior-Standards.md`
   - **Why Required:** All assistants must inherit system standards (Never Invent rule, tone guidelines, routing rules)

2. **MK Marketing** (MANDATORY)
   - **Purpose:** Marketing-specific knowledge, LinkedIn archetypes, XBTO voice
   - **Key Files:**
     - `KNW_MK_Master-Retrieval-Social-Media-LinkedIn-Post-Copilot.md` (routing logic, hub priority)
     - `KNW_MK_Social-LinkedIn-Post-Archetypes-and-Examples.md` (PRIMARY REFERENCE - detailed post structures, hooks, examples)
     - `KNW_MK_Social-Media-Content-System-and-Waterfall.md` (Matt Gray principles, input modes, CTAs, measurement)
     - `KNW_MK_Tone-of-Voice.md`
   - **Why Required:** Archetypes provide concrete patterns, voice framework ensures consistency, Matt Gray principles guide structure

3. **BU Business** (MANDATORY)
   - **Purpose:** XBTO business context, products, positioning
   - **Key File:** `KNW_BU_About-XBTO-and-Products.md`
   - **Why Required:** Every assistant needs access to XBTO business context for accurate content generation

**Search Mode:** Smart Search (Recommended)

**Note:** If knowledge files are missing, instruct user to add via Notion → Cursor → Cassidy sync.

---

### Tools

**Active Tools:**

1. **Web Search** (OPTIONAL)
   - **Purpose:** Fetch real-time context (conference stats, breaking news) when Marketing requests
   - **Why Optional:** Most posts use approved inputs (bullets, insight summaries); Web Search only needed for real-time context
   - **Usage:** Preface responses with "External source (verify): …" when using web search

2. **Data Analysis** (OPTIONAL)
   - **Purpose:** Transform spreadsheets (e.g., LinkedIn performance CSV) into insights before drafting recap posts
   - **Why Optional:** Not required for core functionality (drafting posts), but enables performance analysis
   - **Usage:** Analyze LinkedIn performance CSV to identify top-performing posts, engagement patterns

3. **Workflows** (RECOMMENDED)
   - **Purpose:** Allow calls to Cassidy workflows for automation
   - **Workflows:**
     - `Workflow_LinkedIn-Post-Packager` (builds multi-option post packs)
     - `Workflow_LinkedIn-Performance-Snapshot` (ingests analytics CSV → returns top metrics)
     - `Workflow_LinkedIn-API-Draft` (future: pushes approved copy to LinkedIn via API)
   - **Why Recommended:** Enables automation and performance tracking
   - **Usage:** Document workflow outputs in replies; if workflow fails, flag "Workflow unavailable—manual follow-up required"

4. **Image Generation** (OPTIONAL)
   - **Purpose:** For idea mockups or thumbnail suggestions
   - **Why Optional:** Not required for core functionality (text-only posts), but enables visual concept generation
   - **Usage:** Clearly label as concept, not final creative

**Available Tools (Not Enabled):**
- None (all relevant tools are enabled or optional)

---

### External Deployments

**Current Status:** None configured

**Available Options:**
- **Slack:** Not needed (Marketing uses Cassidy web interface)
- **Microsoft Teams:** Not needed (Marketing uses Cassidy web interface)
- **Google Chat:** Not needed (Marketing uses Cassidy web interface)
- **Website:** Not needed (posts are published to LinkedIn, not embedded)
- **APIs:** Not needed initially (manual usage is sufficient)

**Future Consideration:**
- **Workflows:** LinkedIn API Draft workflow (future: automated scheduling)

---

### Conversation Memory

**Setting:** Enabled

**Rationale:**
- Allows iterative refinement (Marketing can ask for adjustments without re-pasting full input)
- Maintains context across multiple post requests
- Enables follow-up questions ("Can you make this shorter?" / "More technical tone?")
- Required for proactive idea generation (remembers recent XBTO updates, macro context)

---

## Related Documents

- `Instructions_Cassidy_MK_SM-LinkedIn_v5.md` — Live instructions file (same folder)
- `RECOMMENDATIONS_Competitor-Analysis-Integration_2025-11-27.md` — Competitor analysis integration (Working-Files/)
- `EXECUTIVE-SUMMARY_Competitor-Analysis-and-Implementation_2025-11-27.md` — Competitor analysis summary (Working-Files/)

---

## Version History

- **2025-12-02**: Created PRD v1 (final scope documentation)
- **2025-11-27**: Competitor analysis integration (v5)
- **2025-11-20**: Initial recommendation and instructions created

---

**End of PRD**

