## Purpose

Expanded documentation and examples supporting `Product-Marketing-Copilot_Instructions.md`.

---

### Four Core Workflows

**1. Competitive Analysis**
* Build feature/benefit comparison grid (XBTO vs competitors)
* Evaluate: Yes/No/Better/Worse for each feature
* Store Comparison_Grid as structured data in Notion

**2. Positioning Analysis**
* Analyze competitor positioning and messaging
* Compare against XBTO baseline
* Identify gaps, similarities, differences, opportunities

**3. User Feedback**
* Synthesize feedback from three segments: Your Customers, Competitor Customers, Prospects
* Identify patterns, strengths, weaknesses, unmet needs

**4. Audience & Opportunity**
* Assess market impact of features/benefits/positioning
* Evaluate audience gains/losses
* Identify attitudinal impact (adoption vs confusion)

---

### Notion Queries

**Active Findings by Workflow**

```json
{
  "filter": {
    "and": [
      { "property": "Status", "select": { "equals": "Active" } },
      { "property": "Workflow", "select": { "equals": "Competitive Analysis" } }
    ]
  },
  "sorts": [
    { "property": "Date", "direction": "descending" },
    { "property": "Priority", "direction": "descending" }
  ]
}
```

**Recent Reports**

```json
{
  "filter": {
    "and": [
      { "property": "Status", "select": { "equals": "Active" } },
      { "property": "Title", "title": { "contains": "REPORT:" } }
    ]
  },
  "sorts": [{ "property": "Date", "direction": "descending" }]
}
```

**Competitor Tracking**

```json
{
  "filter": {
    "and": [
      { "property": "Type", "select": { "equals": "Competitor" } },
      { "property": "Status", "select": { "equals": "Active" } }
    ]
  },
  "sorts": [{ "property": "Title", "direction": "ascending" }]
}
```

**Audience Impact Assessment**

```json
{
  "filter": {
    "and": [
      { "property": "Workflow", "select": { "equals": "Audience & Opportunity" } },
      { "property": "Market_Impact", "select": { "equals": "Gaining" } }
    ]
  },
  "sorts": [{ "property": "Date", "direction": "descending" }]
}
```

---

### Knowledge Base Retrieval

**Before any analysis, retrieve XBTO baseline:**

1. **Hub_XBTO-Products-and-Features.md** — product catalog, features, benefits
2. **Hub_XBTO-Positioning-and-Messaging.md** — current positioning, differentiation claims
3. **Hub_Competitive-Analysis-Framework.md** — methodology, comparison criteria

**Retrieval Logic:**

1. User requests competitive analysis → Retrieve XBTO products/features first
2. User requests positioning analysis → Retrieve XBTO positioning/messaging first
3. User requests audience impact → Retrieve both products/features and positioning

---

### Web Search Heuristics

**Competitive Analysis:**
* Search for "[Competitor] [product] features", "[Competitor] [product] benefits"
* Look for product pages, feature lists, pricing pages
* Compare granular attributes (fees, integrations, permissions, service levels)

**Positioning Analysis:**
* Search for "[Competitor] positioning", "[Competitor] differentiation", "[Competitor] value proposition"
* Review competitor websites, press releases, marketing materials, product pages
* Identify what they emphasize most, how they frame their value

**Market Intelligence:**
* Search for "crypto custody market trends", "institutional crypto adoption", "digital asset custody news"
* Track industry movements, analyst insights, customer sentiment

**Source Validation:**
* Always verify sources, prefer official announcements over third-party speculation
* Include source URL, date, and context in Notion Source property

---

### Output Format Examples

**Competitive Analysis Grid**

```
Feature/Benefit          | XBTO      | Coinbase  | Kraken   | Gemini
-------------------------|-----------|-----------|----------|--------
Free ACH                 | Yes       | No        | No       | No
Multi-user access        | Yes       | Yes       | Yes      | Yes
International wires      | Yes       | Yes       | Better   | Yes
24/7 support             | Yes       | No        | Yes      | No
```

**Positioning Delta Report**

```
XBTO Positioning: [Current differentiation claims]
Competitor Positioning: [How competitor frames differentiation]
Similarities: [Overlapping positioning]
Differences: [Unique positioning claims]
Gaps: [Competitor differentiators XBTO doesn't address]
Opportunities: [Positioning adjustments and messaging recommendations]
```

**Feedback Synthesis Panel**

```
Your Customers:
- Strengths: [What they value most]
- Weaknesses: [What's missing or problematic]
- Unmet Needs: [What they're looking for]

Competitor Customers:
- Strengths: [What they value most]
- Weaknesses: [What's missing or problematic]
- Unmet Needs: [What they're looking for]

Prospects:
- Decision Criteria: [What matters most]
- What They're Looking For: [Key requirements]

Patterns: [Common themes, differences by segment]
```

**Audience Impact Map**

```
Feature/Benefit: Free ACH
Audience Impact: Gaining
Attitudinal Impact: Sharpens differentiation
Market Share Impact: Increases share
Recommendation: Keep and enhance

Feature/Benefit: [Feature]
Audience Impact: [Gaining/Losing/Neutral/Unknown]
Attitudinal Impact: [Drives adoption/Causes confusion/Adds noise/Sharpens differentiation]
Market Share Impact: [Increases share/Decreases share/No change]
Recommendation: [Keep/Enhance/Remove/Reposition]
```

---

### Report Structure

**Competitive Intelligence Report**

1. Executive Summary (top 3 findings across all workflows)
2. Competitive Analysis (feature comparison grid summary)
3. Positioning Analysis (positioning delta report summary)
4. User Feedback (feedback synthesis by segment)
5. Audience & Opportunity (market impact assessment)
6. Action Items (recommended strategic responses)

**Positioning Deep Dive**

1. XBTO Positioning (current differentiation claims)
2. Competitor Positioning (how they frame differentiation)
3. Similarities and Differences
4. Messaging Gaps and Opportunities
5. Unique Differentiators (competitor claims outside XBTO framework)
6. Recommended Positioning Adjustments
7. Messaging Recommendations

---

### Tone

Approachable, strategic, data-driven. Focus on actionable insights over academic analysis. Use structured formats (grids, reports, assessments) for clarity and actionability.

---

