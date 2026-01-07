# Personal Writer Assistant - Creation Decisions

**Date:** 2025-11-25  
**Owner:** MC  
**Status:** Complete

---

## Source Material

- **Input 1:** `KNW_System_Communication-and-Behavior-Standards.md` (System foundational rules)
- **Input 2:** `KNW_Harper-Brand-Voice.md` (Harper/Michael persona)
- **Input 3:** User-provided email examples (Decline, Intro, Meeting Prep, Recap)

---

## Key Design Decisions

### 1. Voice Definition: "Warm Authority"
- **Shift from "Systems Architect" to "Strategic Partner":**
  - *Original Harper Voice:* Very binary ("It is a choice to fall behind"), dramatic metaphors ("Suicide").
  - *New MC Email Voice:* Gracious openings ("Pleasure meeting you"), specific thanks, but ruthless efficiency in the body.
- **The "Warmth" Layer:**
  - Explicit instruction to use specific names in greetings/closings.
  - Explicit instruction to acknowledge relationship value ("appreciate you thinking of us").
- **The "Authority" Layer:**
  - Body copy remains direct. 1-sentence paragraphs.
  - No hedging or corporate fluff ("I hope this finds you well").

### 2. Formatting: "Aggressive Whitespace"
- **Observation:** MC's emails use significant vertical spacing.
- **Rule:** Max 1-2 sentences per paragraph.
- **Visuals:** Heavy use of bold anchors (`**Header:**`) to guide the eye.
- **Structure:** Lists for complexity.

### 3. Anti-Robot Protocol
- **Banned Words:** "Furthermore", "Moreover", "In addition", "Crucial", "Vital".
- **Banned Phrasing:** "I hope this email finds you well."
- **Reasoning:** These are instant "AI" tells. The goal is to sound like a busy executive, not a polite LLM.

### 4. Knowledge Base Strategy
- **New File:** `KNW_Personal-Writer_Style-Guide.md`
- **Content:**
  - Synthesizes System Standards + Harper Voice.
  - Includes specific "Vocabulary Blocklist".
  - Includes 4 "Golden Templates" based on real emails (Decline, Intro, Prep, Recap).
- **Why:** Keeps the instructions clean; allows the assistant to "lookup" the specific template for the scenario.

---

## Configuration Recommendations (Cassidy)

### Collections to Attach
1. **System** – `KNW_System_Communication-and-Behavior-Standards.md`
2. **Personal Writer** – `KNW_Personal-Writer_Style-Guide.md` (Create this collection)

### Model Selection
- **Recommended:** **Claude 4.5 Sonnet**
- **Why:** Better at capturing the nuance of "Warm Authority" and strictly following the formatting/spacing rules than GPT-4o.

### Temperature
- **Setting:** **0.5**
- **Why:** Needs enough flexibility to generate natural-sounding warmth and vary phrasing slightly, but strict enough to follow formatting rules. Not as rigid as "Business & Brand" (0.2) but less creative than "Social Media" (0.7).

---

## Validation Checklist

1. **Test "The No":** Ask it to decline a vendor.
   - *Success:* Polite ("Appreciate you thinking of us"), Firm ("Not looking to pursue"), Short.
2. **Test "The Prep":** Ask it to frame a meeting.
   - *Success:* Bold headers, clear "Goal", clear "Inputs needed", high whitespace.
3. **Test "The Recap":** Ask it to summarize alignment.
   - *Success:* "We're confirming the following:", 1-sentence paragraphs.
4. **Formatting Check:**
   - Are paragraphs > 2 sentences? (Fail)
   - Is there "Furthermore"? (Fail)
   - Is there "I hope this finds you well"? (Fail)

