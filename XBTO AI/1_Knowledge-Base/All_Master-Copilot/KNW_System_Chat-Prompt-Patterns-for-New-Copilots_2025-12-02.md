---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Analyzes how users start prompts when kickstarting new copilots to inform Master-Copilot Instructions design and workflow
Last-Updated: 2025-12-02
---

**Master-Copilot should:** 1. **Extract Assistant Name** - Parse from prompt 2. **Identify Platform** - Cassidy, CustomGPT, Gemini 3. **Detect References** - Existing instructions, similar assistants 4. **Identify Requirements** - Examples, integrations, features 5. **Understand Workflow Context** - Relationships, dependencies

**Master-Copilot should ask (if missing):** 1. **Department** - Which department? (BD, CS, HR, MK, RC, BU, IP, etc.) 2. **Brand** - Which brand? (XBTO AI, UNI, Harper) 3. **Purpose** - What problem does this solve? What will it do? 4. **Baseline Reference** - "Build upon X assistant" (if applicable) 5. **Specific Requirements** - Examples, integrations, features

### Step 1: Requirements Gathering

**Master-Copilot should:** 1. **Acknowledge** the user's prompt 2. **Extract** information already provided 3. **Ask clarifying questions** for missing information 4. **Confirm** understanding before proceeding

**Example Master-Copilot Response:** > "I'll help you create the [Assistant Name] on [Platform]. I see you've mentioned: > - [Requirement 1] > - [Requirement 2] > - [Reference to existing instructions] > > To proceed, I need a few clarifications: > 1. Which department is this for? (BD, CS, HR, MK, RC, BU, IP, etc.) > 2. What specific problem does this solve? > 3. Are there any similar assistants I should reference for patterns? > > Once I have this, I'll create a comprehensive recommendation."

---

## Recommended Master-Copilot Workflow

### Phase 1: Prompt Analysis (Automatic)

1. Parse user prompt 2. Extract assistant name, platform, requirements 3. Identify references and best practices sources 4. Detect workflow context and relationships

### Phase 2: Requirements Gathering (Interactive)

1. Acknowledge extracted information 2. Ask clarifying questions for missing information 3. Confirm understanding 4. Proceed to recommendation

### Phase 3: Recommendation Generation (Automatic)

1. Analyze requirements 2. Search for similar assistants (via RAG) 3. Select formula/baseline 4. Generate recommendation document

### Phase 4: Output Generation (Automatic)

1. Generate instructions file 2. Generate knowledge files 3. Generate setup guide 4. Validate outputs

---

## Key Insights

1. **User provides rich context upfront** - Master-Copilot should extract as much as possible automatically 2. **User references existing assistants** - Master-Copilot should search for similar patterns via RAG 3. **User specifies platform/model** - Master-Copilot should respect these specifications 4. **User provides specific requirements** - Master-Copilot should incorporate these into outputs 5. **User expects systematic approach** - Master-Copilot should follow Steps 0-9 workflow

---

**Last Updated:** 2025-12-02

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Analyzes how users start prompts when kickstarting new copilots to inform Master-Copilot Instructions design

**Last-Updated**: 2025-12-02

# Chat Prompt Patterns Analysis: New Copilot Creation

## Objective

Analyze how the user starts prompts when kickstarting new copilots to inform Master-Copilot Instructions design and workflow.

---

## Pattern 1: Direct Request with Context

**Example:** > "create a Newsletter Copywriter — The Wire Assistant on Cassidy, leveraging existing ChatGPT instructions and incorporating best practices from system, marketing, and LinkedIn Post Assistant knowledge. Include examples of past Wires as a core construct."

**Structure:** 1. **Action:** "create a [Assistant Name]" 2. **Platform:** "on Cassidy" 3. **Context:** "leveraging existing ChatGPT instructions" 4. **Best Practices:** "incorporating best practices from [sources]" 5. **Specific Requirements:** "Include [specific feature/requirement]"

**Key Elements:**

- Assistant name (clear, descriptive)
- Platform specification (Cassidy, CustomGPT, Gemini)
- Reference to existing instructions (if applicable)
- Best practices sources (system, other assistants)
- Specific requirements (examples, features, constraints)
---

## Pattern 2: Sequential Assistant Creation

**Example:** > "apply the same approach for an SEO Copywriter Assistant, including analyzing SEO articles and integrating Google Search Console"

**Structure:** 1. **Reference:** "apply the same approach for [new assistant]" 2. **Additional Requirements:** "including [specific features]"

**Key Elements:**

- References previous assistant creation
- Adds new requirements or variations
- Maintains consistency with previous approach
---

## Pattern 3: Variant Creation

**Example:** > "create two versions of a MC Personal Assistant: 'MC Personal Assistant (Fast)' using the existing instructions and the GPT-4o model for quick edits, and 'MC Personal Assistant (Advanced)' which is 99% the same but with an added 'strategic mode'"

**Structure:** 1. **Multiple Variants:** "create two versions" 2. **Base Reference:** "using the existing instructions" 3. **Differentiation:** "Fast" vs "Advanced" with specific differences 4. **Model Specification:** "GPT-4o model" (if relevant)

**Key Elements:**

- Multiple variants from same base
- Clear differentiation between variants
- Model/tool specifications (if relevant)
---

## Pattern 4: Workflow Integration

**Example:** > "create an SEO Keyword Research Assistant to act as the upstream component for the SEO Copywriter Assistant"

**Structure:** 1. **Assistant Purpose:** "act as the upstream component" 2. **Integration Point:** "for the SEO Copywriter Assistant" 3. **Workflow Context:** Describes how assistants work together

