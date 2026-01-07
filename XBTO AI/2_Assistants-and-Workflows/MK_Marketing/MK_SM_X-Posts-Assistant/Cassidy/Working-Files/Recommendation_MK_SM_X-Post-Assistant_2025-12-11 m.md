# Recommendation_MK_SM_X-Post-Assistant_2025-12-11.md

Last edited: December 12, 2025 1:13 PM
Last edited by: Daniela Di Noi

```markdown
**File-Type**: Working-Doc

**Source-Type**: Recommendation

**Last-Updated**: 2025-12-11

**Owner**: Marketing (Daniela Di Noi / David Dos Santos)

**Status**: Final

---

## X Post Assistant: Holistic Recommendation

**Date:** 2025-12-11  
**Task:** Create X (Twitter) Post Assistant for XBTO Marketing  
**Status:** Recommendation for Validation

---

### Executive Summary

**What:** Social Media X Post Assistant that turns approved inputs (bullets, transcripts, briefs) into XBTO-grade X (Twitter) posts (1-3 variants) optimized for X's format and audience while maintaining XBTO's institutional voice and compliance standards.

**Why:** X/Twitter requires different content patterns than LinkedIn—shorter, punchier, more conversational, with different engagement mechanics (threads, quote tweets, replies). Adapting the proven LinkedIn Posts Assistant formula to X will enable consistent, on-brand X presence while reducing drafting time by 60-70%.

**Impact:** 60-70% reduction in drafting time, 100% brand compliance, consistent X presence across all content types (market updates, announcements, thought leadership, recruitment), real-time market commentary capability.

---

### Analysis

**Current State:**
- No systematic X presence: XBTO lacks consistent X posting strategy
- Ad hoc ChatGPT usage: Same issues as LinkedIn (re-explaining context, inconsistent quality, compliance risk)
- X requires different patterns than LinkedIn: 280 character limit, real-time posting, data-first hooks, minimal hashtags, ticker symbols
- Missing opportunity to leverage X for real-time market commentary and institutional thought leadership

**Strengths to Build Upon:**
- Proven LinkedIn Posts Assistant structure (archetypes, input modes, self-QA checklist)
- Existing XBTO tone of voice framework (approachable, optimistic, expert)
- Strong brand messaging and compliance guardrails

**Gaps:**
- 
```

```markdown
No X-specific content archetypes or patterns
- No X character limit handling (280 standard, 4,000 Premium, thread structure)
- No X-specific engagement mechanics (threads, quote tweets, hashtag strategy)

**Successful X Account Analysis:**

Based on analysis of three successful institutional crypto X accounts:

1. **The Kobeissi Letter (@KobeissiLetter) - 1.1M followers**
   - "BREAKING:" hook creates urgency
   - Data-first approach (hard numbers in first line)
   - Ticker symbols ($ORCL, $NVDA, $BTC) for discoverability
   - Thread structure for analysis (5-10 tweets, no numbering)
   - Visual data (charts/graphs with every major post)
   - Real-time commentary (posts within minutes of events)

2. **Kalshi (@Kalshi) - 257K followers**
   - "JUST IN:" hook for breaking news
   - Ultra-short posts (single sentence, 50-150 chars)
   - Probability data ("50% chance of [event]")
   - High frequency (every 1-2 hours)
   - No hashtags (clean, news-wire style)

3. **Deribit (@DeribitOfficial) - 71K followers**
   - Technical alerts ("⚠️ Options Expiry Alert")
   - Options data focus (Put/Call ratio, Max Pain)
   - Educational threads (links to YouTube, insights)
   - Compliance disclaimers when needed

**Key Patterns Identified:**
- Character limits: 280 chars standard (aim 240-260 for readability)
- Hooks: "BREAKING:", "JUST IN:", data-first (hard numbers in first line)
- Ticker symbols: $BTC, $ETH, etc. (MANDATORY for crypto/finance posts)
- Hashtags: 0-2 max (or none) - most successful accounts use ZERO hashtags
- Threads: 5-10 tweets, no numbering (Kobeissi style)
- Visuals: Charts/graphs required for market data posts
- Frequency: Multiple posts per day (3-5 optimal, up to 10+ for breaking news)
- Real-time: Post within minutes of market events

---

### Recommendations

**1. Formula Selection: Formula 2 - Complex Retrieval**

**Rationale:**
- **Large knowledge base:**
```

