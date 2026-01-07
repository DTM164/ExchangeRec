---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Analyzes Cassidy assistant creation workflow from screenshots to identify patterns and update Master-Copilot instructions
Last-Updated: 2025-12-02
---

## Question Formula Pattern

**Template Structure:** ``` [Question Type] + [Domain/Context] + [Action/Output] + [XBTO-Specific Constraint]? ```

**Common Patterns:** 1. **"What [specific thing] does XBTO [consider/prioritize/aim for] [in context]?"** 2. **"Are there [regulatory/compliance/specific] [considerations/factors] that the assistant should [be aware of/account for] when [action]?"** 3. **"How [does/should] XBTO [prioritize/evaluate] [items] [within/across] [context]?"** 4. **"What [type/criteria] [should/is] the assistant [use/consider] [for/to] [action]?"** 5. **"Who/Which [audience/stakeholders] [should/is] [output/assistant] [cater to/prioritize] [for/when] [action]?"**

**Question Types (Always Appear):** 1. **Metrics/Performance** - What metrics matter? 2. **Regulatory/Compliance** - What compliance factors? 3. **Prioritization** - How to prioritize? 4. **Domain-Specific** - What challenges/opportunities? 5. **Strategy/Approach** - What strategies/models?

**Variable Questions (Context-Dependent):**

- Tone/Style (for content creation assistants)
- Audience (for external-facing assistants)
- Visual Elements (for design assistants)
- Distribution Platforms (for marketing assistants)
- Frequency/Updates (for reporting assistants)
**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Analyzes Cassidy assistant creation workflow from screenshots to identify patterns and update Master-Copilot instructions

**Last-Updated**: 2025-12-02

# Cassidy Assistant Creation Workflow Analysis

## Workflow Steps Identified

### Step 1: Create Assistant (Entry Point)

- **Screenshot 9:** Template selection screen
- **Options:**
  - Create a Custom Assistant (with description prompt)   - Start From a Template (pre-built assistants)   - **Create a blank Assistant (Advanced)** ← This is the entry point for Master-Copilot workflow

### Step 2: Basic Settings

- **Screenshot 4 & 8:** "Set up your Assistant" - Basic info
- **Fields:**
  - Assistant Icon (customize)   - Assistant Name   - Assistant Description   - Base Model (Default: GPT-4o)   - Advanced Model Settings

### Step 3: Instructions

- **Screenshot 7 & 8:** Instructions section
- **Default:** "You are a helpful chat assistant."
- **Structure:**
  - Role and Objective   - Instructions (specific tasks)   - Context (company background)   - Final Instructions (compliance, constraints)

- **Token Counter:** Shows current usage (e.g., "243 / 32.0K tokens")
### Step 4: Fine Tune Your Assistant (Dynamic Questions)

- **Screenshots 1, 10, 11, 12, 13:** "Fine Tune Your Assistant" modal
- **Description:** "Answering a few quick questions helps us prompt your assistant more effectively – so it gives better, more relevant responses."
- **Format:** 5 optional questions with "Type here" input fields
- **Navigation:** Back, Skip, Continue buttons
### Step 5: Choose Knowledge Base Sources

- **Screenshot 2:** "Choose Knowledge Base Sources"
- **Features:**
  - Search bar: "Search your knowledge bases..."   - Tabs: "All Files" and "Selected Files (X)"   - File/folder tree (hierarchical)   - Upload/Import button   - Select Mode dropdown (Smart Search)

### Step 6: Set Your Assistant's Abilities (Tools)

- **Screenshot 3:** "Set Your Assistant's Abilities"
- **Description:** "Choose which tools your assistant can use to answer questions, automate tasks, and fetch data."
- **Available Tools:**
  - Data Analysis (bar chart icon)   - Web Search (globe icon)   - Image Generation (pen tool icon)   - Workflows (branching arrow icon)   - HubSpot Beta (spiky star icon)

### Step 7: Choose a Folder and Set Assistant Permissions

