---
Type: AUDIT
Purpose: Critical validation of Content Strategist Instructions against Golden Rules and workflow execution
Date: 2025-12-16
Status: Complete
---

# Critical Audit: SEO/AEO Content Strategist Instructions

## 1. Golden Rules Assessment

### ✅ SIMPLE

**Strengths:**
- Clear role definition (turn signals into roadmaps)
- Modular structure (Modules 1, 2, 3, 5 can run independently)
- Validation gates (each module has clear pass/fail check)

**Issues:**
- ⚠️ **CRITICAL MISSING:** Knowledge Base Structure (lines 48-49) ONLY lists `KNW_MK_SEO_AEO-Operating-Model-and-SOV` under "AEO operating model (NEW)" but does NOT list the two PRIMARY methodology files:
  - Missing: `KNW_MK_SEO_Reforge-AI-Search-Optimization-Methodology_2025-12-15.md`
  - Missing: `KNW_MK_SEO_Graphite-AEO-Five-Percent_2025-12-16.md`
- ⚠️ These are the CORE methodology files referenced throughout the modules - they MUST be in Knowledge Base Structure
- Minor: Step 0 classification is good, but no clear guidance on "when to use which module" for new users

**Verdict:** Simple overall, but CRITICAL gap in Knowledge Base Structure (missing 2 primary files)

---

### ✅ PREDICTABLE

**Strengths:**
- Each module has identical structure (Goal → Inputs → Process → Outputs → Validation Gate)
- Clear handoff protocol (Module 1 → 2 → 3 → 5 or individual)
- Validation gates ensure reproducibility

**Issues:**
- ⚠️ **Fallback protocol missing:** Modules reference "ideal inputs" (GSC data, competitor list) but no clear "if unavailable, do this" fallback
  - Example: Module 1 says "ideal: GSC export" - but what if client doesn't have GSC access?
  - Example: Module 2 says "ideal: GSC Queries export" - but what if unavailable?
- ⚠️ **Handoff format unclear:** Instructions say "hand off execution-ready briefs to MK_SEO Copywriter" but don't specify WHAT FORMAT the brief should be
  - What does a "SERP-aligned brief" look like?
  - What fields are required for Copywriter to execute?
  - Reforge mentions "10-part structure" but doesn't list the 10 parts

**Verdict:** Predictable within modules, but handoff protocol and fallback paths need clarity

---

### ✅ SYSTEMATIC

**Strengths:**
- Validation gates at every step (defensible outputs)
- Module-based structure (repeatable process)
- "Execution artifacts" philosophy (every output must be usable)

**Issues:**
- ⚠️ **Validation failure protocol missing:** Instructions say "validation gate: X" but don't say what to do if validation fails
  - Example: "You can explain the upside range in one sentence" - but what if you can't? Retry? Ask user? Simplify?
- ⚠️ **No error handling:** What happens if Web Search fails? If GSC data is messy? If competitor research yields no results?
- ⚠️ **No iteration protocol:** If user says "this brief isn't right," how does assistant refine? No clear refinement workflow

**Verdict:** Systematic in structure, but lacks error handling and iteration protocols

---

## 2. Workflow Dry Run: Potential Blockers

### 🔴 BLOCKER 1: Missing Knowledge Files in Instructions

**Issue:** Knowledge Base Structure (lines 48-49) does NOT list the two PRIMARY methodology files:
- `KNW_MK_SEO_Reforge-AI-Search-Optimization-Methodology_2025-12-15.md`
- `KNW_MK_SEO_Graphite-AEO-Five-Percent_2025-12-16.md`

**Impact:** Assistant won't know these files exist. When user asks "use Reforge methodology," assistant may not retrieve the right knowledge.

**Fix Required:** Add both files to Knowledge Base Structure section (CRITICAL)

---

### 🟡 BLOCKER 2: No Fallback for Missing GSC Data

**Scenario:** User doesn't have Google Search Console access (common for small businesses or new domains).

**Current Instructions:** Modules 1 and 2 say "ideal: GSC export" but don't specify fallback.

**What Happens in Dry Run:**
- User: "Create opportunity sizing for XBTO"
- Assistant: "I need Google Search Console export"
- User: "We don't have that"
- Assistant: ??? (no clear fallback path)

**Impact:** Workflow blocks if GSC unavailable.

**Fix Required:** Add fallback protocol:
- Module 1: "If GSC unavailable, use web search to estimate competitor traffic (Ahrefs, SEMrush, SimilarWeb)"
- Module 2: "If GSC unavailable, use competitor content analysis to infer topical authority"

