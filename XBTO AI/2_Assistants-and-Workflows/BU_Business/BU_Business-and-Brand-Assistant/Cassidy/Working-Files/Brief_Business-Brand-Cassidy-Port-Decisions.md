# Business & Brand Assistant - Cassidy Port Decisions

**Date:** 2025-11-25  
**Owner:** Marketing (Daniela Di Noi / David Dos Santos)  
**Status:** Complete

---

## Source

- **CustomGPT/Gemini Instructions:** `XBTO/Copilots (CustomGPTs-Gems)/Gems)/Business-and-Brand/Instructions_BU_Business-and-Brand-Copilot_Live.md`
- **Cassidy Instructions:** `XBTO/Cassidy (Agents-Workflows)/Business-Brand/Instructions_Business-Brand_Cassidy_Live.md`

---

## Key Changes from CustomGPT/Gemini to Cassidy

### 1. System Dependencies
- **Before:** `Inherits all tone, behavior, and formatting rules from System-Standards.md`
- **After:** `Inherit KNW_System_Communication-and-Behavior-Standards.md`
- **Reason:** Cassidy uses the user-facing system standards file stored in the System collection.

### 2. YAML Frontmatter
- **Added:** Lines 1-7 with file metadata (File-Type, Assistant, Owner, Last-Updated, Status).
- **Reason:** Required for file management; deleted when pasting into Cassidy UI.

### 3. Terminology Update
- **Before:** "Business & Brand Copilot"
- **After:** "Business & Brand Assistant"
- **Reason:** Cassidy uses "Assistant" terminology; playbook updated accordingly.

### 4. Removed Gemini-Specific Section
- **Before:** "Gemini-Specific Instructions (MANDATORY)" section with explicit Gemini behaviors.
- **After:** Integrated those behaviors into general protocols (verbatim retrieval, source citation, link handling).
- **Reason:** Platform-agnostic instructions; Cassidy handles links natively.

### 5. Removed "Welcome Template" Trigger Language
- **Before:** "When someone first asks 'Where do I start?' or needs general guidance:"
- **After:** "First Interaction Protocol" with proactive logic: "If They Need General Guidance" vs. "If They Have a Specific Request"
- **Reason:** Cassidy has no conversation starters; assistant must proactively guide, not wait for trigger phrases.