```markdown
 Will reuse most LinkedIn knowledge files + add X-specific patterns
- **Complex routing:** Needs to handle multiple content types (single posts, threads, quote tweets)
- **Pattern matching:** Requires archetype mapping similar to LinkedIn but adapted for X format

**2. Baseline Assistant: LinkedIn Posts Assistant**

**Why:**
- Proven structure (input modes, archetypes, self-QA checklist, compliance guardrails)
- Similar workflow (bullets → archetype → variants → QA)
- Reusable knowledge files (tone, brand, company context)

**Adaptations for X:**
- **Character limits:** 280 characters (standard), 4,000 characters (Premium), thread structure
- **Tone:** More conversational, punchier, real-time (while maintaining institutional voice)
- **Format:** Single posts, threads (2-10 tweets), quote tweets
- **Engagement:** Different hashtag strategy (1-3 vs. 3-7 on LinkedIn), @mentions, thread hooks
- **Ticker symbols:** $BTC, $ETH (MANDATORY for crypto/finance posts)
- **Real-time capability:** Web Search tool HIGHLY RECOMMENDED for breaking news

**3. Platform: Cassidy**

**Confirmed:** Cassidy platform with Claude 4.5 Sonnet (same as LinkedIn for creative + compliance balance)

---

### Architecture

**Type:** Complex Retrieval (Formula 2)

**Components:**
1. **Input Recognition:** Mode A (bullets) vs. Mode B (insight summary)
2. **Format Detection:** Single post vs. Thread vs. Quote tweet
3. **Archetype Mapping:** Adapt LinkedIn archetypes for X format
4. **Character Limit Handling:** 280 standard, 4,000 Premium, thread structure
5. **Self-QA Checklist:** Hook, length, brand, tone, compliance (adapted for X)

**Integration Points:**
- MK Marketing knowledge collection (tone, messaging, archetypes)
- BU Business knowledge collection (company context, products)
- System knowledge collection (standards, compliance)

---

### Workflow

**Workflow Diagram:**

```
[User Input: Bul
```

```markdown
lets or Insight Summary]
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
[Add Hashtags + @Mentions]
    ↓
[Self-QA Checklist]
    ↓
[Final Output: Ready for Review]
```

**Step-by-Step Workflow:**

**Step 1: Identify Format & Archetype** (~1 min, automated)
- Input: User request (bullets, insight summary, or "suggest posts")
- Process: Identify format (single post, thread, quote tweet) + archetype (Market Update, Announcement, Thought Leadership, etc.)
- Output: Format + archetype identified

**Step 2: Confirm Inputs** (~1 min, semi-automated)
- Input: User input + format + archetype
- Process: Recognize Mode A (bullets) vs. Mode B (insight summary), restate idea, ask for missing essentials
- Output: Confirmed inputs

**Step 3: Draft Posts** (~5-10 min, automated)
- Input: Confirmed inputs + format + archetype
- Process: Generate 1-3 variants, vary angle (story vs. data vs. takeaway), apply X-specific patterns
- Output: 1-3 post variants (labeled Option A/B/C)

**Step 4: Apply Character Limits + Thread Structure** (~2 min, automated)
- Input: Drafted posts
- Process: Ensure 280 character limit (standard) or structure as thread (if longer), apply thread hooks
- Output: Posts with proper character limits or thread structure

**Step 5: Add Hashtags + @Mentions** (~1 min, automated)
- Input: Posts with character limits
- Process: Add 1-3 hashtags (X best practice), add @mentions if relevant
- Output: Posts with hashtags + @mentions

**Step 6: Self-QA Checklist** (~1 min, automated)
- Input: Complete posts
- Process: Run checklist (hook, length, brand, tone, compliance, character count)
- Output: Quality-validated posts

**Step 7: Iterate** (~2-3 min, manual - if needed)
- Input: User feedback
- Process: R
```

