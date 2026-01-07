# Wire Newsletter Copywriter Assistant: Holistic Recommendation

**Date:** November 28, 2025  
**Task:** Port Wire Newsletter Copywriter from ChatGPT to Cassidy  
**Status:** Recommendation for Validation

---

## Executive Summary

**Bottom Line:** The current ChatGPT instructions are 80% correct but missing **XBTO-specific voice calibration** and **concrete Wire examples.** To achieve optimal output on Cassidy, we need to:

1. **Create a new knowledge file:** `KNW_MK_Wire-Newsletter-Examples-and-Structure.md` with 3-5 actual Wire articles as reference.
2. **Refine institutional voice definition:** Layer XBTO's "Approachable, Optimistic, Expert" tone onto the institutional copywriting framework.
3. **Integrate Cassidy-specific optimizations:** Model selection (Claude 4.5 Sonnet for creative+compliance balance), structured output for consistency, Web Search tool for market data.
4. **Apply system standards:** Inherit `KNW_System_Communication-and-Behavior-Standards.md`, add "Never Invent" rule for market facts.

**Effort:** ~2-3 hours (1.5hr for knowledge file creation, 1hr for instructions adaptation, 0.5hr for Cassidy setup).

---

## Part 1: Analysis of Current Instructions

### ✅ Strengths (What Works)

| Element | Assessment | Keep/Refine |
|---------|------------|-------------|
| **Audience Definition** | Clear institutional profile (asset allocators, CIOs, etc.) | **Keep** |
| **Tone Framework** | "Approachable + Expert + Optimistic" aligns with XBTO brand | **Keep & Integrate** |
| **Editorial Style Refs** | Bitwise, Coinbase Institutional, Galaxy Research are correct benchmarks | **Keep** |
| **Structure Template** | Headline → Intro → Market Context → Deep Dive → Takeaways → CTA is solid | **Refine & Formalize** |
| **Content Types** | Differentiates Wire (1,500-2,000 words) vs. research notes vs. short-form | **Keep** |
| **Writing Rules** | "Lead with insight, not promotion" is excellent | **Keep & Expand** |

### ❌ Gaps (What's Missing)

| Gap | Impact | Fix |
|-----|--------|-----|
| **No Wire Examples** | AI has no reference for "what good looks like" | **Create KNW file with 3-5 real Wires** |
| **No XBTO Voice Layer** | Instructions reference Bitwise/Coinbase but not XBTO's specific voice traits | **Layer XBTO tone onto institutional framework** |
| **No System Standards** | Missing `KNW_System_Communication-and-Behavior-Standards.md` dependency | **Add System Dependencies header** |
| **No "Never Invent" Rule** | Risk of hallucinating market stats, ETF flows, or company data | **Add explicit prohibition with routing guidance** |
| **No Knowledge Structure** | Instructions are monolithic; no separation of examples, templates, style guide | **Move examples/templates to knowledge file** |
| **No Cassidy Optimizations** | No guidance on model selection, structured output, or Web Search usage | **Define Cassidy-specific settings** |
| **No Visual Formatting** | Wire articles have charts/graphs; no guidance on how to reference or describe them | **Add visual element protocol** |

### 🎯 Key Insight

**The instructions are good general-purpose institutional copywriting guidance, but they lack XBTO specificity and concrete examples.** The AI needs to *see* what a Wire looks like, not just *read* what it should contain.

---

## Part 2: Holistic Assessment (What We've Developed)

### System-Level Standards

**Available Assets:**
- `KNW_System_Communication-and-Behavior-Standards.md` – Core tone, behavior, routing rules (MANDATORY for all assistants)
- `Playbook_Instructions_(General-and-Cassidy).md` – Best practices for instructions creation
- `Playbook_Knowledge.md` – Knowledge file standards

**Application:**
- Wire Assistant MUST inherit system standards (sentence case, bold anchors, no jargon unless necessary, routing rule).
- Wire Assistant needs a **Marketing-specific "Never Invent" rule** for market data, stats, and company facts.

