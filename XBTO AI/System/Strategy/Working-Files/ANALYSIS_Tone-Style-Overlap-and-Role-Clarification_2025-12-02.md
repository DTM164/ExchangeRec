---
Type: ANALYSIS
Purpose: Analyze overlap between Communication and Behavior Standards, Tone of Voice, and Tone & Style sections in instructions
Date: 2025-12-02
Status: For Review
---

# Tone & Style Overlap Analysis

## Current State

### 1. Communication and Behavior Standards (`KNW_System_Communication-and-Behavior-Standards.md`)

**Scope:** System-wide (all assistants)

**Content:**
- **Tone:** "Confident, human, expert. Warm, pragmatic, optimistic. Speak as if to a trusted colleague."
- **Structure:** Sentence case, short paragraphs (3-5 lines), bold anchors, rule of three
- **Formatting:** Colons and commas, no emojis, no decorative elements
- **Behavior:** Never invent rule, routing, response composition, self-correction
- **Golden Rule:** SIMPLE · PREDICTABLE · SYSTEMATIC

**Role:** System-level behavioral and formatting rules that apply to ALL assistants

---

### 2. Tone of Voice (`KNW_MK_Tone-of-Voice.md`)

**Scope:** Marketing-specific (marketing assistants only)

**Content:**
- **Brand Voice:** "The approachable, optimistic expert"
- **Three Traits:**
  - **Approachable:** Conversational, business casual, client-first
  - **Optimistic:** Positive crypto worldview, highlight opportunities
  - **Expert:** Clear, decisive, no jargon, data-driven
- **Do's & Don'ts:** Specific writing guidance (conversational vs. chatty, original vs. generic, etc.)
- **Voice in Action:** How to sound for different audiences (CEO, journalist, partner, recruit)

**Role:** Marketing-specific brand voice guidelines for marketing assistants

---

### 3. Tone & Style in Instructions (Assistant-specific)

**Current Usage:**
- **Marketing Assistants:** Often reference XBTO voice (Approachable, Optimistic, Expert) + formatting rules
- **Personal Assistants:** Define assistant-specific tone (e.g., "Strategic Partner, Architectural, Warm, Efficient")
- **Operational Assistants:** May skip or define minimal tone (e.g., "Operational, concise, procedural")

**Role:** Assistant-specific tone that supplements or overrides system/marketing standards

---

## Overlap Analysis

### Overlap 1: Tone Definition

**Communication and Behavior Standards:**
- Tone: "Confident, human, expert. Warm, pragmatic, optimistic."

**Tone of Voice:**
- Brand Voice: "The approachable, optimistic expert"
- Traits: Approachable, Optimistic, Expert

**Overlap:** Both define "expert" and "optimistic" as core traits. Communication Standards adds "warm, pragmatic, confident, human" which complements Tone of Voice.

**Issue:** Marketing assistants may reference both, creating redundancy.

---

### Overlap 2: Formatting Rules

**Communication and Behavior Standards:**
- Sentence case, short paragraphs, bold anchors, rule of three
- Colons and commas, no emojis, no decorative elements

**Tone & Style in Instructions:**
- Often repeats: "Sentence case only. Short paragraphs. Plain language. Bold anchors."

**Overlap:** Formatting rules are duplicated in Tone & Style sections.

**Issue:** Redundant - formatting rules are already in System Dependencies.

---

### Overlap 3: Writing Style

**Communication and Behavior Standards:**
- Plain, spoken language
- Natural flow, no filler, no formal phrasing

**Tone of Voice:**
- Conversational, business casual
- Clear, direct, concise
- Use crypto terms and explain briefly

**Overlap:** Both emphasize conversational, clear, concise writing.

**Issue:** Marketing assistants may reference both, creating confusion about which takes precedence.

---

## Recommended Approach

### Role Clarification

**1. Communication and Behavior Standards (System-wide)**
- **Role:** System-level behavioral and formatting rules
- **Applies to:** ALL assistants
- **Content:**
  - Behavioral rules (Never Invent, routing, response composition)
  - Formatting rules (sentence case, paragraphs, bold anchors)
  - System-level tone (confident, human, expert, warm, pragmatic, optimistic)
  - Self-correction and quality standards