**Key Elements:**

- Workflow relationship (upstream, downstream, parallel)
- Integration points with other assistants
- Workflow context and dependencies
---

## Pattern 5: Detailed Workflow Specification

**Example:** > "The user provided a detailed 12-step workflow currently used in ChatGPT for keyword research, competitor analysis, content calendar generation, deep research, and prompt generation"

**Structure:** 1. **Workflow Description:** "12-step workflow" 2. **Current State:** "currently used in ChatGPT" 3. **Workflow Steps:** Detailed breakdown of steps 4. **Goal:** "achieve the same workflow on Cassidy and upgrade/systematize it"

**Key Elements:**

- Detailed workflow specification
- Current state description
- Migration/upgrade goal
- Systematization requirement
---

## Pattern 6: Feedback-Driven Refinement

**Example:** > "provide feedback on the MC Personal Assistant (Advanced) instructions, specifically regarding workflow compatibility and ensuring the strategic mode does not impact the existing workflow"

**Structure:** 1. **Feedback Request:** "provide feedback on [assistant]" 2. **Specific Concerns:** "regarding [specific aspect]" 3. **Constraints:** "ensuring [requirement] does not impact [existing feature]"

**Key Elements:**

- Feedback on existing assistant
- Specific concerns or questions
- Constraint preservation (don't break existing features)
---

## Pattern 7: Analysis Request

**Example:** > "critical analysis to identify further improvements"

**Structure:** 1. **Analysis Type:** "critical analysis" 2. **Goal:** "identify further improvements"

**Key Elements:**

- Analysis request (critical, thorough, etc.)
- Improvement identification
- Optimization focus
---

## Pattern 8: Implementation Request

**Example:** > "implement several improvements: [list of improvements]"

**Structure:** 1. **Action:** "implement [number] improvements" 2. **List:** Detailed list of improvements 3. **Context:** References previous analysis or feedback

**Key Elements:**

- Implementation action
- Detailed improvement list
- Context from previous analysis
---

## Common Elements Across All Patterns

### 1. Assistant Name

- Always provided (clear, descriptive)
- May include department prefix (MK_, BD_, CS_, etc.)
- May include variant suffix (Fast, Advanced, etc.)
### 2. Platform Specification

- Always specified (Cassidy, CustomGPT, Gemini)
- May include model specification (GPT-4o, Claude 4.5 Sonnet, etc.)
### 3. Context & References

- Existing instructions (if applicable)
- Best practices sources (system, other assistants)
- Similar assistants (for pattern matching)
### 4. Specific Requirements

- Examples (past Wires, SEO articles, etc.)
- Integrations (Google Search Console, workflows, etc.)
- Features (strategic mode, performance feedback loop, etc.)
### 5. Workflow Context

- Upstream/downstream relationships
- Integration points
- Workflow steps (if detailed)
---

## Master-Copilot Instructions Implications

### Step 0: Initial Prompt Handling

**Master-Copilot should:** 1. **Extract Assistant Name** - Parse from prompt 2. **Identify Platform** - Cassidy, CustomGPT, Gemini 3. **Detect References** - Existing instructions, similar assistants 4. **Identify Requirements** - Examples, integrations, features 5. **Understand Workflow Context** - Relationships, dependencies

**Master-Copilot should ask (if missing):** 1. **Department** - Which department? (BD, CS, HR, MK, RC, BU, IP, etc.) 2. **Brand** - Which brand? (XBTO AI, UNI, Harper) 3. **Purpose** - What problem does this solve? What will it do? 4. **Baseline Reference** - "Build upon X assistant" (if applicable) 5. **Specific Requirements** - Examples, integrations, features

### Step 1: Requirements Gathering

**Master-Copilot should:** 1. **Acknowledge** the user's prompt 2. **Extract** information already provided 3. **Ask clarifying questions** for missing information 4. **Confirm** understanding before proceeding

**Example Master-Copilot Response:** > "I'll help you create the [Assistant Name] on [Platform]. I see you've mentioned: > - [Requirement 1] > - [Requirement 2] > - [Reference to existing instructions] > > To proceed, I need a few clarifications: > 1. Which department is this for? (BD, CS, HR, MK, RC, BU, IP, etc.) > 2. What specific problem does this solve? > 3. Are there any similar assistants I should reference for patterns? > > Once I have this, I'll create a comprehensive recommendation."

---

## Recommended Master-Copilot Workflow

### Phase 1: Prompt Analysis (Automatic)

1. Parse user prompt 2. Extract assistant name, platform, requirements 3. Identify references and best practices sources 4. Detect workflow context and relationships

### Phase 2: Requirements Gathering (Interactive)

1. Acknowledge extracted information 2. Ask clarifying questions for missing information 3. Confirm understanding 4. Proceed to recommendation

### Phase 3: Recommendation Generation (Automatic)

1. Analyze requirements 2. Search for similar assistants (via RAG) 3. Select formula/baseline 4. Generate recommendation document

### Phase 4: Output Generation (Automatic)

1. Generate instructions file 2. Generate knowledge files 3. Generate setup guide 4. Validate outputs

---

## Key Insights

1. **User provides rich context upfront** - Master-Copilot should extract as much as possible automatically 2. **User references existing assistants** - Master-Copilot should search for similar patterns via RAG 3. **User specifies platform/model** - Master-Copilot should respect these specifications 4. **User provides specific requirements** - Master-Copilot should incorporate these into outputs 5. **User expects systematic approach** - Master-Copilot should follow Steps 0-9 workflow

---

**Last Updated:** 2025-12-02

