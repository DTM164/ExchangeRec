# PRD_MK_SM_X-Post-Assistant_v1_2025-12-11.md

Last edited: December 12, 2025 1:05 PM
Last edited by: Daniela Di Noi

```markdown
**File-Type**: Product-Doc

**Source-Type**: PRD

**Last-Updated**: 2025-12-11

**Owner**: Marketing (Daniela Di Noi / David Dos Santos)

**Status**: Final

---

## Executive Summary

**What:** Social Media X Post Assistant that turns approved inputs (bullets, transcripts, briefs) into XBTO-grade X (Twitter) posts (1-3 variants) optimized for X's format (280 characters or threads) while maintaining XBTO's institutional voice and compliance standards.

**Why:** X/Twitter requires different content patterns than LinkedIn—shorter, punchier, more conversational, real-time posting. Adapting the proven LinkedIn Posts Assistant formula to X will enable consistent, on-brand X presence while reducing drafting time by 60-70%.

**Impact:** 60-70% reduction in drafting time, 100% brand compliance, consistent X presence across all content types (market updates, announcements, thought leadership), real-time market commentary capability.

---

## Objective

**What we're building:**

Social Media X Post Assistant that turns approved inputs (bullets, transcripts, briefs) into XBTO-grade X posts optimized for X's format and audience, based on successful institutional crypto accounts (Kobeissi Letter, Kalshi, Deribit).

**Why:**

X/Twitter requires different content patterns than LinkedIn: 280 character limit, real-time posting, data-first hooks, minimal hashtags, ticker symbols. Manual X post drafting is time-intensive and inconsistent. This assistant reduces drafting time by 60-70% while ensuring 100% brand compliance and X-native formatting.

---

## Problem Statement

**Current state:**
- **No systematic X presence:** XBTO lacks consistent X posting strategy
- **Ad hoc chats:** Marketing uses ChatGPT for occasional X posts, re-explaining context every time
- **Format challenges:** X's 280 character limit requires different approach than LinkedIn
- **Real-time gap:** X rewards real-t
```

```markdown
ime posting (within minutes of events), but manual process too slow
- **Compliance risk:** Manual guardrail checking for short-form content

**Impact:**
- Missed real-time opportunities (breaking news, market events)
- Inconsistent X presence (sporadic posting)
- Risk of brand drift (no systematic patterns)
- Slower execution vs. competitors (Kobeissi, Kalshi post within minutes)

---

## Solution

Develop a Cassidy-based Social Media X Post Assistant that:

1. **Recognizes input modes:**
   - Mode A: Marketer bullets (3-15 talking points)
   - Mode B: Insight summary (from Notebook LM or research)

2. **Determines format:**
   - Single post (280 characters)
   - Thread (5-10 tweets)
   - Quote tweet

3. **Maps to 7 content archetypes:**
   - Breaking News (Kobeissi/Kalshi style)
   - Market Data Drop (Kobeissi style)
   - Thread Analysis (Kobeissi style)
   - Probability/Prediction (Kalshi style)
   - Technical Alert (Deribit style)
   - Educational Thread (Deribit style)
   - Company Announcement (all three use)

4. **Generates 1-3 post variants** with:
   - Data-first hooks (240-260 characters)
   - Ticker symbols ($BTC, $ETH)
   - Minimal hashtags (0-2 max)
   - Thread structure (5-10 tweets if needed)

5. **Applies brand guardrails:**
   - XBTO tone (conversational but institutional)
   - Compliance rules (no performance promises, no invented facts)
   - Self-QA checklist (hook, character count, ticker symbols, tone, compliance)

---

## Workflow

**Purpose:** This section codifies the complete workflow with clear inputs/outputs for each step.

### Workflow Overview

**Two Input Modes + Format Detection:** The assistant recognizes two input modes (Marketer Bullets or Insight Summary), determines format (single post or thread), and generates 1-3 X post variants based on archetype mapping.

### Workflow Diagram (Quick Scan)

```
[User Input: Bullets or Insight Summ
```

```markdown
ary]
    ↓
[Identify Format: Single Post / Thread / Quote Tweet]
    ↓
[Identify Archetype + Clarify Intent]
    ↓
[Confirm Inputs]
    ↓
[Draft Posts (1-3 variants)]
    ↓
[Apply Character Limits + Thread Structure]
    ↓