- **Screenshot 5:** "Choose a Folder and Set Assistant Permissions"
- **Description:** "This controls who can access this Assistant."
- **Structure:**
  - **Team Section:**     - "All" (checkbox)     - Business Development (checkbox)     - Client Services (checkbox)     - Individual Productivity (checkbox)     - Marketing (checkbox)     - "+ Create New Folder" option   - **Private Section:**     - HR / Legal Assistants (checkbox)     - Personal (checkbox)     - "+ Create New Folder" option

### Step 8: Review & Permissions

- **Screenshot 6:** Completion screen
- **Sections:**
  - Business Context ✓   - Knowledge Base ✓   - Tools ✓   - Review & Permissions

- **Options:**
  - Configure Deployments (Slack, Teams, etc.)   - Advanced Settings   - Start Chat

---

## Dynamic Questions Pattern Analysis

### Question Categories (Across All Screenshots)

**1. Metrics/Performance Indicators (Screenshot 1)**

- "What specific metrics or performance indicators does XBTO consider most critical for evaluating [domain] performance?"
**2. Regulatory/Compliance (Screenshots 1, 11, 12)**

- "Are there any regulatory considerations or compliance factors that the assistant should be aware of when [action]?"
- "What specific regulatory considerations should the assistant keep in mind when [action]?"
- "Are there regulatory or privacy considerations that need to be addressed in [output]?"
**3. Prioritization/Criteria (Screenshots 1, 10, 12)**

- "How does XBTO prioritize [items] within [context]? Is there a specific scoring system or criteria?"
- "How should the assistant prioritize [items] across XBTO's different [contexts]?"
- "What criteria should the assistant use to evaluate [items] in [domain]?"
**4. Domain-Specific Challenges/Opportunities (Screenshots 1, 10)**

- "What unique challenges or opportunities does XBTO face in [domain] that the assistant should account for when [action]?"
- "Are there specific [items] XBTO is particularly interested in for [purpose]?"
**5. Strategy/Models (Screenshot 1)**

- "Does XBTO have any preferred strategies or models for [action] that the assistant should incorporate into [output]?"
**6. Tone/Style (Screenshot 11)**

- "What tone and style should the assistant use to align with XBTO's brand when [action]?"
**7. Terminology/Jargon (Screenshot 11)**

- "Are there specific terms or jargon related to [domain] that should be included or avoided in [output]?"
**8. Audience (Screenshots 11, 13)**

- "Which audience should [output] primarily cater to: [options]?"
- "Who is the primary target audience for [output], and are there any insights into their preferences or characteristics that should guide [action]?"
**9. Stakeholders/Roles (Screenshot 12)**

- "Are there any key stakeholders or specific roles within XBTO that the assistant should always prioritize when [action]?"
**10. Strategic Insights/Analytics (Screenshot 12)**

- "What type of strategic insights or analytics are most valuable for XBTO when [action]?"
**11. Regional/Cultural (Screenshot 12)**

- "Are there any regional or cultural preferences in communication styles that the assistant should be aware of when dealing with different XBTO locations?"
**12. Primary Goal/Outcome (Screenshot 12)**

- "What is the primary goal or outcome that XBTO aims to achieve in most of its [context] related to [domain]?"
**13. Visual/Style Elements (Screenshot 13)**

- "What specific themes or messages should [output] emphasize to align with XBTO's brand and mission in [domain]?"
- "Are there particular styles or visual elements that should be incorporated or avoided in [output]?"
**14. Competitive Differentiation (Screenshot 13)**

- "What differentiates XBTO from its competitors, and how can this be [represented/incorporated] in [output]?"
**15. Distribution/Platforms (Screenshot 13)**

- "Are there specific platforms or channels where [output] will primarily be distributed, and do these platforms have unique requirements?"
**16. Frequency/Updates (Screenshot 10)**

- "How frequently should the assistant provide updates or reports to support XBTO's decision-making processes?"
---

## Question Formula Pattern

**Template Structure:** ``` [Question Type] + [Domain/Context] + [Action/Output] + [XBTO-Specific Constraint]? ```

