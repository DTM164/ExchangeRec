check ---
File-Type: Product Doc
Doc-Type: PRD
Copilot: Social Media – LinkedIn Post Generator (V1)
Source-Type: Internal Product Requirements
Owner: Marketing (Daniela)
Last-Updated: 2025-11-19
Status: Draft
---

# PRD – Social Media LinkedIn Post Copilot (V1)

## 1. Overview

**Goal**  
Replace the current ad hoc ChatGPT workflow Marketing uses to draft LinkedIn posts with a single, focused copilot that reliably produces high-quality, on-brand LinkedIn posts from approved inputs, with less back-and-forth and less formulaic output.

**Primary outcome (V1)**  
Given approved input (marketer bullets or insight summary), the copilot generates **1–3 publish-ready LinkedIn post options** for XBTO’s official LinkedIn channels.

---

## 2. Problem Statement

### 2.1 Current state

- **Ad hoc chats**
  - Daniela starts a new ChatGPT chat for each post under a common projectGre
  - Inputs are a mix of rough notes, research, and prior posts.
  - Many turns are spent re-explaining context and correcting tone.

- **Inconsistent quality**
  - Some posts end up solid; others feel **too templated or generic**.
  - Hooks, structure, and calls to action are not consistent.
  - Compliance / “no performance promises” is handled manually in review.

- **High effort per post**
  - Significant human time is spent iterating on draft copy.
  - Little reuse of prior patterns or structure.
  - No clear, repeatable “system” behind posts.

### 2.2 Impact

- Slower campaign execution.
- Cognitive load on Marketing to remember brand / tone / do’s and don’ts every time.
- Risk of drift from XBTO’s core messaging and tone over time.

---

## 3. Objective

### 3.1 V1 Objective

Deliver a single social media copilot that reliably:

- **Consumes**:
  - Short, structured inputs from Marketing.
  - Optional external insight summaries (e.g. NotebookLM workbook output).
- **Produces**:
  - 1–3 LinkedIn post variants that:
    - Are on-brand and aligned with XBTO messaging and tone.
    - Have strong hooks and clear structure.
    - Respect basic compliance constraints (no performance promises, etc.).
- **Reduces**:
  - Back-and-forth editing loops.
  - Formulaic / generic-feeling posts.
  - Manual guardrail checking.

---

## 4. Scope

### 4.1 In scope (V1)

**Channel**

- LinkedIn only (XBTO corporate or brand-led posts).

**Inputs**

- **Mode A – Marketer bullet input**
  - 3–15 bullet points from Marketing covering:
    - Context (event, announcement, insight, product, initiative).
    - Audience (who this is for).
    - Desired takeaway or action.
  - Optional: link to long-form content / Wire article / landing page.

- **Mode B – Insight summary input**
  - 1–3 paragraphs or a short outline pasted from:
    - A NotebookLM research workbook.
    - An internal memo or long-form article draft.
    - A research summary produced elsewhere.
  - The copilot does not research; it only rewrites / structures the given insight.

**Outputs**

- LinkedIn post drafts (1–3 variants):
  - **Structure**
    - 1–2 line hook (scroll-stopping but sober, institutional tone).
    - 4–10 lines of body (short paragraphs or light bullets).
    - Optional 1–2 line CTA when appropriate.
  - **Style**
    - B2B institutional, not “creator influencer”.
    - Matches `Hub_XBTO-Messaging-Framework.md` and `Hub_XBTO-Tone-of-Voice-Guide.md`.
    - No emojis unless explicitly requested.
  - **Metadata**
    - Suggested hashtag block (0–5 tags).
    - Guidance on where to place the link (typically at the end).
  - **Variants**
    - Angle 1: narrative / story-oriented (where appropriate).
    - Angle 2: data- or insight-led.
    - Angle 3: takeaway / lesson-led.

**Self-QA**

- Basic automatic checks before output:
  - Post within 6–14 lines.
  - Clear hook present in first 1–2 lines.
  - Copy is skimmable (no walls of text).
  - No obvious performance promises or implied guarantees.
  - No phrasing that implies an “official regulatory statement”.
- If checks fail, the copilot revises silently, then presents drafts.

### 4.2 Out of scope (V1)

- Other platforms (X/Twitter, Instagram, YouTube, TikTok).
- Full social content calendar or scheduling.
- Automated research / browsing or competitor analysis.
- Employee personal-account policy coaching.
- Asset management (images, video, design) beyond simple textual suggestions.
- Deep analytics / reporting (beyond basic “good practice” checks).

---

## 5. Users and Personas