```markdown
evise based on feedback
- Output: Revised post variant

**Total Time:** ~10-15 minutes per post (same as LinkedIn)

---

### Knowledge Base

**New Knowledge Files to Create:**

1. **`KNW_MK_SM_Master-Retrieval-X-Post-Assistant_2025-12-11.md`**
   - Purpose: Routing logic, hub priority, guardrails for X posts
   - Adapted from LinkedIn Master Retrieval file

2. **`KNW_MK_SM_X-Post-Archetypes-and-Examples_2025-12-11.md`**
   - Purpose: X-specific post archetypes, structures, hooks, examples
   - Adapted from LinkedIn Archetypes file
   - Content: Breaking News, Market Data Drop, Thread Analysis, Probability/Prediction, Technical Alert, Educational Thread, Company Announcement

3. **`KNW_MK_SM_X-Post-Format-and-Best-Practices_2025-12-11.md`**
   - Purpose: X-specific formatting rules, character limits, thread structure, hashtag strategy
   - Content: 280 character limit, 4,000 Premium limit, thread hooks, @mention strategy, hashtag best practices (1-3 tags), ticker symbols ($BTC, $ETH)

**Existing Knowledge Files to Consult:**

- `KNW_System_Communication-and-Behavior-Standards.md` - System standards (all assistants)
- `KNW_System_Regulatory-Compliance-Essentials_2025-12-02.md` - Regulatory compliance (MANDATORY for all assistants)
- `KNW_BU_About-XBTO-and-Products.md` - Company context (all assistants)
- `KNW_MK_Tone-of-Voice.md` - XBTO voice framework (existing)
- `KNW_MK_Messaging-Framework.md` - Company boilerplates, key messages (existing)
- `KNW_MK_Social-Media-Content-System-and-Waterfall.md` - Matt Gray principles, input modes (existing)

---

### X-Specific Archetypes (Based on Successful Accounts)

**1. Breaking News Archetype (Kobeissi/Kalshi style)**
- Hook: "BREAKING:" or "JUST IN:" + [data point or event]
- Context: 1-2 sentences with hard numbers
- Ticker symbols: $BTC, $ETH, etc.
- Hashtags: 0-2 max (or none)
- Visual: Chart/graph if available
- Character
```

```markdown
 limit: 240-260 characters

**Example:**
> BREAKING: Bitcoin falls below $90,000, now down over -5%, as levered long liquidations resume. $250 million worth of levered longs have been liquidated over the last 4 hours. $BTC

**2. Market Data Drop Archetype (Kobeissi style)**
- Hook: Hard number + context (no "BREAKING:" needed)
- Body: 2-3 sentences with data breakdown
- Ticker symbols: MANDATORY ($BTC, $ETH, etc.)
- Hashtags: 0-2 max (or none)
- Visual: Chart/graph REQUIRED
- Character limit: 240-280 characters

**Example:**
> China's official gold reserves rose +30,000 troy ounces in November to a record 2,305 tonnes. This marks their 13th consecutive monthly purchase. As a result, China's gold reserves are now up to a record $311 billion. This represents 9.3% of the country's total reserves.

**3. Thread Analysis Archetype (Kobeissi style)**
- Tweet 1 (Hook): "The [Topic] situation:" or "[Topic] breakdown:"
- Tweet 2-3 (Context): Background, setup, why it matters
- Tweet 4-7 (Analysis): Data, breakdown, implications
- Tweet 8-10 (Takeaway): Conclusion, forward-looking statement
- No thread numbering (Kobeissi style)
- Ticker symbols: Throughout thread where relevant
- Hashtags: 0-2 max on final tweet (or none)

**4. Probability/Prediction Archetype (Kalshi style)**
- Hook: "X% chance of [event]" or "[Probability statement]"
- Format: Single sentence (ultra-short)
- Ticker symbols: If relevant
- Hashtags: 0-2 max (or none)
- Character limit: 50-150 characters

**Example:**
> JUST IN: 50% chance Elon Musk becomes a trillionaire in 2026

**5. Technical Alert Archetype (Deribit style)**
- Hook: "⚠️ Options Expiry Alert" or "📊 Market Update"
- Body: Technical data (Put/Call ratio, Max Pain, Open Interest)
- Ticker symbols: MANDATORY ($BTC, $ETH)
- Hashtags: 0-2 max (or none)
- Visual: Chart/graph REQUIRED

**6. Educational Thread Archetype (Deribit style)**
- Tweet 1 (Ho
```

