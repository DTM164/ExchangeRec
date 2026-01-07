---
Type: ANALYSIS
Purpose: Determine knowledge base requirements for Deck Writer Workflow Assistant
Date: 2025-11-30
Status: For Decision
---

# Knowledge Base Requirements Analysis

## Task Context

**Deck Writer Workflow Assistant:**
- Edits raw content into slide-ready format
- Applies XBTO's communication style
- Converts content to 2-column layout
- Enforces strict formatting rules
- Outputs workflow-compatible format

**Key Question:** What knowledge does it need to edit content effectively without violating "Never Invent" rule?

---

## Required Knowledge (MANDATORY)

### 1. System Communication Standards
**File:** `KNW_System_Communication-and-Behavior-Standards`

**Why Required:**
- Defines "Never Invent" rule (critical guardrail)
- Establishes tone, structure, formatting rules
- Provides routing/escalation guidance
- **Already referenced in instructions** - must be accessible

**Risk if Missing:**
- Assistant may not follow system-level rules
- May violate "Never Invent" rule
- Inconsistent communication standards

---

### 2. Personal Writer Style Guide
**File:** `KNW_Personal-Writer_Style-Guide`

**Why Required:**
- Defines XBTO's communication style ("Warm Authority")
- Provides language rules (avoid robot-speak, use direct language)
- Establishes formatting preferences (bold anchors, rule of three)
- **Already referenced in instructions** - must be accessible

**Risk if Missing:**
- Cannot apply XBTO's voice consistently
- May use wrong tone or language
- Inconsistent with Personal Writer (proven approach)

---

## Optional Knowledge (DECISION NEEDED)

### 3. XBTO Product/Company Knowledge

**Candidate Files:**
- `KNW_BU_About-XBTO-and-Products.md` (Company overview, products, business lines)
- `KNW_MK_Messaging-Framework.md` (Core messages, value propositions, positioning)
- `KNW_MK_Tone-of-Voice.md` (Brand voice guidelines - may overlap with Personal Writer)

**Critical Analysis:**

#### ✅ PROS of Including Product Knowledge

1. **Terminology Accuracy:**
   - Understands correct product names (XCOF, XBTO International, etc.)
   - Knows business line terminology (Asset Management, Market Making, Platform Services)
   - Can edit content without introducing wrong terminology

2. **Contextual Editing:**
   - Understands what user is talking about
   - Can edit more intelligently (e.g., knows "asset management" vs "trading")
   - Can condense verbose content while preserving accuracy

3. **Messaging Alignment:**
   - Knows approved messaging framework
   - Can align user's raw content with XBTO's positioning
   - Ensures slides use correct value propositions

4. **Error Prevention:**
   - Won't invent wrong product names or services
   - Won't use incorrect terminology
   - Helps enforce "Never Invent" rule (knows what NOT to make up)

5. **Intelligent Condensation:**
   - Can condense verbose content while preserving key facts
   - Understands which details are important vs. filler
   - Maintains accuracy when fitting content to word limits

#### ❌ CONS of Including Product Knowledge

1. **Risk of Adding Information:**
   - Might add context user didn't provide
   - Could over-interpret user's intent
   - May supplement user's content with knowledge base facts

2. **Violation of "Never Invent" Rule:**
   - If assistant adds facts from knowledge base that user didn't provide
   - Could create slides with information user didn't intend
   - Blurs line between "editing" and "creating"

3. **Over-Contextualization:**
   - Might assume too much about user's intent
   - Could add background information not requested
   - May make slides more detailed than user wanted

---

## Recommendation: INCLUDE with Strict Guardrails

### Recommended Knowledge Files

**Tier 1: Required (MANDATORY)**
1. `KNW_System_Communication-and-Behavior-Standards` ✅
2. `KNW_Personal-Writer_Style-Guide` ✅

**Tier 2: Recommended (WITH GUARDRAILS)**
3. `KNW_BU_About-XBTO-and-Products.md` ✅ (Company/products context)
4. `KNW_MK_Messaging-Framework.md` ✅ (Approved messaging)

**Tier 3: Optional (May Overlap)**
5. `KNW_MK_Tone-of-Voice.md` ⚠️ (May overlap with Personal Writer - review first)

---

## Guardrails to Add to Instructions

**Critical Addition to Instructions:**

### Knowledge Base Usage Rules

**When using knowledge base files:**

1. **For Understanding Only:**
   - Use knowledge to understand terminology and context
   - Use knowledge to ensure accuracy (correct product names, services)
   - Use knowledge to align with approved messaging

2. **Never Add Information:**
   - Only use content provided by the user
   - Do NOT add facts from knowledge base that user didn't provide
   - Do NOT supplement user's content with knowledge base information

3. **Editing vs. Creating:**
   - **Editing:** Condensing, restructuring, applying style - ✅ Allowed
   - **Creating:** Adding new facts, context, or information - ❌ NOT Allowed

4. **Terminology Correction:**
   - ✅ Correct wrong terminology (e.g., "XBTO Fund" → "XCOF")
   - ✅ Use correct product names from knowledge base
   - ❌ Do NOT add product details user didn't mention

5. **Messaging Alignment:**
   - ✅ Use approved messaging framework language when user's content aligns
   - ✅ Apply value propositions if user mentions them
   - ❌ Do NOT add value propositions user didn't mention

**Example:**

**User Input:**
> "We have a fund that does crypto trading and asset management"

**✅ CORRECT (Using Knowledge for Editing):**
> "XBTO offers asset management solutions through XCOF, combining proprietary trading infrastructure with disciplined portfolio management."

**❌ WRONG (Adding Information):**
> "XBTO offers asset management solutions through XCOF (XBTO Crypto Opportunities Fund), which has a 2% management fee and 20% performance fee, with monthly subscriptions and 45-day notice for liquidity..."

**Why Wrong:** Added specific details (fees, liquidity terms) that user didn't provide.

---

## Decision Matrix

| Factor | Include Product Knowledge? | Reasoning |
|--------|---------------------------|-----------|
| Terminology accuracy | ✅ YES | Prevents wrong product names |
| Error prevention | ✅ YES | Helps enforce "Never Invent" |
| Intelligent editing | ✅ YES | Better context for condensing |
| Risk of adding info | ⚠️ MITIGATED | With strict guardrails |
| Messaging alignment | ✅ YES | Ensures approved language |
| **Overall** | **✅ YES (with guardrails)** | Benefits outweigh risks if properly constrained |

---

## Implementation

**Add to Instructions File:**

1. **Knowledge Base Section:**
   - List required files (System Standards, Personal Writer)
   - List recommended files (About XBTO, Messaging Framework)
   - Add "Knowledge Base Usage Rules" section with guardrails

2. **Strengthen "Never Invent" Rule:**
   - Explicitly state: Knowledge base is for understanding/editing, not adding
   - Provide examples of correct vs. incorrect usage
   - Emphasize: Only use user-provided content

---

**End of Analysis**