[Add Ticker Symbols + Hashtags (0-2 max)]
    ↓
[Self-QA Checklist]
    ↓
[Final Output: Ready for Review]
```

### Step-by-Step Workflow

**Step 1: Identify Format & Archetype** (~1 min, automated)
- **Input:** User request (bullets, insight summary, or "suggest posts")
- **Process:**
  - Determine format: Single post (280 chars) or Thread (5-10 tweets)
  - Identify archetype (Breaking News, Market Data Drop, Thread Analysis, etc.)
  - If unclear: Ask ≤2 concise questions about goal, urgency, or data available
- **Output:** Format + archetype identified
- **Time:** ~1 minute
- **Manual/Automated:** Automated

**Step 2: Confirm Inputs** (~1 min, semi-automated)
- **Input:** User input + format + archetype
- **Process:**
  - Recognize Mode A (bullets) vs. Mode B (insight summary)
  - Restate idea in one sentence
  - Ask for missing essentials once, then proceed
- **Output:** Confirmed inputs
- **Time:** ~1 minute
- **Manual/Automated:** Semi-automated (may require user clarification)

**Step 3: Draft Posts** (~5-10 min, automated)
- **Input:** Confirmed inputs + format + archetype
- **Process:**
  - Generate 1-3 variants
  - Vary angle (data vs. context vs. takeaway)
  - Apply X-specific patterns (data-first hooks, punchy tone)
  - Keep single posts 240-260 characters
  - Structure threads 5-10 tweets with clear progression
- **Output:** 1-3 post variants (labeled Option A/B/C)
- **Time:** ~5-10 minutes
- **Manual/Automated:** Automated

**Step 4: Apply Character Limits + Thread Structure** (~2 min, automated)
- **Input:** Drafted posts
- **Process:**
  - Ensure ≤280 characters for single posts (aim 240-260)
  - Structure threads: Hook → Context → An
```

```markdown
alysis → Takeaway
  - No thread numbering (Kobeissi style)
- **Output:** Posts with proper character limits or thread structure
- **Time:** ~2 minutes
- **Manual/Automated:** Automated

**Step 5: Add Ticker Symbols + Hashtags** (~1 min, automated)
- **Input:** Posts with character limits
- **Process:**
  - Add ticker symbols ($BTC, $ETH, etc.) for crypto/finance posts
  - Add 0-2 hashtags (or none) - X best practice
- **Output:** Posts with ticker symbols + minimal hashtags
- **Time:** ~1 minute
- **Manual/Automated:** Automated

**Step 6: Self-QA Checklist** (~1 min, automated)
- **Input:** Complete posts
- **Process:**
  - Run checklist silently:
    1. Hook passes X test (data-first, punchy, grabs attention)
    2. Character count (≤280 for single posts, each tweet ≤280 for threads)
    3. Ticker symbols (crypto/finance posts include $BTC, $ETH)
    4. Hashtags (0-2 max or none)
    5. Brand alignment (XBTO descriptions match brand/product hubs)
    6. Tone alignment (conversational but institutional, punchy, data-driven)
    7. Compliance (no performance promises, no invented facts)
    8. Visual recommendation (market data posts need chart/graph)
  - Fix silently before presenting
- **Output:** Quality-validated posts (ready for review)
- **Time:** ~1 minute
- **Manual/Automated:** Automated

**Step 7: Iterate (If Needed)** (~2-3 min, manual)
- **Input:** User feedback (e.g., "shorter", "more data", "thread format")
- **Process:**
  - Treat feedback as constraints
  - Revise strongest option
  - Keep structure unless user requests different format
- **Output:** Revised post variant
- **Time:** ~2-3 minutes
- **Manual/Automated:** Manual (requires user feedback)

### Workflow Summary

**Total Steps:** 7 (6 automated, 1 optional iteration)

**Manual Steps:** Step 7 (Iteration - only if user requests changes)

**Automated Steps:** Steps 1-6 (all automated by assista
```