```markdown
ok): Question or concept name
- Tweet 2-3 (Explanation): Plain language breakdown
- Tweet 4-5 (Implications): Why it matters, practical applications
- Tweet 6 (CTA): Link to full article/video

**7. Company Announcement Archetype (All three use)**
- Hook: "ANNOUNCEMENT:" or direct statement
- Body: 2-4 sentences with key details
- Gratitude: Optional (brief, 1 line max - rare on X)
- Ticker symbols: If relevant
- Hashtags: 0-2 max (or none)
- Visual: Product image or graphic

---

### Expected Impact

**Immediate (Week 1):**
- 60-70% reduction in X post drafting time (30-45 min → 10-15 min per post)
- 100% brand compliance (automatic guardrails, self-QA checklist)
- Consistent quality across all X content types

**Short-term (Months 1-3):**
- Consistent X posting cadence (daily market updates, real-time commentary)
- Improved engagement rates (X-optimized hooks and thread structure)
- Reduced iteration cycles (1-2 turns vs. 5-10 turns in ChatGPT)

**Medium-term (Months 4-6):**
- Multi-platform content strategy (LinkedIn + X coordinated)
- Performance feedback loop (analytics integration)
- Thread automation (multi-tweet thread generation)

---

### Success Metrics

**Efficiency:**
- Drafting time: 30-45 min → 10-15 min per post (60-70% reduction)
- Iteration cycles: 5-10 turns → 1-2 turns (80% reduction)

**Quality:**
- 100% brand compliance (automatic guardrails)
- Consistent posting cadence (daily vs. ad hoc)

**Impact:**
- Engagement rate improvement (track vs. baseline)
- Follower growth rate
- Reduced cognitive load on Marketing

---

### Key Differences: X vs. LinkedIn

| **Aspect** | **LinkedIn** | **X (Twitter)** |
|------------|--------------|-----------------|
| **Length** | 6-16 lines | 1-3 sentences (240-260 chars) |
| **Hooks** | "Market Pulse \|", "Education:" | "BREAKING:", "JUST IN:", Data-first |
| **Hashtags** | 3-7 hashtags | 0-2 hashtags (use ticke
```

```markdown
r symbols instead) |
| **Tone** | Reflective, educational | Real-time, punchy, data-first |
| **Gratitude** | Mandatory for announcements | Rare/optional |
| **Emojis** | Series only (📊, 🎤) | Minimal (⚠️ for alerts) |
| **Threads** | Rare | Common (5-10 tweets) |
| **Frequency** | 1-3x per week | Multiple per day |
| **Visuals** | Optional | Required for data posts |
| **Ticker Symbols** | Not used | Required ($BTC, $ETH) |

---

### Next Steps

1. **Approve Recommendation** - Review and approve this recommendation
2. **Create Instructions File** - Build complete instructions file based on this recommendation
3. **Create Knowledge Files** - Create 3 new X-specific knowledge files
4. **Create PRD** - Document complete requirements and setup guide
5. **Deploy to Cassidy** - Follow setup guide to create assistant
6. **Test** - Test with sample X posts
7. **Deploy to Marketing** - Grant access to Marketing team

---

**Recommendation Status:** Ready for approval and implementation

**Estimated Time to Deploy:** 2-3 hours (following systematic workflow)

**Risk Level:** Low (proven LinkedIn structure adapted for X format)

---

**Last Updated:** 2025-12-11

```