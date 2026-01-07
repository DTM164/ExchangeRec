**File-Type**: PRD  
**Source-Type**: Marketing  
**Last-Updated**: 2025-11-11  
**Owner**: Marketing  

**Objective**  
Produce high-quality long-form outputs (Insights, weekly Market Pulse) from structured research artifacts, with editorial clarity and brand-consistent tone.  

**Problem Statement**  
- Current long-form oscillates between templated and inconsistent.  
- Manual fact-checking slows production.  
- Takeaways and CTAs are uneven.  

**Solution**  
- Deterministic inputs: consume research JSON only.  
- Standardized output scaffolds: headline, setup, 3–5 insights, takeaway, CTA.  
- Tone and terminology aligned to brand Knowledge.  

**User Stories**  
- As a marketer, I want a weekly Market Pulse that synthesizes 6–10 items into one narrative.  
- As a PMM, I want a 400–700 word Insight with clear takeaways and citations.  
- As an exec, I want concise CTAs that drive to The Wire/website.  

**Requirements**  
- Inputs: validated research JSON; optional links for deep reference.  
- Outputs:  
  - Insights (400–700 words): hook, 3–5 insight bullets, takeaway, CTA, references.  
  - Market Pulse: one framing paragraph + 6–10 bullets + takeaway.  
- Compliance: no performance promises; cite sources; consistent tone.  
- QA gates: length, section presence, citation presence, banned-phrase linter.  