```markdown
nt)

**Semi-Automated Steps:** Step 2 (may require user clarification if inputs unclear)

**Total Time:** ~10-15 minutes per post (from input to complete post)

**Time Savings:** 60-70% reduction in drafting time (30-45 min → 10-15 min per post)

---

## Knowledge Base

**Purpose:** Document what knowledge files were created for this assistant vs. what existing files are consulted. This provides traceability (what was created) and reusability (what was reused).

**New Knowledge Files Created:**

- `KNW_MK_SM_Master-Retrieval-X-Post-Assistant_2025-12-11.md` - Created for this assistant (routing logic, hub priority, guardrails for X posts)
- `KNW_MK_SM_X-Post-Archetypes-and-Examples_2025-12-11.md` - Created for this assistant (7 X-specific archetypes, structures, hooks, examples from Kobeissi Letter, Kalshi, Deribit)
- `KNW_MK_SM_X-Post-Format-and-Best-Practices_2025-12-11.md` - Created for this assistant (character limits, thread structure, ticker symbols, hashtag strategy, visual recommendations)

**Existing Knowledge Files Consulted:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance (MANDATORY for all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (adapted for X: more conversational, punchier)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)
- `KNW_MK_Social-Media-Content-System-and-Waterfall.md` - Matt Gray principles, input modes (existing)

**Note:** This section documents knowledge file creation/usage. For configuration details (which collections to enable), see Cassidy Setup Guide section.

---

## Requirements

**Must have:**
- Recognize input modes (bullets vs. insight summary)
- Determine format (single post vs.
```

```markdown
 thread vs. quote tweet)
- Map to 7 content archetypes (Breaking News, Market Data Drop, Thread Analysis, Probability/Prediction, Technical Alert, Educational Thread, Company Announcement)
- Generate 1-3 post variants with X-optimized patterns (data-first hooks, 240-260 chars)
- Apply X format rules (280 character limit, ticker symbols, 0-2 hashtags, thread structure)
- Apply brand guardrails (XBTO tone adapted for X, compliance rules, self-QA checklist)
- Real-time capability (web search for breaking news)

**Should have:**
- Workflow integration (X Post Packager, Performance Snapshot)
- Visual recommendations (chart/graph for data posts)
- Multi-format support (single post, thread, quote tweet)

---

## Architecture

**Type:** Complex Retrieval (Formula 2)

**Input Modes:**

```
[Mode A: Marketer Bullets]
    ↓
[Assistant: Parse → Determine Format → Identify Archetype → Generate Posts]
    ↓
[1-3 Post Variants]

[Mode B: Insight Summary]
    ↓
[Assistant: Parse → Determine Format → Identify Archetype → Generate Posts]
    ↓
[1-3 Post Variants]
```

**Content Archetypes:**

- **Breaking News:** Urgent market news, real-time updates ("BREAKING:", "JUST IN:")
- **Market Data Drop:** Data-first posts with hard numbers (Kobeissi style)
- **Thread Analysis:** 5-10 tweet threads for deeper analysis (Kobeissi style)
- **Probability/Prediction:** Prediction market data, probability statements (Kalshi style)
- **Technical Alert:** Options expiry, technical analysis (Deribit style)
- **Educational Thread:** Concept breakdowns, explainers (Deribit style)
- **Company Announcement:** Awards, partnerships, products (all three use)

**Format Types:**

- **Single Post:** 280 characters max (aim 240-260)
- **Thread:** 5-10 tweets, no numbering
- **Quote Tweet:** Add XBTO perspective to existing tweet

---

## Key Features

### 1. X-Specific Archetypes (Based on Successful Accounts)

```

```markdown
**Patterns from Kobeissi Letter (1.1M followers):**
- "BREAKING:" hook for urgent news
- Data-first approach (hard numbers in first line)
- Ticker symbols ($ORCL, $NVDA, $BTC)
- Thread structure for analysis (5-10 tweets, no numbering)
- Visual data (charts/graphs with every major post)

**Patterns from Kalshi (257K followers):**
- "JUST IN:" hook for breaking news
- Ultra-short posts (single sentence, 50-150 chars)
- Probability data ("50% chance of [event]")
- High frequency (every 1-2 hours)
- No hashtags (clean, news-wire style)

**Patterns from Deribit (71K followers):**
- Technical alerts ("⚠️ Options Expiry Alert")
- Options data focus (Put/Call ratio, Max Pain)
- Educational threads (links to YouTube, insights)
- Compliance disclaimers when needed

### 2. Character Limit Handling (CRITICAL)

**Standard posts:** 280 characters max (aim 240-260)

**Thread structure:** 5-10 tweets max
- Hook tweet (data-first, punchy)
- Context (1-2 tweets)
- Analysis (3-5 tweets)
- Takeaway (1 tweet)
- No thread numbering (Kobeissi style)

### 3. Ticker Symbol Strategy (MANDATORY)

**Always use for crypto/finance posts:**
- $BTC (Bitcoin), $ETH (Ethereum), $SOL (Solana), $XRP (Ripple)
- $ORCL (Oracle), $NVDA (Nvidia), $MSFT (Microsoft)

**Why:** Increases discoverability, standard practice for institutional accounts.

### 4. Minimal Hashtag Strategy (0-2 Max)

**Best practice:** 0 hashtags (use ticker symbols instead)

**XBTO approach:** 0-2 hashtags max (or none), use ticker symbols for discoverability.

### 5. Self-QA Checklist (MANDATORY)

**Before each response, silently check:**
1. Hook passes X test (data-first, punchy, grabs attention)
2. Character count (≤280 for single posts, aim 240-260)
3. Ticker symbols (crypto/finance posts include $BTC, $ETH)
4. Hashtags (0-2 max or none)
5. Brand alignment (XBTO descriptions match brand/product hubs)
6. Tone alignment (conversatio
```