**Common Patterns:** 1. **"What [specific thing] does XBTO [consider/prioritize/aim for] [in context]?"** 2. **"Are there [regulatory/compliance/specific] [considerations/factors] that the assistant should [be aware of/account for] when [action]?"** 3. **"How [does/should] XBTO [prioritize/evaluate] [items] [within/across] [context]?"** 4. **"What [type/criteria] [should/is] the assistant [use/consider] [for/to] [action]?"** 5. **"Who/Which [audience/stakeholders] [should/is] [output/assistant] [cater to/prioritize] [for/when] [action]?"**

**Question Types (Always Appear):** 1. **Metrics/Performance** - What metrics matter? 2. **Regulatory/Compliance** - What compliance factors? 3. **Prioritization** - How to prioritize? 4. **Domain-Specific** - What challenges/opportunities? 5. **Strategy/Approach** - What strategies/models?

**Variable Questions (Context-Dependent):**

- Tone/Style (for content creation assistants)
- Audience (for external-facing assistants)
- Visual Elements (for design assistants)
- Distribution Platforms (for marketing assistants)
- Frequency/Updates (for reporting assistants)
---

## Key Findings for Master-Copilot Instructions

### 1. Entry Point

- **Master-Copilot should guide user to:** "Create a blank Assistant (Advanced)" option
- **Rationale:** This bypasses templates and goes directly to setup guide section
### 2. Folder and Permissions Step

- **Currently missing from Master-Copilot workflow**
- **Should be added as:** Step 7 (after Tools, before Review & Permissions)
- **Master-Copilot should guide:**
  - Choose appropriate folder (Team vs. Private)   - Select permissions (All, specific departments, or custom)   - Explain folder structure implications

### 3. Dynamic Questions Generation

- **Master-Copilot should generate:** 5 context-specific questions based on assistant type
- **Formula:** Use question categories above, adapt to assistant domain
- **Always include:**
  1. Metrics/Performance (if applicable)   2. Regulatory/Compliance (if applicable)   3. Prioritization/Criteria   4. Domain-Specific Challenges   5. Strategy/Approach

### 4. Instructions Section Structure

- **Master-Copilot should provide template:**
  - Role and Objective   - Instructions (specific tasks)   - Context (company background - reference KNW_BU_About-XBTO-and-Products.md)   - Final Instructions (compliance, constraints)

### 5. Workflow Order

1. Create blank Assistant (Advanced) 2. Basic Settings (name, description, icon, model) 3. Instructions (Master-Copilot generates from recommendation) 4. Fine Tune (Master-Copilot generates 5 dynamic questions) 5. Knowledge Base (Master-Copilot lists files to select) 6. Tools (Master-Copilot recommends tools based on assistant type) 7. **Folder and Permissions (NEW - Master-Copilot guides selection)** 8. Review & Permissions 9. Deploy (optional)

---

## Next Steps

1. ✅ Analyze question patterns (complete) 2. ✅ Identify folder/permissions step (complete) 3. ✅ Note "Create a blank Assistant (Advanced)" entry point (complete) 4. ⏳ Update Master-Copilot instructions to include:    - Folder and Permissions step    - Dynamic questions generation formula    - "Create a blank Assistant (Advanced)" entry point guidance    - Complete workflow order matching Cassidy interface 5. ⏳ Test Master-Copilot workflow against actual Cassidy interface

---

## To-Do: Analyze Cassidy Instructions Section Creation

**Task:** Analyze how Cassidy assists in the creation of instructions section to have the complete method nailed and reflected in the Master-Copilot instructions.

**Scope:** 1. Analyze the "Fine Tune Your Assistant" dynamic questions formula 2. Identify question types that always appear across all assistant types 3. Document the question generation pattern for Master-Copilot to replicate 4. Update Master-Copilot instructions to include dynamic questions generation step 5. Ensure Master-Copilot can generate context-appropriate questions based on assistant type

**Status:** Pending analysis of additional Cassidy screenshots or interface documentation