**Primary user – Marketing Manager (Daniela)**

- Owns XBTO social presence.
- Needs to go from idea → strong LinkedIn post quickly.
- Responsible for brand consistency, tone, and compliance.

**Secondary user – Other Marketing / Comms staff**

- May contribute bullets or summaries as input.
- Will review and lightly tweak outputs before publishing.

**Reviewers – Brand / Compliance (indirect)**

- Don’t use the copilot directly, but benefit from more consistent, compliant drafts.

---

## 6. User Stories

- **US1**  
  As a marketing lead, I want to paste 8–10 bullets about an upcoming event so the copilot can give me 2–3 polished LinkedIn posts, so I spend less time rewriting and more time on strategy.

- **US2**  
  As a content marketer, I want to paste a 2-paragraph research summary and specify “audience: institutional allocators” so the copilot shapes the post accordingly and maintains our institutional tone.

- **US3**  
  As a marketer, I want the copilot to automatically flag and remove performance-like language so I don’t need to manually scan every draft for risky phrasing.

- **US4**  
  As a marketing lead, I want to say “shorter / more technical / fewer buzzwords” and get a quick revision, so I can iterate in 1–2 turns instead of rebuilding the post.

- **US5**  
  As a marketing lead, I want post variants that feel distinct in angle but still on-brief, so I can pick the best one for the campaign without rethinking the structure myself.

---

## 7. Functional Requirements

**FR1 – Intent capture**

- Ask the user:
  - Who is the primary audience?
  - What is the goal of this post? (e.g. educate, announce, drive to article, event, lead-gen).
  - Any hard constraints? (max lines, must-mention items, “no CTA”, “no hashtags”, etc.).

**FR2 – Input parsing**

- Parse bullet lists and summaries to:
  - Identify the main idea and 1–3 supporting points.
  - Detect references to assets (Wire article, deck, event page).
  - Preserve any mandatory phrases verbatim when requested.

**FR3 – LinkedIn post generation**

- Generate 1–3 candidate posts that:
  - Use an explicit hook → elaboration → takeaway/CTA pattern.
  - Respect tone, length, and banned-phrases constraints.
  - Follow XBTO messaging priorities from Brand knowledge.

**FR4 – Variants**

- When multiple variants are requested:
  - Keep the same core message.
  - Vary the angle (story vs. data vs. lesson) and structure slightly.
  - Clearly label them (Option A / B / C).

**FR5 – QA and revision**

- Run a built-in checklist:
  - Lines / length.
  - Presence of hook.
  - Compliance phrases.
  - Skimmability.
- If the user gives a direct modification request (“shorter”, “more formal”), apply targeted edits without discarding structure.

---

## 8. Non-Functional Requirements

**NFR1 – Consistency**

- Outputs must be consistent in tone and structure across sessions.

**NFR2 – Transparency**

- When declining to include language due to compliance risk, the copilot briefly explains why.

**NFR3 – Extensibility**

- The design should make it easy to:
  - Add X/Twitter and other platforms later.
  - Plug into future “content waterfall” logic.

---

## 9. Dependencies

**System-level (behavior and tone)**

- `Main/00_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- `Main/00_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`
- `Main/00_System-Level/CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md`

**Brand knowledge (existing)**

- `Hub_About-XBTO_and-Product-Overview_Knowledge-Base.md`
- `Hub_XBTO-Messaging-Framework.md`
- `Hub_XBTO-Tone-of-Voice-Guide.md`
- `Hub_Visual-Identity.md`
- `Hub_Where-to-Find-Brand-Assets.md`

**Missing / to create (for later versions)**

- LinkedIn-specific Social Playbook for XBTO brand channels (derived from Matt Gray playbook).
- Lightweight Social Content Compliance Guardrails (Brand Channels) doc (separate from employee personal policy).

---

## 10. Risks and Assumptions

**Assumptions**

- Marketing provides approved and accurate inputs.
- Final human review still occurs before publishing.
- Brand and tone docs are kept current.

**Risks**

- If brand docs are outdated, the copilot will reinforce outdated messaging.
- Over time, Marketing may want features (research, calendars, multi-platform) that go beyond V1 scope; these must be treated as future phases, not scope creep.

---

## 11. Future Extensions (Not V1)

- Multi-platform support (X/Twitter, Instagram, YouTube, TikTok).
- Full “content waterfall” automation (pillar → LinkedIn → X → Reels → newsletter).
- Integration with research agents (NotebookLM / other research copilots).
- Calendar planning, scheduling, and performance feedback loops.

---