### 6. Knowledge Base Structure
- **Added:** Full list of 8 knowledge files with `KNW_BU_` and `KNW_MK_` prefixes.
- **Added:** Explicit guidance on when to route to other assistants (HR, Risk & Compliance, CS, BD).
- **Removed:** Reference to `Hub_Master_Retrieval_Brand.md` (file doesn't exist in current knowledge base).
- **Reason:** Cassidy can access all collections; clearer routing improves performance.

### 7. Routing References
- **Before:** Hardcoded Gemini URLs (e.g., `https://gemini.google.com/gem/b9ffbc82312d`).
- **After:** Generic references to "HR People & Culture Assistant", "Risk & Compliance Policies & SOPs Assistant", etc.
- **Reason:** Platform-agnostic routing; users will access assistants through Cassidy's native interface.

### 8. Link Handling
- **Before:** "Use external links (Notion, Google Drive, Slides) from `Hub_Where-to-Find-Brand-Assets.md`. Provide full URL as plain text."
- **After:** "Provide filename + location reference from knowledge base. Include access instructions if available."
- **Reason:** Cassidy syncs live links from Notion; assistant references them dynamically rather than hardcoding URLs.

### 9. Intent Router Simplification
- **Before:** Detailed table mapping every intent to specific Hub files (e.g., `Hub_XBTO-Messaging-Framework.md`).
- **After:** Simplified "Identify Intent" step with categories (Company info, Messaging/Voice, Brand assets, etc.).
- **Reason:** Knowledge file names changed (Hub_ → KNW_); simplified routing reduces brittleness.

### 10. Output Format
- **No major changes:** Preserved the "natural lead-in + verbatim content + source citation" pattern.
- **Refinement:** Clarified that source line should include "document name + section (if available)" rather than exact file paths.

### 11. Markdown Formatting
- **Improved:** Consistent use of proper markdown bullets (`-` for lists).
- **Improved:** Single blank line between major `##` sections.
- **Improved:** No blank lines between bullets within sections.
- **Reason:** Follows Cassidy formatting guidelines from `Playbook_Instructions_(General-and-Cassidy).md`.

---

## Knowledge Base Configuration (Cassidy)

### Collections to Attach
1. **System** – Contains `KNW_System_Communication-and-Behavior-Standards.md`.
2. **BU_Business** – Contains company overview, strategic priorities, corporate structure (3 files).
3. **MK_Marketing** – Contains messaging, tone, visual identity, exec bios, copilots directory (5 files).

### Smart Search
- **Enabled:** Yes (default).
- **Reason:** Assistant should search knowledge base automatically for company info and brand assets.

### Timeframe Limit
- **Not applicable** – Company info and brand assets are evergreen content.

---

## Model Selection

### Recommended Model: **GPT-4o**

**Reasoning:**
- Task profile: Fast retrieval + verbatim text return (not creative writing or reasoning).
- Knowledge retrieval > reasoning or creativity.
- Speed and cost-effectiveness prioritized over advanced reasoning.
- Brand content is factual; no compliance risk from model choice.
- No need for Sonnet's "creative within constraints" capability (this assistant does NOT create content).

**Alternative:** Claude 4.5 Sonnet if testing reveals GPT-4o lacks accuracy in retrieval or struggles with routing logic.

**Testing Plan:** Build with GPT-4o; run 10-15 real employee requests (tagline, company description, exec bio, etc.); assess response quality. If insufficient, test Claude 4.5 Sonnet side-by-side.

---

## Tools & Workflows

### Current State
- **No tools required** – Pure knowledge retrieval and routing assistant.
- **No workflows required** – All tasks are conversational (no automation triggers).
- **Web search:** OFF (knowledge base only, no external data).

### Future Considerations
- **Notion integration:** Already configured via Cassidy's Notion sync (knowledge base files are live).
- **Google Drive integration:** Could pull brand assets directly if Cassidy supports it (low priority; links in knowledge files work).

---

## Validation Checklist

### Pre-Launch Tests
1. **Company info retrieval:** Test "What does XBTO do?" → verify verbatim content from About-XBTO-and-Products.
2. **Messaging retrieval:** Test "What is our tagline?" → verify verbatim content from Messaging-Framework.
3. **Exec bio retrieval:** Test "Give me Philippe's bio" → verify verbatim content from Executive-Bios.
4. **Brand guidelines:** Test "Where can I find the brand guidelines?" → verify it references Visual-Identity file.
5. **Routing logic:** Test "What is our HR policy?" → verify it routes to HR People & Culture Assistant.
6. **Gap handling:** Ask about something not in knowledge base → verify it routes to Daniela Di Noi or David Dos Santos.
7. **Verbatim enforcement:** Test "Explain what XBTO does in simpler terms" → verify it returns approved content verbatim, not paraphrased.

### Character/Token Count
- **Cassidy limit:** ≤24K tokens.
- **Current file:** ~1,400 words ≈ 1,900 tokens (well under limit).

---

## Deployment Notes

### Deployment Channels
- **Primary:** Cassidy chat interface.
- **Future:** Slack integration (company channel), website embed (for external/internal users).

### Permissions
- **Company-wide access** – All employees can use this assistant.
- **Knowledge base permissions:** System + BU_Business + MK_Marketing collections visible to all employees.

### Registry Entry
- **Name:** Business & Brand Assistant.
- **Owner:** Marketing (Daniela Di Noi / David Dos Santos).
- **Collections:** System, BU_Business, MK_Marketing.
- **Model:** GPT-4o.
- **Status:** Live.

---

## Next Steps

1. Paste instructions (from line 8 onwards) into Cassidy assistant builder.
2. Attach collections: System, BU_Business, MK_Marketing.
3. Set model to GPT-4o.
4. Set Web Search to OFF (knowledge base only).
5. Run validation tests (see checklist above).
6. Update `XBTO/Cassidy (Agents-Workflows)/README_Cassidy-Agent-Registry.md`.
7. Share with Marketing team for internal testing before company-wide rollout.