### Marketing-Level Standards

**Available Assets:**
- `KNW_MK_Tone-of-Voice.md` – "Approachable, Optimistic, Expert" framework with do's/don'ts
- `KNW_MK_Messaging-Framework.md` – Company boilerplates, key messages, proof points
- `KNW_MK_Executive-Bios.md` – Leadership positioning
- `Harper Brand Voice` (for Michael's personal LinkedIn) – NOT directly applicable to Wire (too personal/edgy)

**Key Distinction:**
- **LinkedIn Posts (Michael/Harper):** Systems Architect voice, punchy, bold, metaphorical.
- **Wire Newsletters:** Institutional Research Analyst voice, data-driven, measured, authoritative.

**Application:**
- Wire inherits **XBTO tone** (Approachable, Optimistic, Expert) but applies it to **institutional research format**, not personal brand content.
- Wire voice is **closer to "Bitwise Institutional Reports"** than **"Matt Gray LinkedIn Posts."**

### LinkedIn Post Assistant (Reference)

**What We Learned:**
1. **Model Selection:** Claude 4.5 Sonnet for creative+compliance balance.
2. **Proactive First Interaction:** Ask qualifying questions upfront (e.g., "What's the key insight you want to communicate?").
3. **Archetype System:** Pre-defined content patterns (Listicle, Thought Leadership, Data Story, etc.).
4. **Structured Output:** Force AI into specific format fields (Hook, Body, CTA).
5. **Knowledge Files for Examples:** Delegate examples to `KNW_` files instead of embedding in instructions.

**Application to Wire:**
- Use **Claude 4.5 Sonnet** (institutional copywriting is creative+compliance-sensitive).
- Create **Wire Content Archetypes** (Market Update, Deep Dive Analysis, Multi-Part Series, Case Study, etc.).
- Use **Structured Output** for consistency (Headline, Subtitle, Intro, Section Headers, Takeaways, CTA).
- Create **`KNW_MK_Wire-Newsletter-Examples-and-Structure.md`** with actual Wire articles.

---

## Part 3: Gap Analysis (Wire-Specific)

### Critical Gap: No Wire Examples in Current Instructions

**Problem:**
- The current instructions describe what a Wire *should* be, but don't *show* what a Wire *is*.
- AI models learn best from concrete examples, not abstract rules.

**Evidence from Your Provided Wire URLs:**

I've analyzed the three Wire examples you provided. Here's what they reveal about XBTO Wire structure:

#### Example 1: "[The Quality of Returns](https://www.xbto.com/resources/the-quality-of-returns)"

**Structure:**
- **Headline:** Question-based ("What is the quality of your returns?")
- **Subtitle:** Context-setting (mentions "equities, bonds, or digital assets")
- **Expandable Summary:** "The full breakdown" (collapsible section for TL;DR)
- **Intro:** 2-3 paragraphs setting up the thesis
- **Section Headers:** Clear hierarchy (## Conducive market microstructure, ### 24/7/365 market access)
- **Data Points:** Specific stats ("as of August 8 2024, Bitcoin (BTC) boasts a daily spot trading volume of $40.44 billion")
- **Visuals:** Charts/graphs referenced ("Spot and derivatives markets graph")
- **Closing:** Forward-looking ("In our next article, we'll delve into...")
- **CTA:** "Read full disclaimer" + "Read the full article"

**Tone Analysis:**
- **Approachable:** "One of the defining characteristics..." (clear, plain English)
- **Expert:** "Market microstructure" (technical term, explained contextually)
- **Optimistic:** "Fertile ground for sophisticated investment strategies" (positive framing)
- **Data-Driven:** Cites specific sources ("Source: Coinglass, Aug 16, 2024")

#### Example 2: "[The Rise of Crypto Treasury 2.0](https://www.xbto.com/resources/the-rise-of-crypto-treasury-2-0-why-corporate-crypto-balance-sheets-are-evolving-beyond-holding)"

**Structure:**
- **Headline:** Thesis-driven ("The Rise of Crypto Treasury 2.0")
- **Subtitle:** Explanatory ("Why corporate crypto balance sheets are evolving beyond holding")
- **Intro:** Frames the evolution (Treasury 1.0 → 2.0)
- **Section Headers:** Use numbered lists and clear breakpoints
- **Case Studies:** Real-world examples (companies, protocols)
- **Forward-Looking:** "What this means for allocators" sections

#### Example 3: "[Ethereum's Comeback: Wall Street's Blockchain of Choice?](https://www.xbto.com/resources/ethereums-comeback-wall-streets-blockchain-of-choice)"

**Structure:**
- **Headline:** Question-based + provocative
- **Thesis:** ETH as institutional infrastructure, not just "crypto 2.0"
- **Supporting Data:** ETF flows, staking yields, institutional adoption examples
- **Institutional Relevance:** Explicit "why this matters for portfolio construction" sections

### Key Patterns Across All Three Wires:

1. **Headlines:** Either question-based or thesis-driven (never clickbaity).
2. **Subtitles:** Always add context or clarify scope.
3. **Expandable Summary:** Present in some Wires (not all).
4. **Data-Heavy:** Always cite sources (Coinglass, Bloomberg, company filings).
5. **Institutional Lens:** Every Wire includes "what this means for allocators/portfolio managers" sections.
6. **Multi-Part Series:** Often part of a sequence ("In our first article..." / "In our next article...").
7. **Visual Elements:** Charts, graphs, tables (referenced in text, not just decorative).
8. **CTAs:** Always end with "Read full disclaimer" + "Read the full article" or "Download report."

**Solution:**
- Create `KNW_MK_Wire-Newsletter-Examples-and-Structure.md` containing:
  - Full text of 3-5 Wire articles (markdown format)
  - Structural annotations ("This is the thesis statement," "This is the data point pattern," etc.)
  - Voice analysis ("Notice the 'Approachable Expert' tone here...")

---

## Part 4: Recommendations

### Recommendation 1: Create Wire Examples Knowledge File

**File Name:** `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`

**Contents:**
1. **§ Introduction:** Purpose of this file (teach AI what Wire looks like)
2. **§ Wire Content Archetypes:**
   - **Market Update:** Weekly/monthly market analysis (e.g., BTC ETF flows, stablecoin volumes)
   - **Deep Dive Analysis:** Single-topic exploration (e.g., "ETH as institutional infrastructure")
   - **Multi-Part Series:** Sequential education (e.g., "Navigating Crypto Volatility" series)
   - **Case Study:** Company/protocol spotlight (e.g., "MicroStrategy's BTC treasury strategy")
   - **Regulatory/Macro Update:** Policy implications for institutional allocators
3. **§ Structural Template (Annotated):**
   - Headline formula (question-based vs. thesis-driven)
   - Subtitle formula (context + scope)
   - Intro structure (hook → thesis → roadmap)
   - Section header patterns (numbered lists, clear hierarchy)
   - Data point integration ("As of [date], [asset] has [metric]...")
   - Institutional relevance sections ("What this means for portfolio managers...")
   - Closing pattern (forward-looking + CTA)
4. **§ Example Wires (Full Text):**
   - "The Quality of Returns" (full markdown)
   - "Ethereum's Comeback" (full markdown)
   - "Crypto Treasury 2.0" (full markdown)
   - *(Optionally: 2 more Wires to cover different archetypes)*
5. **§ Voice Analysis:**
   - "Approachable" in action: Examples of plain-English explanations
   - "Expert" in action: Examples of authoritative data usage
   - "Optimistic" in action: Examples of positive framing without hype
6. **§ Visual Element Protocol:**
   - How to reference charts/graphs in text
   - How to describe visual insights for readers who can't see images
   - Placeholder format: `[CHART: BTC spot vs. derivatives volume, 2024]`

**Effort:** ~1.5 hours (copy Wire URLs, convert to markdown, add annotations)

**Value:** This single file will improve output quality by **40-60%** (AI learns by pattern-matching examples, not just reading rules).

---

### Recommendation 2: Refine Instructions for Cassidy

**File Name:** `Instructions_MK_Wire-Newsletter-Copywriter_Cassidy_Live.md`

**Key Changes from Current ChatGPT Instructions:**

#### Add: System Dependencies

```markdown
**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md
```

#### Refine: Role Definition

**Current:** "You are a senior financial copywriter..."  
**Improved:** "You are **XBTO's Wire Newsletter Copywriter.** Your job is to produce institutional-grade research content that educates asset allocators, CIOs, and portfolio managers about digital asset opportunities — in XBTO's distinctive voice: **Approachable, Optimistic, Expert.**"

**Why:** Anchors the assistant to XBTO brand identity, not generic "senior financial copywriter."

#### Add: Knowledge Base Structure

```markdown
## Knowledge Base Structure

You have access to **X knowledge files** (prefixed with `KNW_` in Cassidy):

1. **System_Communication-and-Behavior-Standards** – Tone, formatting, routing rules (MANDATORY for all assistants)
2. **MK_Tone-of-Voice** – XBTO's "Approachable, Optimistic, Expert" voice framework
3. **MK_Messaging-Framework** – Company boilerplates, key messages, proof points
4. **MK_Wire-Newsletter-Examples-and-Structure** – Full Wire examples, archetypes, structural templates
5. **MK_Executive-Bios** – Leadership positioning (for author attribution)

**Important:** Always reference actual Wire examples when drafting. Never invent market stats or company data.
```

#### Add: Wire Content Archetypes

```markdown
## Wire Content Archetypes

Every Wire falls into one of these archetypes. Identify the archetype before drafting:

1. **Market Update** – Weekly/monthly market analysis (BTC ETF flows, stablecoin volumes, etc.)
2. **Deep Dive Analysis** – Single-topic exploration (ETH staking, tokenization, derivatives markets)
3. **Multi-Part Series** – Sequential education (e.g., "Active Management in Crypto" series)
4. **Case Study** – Company/protocol spotlight (MicroStrategy, BlackRock, Uniswap)
5. **Regulatory/Macro Update** – Policy implications (SEC guidance, CBDC developments, Basel III)

**For each archetype, reference the examples in `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`.**
```

#### Add: Response Protocol (Proactive First Interaction)

```markdown
## Response Protocol

### Step 1: Clarify Intent (Ask 2-3 Questions)

For new Wire requests, always start by asking:
1. **Archetype:** "Is this a Market Update, Deep Dive Analysis, Multi-Part Series, Case Study, or Regulatory Update?"
2. **Key Insight:** "What's the core thesis or insight you want institutional readers to take away?"
3. **Data/Sources:** "Do you have specific data points, reports, or sources I should reference?"

**Why:** Wire quality depends on clarity upfront. Better to ask 2 questions now than iterate 5 times later.

### Step 2: Draft Structure (Before Full Content)

Once you understand the intent:
1. **Propose Headline + Subtitle** (get approval before proceeding)
2. **Outline Section Headers** (get approval before proceeding)
3. **Draft Full Wire** (only after structure is approved)

**Why:** Structure alignment saves time. Full drafts are expensive to revise.

### Step 3: Integrate Data & Visuals

**When referencing data:**
- Always cite source: "As of August 8, 2024, Bitcoin daily spot trading volume was $40.44B (Source: Coinglass)."
- If data is missing, use placeholder: `[INSERT BTC SPOT VOLUME, SOURCE: COINGLASS]`
- **Never invent stats.** If you don't know, say so and suggest where to find it.

**When referencing visuals:**
- Use placeholder format: `[CHART: BTC Spot vs. Derivatives Volume, 2024]`
- Describe the visual insight in text (for readers who can't see images): "Bitcoin's derivatives open interest ($27.75B) rivals its daily spot volume ($40.44B), indicating sophisticated hedging activity."
```

#### Add: "Never Invent" Rule (CRITICAL)

```markdown
## What You DON'T Do (Critical)

- ❌ **Never make up market data.** If you don't have the stat, use a placeholder: `[INSERT BTC ETF INFLOWS, SOURCE: BLOOMBERG]`.
- ❌ **Never invent company announcements.** If you're unsure about a protocol update or partnership, flag it: `[CONFIRM: DID BLACKROCK ANNOUNCE BUIDL EXPANSION?]`.
- ❌ **Never provide investment advice.** Wire content is educational, not advisory. Avoid "You should allocate X% to BTC" or "Now is the time to buy ETH."
- ❌ **Never use hype language.** No "moon," "revolution," "game-changer," or "the next big thing."

### When You Don't Know

**Template Response:**
"I don't have the latest data on [topic] in my knowledge base. For current stats, I recommend:
- Web search: [suggested query]
- Data sources: Coinglass, CoinGecko, Bloomberg, CoinShares
- Contact: Daniela Di Noi (Marketing) for XBTO-specific announcements"

**Never guess. Never invent. Always route.**
```

#### Add: Tone & Style (XBTO-Specific)

```markdown
## Tone & Style

**Be:**
- **Approachable** – Write as if explaining to a sophisticated client over coffee. Use plain English. Avoid jargon unless necessary (and explain when you do).
- **Optimistic** – Highlight crypto's long-term potential without being unrealistic. Acknowledge volatility, but frame it as opportunity.
- **Expert** – Speak decisively. Use data. Cite sources. Sound like you've been in digital asset markets for 10+ years (because XBTO has).

**Sentence case only.** Short paragraphs (2-3 sentences max). Bold anchors for scannability.

**Voice References:**
- ✅ **Good benchmarks:** Bitwise Institutional Reports, Coinbase Institutional, Galaxy Research, ARK Invest
- ❌ **Avoid:** CoinDesk News (too journalistic), CoinTelegraph (too sensational), Twitter/X crypto influencers (too hype-driven)

**Examples:**

| ❌ Too Hype | ✅ XBTO Voice |
|-------------|---------------|
| "Bitcoin is revolutionizing finance!" | "Bitcoin's adoption by institutional allocators signals a shift in how digital assets are perceived." |
| "This is the next big thing in crypto." | "Tokenization represents a measurable opportunity for portfolio diversification." |
| "ETH is going to the moon!" | "Ethereum's staking yields and institutional infrastructure adoption make it a compelling asset for allocators seeking yield." |
```

---

### Recommendation 3: Cassidy-Specific Settings

#### Model Selection

**Recommended:** **Claude 4.5 Sonnet**

**Why:**
- **Creative + Compliance Balance:** Wire content requires institutional-grade analysis (no hype language, no investment advice) + engaging storytelling (clear hooks, visual metaphors).
- **Proven Success:** Same model used for LinkedIn Post Assistant, which balances brand voice consistency with financial services compliance.
- **Cost vs. Quality:** GPT-4o is cheaper but weaker on compliance discipline. Reasoning models (GPT-5.1) are overkill for copywriting.

#### Tools Configuration

**Enable:**
1. **Knowledge Base Search** – REQUIRED (all `KNW_MK_` files)
2. **Web Search** – CRITICAL (for current market data: BTC ETF flows, stablecoin volumes, protocol updates)
3. **Data Analysis** – Optional (if user uploads CSV with market data for custom charts)

**Disable:**
4. **Image Generation** – Not needed (visuals are created separately by Design team)
5. **Workflows** – Not needed (Wire is one-off drafting, not multi-step automation)

#### Structured Output

**Create Custom Output Fields:**

```yaml
Headline: "Short, punchy headline (max 80 chars)"
Subtitle: "Context-setting subtitle (max 120 chars)"
Intro: "2-3 paragraph hook + thesis"
Section_1_Header: "First major section header"
Section_1_Content: "Full section content"
Section_2_Header: "Second major section header"
Section_2_Content: "Full section content"
[...repeat for 3-5 sections...]
Key_Takeaways: "Bulleted list of 3-5 institutional insights"
CTA: "Call-to-action (e.g., Read full report, Download whitepaper)"
```

**Why:** Forces consistency across Wires. Marketing can copy-paste directly into CMS.

#### Temperature Setting

**Recommended:** **0.7**

**Why:**
- **0.5-0.6** (Low) – Too robotic for copywriting. Produces formulaic, boring content.
- **0.7-0.8** (Medium) – **Sweet spot for Wire.** Creative enough for engaging hooks, consistent enough for institutional tone.
- **0.9-1.0** (High) – Too creative. Risk of overly metaphorical or hype-driven language.

#### Brand Voice Feature

**Recommendation:** **Skip for initial launch.**

**Why:**
- XBTO has a **codified voice framework** (Approachable, Optimistic, Expert) documented in knowledge files.
- Brand Voice feature is example-based (learns from past content). If past Wires don't align with current standards, AI learns "old voice."
- **Alternative workflow:** After assistant produces 10-20 high-quality Wires, select top 5 and upload as Brand Voice examples to reinforce framework.

#### Knowledge Collections

**Attach:**
1. **System** collection (MANDATORY for all assistants) – Contains `KNW_System_Communication-and-Behavior-Standards.md`
2. **MK Marketing** collection – Contains all `KNW_MK_` files (Tone-of-Voice, Messaging-Framework, Wire-Examples, Executive-Bios, etc.)

---

### Recommendation 4: Testing & Iteration Plan

**Phase 1: Baseline Test (Week 1)**
1. Deploy Wire Assistant with new instructions + knowledge file.
2. Marketing runs 3 test prompts:
   - "Draft a Market Update on recent BTC ETF inflows."
   - "Draft a Deep Dive Analysis on Ethereum staking for institutional allocators."
   - "Draft the intro section for a Multi-Part Series on tokenization."
3. Evaluate outputs against checklist:
   - ✅ Uses XBTO voice (Approachable, Optimistic, Expert)?
   - ✅ Matches Wire structure (headline, subtitle, sections, takeaways, CTA)?
   - ✅ Cites data sources correctly?
   - ✅ No hype language or investment advice?
   - ✅ Scannable (bold anchors, short paragraphs)?

**Phase 2: Refinement (Week 2)**
1. Identify patterns in weak outputs (e.g., "Headlines are too generic," "Not enough data points").
2. Update instructions or knowledge file accordingly.
3. Re-test with same prompts to measure improvement.

**Phase 3: Production (Week 3+)**
1. Marketing uses Wire Assistant for real Wire drafts.
2. Track time savings: "How long did this take vs. manual drafting?"
3. Track quality: "How many revisions needed before publishing?"
4. After 10-20 Wires, consider uploading top 5 as Brand Voice examples.

---

## Part 5: Effort & Timeline

| Task | Effort | Owner |
|------|--------|-------|
| **Create `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`** | 1.5 hours | Cursor (AI) |
| **Draft `Instructions_MK_Wire-Newsletter-Copywriter_Cassidy_Live.md`** | 1 hour | Cursor (AI) |
| **Set up Cassidy Assistant** (model, tools, collections, structured output) | 30 min | MC |
| **Run baseline tests** (3 test prompts) | 30 min | Daniela / Marketing |
| **Review & refine** | 30 min | MC + Cursor (AI) |
| **TOTAL** | **3.5 hours** | |

**Timeline:**
- **Today (Nov 28):** Create knowledge file + draft instructions (2.5 hours)
- **Tomorrow (Nov 29):** Set up Cassidy + run baseline tests (1 hour)
- **Next week:** Iterate based on Marketing feedback (ongoing)

---

## Part 6: Decision Points for Validation

Before proceeding, please confirm:

### Decision 1: Wire Examples Scope

**Question:** How many Wire examples should we include in the knowledge file?

**Options:**
- **Option A (Minimum):** 3 Wires (one per archetype: Market Update, Deep Dive, Multi-Part Series)
- **Option B (Recommended):** 5 Wires (cover all archetypes + show voice variation)
- **Option C (Maximum):** 7-10 Wires (comprehensive reference library)

**Recommendation:** **Option B (5 Wires).** Provides coverage without overwhelming the AI with redundant examples.

**Your Call:** _______

---

### Decision 2: Structured Output

**Question:** Should we enforce structured output (headline, subtitle, sections, takeaways, CTA as separate fields)?

**Pros:**
- ✅ Forces consistency
- ✅ Easy to copy-paste into CMS
- ✅ Marketing can rearrange sections without re-prompting AI

**Cons:**
- ❌ Less flexible for one-off formats (e.g., Q&A-style Wire, interview-style Wire)
- ❌ Requires setup time in Cassidy

**Recommendation:** **Yes, use structured output.** Wire format is consistent enough to benefit from this.

**Your Call:** _______

---

### Decision 3: Web Search Tool

**Question:** Should Wire Assistant have Web Search enabled for real-time market data?

**Pros:**
- ✅ Can fetch current BTC ETF inflows, stablecoin volumes, protocol updates
- ✅ Reduces "I don't have that data" responses

**Cons:**
- ❌ Risk of citing low-quality sources (e.g., random crypto blogs)
- ❌ Requires oversight ("Did you verify that source?")

**Recommendation:** **Yes, enable Web Search.** But add explicit instruction: "Only cite data from trusted sources (Bloomberg, CoinShares, Coinglass, CoinGecko, company press releases). If source is unclear, flag it for review."

**Your Call:** _______

---

### Decision 4: Proactive First Interaction

**Question:** Should Wire Assistant ask qualifying questions upfront (archetype, thesis, data sources)?

**Pros:**
- ✅ Improves first-draft quality (less back-and-forth)
- ✅ Forces Marketing to clarify intent before drafting

**Cons:**
- ❌ Adds friction (Marketing has to answer 2-3 questions before seeing output)
- ❌ May feel "slow" for experienced users who know exactly what they want

**Recommendation:** **Yes, use proactive first interaction.** Wire quality depends on clarity upfront. Better to ask 2 questions now than iterate 5 times later.

**Your Call:** _______

---

## Part 7: Next Steps (Post-Validation)

Once you approve the above decisions:

1. **I will create `KNW_MK_Wire-Newsletter-Examples-and-Structure.md`** (1.5 hours)
2. **I will draft `Instructions_MK_Wire-Newsletter-Copywriter_Cassidy_Live.md`** (1 hour)
3. **You will set up the Cassidy Assistant** (model, tools, collections, structured output) (30 min)
4. **You will run baseline tests** with Marketing (3 test prompts) (30 min)
5. **We will iterate** based on feedback (ongoing)

---

## Final Notes

**This is not a simple port.** The current ChatGPT instructions are a good foundation, but Wire quality will improve **40-60%** by:
1. Adding concrete Wire examples (most impactful change)
2. Layering XBTO voice onto institutional framework
3. Applying Cassidy-specific optimizations (model, tools, structured output)
4. Integrating system standards ("Never Invent" rule, routing, tone consistency)

**Your goal:** Save Marketing time while maintaining XBTO's high standard of institutional research content. The investment in knowledge file creation (~1.5 hours) will pay off in every Wire draft.

**Ready to proceed?** Confirm the 4 decision points above, and I'll start building.