```markdown
nal but institutional, punchy, data-driven)
7. Compliance (no performance promises, no invented facts)
8. Visual recommendation (market data posts need chart/graph)

---

## Expected Impact

### Immediate (Week 1)

- **60-70% reduction in X post drafting time** (30-45 min → 10-15 min per post)
- **100% brand compliance** (automatic guardrails, self-QA checklist)
- **Consistent X presence** (daily posting capability)
- **X-native formatting** (280 character limit, ticker symbols, minimal hashtags)

### Short-term (Months 1-3)

- **Real-time market commentary** (post within minutes of events)
- **Improved engagement rates** (X-optimized hooks, data-first approach)
- **Follower growth** (consistent posting cadence, high-quality content)
- **Reduced iteration cycles** (1-2 turns vs. 5-10 turns in ChatGPT)

### Medium-term (Months 4-6)

- **Multi-platform content strategy** (LinkedIn + X coordinated)
- **Performance feedback loop** (analytics integration)
- **Thread automation** (multi-tweet thread generation)
- **Real-time alerts** (automated posting for market events)

---

## Success Metrics

**Efficiency:**
- Drafting time: 30-45 min → 10-15 min per post (60-70% reduction)
- Iteration cycles: 5-10 turns → 1-2 turns (80% reduction)
- Posting frequency: Ad hoc → 3-5 posts per day (consistent presence)

**Quality:**
- 100% brand compliance (automatic guardrails)
- 100% X format compliance (280 chars, ticker symbols, minimal hashtags)
- Consistent posting cadence (daily vs. sporadic)

**Impact:**
- Engagement rate improvement (track vs. baseline)
- Follower growth rate (track monthly)
- Real-time posting capability (within 5-15 minutes of events)
- Reduced cognitive load on Marketing

---

## Cassidy Setup Guide

### Step 1: Create Blank Assistant (Advanced)

- In Cassidy, click "Create a blank Assistant (Advanced)"
- This bypasses templates and goes directly to setup

###
```

```markdown
 Step 2: Basic Settings

**Assistant Icon:** Customize (X/Twitter logo or XBTO logo)

**Assistant Name:** X Post Assistant

**Assistant Description:**
> Social Media X Post Assistant that turns approved inputs into XBTO-grade X (Twitter) posts optimized for X's format (280 characters or threads) while maintaining XBTO's institutional voice and compliance standards.

**Base Model:** Claude 4.5 Sonnet

**Advanced Model Settings:**
- **Temperature:** 0.7 (balanced creativity)

### Step 3: Instructions

**Copy-paste complete instructions file:**
- File: `Instructions_Cassidy_MK_SM_X-Post-Assistant_v1_2025-12-11.md`
- Character count: ~8,500 characters (well within limits)

### Step 4: Fine Tune Your Assistant

**Answer 5 dynamic questions:**

1. **Regulatory considerations?**
   - Yes. XBTO operates under BMA and FSRA oversight. No performance promises, no "safe/guaranteed" wording. Flag sensitive posts for compliance review.

2. **What tone should the assistant use?**
   - Conversational but institutional, punchy, data-driven. More casual than LinkedIn but still professional. Follow XBTO brand voice (Approachable, Optimistic, Expert) adapted for X.

3. **What metrics does XBTO prioritize?**
   - Engagement rate, follower growth rate, real-time posting capability (within 5-15 minutes), posting frequency (3-5 posts per day), brand compliance (100%).

4. **What unique challenges does XBTO face?**
   - X's 280 character limit requires different approach. Real-time posting (within minutes) is critical. Balancing conversational tone with institutional credibility. Compliance for short-form content.

5. **What target audience?**
   - Institutional investors, C-levels, KOLs, Web3 experts, crypto traders, financial professionals. X audience expects real-time, data-driven market commentary.

### Step 5: Choose Knowledge Base Sources

**Collections to Enable:**

1. **System** (MAND
```

