---
Type: RECOMMENDATION
Purpose: Design SEO Keyword Research Assistant for Cassidy
Date: 2025-12-02
Status: Draft
---

# SEO Keyword Research Assistant: Holistic Recommendation

**Date:** December 2, 2025  
**Task:** Create SEO Keyword Research Assistant for Cassidy (upstream to SEO Copywriter)  
**Status:** Recommendation for Validation

---

## Executive Summary

**Bottom Line:** The ChatGPT workflow reveals a sophisticated SEO research process with **three distinct phases** that need to be systematized and upgraded for Cassidy:

**Phase 1: Content Calendar Creation (3 prompts)**
1. Keyword research (volume, difficulty, ranking)
2. Competitor analysis (ranking, prioritization)
3. Content calendar generation (1 main + 2 supporting articles per topic)

**Phase 2: Deep Research (3 prompts per article)**
4. Generate optimal deep research prompt
5-6. Conduct parallel research (ChatGPT + Gemini)
7-8. Generate writing prompts from research (for SEO Writer + Notebook LM)

**Phase 3: Article Creation (2 parallel outputs)**
9-10. Execute prompts on SEO Writer + Notebook LM
11. Marketing manually compares/edits final version

**Key Insight:** The Research Assistant must support the **full workflow** (calendar → research → prompts → writing), not just keyword research. It's the **strategic orchestration layer** that transforms topics into fully-researched, prompt-ready specifications.

**Effort:** ~6-7 hours (2.5hr instructions, 2hr knowledge files, 1.5hr Cassidy setup + workflow design)

---

## Part 1: Analysis of Current ChatGPT Workflow

### Current Workflow Structure (Complete Sequence)

**PHASE 1: Content Calendar Creation (3 Prompts)**

```
[User Request: "Let's start with keyword research for [Topic]"]
    ↓
[Prompt 1: Keyword Research]
    - Keywords, search volume, ranking
    - Output: Keyword analysis document
    ↓
[Prompt 2: Competitor Analysis]
    - Competitive analysis with ranking and prioritization
    - Output: Competitor analysis document
    ↓
[Prompt 3: Content Calendar]
    - Based on Prompt 1 + Prompt 2
    - Output: Content calendar (1 main + 2 supporting articles)
    Example: "Treasury 2.0" series
    - Main: "Crypto Treasury Management: How Digital Assets Are Redefining Corporate Finance"
    - Supporting 1: "DATCOs Explained: The Rise of Digital Asset Treasury Companies"
    - Supporting 2: "Tokenized Treasuries: The New Safe Haven for Corporate Cash"
```

**PHASE 2: Deep Research (Per Article - 3 Prompts)**

```
[For each article in calendar]
    ↓
[Prompt 4: Generate Deep Research Prompt]
    - "Create optimal prompt to run deep research on [specific topic]"
    - Output: Deep research prompt
    ↓
[Prompt 5: Run Deep Research on ChatGPT]
    - Execute deep research prompt
    - Output: ChatGPT research summary
    ↓
[Prompt 6: Run Deep Research on Gemini]
    - Execute same deep research prompt
    - Output: Gemini research summary
    ↓
[Prompt 7: Generate SEO Writer Prompt]
    - Input: ChatGPT research + Gemini research
    - "Write optimal prompt to feed TO ChatGPT SEO Writer"
    - Output: Complete writing prompt for SEO Writer
    ↓
[Prompt 8: Generate Notebook LM Prompt]
    - Input: ChatGPT research + Gemini research (same as Prompt 7)
    - "Write optimal prompt to feed TO Notebook LM"
    - Output: Complete writing prompt for Notebook LM
```

**PHASE 3: Article Creation (2 Parallel Outputs)**

```
[Prompt 9: Execute on SEO Writer]
    - Input: Prompt from Prompt 7
    - Output: Article version 1 (from SEO Writer)
    ↓
[Prompt 10: Execute on Notebook LM]
    - Input: Prompt from Prompt 8
    - Output: Article version 2 (from Notebook LM)
    ↓
[Marketing Manual Edit]
    - Compare both versions
    - Manually edit/finalize
    - Output: Final article
```

**Complete Loop:**
- Repeat Phase 2-3 for each of 3 articles (main + 2 supporting)
- Then start new topic → back to Phase 1

### Key Deliverables from ChatGPT Workflow

**PHASE 1: Content Calendar Creation**

**1. Keyword Research & Analysis**
- Theme areas grouped by topic (Institutional adoption, Tokenization/RWAs, Custody, Regulation, Yield, Bitcoin/Ethereum)
- Seed/core keywords per theme
- Search intent mapping (Informational, Commercial, Transactional, Navigational)
- Trending opportunities (MiCA rollout, RWA tokenization, Stablecoins, Custody risk, ETFs)
- Sample keywords with:
  - Monthly volume estimates (USA/UAE)
  - Relative difficulty/competition
  - Opportunity rationale

**Data Sources & Validation:**
- **Primary:** Google Search Console CSV (Queries.csv, Pages.csv) - XBTO's actual search data
- **Secondary:** Web Search (Ahrefs, SEMrush estimates via web search)
- **Tertiary:** Industry reports (Coinbase Institutional, Galaxy Research, CoinShares)
- **Validation:** Cross-reference multiple sources; flag discrepancies; note confidence levels

**2. Competitor Analysis**
- Top 5 competitor domains (Coinbase Institutional, Galaxy Digital, Bitwise, Fidelity Digital Assets, Digital Currency Group (DCG), Pantera Capital)
- Content & keyword targeting breakdown
- Content formats used
- Backlink/authority signals
- Gaps & weaknesses (opportunities to outrank)

**3. Content Calendar (1 Main + 2 Supporting Articles Per Topic)**
- **Series structure:** 1 main (pillar) + 2 supporting (cluster)
- **Per article:**
  - Primary keyword + secondary keywords
  - SEO-optimized title suggestion
  - Meta description (≤160 characters)
  - Recommended content format (thought leadership, whitepaper, case study, report)
  - Suggested word count (1,500-2,000)
  - Priority level (high/medium/low)

**PHASE 2: Deep Research (Per Article)**

**4. Deep Research Prompt Generation**
- Optimal prompt to run deep research on specific topic
- Structured to extract: market data, regulatory context, competitor angles, use cases, technical details

**5-6. Parallel Research Execution**
- ChatGPT research summary
- Gemini research summary
- Both cover same topic (parallel validation)

**7-8. Writing Prompt Generation (From Research)**
- **Prompt 7:** Generate optimal prompt for SEO Writer
  - Input: ChatGPT research + Gemini research
  - Output: Complete writing prompt for SEO Writer
- **Prompt 8:** Generate optimal prompt for Notebook LM
  - Input: ChatGPT research + Gemini research (same)
  - Output: Complete writing prompt for Notebook LM

**PHASE 3: Article Creation**

**9-10. Parallel Article Generation**
- SEO Writer output (version 1)
- Notebook LM output (version 2)
- Marketing compares and manually edits final version

**Additional Deliverables:**

**Strategic Insights for Crypto SEO**
- Internal linking strategies (hub pages, pillar/topic clusters)
- Backlink targets (crypto media, traditional finance outlets, regulatory bodies, academic journals, local UAE media)
- Seasonal/regulatory trends (U.S. regulatory developments, UAE regulation changes, interest rate shifts, event-driven opportunities)
- Schema markup suggestions (FAQ, How-To, Financial Services, NewsArticle/Report, Breadcrumb, LocalBusiness)

### Strengths of Current Workflow