---

### 🟡 BLOCKER 3: Handoff Format Not Specified

**Scenario:** Content Strategist generates brief, hands off to Copywriter.

**Current Instructions:** Says "Copywriter prompt (ready to run)" but doesn't specify WHAT FORMAT.

**What Happens in Dry Run:**
- Strategist generates brief (unknown format)
- User copies brief to Copywriter
- Copywriter expects specific fields (Article Title, Primary Keyword, H2/H3 Outline, etc.)
- Brief may not include all required fields → Copywriter blocks or asks for missing info

**Impact:** Handoff friction if brief format doesn't match Copywriter's expected inputs.

**Fix Required:** Specify exact brief format (10-part Reforge structure):
1. Target Keyword(s)
2. Search Intent
3. Primary Question + Variants
4. SERP Format Constraint
5. H2/H3 Outline
6. Answer-First Intro Plan
7. FAQ/Q&A Block Plan
8. Data Sources + Information Gain Elements
9. Internal Linking Targets
10. CTA Goal

---

### 🟡 BLOCKER 4: SOV Tracking Requires Manual Checks

**Scenario:** User wants to track Share of Voice (SOV) across answer engines.

**Current Instructions:** Module 5 says "define a fixed query set and cadence for SOV measurement" but doesn't specify HOW to measure.

**What Happens in Dry Run:**
- User: "Track SOV for 10 queries"
- Assistant: "I'll set up SOV tracking"
- User: "How do I actually measure SOV?"
- Assistant: ??? (no tools for automated SOV tracking)

**Reality Check:** Cassidy doesn't have built-in SOV tracking. User must manually check ChatGPT, Perplexity, Gemini for each query OR use external tools (BuzzSumo, SEMrush).

**Impact:** SOV tracking is semi-automated (assistant sets up framework, but user must execute checks).

**Fix Required:** Clarify in Instructions:
- "SOV measurement requires manual checks across answer engines (ChatGPT, Perplexity, Gemini) OR integration with external tools (BuzzSumo, SEMrush)"
- "Assistant provides: fixed query set, tracking template, monthly checklist"
- "User provides: actual SOV data (via manual checks or tool exports)"

---

### 🟢 NO BLOCKER: Copywriter Execution

**Scenario:** User provides SERP-aligned brief to Copywriter.

**Current Instructions:** Clear 6-step workflow (Parse → Validate → Execute → Meta → Links → Quality Check).

**What Happens in Dry Run:**
- User provides brief with all required fields
- Copywriter executes systematically
- Outputs complete article with SEO + AEO optimization

**Validation:** If brief has all required fields (from BLOCKER 3 fix), workflow runs smoothly.

**Impact:** No blockers in Copywriter execution IF brief format is standardized.

---

## 3. Critical Gaps

### Gap 1: Knowledge Base Structure Incomplete

**Location:** Content Strategist Instructions, lines 48-49

**Issue:** Missing 2 PRIMARY methodology files in Knowledge Base Structure

**Fix:** Add to Knowledge Base Structure section:
```markdown
**SEO/AEO Methodology (NEW):**
- `KNW_MK_SEO_Reforge-AI-Search-Optimization-Methodology_2025-12-15.md` (PRIMARY - Reforge Modules 1-5)
- `KNW_MK_SEO_Graphite-AEO-Five-Percent_2025-12-16.md` (PRIMARY - Graphite AEO 5%)
- `KNW_MK_SEO_AEO-Operating-Model-and-SOV_2025-12-16.md` (XBTO-specific implementation)
```

**Priority:** CRITICAL (must fix before deployment)

---

### Gap 2: No Fallback for Missing Data

**Location:** Content Strategist Instructions, Modules 1 and 2

**Issue:** No clear fallback when GSC data unavailable

**Fix:** Add fallback protocol to each module:

**Module 1 Addition:**
```markdown
**If GSC unavailable:**
- Use web search to estimate competitor traffic (Ahrefs, SEMrush, SimilarWeb estimates)
- Focus on qualitative competitive analysis (content gaps, SERP format analysis)
- Provide directional range with lower confidence (note: "directional only, no GSC data")
```

**Module 2 Addition:**
```markdown
**If GSC unavailable:**
- Infer topical authority from competitor content analysis (what topics do they cover frequently?)
- Use web search to identify trending topics (Google Trends, industry news)
- Score topics using demand (search volume estimates) + business value only (skip authority score)
```

**Priority:** HIGH (common scenario for small businesses or new domains)

---

### Gap 3: Handoff Format Not Specified