```markdown
ATORY)
   - `KNW_System_Communication-and-Behavior-Standards.md`
   - `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` (MANDATORY)

2. **MK Marketing** (MANDATORY)
   - `KNW_MK_SM_Master-Retrieval-X-Post-Assistant_2025-12-11.md`
   - `KNW_MK_SM_X-Post-Archetypes-and-Examples_2025-12-11.md` (PRIMARY)
   - `KNW_MK_SM_X-Post-Format-and-Best-Practices_2025-12-11.md`
   - `KNW_MK_Tone-of-Voice.md`
   - `KNW_MK_Social-Media-Content-System-and-Waterfall.md`

3. **BU Business** (MANDATORY)
   - `KNW_BU_About-XBTO-and-Products.md`

**Search Mode:** Smart Search (Recommended)

### Step 6: Set Your Assistant's Abilities (Tools)

**Active Tools:**

1. **Web Search** (HIGHLY RECOMMENDED)
   - For real-time market data, breaking news, crypto events

2. **Data Analysis** (OPTIONAL)
   - For X performance CSV analysis

3. **Workflows** (OPTIONAL - Future)
   - `Workflow_X-Post-Packager`
   - `Workflow_X-Performance-Snapshot`

4. **Image Generation** (OPTIONAL)
   - For chart mockups

### Step 7: Choose a Folder and Set Assistant Permissions

**Choose Folder:**
- **Team:** Marketing

**Set Permissions:**
- **Who can access:** Marketing team

### Step 8: Review & Permissions

**Review all settings:**
- Business Context: X Post Assistant for Marketing ✓
- Knowledge Base: System, MK Marketing, BU Business ✓
- Tools: Web Search (HIGHLY RECOMMENDED) ✓
- Permissions: Marketing team ✓

**Click "Continue" to complete setup**

---

## Model Selection

**Model:** Claude 4.5 Sonnet

**Rationale:**
- Creative + Compliance Balance
- Context Understanding
- Quality Output
- Character Limit Handling
- Real-Time Capability

**Temperature:** 0.7 (balanced creativity)

---

## Validation Checklist

**Before deployment, validate:**

✅ Instructions file: Complete, all sections present  
✅ Knowledge files: 3 new files created, formatted correctly  
✅ PRD: All sections present, knowledge base do
```

```markdown
cumented  
✅ Character count: Instructions file ≤24K tokens  
✅ Naming convention: All files follow standard naming  
✅ Date suffix: All files include 2025-12-11  
✅ System Dependencies: Included in instructions  
✅ Regulatory Compliance: Documented in PRD  

---

## Deployment Steps

1. **Create folder structure:**
   - `XBTO AI/2_Assistants-and-Agents/MK/X-Post-Assistant/`

2. **Save Instructions file:**
   - `Instructions_Cassidy_MK_SM_X-Post-Assistant_v1_2025-12-11.md`

3. **Save Knowledge files:**
   - `KNW_MK_SM_Master-Retrieval-X-Post-Assistant_2025-12-11.md`
   - `KNW_MK_SM_X-Post-Archetypes-and-Examples_2025-12-11.md`
   - `KNW_MK_SM_X-Post-Format-and-Best-Practices_2025-12-11.md`

4. **Save PRD:**
   - `PRD_MK_SM_X-Post-Assistant_v1_2025-12-11.md`

5. **Sync to Cassidy:**
   - Notion → Cursor → Cassidy sync

6. **Create assistant in Cassidy:**
   - Follow Cassidy Setup Guide (Steps 1-8)

7. **Test assistant:**
   - Test with sample scenarios

8. **Deploy:**
   - Grant access to Marketing team

---

**Last Updated:** 2025-12-11

```