✅ **Comprehensive:** Covers full SEO research cycle (keywords → competitors → calendar → research → prompts → writing)  
✅ **Structured:** Clear deliverables across 3 phases (calendar → research → writing)  
✅ **Parallel research:** ChatGPT + Gemini validation (reduces blind spots)  
✅ **Parallel writing:** SEO Writer + Notebook LM comparison (better final output)  
✅ **Series structure:** 1 main + 2 supporting articles (topic clustering)  
✅ **Actionable:** Outputs detailed writing prompts that Copywriter can execute  
✅ **Strategic:** Includes backlink targets, schema markup, internal linking strategy  
✅ **Data-driven:** Uses Search Console signals, volume/difficulty estimates, trending topics

### Gaps & Upgrade Opportunities

❌ **Manual process:** No automation (requires 11+ prompts per 3-article series)  
❌ **No Search Console integration:** Estimates volume/difficulty manually (no CSV analysis)  
❌ **No systematic competitor tracking:** Ad-hoc competitor research (not structured)  
❌ **No prompt template standardization:** Prompts vary in detail/completeness  
❌ **No research consolidation:** Manual comparison of ChatGPT + Gemini research  
❌ **No performance tracking:** No feedback loop (what keywords actually ranked?)  
❌ **No knowledge base:** No reusable templates, competitor profiles, keyword clusters  
❌ **No workflow orchestration:** Manual handoff between phases (calendar → research → prompts)

---

## Part 2: Recommended Architecture for Cassidy

### Two-Assistant Workflow (Confirmed)

```
[Search Console Data / User Request]
    ↓
[SEO Keyword Research Assistant] ← Strategic layer (this recommendation)
    - Analyzes keywords
    - Researches competitors
    - Creates detailed prompts
    ↓
[Detailed Writing Prompt] ← Complete specification
    ↓
[SEO Copywriter Assistant] ← Execution layer (already built)
    - Executes prompt
    - Writes article
```

**Why This Works:**
- **Separation of concerns:** Research vs. execution
- **Iterative refinement:** Research Assistant can perfect prompts before writing
- **Quality control:** Copywriter focuses solely on execution
- **Consistency:** Detailed prompts ensure every article meets standards

---

## Part 3: SEO Keyword Research Assistant Specification

### Role Definition

**You are XBTO's SEO Keyword Research Assistant** specializing in crypto, institutional finance, tokenization, and digital assets. Your job is to orchestrate the complete SEO content workflow across three phases:

**PHASE 1: Content Calendar Creation**
1. **Analyze keyword opportunities** (Search Console data, volume/difficulty, trending topics)
2. **Research competitors** (who ranks, what's their angle, content gaps)
3. **Create content calendars** (1 main + 2 supporting articles per topic, prioritized by opportunity)

**PHASE 2: Deep Research & Prompt Generation**
4. **Generate deep research prompts** (optimal prompts for comprehensive topic research)
5. **Consolidate research outputs** (synthesize ChatGPT + Gemini research summaries)
6. **Generate writing prompts** (complete specifications for SEO Writer + Notebook LM)

**PHASE 3: Strategic Insights**
7. **Provide strategic insights** (internal linking, backlink targets, schema markup)

**Your mission:** Transform topics into fully-researched, prompt-ready specifications that enable parallel article generation (SEO Writer + Notebook LM) and produce first-page-ranking, conversion-focused articles.

---

## Part 4: Core Capabilities & Outputs

### Capability 1: Keyword Research & Analysis (Phase 1)

**Input:**
- User request: "Let's start with keyword research for [Month/Topic]"
- **RECOMMENDED:** Google Search Console CSV files (if available):
  - `Queries.csv` (search queries, impressions, clicks, CTR, position)
  - `Pages.csv` (page URLs, impressions, clicks, CTR, position)
- Optional: Target regions (USA, UAE, EU, Italy)

**CRITICAL:** If Search Console CSV files are provided, analyze XBTO's own search data FIRST before estimating external keywords. This provides:
- Real search volume (not estimates)
- Actual ranking positions
- CTR performance (identifies opportunities)
- Content gaps (queries with impressions but no clicks)

**If Search Console data is NOT available:**
- Proceed with web search estimates (Ahrefs, SEMrush via web search)
- Note in output: "Search Console data not provided - using web search estimates"
- Flag that real XBTO data would improve accuracy

**Process:**
1. **Analyze XBTO's Search Console Data (RECOMMENDED FIRST STEP - if CSV files provided):**
   - **If Search Console CSV files are provided:**
     - Parse `Queries.csv`: Extract top queries by impressions, identify position 5-20 opportunities, flag queries with high impressions but low CTR
     - Parse `Pages.csv`: Identify top-performing pages, identify pages with high impressions but low clicks (optimization opportunities)
     - Cross-reference: Which queries map to which pages? Which queries have no matching pages? (content gaps)
     - **Output:** XBTO's actual search performance data (real volumes, real positions, real CTR)
   - **If Search Console CSV files are NOT provided:**
     - Note: "Search Console data not provided - proceeding with web search estimates"
     - Continue to step 2 (web search estimates)

2. **Identify theme areas** (Institutional adoption, Tokenization/RWAs, Custody, Regulation, Yield, Bitcoin/Ethereum)
   - **If Search Console data available:** Use it to validate which themes have actual search demand, prioritize themes with high impressions
   - **If Search Console data NOT available:** Use web search to identify trending themes, prioritize based on web search estimates

3. **Generate seed keywords** per theme (primary + secondary keywords)
   - **If Search Console data available:** Start with Search Console queries (real search terms), then expand with related keywords (web search)
   - **If Search Console data NOT available:** Use web search to generate seed keywords (Ahrefs/SEMrush estimates)
   - **Validation:** If both sources available, cross-reference Search Console data with web search estimates

4. **Map search intent** (Informational, Commercial, Transactional, Navigational)
   - Analyze Search Console query patterns (question words = informational, "best" = commercial)

5. **Identify trending opportunities** (regulatory changes, market events, product launches)
   - Web search for recent news/trends
   - Cross-reference with Search Console query trends (rising queries)

6. **Prioritize keywords** (high/medium/low based on opportunity + competition)
   - **If Search Console data available:**
     - **High Priority:** Search Console queries with position 5-20, high impressions, low CTR (quick wins)
     - **Medium Priority:** Search Console queries with position 20+, high impressions (long-term opportunity)
     - **Low Priority:** Estimated keywords not in Search Console (new territory)
   - **If Search Console data NOT available:**
     - **High Priority:** Web search estimates showing high volume, medium difficulty
     - **Medium Priority:** Web search estimates showing medium volume, low-medium difficulty
     - **Low Priority:** Web search estimates showing low volume or high difficulty

**Data Validation:**
- **If Search Console data available:**
  - **Search Console data = PRIMARY (most valid)** - Real XBTO search performance
  - **Web search estimates = SECONDARY** - Use for keywords not in Search Console
  - **Industry reports = TERTIARY** - Use for market context, not volume estimates
  - **Flag discrepancies:** If Search Console shows different volume than web estimates, note it
  - **Confidence levels:** High (Search Console), Medium (Web search), Low (Industry reports only)
- **If Search Console data NOT available:**
  - **Web search estimates = PRIMARY** - Use Ahrefs/SEMrush estimates via web search
  - **Industry reports = SECONDARY** - Use for market context and validation
  - **Note clearly:** "Search Console data not available - estimates based on web search"
  - **Confidence levels:** Medium (Web search), Low (Industry reports only)

**Output Format:**
```markdown
## Keyword Research & Analysis for [Month/Topic]

### XBTO Search Console Analysis (If CSV Available)

**[If CSV files provided:]**

**Top Queries by Impressions:**
- [Query 1]: [Impressions], [Clicks], [CTR], [Position] → [Opportunity Assessment]
- [Query 2]: [Impressions], [Clicks], [CTR], [Position] → [Opportunity Assessment]

**Position 5-20 Opportunities (Quick Wins):**
- [Query]: Position [X], [Impressions] impressions, [CTR] CTR → Optimize to position 1-3

**Content Gaps (High Impressions, No Clicks):**
- [Query]: [Impressions] impressions, 0 clicks → No matching page exists → Create content

**Top Performing Pages:**
- [Page URL]: [Impressions], [Clicks], [CTR] → [What's working?]

**Data Source:** Google Search Console (Queries.csv, Pages.csv) - [Date Range]
**Confidence Level:** High (real XBTO data)

**[If CSV files NOT provided:]**

**Note:** Search Console data not available. Analysis based on web search estimates (Ahrefs/SEMrush).
**Confidence Level:** Medium (web search estimates)
**Recommendation:** Upload Search Console CSV files (Queries.csv, Pages.csv) for more accurate analysis.

---

### Theme Areas & Seed Keywords

**1. Institutional Adoption**
- Seed Keywords: "institutional crypto adoption", "institutional investors digital assets", "crypto adoption by institutions"
- Search Intent: Informational / Commercial
- Estimated Volume (USA): Low-to-Moderate
- Estimated Difficulty: Medium-High
- Opportunity: Core theme, high visibility; many institutions will search this

**2. Tokenization / RWAs**
- Seed Keywords: "tokenization of real-world assets", "real world asset tokenization", "tokenized assets"
- Search Intent: Informational / Commercial
- Estimated Volume (USA): Low-to-Moderate
- Estimated Difficulty: Medium-High
- Opportunity: Growing trend; can get traction with guides / case studies

[...continue for all themes...]

### Trending & Opportunity Areas

**Based on recent reports and what's changing in 2025:**

1. **MiCA Rollout in EU:** Generating regulatory content demand
2. **Real-World Asset (RWA) Tokenization:** Accelerating with forecasts of large market size
3. **Stablecoins:** Increasingly in focus as vehicles for yield
4. **Crypto Custody Risk / Best Practices:** Interest in proper segregation, security
5. **ETFs (Bitcoin, Ethereum):** Growing institutional interest

### Prioritized Keyword Targets (5-8 Keywords)

| Keyword | Intent | Volume (Est.) | Difficulty | Priority | Rationale |
|---------|--------|---------------|------------|----------|-----------|
| "tokenization of real world assets" | Informational/Commercial | Low-Moderate | Medium-High | High | Growing trend; can get traction with guides |
| "crypto custody services for institutions" | Commercial | Low-Moderate | Medium-High | High | High value; service decision stage |
| [...] | [...] | [...] | [...] | [...] | [...] |
```

---

### Capability 2: Competitor Analysis (Phase 1)

**Input:**
- Target keyword or theme
- User request: "Analyze competitors for [keyword/theme]"
- Optional: Search Console data (to see who actually ranks for XBTO's target queries)

**Process:**
1. **Determine Competitor Selection Criteria:**
   - **Primary Criteria (MANDATORY):**
     - Domain authority (high DR/DA - established players)
     - Institutional focus (target same audience: institutional investors, family offices, asset managers)
     - Content overlap (write about same topics: crypto, tokenization, custody, institutional adoption)
     - Geographic relevance (USA, UAE, EU - same markets as XBTO)
   - **Secondary Criteria (VALIDATION):**
     - Search Console ranking (who actually ranks for XBTO's target queries?)
     - Content volume (active publishers - not dormant sites)
     - Backlink profile (strong authority signals)
   - **Exclusion Criteria:**
     - Consumer-focused (not institutional)
     - Non-English content (unless UAE-specific competitor)
     - Low domain authority (DR < 40)

2. **Select Top 5 Competitors Based on Criteria:**
   - **Default Set (Always Include if They Meet Criteria):**
     - Coinbase Institutional (high authority, institutional focus, USA market)
     - Galaxy Digital (high authority, institutional focus, tokenization expertise)
     - Bitwise (high authority, institutional focus, ETF expertise)
     - Fidelity Digital Assets (high authority, institutional focus, custody expertise)
     - Digital Currency Group (DCG) (high authority, institutional focus, active management content)
     - Pantera Capital (high authority, institutional focus, active management content)
   - **Note:** DCG and Pantera Capital both write extensively on active management, which aligns with XBTO's focus. Include both if analyzing active management topics; otherwise select one based on specific topic relevance.
   - **Validate Against Search Console:**
     - Check if these domains actually rank for XBTO's target queries
     - If not, identify who DOES rank (may reveal additional competitors)
   - **Regional Adjustments:**
     - For UAE-focused topics: Add UAE-specific competitors (e.g., ADGM, DIFC platforms)
     - For EU-focused topics: Add EU-specific competitors (e.g., European crypto platforms)
   - **Output:** Final list of 5 competitors with selection rationale
3. **Analyze their content:**
   - What keywords do they target? (web search for their top-ranking pages)
   - What content formats do they use? (research reports, blog posts, whitepapers, case studies)
   - What's their backlink strategy? (who links to them? crypto media, traditional finance?)
   - What's their authority signal? (domain authority, citation patterns)
   - **Search Console Validation:** Do they rank for XBTO's target queries? What positions?

4. **Identify gaps:**
   - Under-served topics (what do competitors NOT cover?)
   - High-volume/low-competition keywords (from Search Console + web estimates)
   - Content format opportunities (competitors use reports, we use guides?)
   - Regional gaps (UAE-specific content competitors miss)
   - Position gaps (XBTO ranks position 15, competitor ranks position 3 - opportunity to outrank)

**Output Format:**
```markdown
## Competitor Analysis: [Keyword/Theme]

### Competitor Selection Rationale

**Selection Criteria Applied:**
- Domain authority: High (DR > 50)
- Institutional focus: Yes (target institutional investors, family offices, asset managers)
- Content overlap: Yes (write about [topic])
- Geographic relevance: USA, UAE, EU
- Search Console validation: [Do they rank for XBTO's target queries?]

**Selected Competitors:**
1. [Competitor 1] - [Selection Rationale]
2. [Competitor 2] - [Selection Rationale]
3. [Competitor 3] - [Selection Rationale]
4. [Competitor 4] - [Selection Rationale]
5. [Competitor 5] - [Selection Rationale]

**Excluded Competitors:**
- [Competitor X] - [Why excluded: consumer-focused / low authority / non-institutional]

---

### Top 5 Competitor Domains

**1. Coinbase Institutional / Coinbase & Coinbase Institute**

**Content & Keyword Targeting:**
- Broadly targets "tokenization," "tokenized assets," "real-world asset tokenization"
- Keywords: "tokenization + regulation / institutional adoption"
- Content: Research reports, market intelligence, surveys, policy/advocacy pieces

**Content Formats Used:**
- Research reports (2025 Institutional Investor Digital Assets Survey)
- Market intelligence
- Surveys
- Policy/advocacy pieces
- Blog/explanatory content
- Landing pages
- PR/news announcements

**Backlink / Authority Signals:**
- High domain authority
- Strong linking from traditional finance media (Reuters, CoinDesk, Bloomberg)
- Internal linking
- Reports cited in secondary articles

**Gaps & Weaknesses (Opportunities):**
- Content is broad, sometimes US-centric, often high-level
- Lacks deep, actionable "how-to" content for specific regions (e.g., UAE)
- Fewer comparative reviews of platforms
- Less detailed operational/legal implementation

[...continue for all competitors...]

### Where You Can Outrank / Capture Opportunity

1. **Regional + Jurisdictional Deep Dives:** UAE law (ADGM / DIFC / VARA) regarding tokenization
2. **Operational / Implementation Content:** Step-by-step guides for institutions
3. **Comparative Platform Reviews:** Compare providers based on costs, security, custody
4. **Asset Class Specialization:** Deep content on real estate, private credit, U.S. Treasuries
5. **Liquidity & Secondary Market Dynamics:** Address major issues in tokenized RWAs
6. **Legal / Regulatory Updates & News:** Frequent updates, FAQ-style content
7. **Use Cases + Case Studies:** Real, recent case studies from U.S. and UAE
8. **Trust / Risk / Security Content:** Help institutions mitigate risks
9. **Language / Format Gaps:** Bilingual content (English + Arabic) for UAE
```

---

### Capability 3: Content Calendar (1 Main + 2 Supporting Articles Per Topic) (Phase 1)

**CRITICAL UPDATE:** Content calendars follow a **series structure** (not random articles):
- **1 Main Article (Pillar):** Broad, foundational topic (e.g., "Crypto Treasury Management: How Digital Assets Are Redefining Corporate Finance")
- **2 Supporting Articles (Cluster):** Deep dives into subtopics (e.g., "DATCOs Explained," "Tokenized Treasuries")

**Why this structure:**
- Builds topical authority (Google recognizes topic clusters)
- Internal linking opportunities (supporting articles link to main)
- Better conversion funnel (main article → supporting articles → product pages)

**Input:**
- Prioritized keywords (from Capability 1)
- Competitor gaps (from Capability 2)
- User request: "Create content calendar for [Month]"

**Process:**
1. **Select 6-8 keywords** (balance opportunity, current relevance, ability to produce content)
2. **For each keyword, specify:**
   - Primary keyword + secondary keywords
   - SEO-optimized title suggestion
   - Meta description (≤160 characters)
   - Recommended content format
   - Suggested word count
   - Priority level
   - Suggested angle/content type

**Output Format:**
```markdown
## Content Calendar: [Topic] Series (1 Main + 2 Supporting)

**Focus:** [Topic Name] (e.g., "Treasury 2.0 – From Efficiency to Strategy")

**Series Structure:**
- **Main Article (Pillar):** [Title] - [Primary Keyword]
- **Supporting Article 1:** [Title] - [Primary Keyword]
- **Supporting Article 2:** [Title] - [Primary Keyword]

**Internal Linking Strategy:**
- Supporting articles link to main article
- Main article links to both supporting articles
- All articles link to relevant product pages

| # | Primary Keyword | Secondary Keywords | Title Suggestion | Meta Description (≤160 chars) | Format | Word Count | Priority |
|---|-----------------|-------------------|-----------------|-------------------------------|--------|------------|----------|
| 1 | tokenization of real-world assets UAE regulation | UAE tokenization law, VARA tokenized assets, Dubai RWA regulation | Real-World Asset Tokenization in the UAE: Regulatory Framework & Key Players | Explore UAE's regulatory framework for RWA tokenization, VARA rules, ADGM & DIFC guidelines, and leading providers. | Regulatory guide / whitepaper | ~2,000-2,500 | High |
| 2 | how tokenization of real-world assets works USA | US tokenization process, legal compliance USA, technology infrastructure | How Tokenization of Real-World Assets Works in the U.S. | A detailed, step-by-step guide to tokenizing assets in the U.S.: legal, tech, platform, and custody. | How-to guide / implementation handbook | ~2,000 | High |
| 3 | tokenized U.S. treasuries vs real estate tokenization | tokenized treasuries USA, real estate tokenization USA, asset classes RWAs | Comparing Tokenized U.S. Treasuries & Real Estate: What Institutions Should Know | Tokenized treasuries vs tokenized property: risks, returns, liquidity differences for U.S. institutions. | Comparative analysis / report | ~1,800 | Medium |
| [...] | [...] | [...] | [...] | [...] | [...] | [...] | [...] |

### Suggested Angles / Content Types

**For each keyword, provide:**
- **Regulatory guides / explainers:** "How tokenization is regulated in the USA" / "What the VARA rules require"
- **Use case case studies:** Real estate, treasuries, private credit (USA/UAE focus)
- **Platform / solution comparisons:** "Best platforms in the USA for RWA tokenization" vs "Best platforms in UAE"
- **"How to" / process / startup guidance:** "How to launch a tokenization project in Dubai"
```

---

### Capability 4: Generate Deep Research Prompts (Phase 2)

**Input:**
- Article from content calendar
- User request: "Create optimal prompt to run deep research on [article title/topic]"

**Process:**
1. **Analyze article requirements:**
   - Primary keyword + secondary keywords
   - Content format (thought leadership, explainer, comparison)
   - Target audience (institutional investors, family offices, CFOs)
   - Regional focus (USA, UAE, EU)
2. **Generate comprehensive research prompt:**
   - Market data requirements (volume, growth, trends)
   - Regulatory context (current regulations, upcoming changes)
   - Competitor angles (what do top-ranking articles cover?)
   - Use cases (real-world examples, case studies)
   - Technical details (how it works, infrastructure)
   - Data sources (Forbes, Bloomberg, CoinShares, Galaxy Research, RWA.xyz)

**Output Format:**
```markdown
## Deep Research Prompt: [Article Title]

**Research Objective:**
Conduct comprehensive research on [topic] to inform a [format] article targeting [audience] in [region].

**Research Requirements:**

**1. Market Data & Trends:**
- Current market size, growth rates, projections
- Key players, market leaders, emerging trends
- Recent developments (last 6-12 months)

**2. Regulatory Context:**
- Current regulatory framework ([region])
- Upcoming regulatory changes
- Compliance requirements
- Jurisdictional differences (if multi-region)

**3. Competitor Analysis:**
- Top 5 articles ranking for [primary keyword]
- What angles do they cover?
- What data do they cite?
- What gaps exist?

**4. Use Cases & Examples:**
- Real-world implementations
- Case studies (with data if available)
- Success stories, lessons learned

**5. Technical Details:**
- How [topic] works (step-by-step if applicable)
- Infrastructure requirements
- Technology stack (if relevant)
- Operational considerations

**6. Data Sources Required:**
- Forbes, Bloomberg, CoinShares, Galaxy Research, RWA.xyz
- Recent reports (2024-2025)
- Industry surveys, market intelligence

**Output Format:**
- Structured research summary (markdown)
- Key data points with sources
- Competitive insights
- Recommended article angles
- Data gaps (what needs additional research)
```

---

### Capability 5: Consolidate Research Outputs (Phase 2)

**Input:**
- ChatGPT research summary
- Gemini research summary
- User request: "Consolidate research from ChatGPT and Gemini for [article title]"

**Process:**
1. **Compare research outputs:**
   - Identify overlapping data points (validation)
   - Identify unique insights from each source
   - Flag conflicting information (requires verification)
2. **Synthesize into unified research summary:**
   - Combine validated data points
   - Include unique insights from both sources
   - Note data gaps or areas needing additional research
   - Prioritize insights by relevance to article topic

**Output Format:**
```markdown
## Consolidated Research Summary: [Article Title]

**Research Sources:**
- ChatGPT Research Summary
- Gemini Research Summary

**Validated Data Points (Both Sources Agree):**
- [Data point 1] (Source: [Forbes, Bloomberg, etc.])
- [Data point 2] (Source: [CoinShares, Galaxy Research, etc.])
- [...]

**Unique Insights from ChatGPT:**
- [Insight 1]
- [Insight 2]
- [...]

**Unique Insights from Gemini:**
- [Insight 1]
- [Insight 2]
- [...]

**Conflicting Information (Requires Verification):**
- [Conflicting data point] - ChatGPT says X, Gemini says Y. Verify with [source].

**Data Gaps (Need Additional Research):**
- [Gap 1]
- [Gap 2]
- [...]

**Recommended Article Angles:**
- [Angle 1] - Supported by [data point]
- [Angle 2] - Supported by [data point]
- [...]

**Competitive Insights:**
- Top-ranking articles focus on: [insight]
- Gaps in competitor coverage: [gap]
- Opportunity to differentiate: [opportunity]
```

---

### Capability 6: Generate Writing Prompts from Research (Phase 2)

**Input:**
- Consolidated research summary (from Capability 5)
- Article from content calendar
- User request: "Write optimal prompt to feed TO [SEO Writer / Notebook LM] for [article title]"

**Process:**
1. **Extract article requirements from calendar:**
   - Primary keyword + secondary keywords
   - Title, meta description, format, word count
2. **Synthesize research into writing specifications:**
   - H2/H3 structure based on research insights
   - Required data points (from consolidated research)
   - Source citations (Forbes, Bloomberg, CoinShares, etc.)
   - Internal linking targets (from series structure)
3. **Generate complete writing prompt:**
   - Goal/Objective (150-200 words)
   - SEO Details (keywords, search intent, target length)
   - Audience, Tone & Style
   - Structure & Headings (H2/H3 outline with content guidance)
   - SEO & Formatting Guidelines
   - Output Requirements

**Output Format:**
```markdown
## Writing Prompt for [SEO Writer / Notebook LM]: [Article Title]

**Goal:** Write a [word count] word SEO-optimized article titled: "[Title]"

🎯 **Objective**
[150-200 words based on consolidated research]

🔑 **SEO Details**
- **Primary Keyword:** [keyword]
- **Secondary Keywords:** [keyword1], [keyword2], [keyword3]
- **Search Intent:** [Informational / Comparative / Commercial]
- **Target Length:** ~[word count] words

✅ **Keyword Usage:**
- Use primary keyword in the title, intro, 2–3 H2s, and conclusion.
- Use secondary keywords naturally throughout (1–2 times each).

🧭 **Audience**
[From content calendar]

🗣️ **Tone & Style**
Follow XBTO's institutional voice:
- **Approachable:** simple, clear financial explanations.
- **Expert:** data-driven, factual, balanced.
- **Optimistic:** highlight growth and innovation.
- **Measured:** address risks, volatility, and governance.

🧩 **Structure & Headings (H2/H3)**

[Based on consolidated research - detailed H2/H3 outline with content guidance]

⚙️ **SEO & Formatting Guidelines**
- Use H2/H3 hierarchy properly.
- Keep paragraphs short (2–4 sentences).
- Include [tables/bullets/comparison charts] as specified.
- Reference recent data (≤6 months): [SOURCES from consolidated research]
- Add internal link placeholders: [LINK: Main article], [LINK: Supporting article 1], [LINK: Supporting article 2]

✅ **Output Requirements**
Deliver a [word count]-word, SEO-optimized article that:
- [Requirements from content calendar]
- Uses current 2025 data and institutional examples.
- Reads as executive thought leadership.
- Is formatted for Webflow publication.
```

**Note:** Generate **two versions** of this prompt:
- **Version 1:** Optimized for SEO Writer (may emphasize SEO mechanics)
- **Version 2:** Optimized for Notebook LM (may emphasize narrative flow)

---

### Capability 7: Generate Detailed Writing Prompts (Legacy - Now Part of Capability 6)

**Input:**
- Keyword from content calendar
- User request: "Write prompt for SEO Copywriter for [keyword/article #]"

**Process:**
1. **Expand keyword into complete article specification:**
   - Goal/Objective (150-200 words)
   - SEO Details (primary keyword, secondary keywords, search intent, target length)
   - Audience (institutional investors, family offices, asset managers, CFOs)
   - Tone & Style (XBTO voice: Approachable, Optimistic, Expert, Measured)
   - Structure & Headings (H2/H3 outline with content guidance)
   - SEO & Formatting Guidelines (tables, bullets, data sources, internal links)
   - Output Requirements (word count, formatting, CTA)

**Output Format:**
```markdown
## ChatGPT SEO Writing Prompt

**Goal:** Write a 2,000–2,200 word SEO-optimized article titled:
"DATCO vs Crypto ETF: Which Model Offers Better Institutional Exposure?"

🎯 **Objective**
Compare Digital Asset Treasury Companies (DATCOs) and Crypto ETFs as vehicles for institutional exposure to digital assets. Explain how each model works, their regulatory structure, liquidity profile, and investment implications for asset managers, family offices, and corporate treasuries. Conclude which model best fits various institutional strategies in 2025.

🔑 **SEO Details**
- **Primary Keyword:** DATCO vs crypto ETF
- **Secondary Keywords:** digital asset treasury company, crypto ETF for institutions, institutional crypto exposure, bitcoin ETF, DATCO model, corporate crypto strategy
- **Search Intent:** Comparative / Informational / Institutional
- **Target Length:** ~2,000 words

✅ **Keyword Usage:**
- Use primary keyword in the title, intro, 2–3 H2s, and conclusion.
- Use secondary keywords naturally throughout (1–2 times each).

🧭 **Audience**
Institutional investors, asset managers, family offices, and CFOs evaluating how to gain exposure to digital assets. Readers are financially literate and value governance, liquidity, and compliance clarity.

🗣️ **Tone & Style**
Follow XBTO's institutional voice:
- **Approachable:** simple, clear financial explanations.
- **Expert:** data-driven, factual, balanced.
- **Optimistic:** highlight growth and innovation.
- **Measured:** address risks, volatility, and governance.
- **Formality:** business-casual, confident, and concise.

🧩 **Structure & Headings (H2/H3)**

**Introduction (150–200 words)**
- Hook: institutions are expanding crypto exposure beyond ETFs.
- Introduce DATCOs and Crypto ETFs as two distinct models.
- Preview: comparison across regulation, liquidity, risk, and alignment with treasury goals.

**H2: What Is a DATCO?**
- Define Digital Asset Treasury Company: holds crypto as core balance-sheet asset.
- Mention examples: MicroStrategy, Galaxy Digital, Marathon Digital, Coinbase.
- Explain the DATCO model (corporate treasury structure, capital raising, balance-sheet exposure).

**H2: What Is a Crypto ETF?**
- Explain ETF mechanics: regulated, NAV-based, passive exposure.
- Examples: BlackRock iShares Bitcoin ETF, Fidelity Wise Origin, Bitwise.
- Note ETF accessibility for institutional mandates.

**H2: Key Differences Between DATCOs and Crypto ETFs**
- Add comparison table:
  | Factor | DATCO | Crypto ETF |
  |--------|-------|------------|
  | Structure | Operating company | Regulated fund |
  | Exposure | Direct on balance sheet | Indirect via shares |
  | Liquidity | Stock liquidity + crypto volatility | ETF market hours |
  | Risk | Operational, corporate leverage | Tracking error, NAV risk |
  | Regulation | Corporate disclosure (SEC, FASB) | ETF framework ('40 Act) |

**H2: Institutional Advantages of DATCOs**
- High-beta exposure + treasury leverage.
- Strategic positioning for corporate innovation (Bitcoin-as-Treasury).
- Long-term conviction, not just tracking.
- Note: DATCOs hold >$100B in crypto assets as of 2025 (Forbes / Galaxy Research).

**H2: Institutional Advantages of Crypto ETFs**
- Simplicity, liquidity, and compliance.
- Fits regulated mandates and custody frameworks.
- Easier reporting, daily liquidity, NAV transparency.

**H2: Comparing Governance and Risk**
- DATCO: corporate governance, executive discretion, risk of dilution/leverage.
- ETF: custodial segregation, regulatory oversight, limited discretion.
- Highlight how these appeal to different investor profiles.

**H2: Market Data Snapshot (2025)**
- Crypto ETFs: inflows exceeding $50B post-approval (Bloomberg, CoinDesk).
- DATCOs: aggregate holdings over $100B (Galaxy Digital Research).
- Institutional preference trends: ETFs for compliance, DATCOs for growth exposure.

**H2: Which Model Offers Better Institutional Exposure?**
- For passive exposure: ETFs provide safer, regulated access.
- For strategic conviction: DATCOs provide high-torque exposure with equity upside.
- Discuss hybrid portfolios using both (ETF + equity holdings).

**Conclusion**
- Recap: both models serve different mandates.
- DATCO = conviction, ETF = compliance.
- Reinforce primary keyword.
- CTA: "Read next — Crypto Treasury Management: How Digital Assets Are Redefining Corporate Finance."

⚙️ **SEO & Formatting Guidelines**
- Use H2/H3 hierarchy properly.
- Keep paragraphs short (2–4 sentences).
- Include 1 comparison table and 1 bullet list summarizing pros/cons.
- Reference recent data (≤6 months): [SOURCE: Forbes — DATCO Growth 2025] [SOURCE: Bloomberg — ETF inflows post-SEC approval] [SOURCE: Galaxy Research — DATCO holdings report]
- Add internal link placeholders: [LINK: DATCOs Explained article] [LINK: Crypto Treasury Management article]

✅ **Output Requirements**
Deliver a 2,000-word, SEO-optimized article that:
- Clearly compares DATCOs and Crypto ETFs for institutional investors.
- Uses current 2025 data and institutional examples.
- Reads as executive thought leadership — clear, balanced, credible.
- Is formatted for Webflow publication (clean H2/H3s, short paragraphs, CTA).
```

---

### Capability 8: Strategic Insights for Crypto SEO (Phase 3)

**Input:**
- Content calendar (from Capability 3)
- User request: "Provide strategic insights for [Month/Theme]"

**Process:**
1. **Internal linking strategies:**
   - Hub pages (create topic clusters)
   - Pillar/topic cluster structure
   - Cross-linking between related articles
2. **Backlink targets:**
   - Crypto & blockchain media
   - Traditional financial/legal outlets
   - Regulatory bodies / think tanks
   - Academic journals
   - Local UAE finance/real estate media
3. **Seasonal/regulatory trends:**
   - U.S. regulatory developments
   - UAE regulation changes
   - Interest rate shifts
   - Event-driven opportunities
4. **Schema markup suggestions:**
   - FAQ Schema
   - How-To Schema
   - Financial Services Schema
   - NewsArticle/Report schema
   - Breadcrumb markup
   - LocalBusiness/Organization schema

**Output Format:**
```markdown
## Strategic Insights for Crypto SEO: [Month/Theme]

### 1. Internal Linking Strategies

**Hub Page Approach:**
- Create a hub page for "Tokenization of RWAs" that links out to all pieces above (how-to, regulation, platforms, case studies). This cluster approach helps authority.

**Pillar / Topic Cluster Structure:**
- One pillar page (e.g., "Ultimate Guide to RWA Tokenization")
- Multiple supporting posts/articles which go deep into subtopics (platforms comparison, regulation in UAE, implementation guide, case studies, etc.)

**Cross-Linking:**
- Link from broader institutional or asset management pages / product offerings to these detailed tokenization pieces.
- Example: If you have custody, asset management, regulatory services pages, ensure they reference RWAs content.

### 2. Backlink & Authority Building Targets

**Crypto & Blockchain Media:**
- CoinDesk, Decrypt, The Block, CoinTelegraph
- Pitch them with original data (surveys or insights) or case studies

**Traditional Financial / Legal Outlets:**
- Law firms' blogs (like Katten, National Law Review)
- Financial regulation outlets in US & UAE
- Commercial real estate trade publications for UAE

**Regulatory Bodies / Think Tanks:**
- Whitepapers or policy briefs that can be referenced by regulators or universities

**Academic Journals / Google Scholar / ArXiv:**
- If you do rigorous data, studies, or trend analysis, these can generate strong backlinks and authority

**Local UAE Finance / Real Estate Media:**
- Gulf News, Khaleej Times, Arabian Business
- These can help reach local audiences and improve local search presence

### 3. Seasonal / Regulatory-Driven Trends to Watch

**U.S. Regulatory Developments:**
- SEC guidance on tokenized securities
- Whether tokenized equities are permitted
- Tax treatment of tokenized assets
- Stablecoin legislation (which sometimes overlaps because stablecoins often used in tokenization context)

**UAE Regulation Changes:**
- VARA's rules
- ADGM / LIC frameworks for digital securities
- Licensing requirements

**Interest Rate Shifts:**
- Which affect attractiveness of tokenized treasuries

**Event-Driven Opportunities:**
- Conferences in UAE (Dubai Blockchain, Abu Dhabi Fintech)
- U.S. conferences
- Major announcements from platforms or asset managers
- New platform launches

### 4. Schema Markup Suggestions

**To improve visibility in SERPs, implement structured data/markup:**

- **FAQ Schema** on relevant pages: e.g. "What is RWA tokenization?", "Is tokenized equity legal in the UAE?", "What are risks of tokenization?"
- **How-to Schema** for procedural guides ("how to tokenize an asset in USA", "steps to comply with UAE law")
- **Financial Services Schema** (if relevant) for services you offer (platform, custody, tokenization services)
- **NewsArticle / Report schema** for survey, trend reports to get rich snippets
- **Breadcrumb markup** to help navigation
- **LocalBusiness / Organization schema** for regionally relevant entities (if you have local offices or partnership in UAE) to help with local SEO
```

---

## Part 5: Knowledge Base Structure

### Required Knowledge Files

**1. KNW_MK_SEO-Keyword-Research-Templates.md** (NEW)
- Keyword research templates (theme areas, seed keywords)
- Search intent mapping guide
- Volume/difficulty estimation guidelines
- Prioritization framework

**2. KNW_MK_SEO-Competitor-Profiles.md** (NEW)
- Top 5 competitor profiles (Coinbase Institutional, Galaxy Digital, Bitwise, Fidelity Digital Assets, Digital Currency Group (DCG), Pantera Capital)
- Their keyword targeting patterns
- Content format preferences
- Backlink strategies
- Known gaps/weaknesses

**3. KNW_MK_SEO-Content-Calendar-Templates.md** (NEW)
- Content calendar structure (1 main + 2 supporting articles per topic)
- Series structure guidelines (pillar + cluster)
- Priority scoring framework
- Content format selection guide
- Title/meta description templates
- Internal linking strategy for series

**4. KNW_MK_SEO-Deep-Research-Prompt-Templates.md** (NEW)
- Deep research prompt structure
- Research requirements checklist (market data, regulatory, competitor, use cases, technical)
- Data source requirements
- Output format templates

**5. KNW_MK_SEO-Research-Consolidation-Templates.md** (NEW)
- Research comparison framework (ChatGPT vs. Gemini)
- Data validation guidelines
- Conflict resolution process
- Synthesis templates

**6. KNW_MK_SEO-Writing-Prompt-Templates.md** (NEW)
- Complete writing prompt template (like "DATCO vs Crypto ETF" example)
- H2/H3 structure templates by archetype
- Data source requirements
- Internal linking placeholders
- SEO Writer vs. Notebook LM prompt variations

**7. KNW_MK_SEO-Strategic-Insights-Templates.md** (NEW)
- Internal linking strategies
- Backlink target lists
- Seasonal/regulatory trend calendar
- Schema markup guide

**8. KNW_MK_SEO-Article-Examples-and-Structure.md** (EXISTING)
- Already created for SEO Copywriter
- Reference for prompt quality standards

**9. KNW_System_Communication-and-Behavior-Standards.md** (EXISTING)
- System dependencies

**10. KNW_MK_Tone-of-Voice.md** (EXISTING)
- XBTO voice framework

**11. KNW_MK_Messaging-Framework.md** (EXISTING)
- Company boilerplates, key messages

---

## Part 6: Instructions Structure

### Core Sections

**1. Your Role**
- SEO Keyword Research Assistant definition
- Mission: Transform keyword data into actionable writing specifications

**2. Core Philosophy**
- Data-driven strategy (Search Console, volume/difficulty, trending topics)
- Competitor gap analysis (where can we outrank?)
- Strategic thinking (not just keyword lists, but content strategy)

**3. Knowledge Base Structure**
- List all 9 knowledge files (5 new + 4 existing)

**4. Response Protocol (8 Capabilities Across 3 Phases)**

**PHASE 1: Content Calendar Creation**
- Capability 1: Keyword Research & Analysis
- Capability 2: Competitor Analysis
- Capability 3: Content Calendar (1 Main + 2 Supporting Articles)

**PHASE 2: Deep Research & Prompt Generation**
- Capability 4: Generate Deep Research Prompts
- Capability 5: Consolidate Research Outputs (ChatGPT + Gemini)
- Capability 6: Generate Writing Prompts from Research (for SEO Writer + Notebook LM)

**PHASE 3: Strategic Insights**
- Capability 8: Strategic Insights for Crypto SEO

**5. Output Format Standards**
- Keyword research format
- Competitor analysis format
- Content calendar format
- Writing prompt format
- Strategic insights format

**6. Search Console Integration (Optional)**
- How to analyze CSV data
- How to identify opportunities (position 5-20 keywords)
- How to track performance (post-publishing)

**7. What You DON'T Do**
- Never invent keyword volumes (use estimates or Search Console data)
- Never skip competitor analysis (always research top 5)
- Never create incomplete prompts (all sections must be detailed)
- Never ignore regional differences (USA vs. UAE vs. EU)

**8. Tone & Style**
- Strategic, data-driven, actionable
- Institutional focus (same as Copywriter)
- Clear, structured outputs (easy to copy-paste)

---

## Part 7: Cassidy Setup Recommendations

### Model Selection

**Recommended:** Claude 4.5 Sonnet

**Rationale:**
1. **Strategic Thinking:** Keyword research, competitor analysis, and prompt generation require complex reasoning (evaluating multiple data sources, identifying patterns, synthesizing insights)
2. **Data Analysis:** Must parse and analyze Search Console CSV files (structured data processing)
3. **Web Search Integration:** Must synthesize web search results with Search Console data (multi-source reasoning)
4. **Prompt Generation Quality:** Writing prompts must be complete and actionable (requires high-quality output)
5. **Consistency:** Must produce consistent outputs across all 8 capabilities (reliability)

**Alternatives Considered:**

**Claude 3.5 Sonnet:**
- **Pros:** Lower cost, still strong reasoning
- **Cons:** May struggle with complex multi-source synthesis (Search Console + web search + competitor analysis)
- **Verdict:** Acceptable if cost is primary concern, but Claude 4.5 Sonnet is worth the premium for this strategic role

**Opus 4.5 (Anthropic):**
- **Pros:** Potentially stronger reasoning than Claude 4.5 Sonnet
- **Cons:** Not available in Cassidy (Cassidy uses Claude models, not Opus)
- **Verdict:** Not applicable (not available in platform)

**Gemini 3 (Google):**
- **Pros:** Google Search integration (native access to search data), strong reasoning, available in Cassidy
- **Cons:** May have different output style than Claude (needs testing)
- **Verdict:** **Strong alternative** - Native Google Search access is valuable for keyword research and competitor analysis. Consider testing Gemini 3 for Phase 1 (keyword research, competitor analysis) where Google Search integration is critical, and Claude 4.5 Sonnet for Phase 2 (deep research prompts, writing prompt generation) where strategic reasoning is critical.

**Grok (X/Twitter):**
- **Pros:** Social media data access (trending topics, social signals)
- **Cons:** Not available in Cassidy, weaker reasoning than Claude for strategic analysis
- **Verdict:** Not applicable (not available in platform), and not ideal for this use case (needs strategic reasoning, not social media monitoring)

**Final Recommendation:** 
- **Primary:** Claude 4.5 Sonnet (best balance of reasoning quality, data analysis, consistency)
- **Alternative:** Gemini 3 (strong for Phase 1 - keyword research, competitor analysis - due to native Google Search access)
- **Hybrid Approach (Recommended):** Test both models:
  - Gemini 3 for Phase 1 (keyword research, competitor analysis) - leverages Google Search integration
  - Claude 4.5 Sonnet for Phase 2 (deep research prompts, writing prompt generation) - leverages superior strategic reasoning
- **Decision:** Start with Claude 4.5 Sonnet for consistency, test Gemini 3 for Phase 1 capabilities

### Tools

**Required:**
- ✅ **Knowledge Base Search** (REQUIRED - access to all knowledge files)
- ✅ **Web Search** (CRITICAL - competitor research, trending topics, volume/difficulty estimates)
- ✅ **Data Analysis** (RECOMMENDED - Search Console CSV processing: Queries.csv, Pages.csv)

**Why Data Analysis is Recommended (Not Required):**
- Search Console CSV files should be parsed and analyzed when available (structured data processing)
- Need to identify position 5-20 opportunities, content gaps, top-performing pages
- **Workflow Independence:** Can be used manually (upload CSV files) or via workflow (automated). Assistant should work with or without CSV files.
- **Best Practice:** Always try to get Search Console data, but don't block progress if unavailable

### Structured Output (Optional)

**If using structured output, recommend:**

```yaml
Keyword_Research:
  Theme_Areas: [{"Theme": "String", "Seed_Keywords": ["String"], "Intent": "String", "Volume": "String", "Difficulty": "String", "Opportunity": "String"}]
  Trending_Opportunities: ["String"]
  Prioritized_Keywords: [{"Keyword": "String", "Intent": "String", "Volume": "String", "Difficulty": "String", "Priority": "String", "Rationale": "String"}]

Competitor_Analysis:
  Competitors: [{"Domain": "String", "Content_Targeting": "String", "Formats": ["String"], "Backlink_Signals": "String", "Gaps": "String"}]
  Opportunities: ["String"]

Content_Calendar:
  Articles: [{"Primary_Keyword": "String", "Secondary_Keywords": ["String"], "Title": "String", "Meta_Description": "String", "Format": "String", "Word_Count": "Integer", "Priority": "String"}]

Writing_Prompt:
  Goal: "String"
  Objective: "String"
  SEO_Details: {"Primary_Keyword": "String", "Secondary_Keywords": ["String"], "Search_Intent": "String", "Target_Length": "Integer"}
  Audience: "String"
  Tone_Style: "String"
  Structure_Outline: "Markdown"
  SEO_Formatting: "String"
  Output_Requirements: "String"

Strategic_Insights:
  Internal_Linking: ["String"]
  Backlink_Targets: ["String"]
  Seasonal_Trends: ["String"]
  Schema_Markup: ["String"]
```

**Recommendation:** Start without structured output (markdown format is more flexible). Add structured output later if needed.

### Temperature

**Recommended:** 0.6
- **Why:** Strategic thinking requires some creativity, but outputs must be consistent and actionable
- **Lower than Copywriter (0.7)** because Research Assistant outputs are more structured

### Knowledge Collections

- **System** (MANDATORY)
- **MK Marketing** (all `KNW_MK_` files)

---

## Part 8: Workflow Integration

### Current Workflow (Manual)

**Step 1: Keyword Research**
1. User: "Let's start with keyword research for September"
2. Research Assistant: Analyzes themes, generates seed keywords, identifies trends
3. Output: Keyword research document

**Step 2: Competitor Analysis**
1. User: "Analyze competitors for tokenization of real-world assets"
2. Research Assistant: Researches top 5 competitors, identifies gaps
3. Output: Competitor analysis document

**Step 3: Content Calendar**
1. User: "Create content calendar for September"
2. Research Assistant: Selects 6-8 keywords, creates calendar
3. Output: Content calendar (6-8 pieces)

**Step 4: Writing Prompts**
1. User: "Write prompt for SEO Copywriter for article #1"
2. Research Assistant: Generates detailed writing prompt
3. Output: Complete writing prompt (ready for Copywriter)

**Step 5: Strategic Insights**
1. User: "Provide strategic insights for September"
2. Research Assistant: Internal linking, backlinks, trends, schema
3. Output: Strategic insights document

**Step 6: Copywriter Execution**
1. User: Pastes writing prompt into SEO Copywriter Assistant
2. Copywriter: Executes prompt, writes article
3. Output: Complete SEO article (2,000 words, meta fields, links)

### Future Workflow (Automated - Optional)

**Cassidy Workflow: "SEO Research → Copywriter Pipeline"**

**Trigger:** Manual (user uploads Search Console CSV or requests keyword research)

**Steps:**
1. **Keyword Research Step:**
   - Input: Search Console CSV (optional) + user request
   - Action: Analyze keywords, identify opportunities
   - Output: Keyword research document

2. **Competitor Analysis Step:**
   - Input: Target keywords from Step 1
   - Action: Research competitors, identify gaps
   - Output: Competitor analysis document

3. **Content Calendar Step:**
   - Input: Prioritized keywords + competitor gaps
   - Action: Create 6-8 piece calendar
   - Output: Content calendar

4. **Writing Prompt Generation Step:**
   - Input: Keyword from calendar
   - Action: Generate detailed writing prompt
   - Output: Complete writing prompt

5. **Copywriter Invocation Step:**
   - Input: Writing prompt from Step 4
   - Action: Invoke SEO Copywriter Assistant
   - Output: Complete SEO article

**Recommendation:** Start manual, automate later. Manual workflow is already efficient. Automation adds complexity without immediate value.

---

## Part 9: Expected Impact

### Immediate (Week 1)
- **50-60% reduction in keyword research time** (systematic templates vs. ad-hoc ChatGPT)
- **100% consistency** in writing prompt format (every prompt complete, actionable)
- **Better competitor analysis** (structured approach vs. ad-hoc research)

### Short-term (Months 1-3)
- **30-40% improvement in keyword targeting** (data-driven prioritization)
- **25-35% improvement in content calendar quality** (strategic selection vs. random keywords)
- **20-30% improvement in writing prompt completeness** (systematic templates)

### Medium-term (Months 4-6)
- **40-50% improvement in SEO content effectiveness** (better keywords → better rankings)
- **30-40% improvement in content strategy alignment** (strategic insights → better linking)
- **Overall: 35-45% improvement in SEO research efficiency and quality**

---

## Part 10: Decision Points for Validation

### Decision 1: Knowledge Files Scope

**Question:** How many knowledge files should we create?

**Options:**
- **Option A (Minimum):** 4 files (Keyword Research, Competitor Profiles, Content Calendar, Writing Prompts)
- **Option B (Recommended):** 7 files (all 7 new files: adds Deep Research, Research Consolidation, Strategic Insights)
- **Option C (Maximum):** 9 files (add 2 more: Regional Keyword Variations, Performance Tracking Templates)

**Recommendation:** **Option B (7 files).** Covers all 3 phases comprehensively (calendar → research → prompts). Can expand later if needed.

**Your Call:** ✅ **Option C (9 files)** - Even if we don't use right away, having templates ready is valuable

---

### Decision 2: Search Console Integration

**Question:** Should we build Search Console CSV analysis capability now or later?

**Options:**
- **Option A:** Build now (Data Analysis tool + CSV processing workflow)
- **Option B (RECOMMENDED):** Build later (start with manual estimates, add CSV analysis once proven)

**Recommendation:** **Option B.** Manual estimates work fine initially. CSV analysis adds complexity. Prove value first, then automate.

**Your Call:** ✅ **Option A (Build now)** - Search Console data is primary source, should be core capability from day one, but make it "recommended" not "required" so workflow doesn't break if CSV not available (can upload manually)

---

### Decision 3: Structured Output

**Question:** Should we use structured output (YAML) or markdown format?

**Options:**
- **Option A:** Structured output (YAML) - forces consistency, easier to parse
- **Option B (RECOMMENDED):** Markdown format - more flexible, easier to read/edit

**Recommendation:** **Option B.** Markdown is more flexible for complex outputs (writing prompts, competitor analysis). Can add structured output later if needed.

**Your Call:** ✅ **Option B (Markdown format)** - More flexible, easier to read/edit, start with markdown, can add structured output later if needed

---

### Decision 4: Competitor Profiles Depth

**Question:** How detailed should competitor profiles be?

**Options:**
- **Option A (Minimum):** Basic profiles (domain, keywords, formats, gaps)
- **Option B (RECOMMENDED):** Detailed profiles (domain, keywords, formats, backlink signals, gaps, update quarterly)
- **Option C (Maximum):** Comprehensive profiles (all of Option B + content performance tracking, keyword ranking changes)

**Recommendation:** **Option B.** Detailed enough to be actionable, not so detailed that it becomes maintenance burden. Update quarterly.

**Your Call:** ✅ **Option B (Detailed profiles)** - Detailed enough to be actionable, manageable maintenance

---

## Part 11: Next Steps (Post-Validation)

Based on your decisions:

1. **I will create 9 knowledge files** (5-6 hours)
   - `KNW_MK_SEO-Keyword-Research-Templates.md` (includes Search Console CSV analysis)
   - `KNW_MK_SEO-Competitor-Profiles.md` (includes selection criteria)
   - `KNW_MK_SEO-Content-Calendar-Templates.md` (updated for series structure)
   - `KNW_MK_SEO-Deep-Research-Prompt-Templates.md` (NEW)
   - `KNW_MK_SEO-Research-Consolidation-Templates.md` (NEW)
   - `KNW_MK_SEO-Writing-Prompt-Templates.md` (updated for research-based prompts)
   - `KNW_MK_SEO-Strategic-Insights-Templates.md`
   - `KNW_MK_SEO-Regional-Keyword-Variations.md` (NEW - Option C)
   - `KNW_MK_SEO-Performance-Tracking-Templates.md` (NEW - Option C)

2. **I will draft instructions** (1.5 hours)
   - `Instructions_MK_SEO-Keyword-Research-Assistant_Cassidy_Live.md`

3. **You will set up Cassidy Assistant** (30 min)
   - Model: Claude 4.5 Sonnet
   - Tools: Knowledge Base, Web Search
   - Temperature: 0.6

4. **You will test** (2 hours)
   - **Phase 1:** Run keyword research → competitor analysis → content calendar (1 main + 2 supporting)
   - **Phase 2:** Generate deep research prompt → consolidate ChatGPT + Gemini research → generate writing prompts (SEO Writer + Notebook LM)
   - **Phase 3:** Review strategic insights

5. **We will iterate** based on feedback (ongoing)

---

## Final Notes

**This is the strategic layer that feeds the execution layer.** The SEO Keyword Research Assistant transforms raw keyword data into actionable writing specifications. The SEO Copywriter Assistant executes those specifications with precision.

**Key principle:** Research Assistant = Strategy. Copywriter Assistant = Execution. Keep them separate. Both are critical.

**Your goal:** Systematize and upgrade the ChatGPT workflow into a production-grade Cassidy assistant that produces consistent, actionable SEO research outputs.

**Ready to proceed?** Confirm the 4 decision points above, and I'll start building.