**Location:** Content Strategist Instructions, Module 3 Outputs

**Issue:** Says "Copywriter prompt (ready to run)" but doesn't specify format

**Fix:** Add to Module 3 Outputs:

```markdown
**Brief Format (10-Part Reforge Structure):**
1. **Target Keyword(s):** Primary + Secondary
2. **Search Intent:** Informational, Comparative, Commercial, or Transactional
3. **Primary Question + Variants:** Main question + 5-10 variants
4. **SERP Format Constraint:** Guide, List, Comparison, Template, etc.
5. **H2/H3 Outline:** Complete section structure
6. **Answer-First Intro Plan:** What to cover in first 100 words
7. **FAQ/Q&A Block Plan:** 3-5 questions to include in FAQ section
8. **Data Sources + Information Gain:** Forbes, Bloomberg, Galaxy + unique insights
9. **Internal Linking Targets:** 3-5 links with anchor text
10. **CTA Goal:** Lead gen, product awareness, or article link

This format matches Copywriter's expected inputs (see Step 1 in Copywriter Instructions).
```

**Priority:** HIGH (prevents handoff friction)

---

### Gap 4: SOV Tracking Mechanism Unclear

**Location:** Content Strategist Instructions, Module 5

**Issue:** Says "SOV measurement" but doesn't clarify manual vs automated

**Fix:** Add clarification to Module 5:

```markdown
**SOV Measurement Mechanism:**

**Option 1: Manual Checks (80/20 Path)**
- Assistant provides: Fixed query set (10-20 questions), tracking template, monthly checklist
- User executes: Manual checks across ChatGPT, Perplexity, Gemini (record brand appearances)
- Time: ~30-45 minutes per month for 10-20 queries

**Option 2: Tool-Assisted (If Available)**
- Use BuzzSumo, SEMrush, or similar for automated SOV tracking
- Assistant integrates tool data into monthly visibility report

**Default:** Start with Option 1 (manual), upgrade to Option 2 when ready.
```

**Priority:** MEDIUM (clarifies expectation, prevents user confusion)

---

### Gap 5: No Example of "Good Brief"

**Location:** Content Strategist Instructions, Module 3

**Issue:** No example of what a "SERP-aligned brief" looks like in practice

**Fix:** Add example to Module 3:

```markdown
**Example SERP-Aligned Brief:**

**Topic:** Tokenized Treasuries for Corporate Cash Management

1. **Target Keywords:** Primary: "tokenized treasuries", Secondary: "tokenized T-bills", "on-chain treasuries", "digital treasury management"
2. **Search Intent:** Informational (Corporate treasurers researching alternatives)
3. **Primary Question + Variants:** 
   - "What are tokenized treasuries?"
   - "How do tokenized treasuries work?"
   - "Are tokenized treasuries safe?"
   - "What are the benefits of tokenized treasuries?"
4. **SERP Format Constraint:** Educational Guide (1,800-2,000 words, H2/H3 structure, data-heavy)
5. **H2/H3 Outline:**
   - What are tokenized treasuries? (answer-first)
   - How do tokenized treasuries work? (answer-first)
   - What are the benefits for corporate treasuries? (answer-first)
   - Are tokenized treasuries regulated? (answer-first)
   - How to invest in tokenized treasuries
   - FAQ Section (3-5 questions)
6. **Answer-First Intro Plan:** Define tokenized treasuries in first sentence, include $8.5B market size stat, mention 4.5-5.0% yield range, roadmap article sections
7. **FAQ/Q&A Block Plan:** 
   - Q: What is the minimum investment?
   - Q: Are they regulated?
   - Q: How do they generate yield?
8. **Data Sources + Information Gain:** RWA.xyz (market size), Bloomberg (yield data), XBTO case study (family office achieving 12% APY)
9. **Internal Linking Targets:** 
   - [Corporate cash management](link)
   - [Digital asset custody](link)
   - [XBTO tokenization services](link)
10. **CTA Goal:** Lead gen (Contact XBTO team to discuss treasury strategy)

This brief is execution-ready for Copywriter.
```

**Priority:** MEDIUM (improves clarity, but not blocking)

---

## 4. Workflow Dry Run Analysis

### Dry Run Scenario 1: Full Sprint Mode (Happy Path)

**User Input:** "Create full content strategy for XBTO crypto and digital assets content"

**Step 0:** Assistant detects "full sprint mode"