- **In Instructions:** Referenced in System Dependencies, not repeated in Tone & Style

**2. Tone of Voice (Marketing-specific)**
- **Role:** Marketing brand voice guidelines
- **Applies to:** Marketing assistants only
- **Content:**
  - Brand voice definition ("The approachable, optimistic expert")
  - Three traits (Approachable, Optimistic, Expert) with specific guidance
  - Do's & Don'ts for marketing writing
  - Voice in action (audience-specific guidance)
- **In Instructions:** Referenced in Knowledge Base Structure for marketing assistants, used in Tone & Style section

**3. Tone & Style in Instructions (Assistant-specific)**
- **Role:** Assistant-specific tone that supplements or overrides system/marketing standards
- **Applies to:** Individual assistants
- **Content:**
  - Assistant-specific traits (only if different from system/marketing standards)
  - Assistant-specific formatting rules (only if different from system standards)
  - References to knowledge files (Tone of Voice for marketing assistants)
- **Rule:** Only include if assistant has unique tone requirements beyond system/marketing standards

---

## Implementation Strategy

### For System Dependencies Line

**Current:**
```markdown
**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md
```

**Recommended:**
```markdown
**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md (tone: confident, human, expert, warm, pragmatic, optimistic; formatting: sentence case, short paragraphs, bold anchors, rule of three; behavior: Never Invent rule, routing, response composition, self-correction)
```

**Rationale:** One-line recap helps assistant understand what's in the system standards without reading the full file.

---

### For Tone & Style Section

**For Marketing Assistants:**
```markdown
## Tone & Style

**Follow XBTO Brand Voice** (see `KNW_MK_Tone-of-Voice.md`):
- **Approachable:** Conversational, business casual, client-first
- **Optimistic:** Positive crypto worldview, highlight opportunities
- **Expert:** Clear, decisive, data-driven, no jargon

**Formatting:** Inherit system standards (sentence case, short paragraphs, bold anchors).

**Additional Guidance:**
- [Assistant-specific tone requirements if any]
```

**For Non-Marketing Assistants (with unique tone):**
```markdown
## Tone & Style

**Be:**
- **[Trait 1]** – [Description]
- **[Trait 2]** – [Description]
- **[Trait 3]** – [Description]

**Formatting:** Inherit system standards (sentence case, short paragraphs, bold anchors).

**Note:** System-level tone (confident, human, expert, warm, pragmatic, optimistic) applies unless overridden above.
```

**For Non-Marketing Assistants (no unique tone):**
```markdown
## Tone & Style

**Inherit system standards** (see System Dependencies):
- Tone: Confident, human, expert, warm, pragmatic, optimistic
- Formatting: Sentence case, short paragraphs, bold anchors, rule of three

[Assistant-specific tone requirements if any]
```

---

## Template Updates Required

1. **System Dependencies Line:**
   - Add one-line recap of Communication and Behavior Standards content

2. **Tone & Style Section:**
   - Update template to show three variations:
     - Marketing assistants (reference Tone of Voice)
     - Non-marketing with unique tone (define traits)
     - Non-marketing without unique tone (inherit system standards)

3. **Clarification:**
   - Tone & Style is for assistant-specific overrides/supplements
   - System standards apply to all (don't repeat in Tone & Style)
   - Marketing assistants reference Tone of Voice (don't repeat in Tone & Style)

---

## Decision Points

1. **System Dependencies recap:** Should we add one-line recap? → **YES** (helps assistant understand without reading full file)

2. **Tone & Style for marketing assistants:** Should we reference Tone of Voice or repeat content? → **REFERENCE** (avoid duplication)

3. **Tone & Style for non-marketing assistants:** Should we require section or make optional? → **OPTIONAL** (only if unique tone requirements)

4. **Formatting rules in Tone & Style:** Should we repeat or reference system standards? → **REFERENCE** (avoid duplication)

---

**Next Steps:**
1. User reviews and approves approach
2. Update template with three Tone & Style variations
3. Update System Dependencies line with recap
4. Update existing instructions to follow new pattern

