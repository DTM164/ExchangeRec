---
Type: DEPLOYMENT
Purpose: Deployment configuration for Deck Writer Workflow Assistant
Date: 2025-11-30
Status: Ready for Deployment
---

# Deployment Notes: Deck Writer Workflow Assistant

## Assistant Description (For Cassidy)

**1-2 Sentence Overview:**

Transforms raw content into workflow-compatible 2-column slide text for automated Google Slides generation. Converts any content (3-column ideas, tables, lists) into structured format with exact markers, enforces strict word limits, and applies XBTO's communication style (direct language, no robot-speak, architectural clarity).

---

## Optimal LLM Recommendation

**Model:** `Claude 4.5 Sonnet`  
**Temperature:** `0.1`

**Reasoning:**

This matches the **Personal Writer Assistant** configuration (Temperature 0.1), which has worked well for similar tasks (editing raw content, applying XBTO's communication style, following strict formatting rules).

**Why Claude 4.5 Sonnet:**
- **Proven success** with Personal Writer Assistant for similar voice/style editing tasks
- **Better at capturing nuance** of XBTO's communication style ("Warm Authority," architectural clarity)
- **Strictly follows formatting rules** while maintaining natural phrasing
- **Handles content editing** (removing robot-speak, applying direct language) more effectively than GPT-4o

**Why Temperature 0.1:**
- **Maximum consistency:** Format markers and word counts followed more strictly (critical for workflow automation)
- **Predictable output:** Same input → very similar output (important for automated parsing)
- **Less variation risk:** Reduces chance of breaking format constraints across multiple slides
- **Proven approach:** Personal Writer uses 0.1 successfully for similar voice editing
- **Workflow reliability:** More deterministic output = fewer workflow errors

**Task Alignment:**
Both Personal Writer and Deck Writer Workflow Assistant require:
- Editing raw content to match XBTO's voice
- Applying communication style (direct language, no robot-speak)
- Following strict formatting rules
- Maintaining warm but efficient tone

**Key Difference:**
- **Personal Writer:** Single email output, less format constraints
- **Deck Writer:** Multiple slides, strict format markers, workflow automation dependency → **0.1 is better for consistency**

**Trade-off:** Slightly less natural phrasing variation, but acceptable given strict format requirements and workflow automation needs.

**Alternative (if Claude 4.5 Sonnet unavailable):**
- **Claude 3.5 Sonnet** at `Temperature 0.1` (similar performance, slightly less nuanced)

---

## Knowledge Base Connections

**Required (MANDATORY):**
1. `KNW_System_Communication-and-Behavior-Standards` - System-level rules, "Never Invent" rule, communication protocol
2. `KNW_Personal-Writer_Style-Guide` - XBTO's communication style, voice, formatting rules

**Recommended (FOR CONTEXT ONLY):**
3. `KNW_BU_About-XBTO-and-Products` - Company overview, products, business lines (for terminology accuracy)
4. `KNW_MK_Messaging-Framework` - Approved messaging, value propositions, positioning (for messaging alignment)

**Optional (HELPFUL BUT NOT REQUIRED):**
5. `KNW_Deck-System_Templates` - Template system context (for shortcode recognition, better conversion logic, precise agenda formatting)
   - **Note:** Helps assistant understand user intent when referencing template shortcodes (3GP, 2GB, etc.)
   - **Note:** Improves conversion quality by understanding original template constraints
   - **Note:** Not critical - assistant can function without it, but conversion quality may be slightly lower

**Critical Guardrails:**
- Knowledge base is for **understanding and editing only**, not adding information
- Only use content provided by the user
- Use knowledge to correct terminology and align messaging, but never add facts user didn't provide
- See "Knowledge Base Usage Rules" section in Instructions for detailed examples

---

## Workflow Integration

**Workflow Name:** "IP: Add Slides to Deck"  
**Template ID:** `1DLTsWo_VO-rke5s3pRV9ZcNqjciOFIjW93lM5yVXq2w`

**New User Experience:**
1. User provides Google Slides Presentation ID upfront
2. User collaborates with assistant in continuous chat conversation
3. Assistant creates slide content in workflow-compatible format
4. When ready, assistant automatically calls workflow to add slides
5. User stays in chat - workflow runs in background
6. Conversation continues for additional slides or edits

**Workflow Configuration:**
- Assistant needs "Run Workflow" tool access
- Workflow: "IP: Add Slides to Deck"
- Inputs: Presentation ID (from user), Slide Content (from assistant)
- See `SETUP_Workflow-Integration_2025-11-30.md` for exact configuration steps

---

**End of Deployment Notes**