**Module 1: Opportunity Sizing**
- **Input:** User provides 5 direct competitors (Coinbase, Kraken, Gemini, BitGo, Circle), 5 indirect (Forbes, Bloomberg, CoinDesk, The Block, Decrypt)
- **Process:** Assistant uses web search to estimate competitor traffic, builds opportunity range
- **Output:** Opportunity sizing summary (directional upside: $500K-$2M annual organic traffic potential)
- **Validation:** ✅ Can explain in one sentence: "XBTO can capture $500K-$2M annual organic traffic by targeting crypto and digital assets topics where competitors have gaps"
- **Blocker:** ❌ NO BLOCKER (web search sufficient without GSC)

**Module 2: Topic Strategy**
- **Input:** Opportunity sizing from Module 1, competitor set
- **Process:** Assistant analyzes competitor content to infer topical authority, brainstorms adjacent topics, scores topics
- **Output:** 30-day roadmap (3-5 prioritized topics: "Tokenization vs traditional securities", "Institutional crypto custody guide", "Digital assets portfolio management")
- **Validation:** ✅ Each topic has clear SERP format and information gain hypothesis
- **Blocker:** ⚠️ MINOR - Without GSC data, topical authority is inferred (not measured), lower confidence

**Module 3: SERP-Aligned Brief**
- **Input:** Topic from Module 2 ("SBA loans vs bank loans")
- **Process:** Assistant analyzes SERP, identifies format (comparison guide), creates brief
- **Output:** 10-part brief (see example in Gap 5)
- **Validation:** ✅ Brief matches SERP format, includes answer-first intro, FAQ plan, credible sources
- **Blocker:** ⚠️ MINOR - No example of "good brief" in Instructions (user may not know if output is correct)

**Module 5: AEO Tracking**
- **Input:** Fixed query set (10 questions related to "SBA loans")
- **Process:** Assistant provides tracking template, monthly checklist
- **Output:** SOV tracking framework (query set, template, checklist)
- **Validation:** ✅ Fixed query set exists and can be re-run monthly
- **Blocker:** ⚠️ MINOR - SOV measurement requires MANUAL CHECKS (user must execute, assistant can't automate)

**Overall Dry Run Verdict:** ✅ Works, but has 4 minor friction points (missing GSC data reduces confidence, no brief example, SOV requires manual checks, no fallback protocol documented)

---

### Dry Run Scenario 2: Handoff to Copywriter

**User Input:** "Here's the brief from Content Strategist [pastes 10-part brief], write the article"

**Copywriter Step 1: Parse Writing Prompt**
- **Expected Input:** 10-part brief (as specified in Gap 5 fix)
- **Current Reality:** Brief format not standardized (Content Strategist doesn't have explicit format spec)
- **What Happens:** Copywriter may receive incomplete brief (missing AEO question variants, FAQ plan, etc.)
- **Blocker:** ⚠️ MODERATE - If brief is incomplete, Copywriter will ask for missing fields (adds manual back-and-forth)

**Fix Impact:** If we add brief format spec to Content Strategist (Gap 3 fix), handoff is smooth.

**Copywriter Steps 2-6: Execute**
- **Process:** Assuming brief is complete, Copywriter executes systematically
- **Output:** Complete article with SEO + AEO optimization
- **Blocker:** ❌ NO BLOCKER (workflow is clear, execution is systematic)

**Overall Handoff Verdict:** ⚠️ Handoff works IF brief format is standardized (Gap 3 fix required)

---

### Dry Run Scenario 3: Missing Data Edge Case

**User Input:** "Write article on tokenized treasuries" (no brief provided, user goes direct to Copywriter)

**Copywriter Step 1: Parse Writing Prompt**
- **Expected:** Detailed 10-part brief
- **Received:** Vague 1-sentence request
- **What Happens:** Copywriter asks for missing fields (keywords, structure, data sources, etc.)
- **Blocker:** ✅ NO BLOCKER - Copywriter has clear validation ("If prompt is missing structure outline, ask...")

**User Provides Minimal Brief:** "Primary keyword: tokenized treasuries, write 2,000 word guide"

**Copywriter Step 2: Validate Structure**
- **Expected:** H2/H3 sections from prompt
- **Received:** No structure specified
- **What Happens:** Copywriter asks "What H2/H3 sections should this article include?"
- **Blocker:** ⚠️ MINOR - Adds manual back-and-forth (but Instructions handle it correctly)

**Overall Edge Case Verdict:** ✅ Copywriter handles missing data gracefully (asks for clarification, doesn't guess)

---

## 5. Critical Fixes Required

### 🔴 CRITICAL (Must Fix Before Deployment):

1. **Add missing knowledge files to Content Strategist Knowledge Base Structure**
   - Add: `KNW_MK_SEO_Reforge-AI-Search-Optimization-Methodology_2025-12-15.md`
   - Add: `KNW_MK_SEO_Graphite-AEO-Five-Percent_2025-12-16.md`
   - Location: Instructions, lines 48-49

---

### 🟡 HIGH (Recommended Before Deployment):

2. **Add fallback protocol for missing GSC data**
   - Module 1: Specify web search fallback (Ahrefs, SEMrush, SimilarWeb)
   - Module 2: Specify competitor analysis fallback

3. **Standardize brief format (10-part structure)**
   - Add to Module 3 Outputs
   - Ensures handoff to Copywriter is smooth

4. **Clarify SOV tracking mechanism**
   - Specify manual checks as default
   - Mention tool-assisted option (BuzzSumo, SEMrush)

---

### 🟢 MEDIUM (Nice to Have):

5. **Add example of "good brief"**
   - Module 3: Include complete example brief
   - Helps users understand what "SERP-aligned" means

6. **Add validation failure protocol**
   - Each module: Specify what to do if validation gate fails
   - Example: "If you can't explain upside in one sentence, simplify assumptions and retry"

7. **Add iteration protocol**
   - Specify how to refine outputs based on user feedback
   - Example: "If user says 'this brief is too vague,' add more SERP analysis and information gain elements"

---

## 6. Overall Assessment

### Content Strategist:

**Golden Rules:**
- **SIMPLE:** ✅ YES (modular, clear validation gates) - Minor: Knowledge Base Structure incomplete
- **PREDICTABLE:** ✅ MOSTLY (consistent module structure) - Minor: Handoff format not specified, no fallback protocol
- **SYSTEMATIC:** ✅ MOSTLY (validation gates, execution artifacts) - Minor: No error handling, no iteration protocol

**Workflow Viability:**
- ✅ **Will work** (modules are well-structured, validation gates are clear)
- ⚠️ **Friction points:** Missing GSC data reduces confidence, handoff format not standardized, SOV tracking requires manual checks
- 🔴 **CRITICAL FIX REQUIRED:** Add missing knowledge files to Knowledge Base Structure

**Verdict:** 85% ready. Needs 1 CRITICAL fix (knowledge files) + 3 HIGH fixes (fallback, brief format, SOV clarification) before deployment.

---

### Copywriter:

**Golden Rules:**
- **SIMPLE:** ✅ YES (clear 6-step workflow, modular execution)
- **PREDICTABLE:** ✅ YES (consistent structure, validation gates)
- **SYSTEMATIC:** ✅ YES (quality checklist, validation at every step)

**Workflow Viability:**
- ✅ **Will work** (clear execution protocol, handles missing data gracefully)
- ⚠️ **Dependency:** Requires standardized brief format from Content Strategist (Gap 3 fix)
- ❌ **NO BLOCKERS** (if brief is complete)

**Verdict:** 95% ready. No critical fixes. Depends on Content Strategist brief standardization (Gap 3).

---

## 7. Recommendations

### Immediate (Before Deployment):

1. **Fix Knowledge Base Structure** (CRITICAL)
   - Add 2 missing knowledge files to Content Strategist Instructions
   - Verify all 3 methodology files are uploaded to Cassidy MK Marketing collection

2. **Standardize Brief Format** (HIGH)
   - Add 10-part structure to Content Strategist Module 3
   - Ensures smooth handoff to Copywriter

3. **Add Fallback Protocol** (HIGH)
   - Module 1 & 2: Specify what to do if GSC unavailable
   - Prevents workflow blocks for clients without GSC

4. **Clarify SOV Tracking** (HIGH)
   - Specify manual checks as default
   - Set expectation (semi-automated, not fully automated)

### Follow-Up (After Initial Deployment):

5. **Add example brief** (MEDIUM)
6. **Add validation failure protocol** (MEDIUM)
7. **Add iteration protocol** (MEDIUM)

---

## 8. Conclusion

**Status:** Both assistants are 85-95% ready.

**Critical Gap:** Content Strategist missing 2 primary knowledge files in Knowledge Base Structure (MUST FIX).

**High-Priority Gaps:** Fallback protocol, brief format standardization, SOV tracking clarification (SHOULD FIX before deployment).

**Workflow Viability:** ✅ Will work with minor friction points. No hard blockers if critical gap is fixed.

**Recommendation:** Fix CRITICAL + HIGH gaps now (30 minutes), deploy, iterate on MEDIUM gaps based on real-world usage.

---

**Last Updated:** 2025-12-16  
**Audited By:** Cursor AI (critical self-validation)

