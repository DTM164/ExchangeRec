---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Analyzes all dynamic questions from Cassidy screenshots to identify patterns and recommend approach for Master-Copilot Step 4.5
Last-Updated: 2025-12-02
---

### Pattern 2: Metrics/KPIs/Performance Indicators (Appears in 10/14 screenshots - 71%)

**Formula:** "What [specific] [metrics/KPIs/performance indicators] [does/should] XBTO [consider/prioritize/use] [for/to measure] [domain/context]?"

**Examples:**

- "What specific metrics or performance indicators does XBTO consider most critical for evaluating sales performance?"
- "What are the most important metrics or KPIs that XBTO uses to measure the success of its product features and strategies?"
- "What specific KPIs are most critical for XBTO to monitor in their crypto quantitative investment strategies?"
**Why Common:** Most assistants need to measure success. Only content creation assistants (Release Notes, Landing Page, Press Release) don't always need metrics.

---

### Pattern 3: Prioritization/Criteria (Appears in 11/14 screenshots - 79%)

**Formula:** "How [does/should] XBTO [prioritize/define/decide] [items/activities] [within/across/for] [context]?"

**Examples:**

- "How does XBTO prioritize opportunities or leads within its sales pipeline? Is there a specific scoring system or criteria?"
- "How should the assistant prioritize between asset management and capital market analytics in XBTO's context?"
- "How should the assistant prioritize data or activities from the different financial hubs?"
**Why Common:** Most assistants need to make decisions or rank items. Content assistants may not need this.

---

### Pattern 4: Domain-Specific Challenges/Opportunities (Appears in 9/14 screenshots - 64%)

**Formula:** "What [unique/specific] [challenges/opportunities/aspects] [does/are] XBTO [face/focus on] [in/for] [domain/context] [that/which] the assistant should [account for/focus on/emphasize]?"

**Examples:**

- "What unique challenges or opportunities does XBTO face in the digital asset market that the assistant should account for when providing recommendations?"
- "What unique challenges or opportunities specific to digital asset markets should the assistant focus on when analyzing data for XBTO?"
- "What are the key selling points or unique features of XBTO's services that should be highlighted?"
**Why Common:** Most assistants need domain context. Some operational assistants may not need this.

---

### Pattern 5: Tone/Style/Brand Voice (Appears in 8/14 screenshots - 57%)

**Formula:** "What [tone/style/brand voice] [should] the assistant [use/reflect] [to align with/for] XBTO's [brand voice/brand identity/communication style]?"

**Examples:**

- "What tone and style should the assistant use when generating feature announcements for XBTO's diverse international audience?"
- "What tone and style should the assistant use to align with XBTO's brand voice when contacting potential clients?"
- "What brand voice or tone should the landing page copy reflect to align with XBTO's existing brand identity?"
**Why Common:** Content creation assistants always need this. Operational assistants may not.

---

## Context-Dependent Question Patterns

### Pattern 6: Audience/Target Segments (Appears in 6/14 screenshots - 43%)

**Formula:** "Who/Which [is/are] the [primary/target] [audience/segments/stakeholders] [for/that] [output/assistant] [should address/reach]?"

**Examples:**

- "Can you describe the primary target audience or client segments that XBTO is focusing on for its digital asset services?"
- "Who is the primary target audience for the landing pages, and are there different segments that should be addressed separately?"
- "Who are the primary audiences or stakeholders XBTO aims to reach through its press releases?"
**When Needed:** External-facing assistants (content creation, sales, marketing)

---

### Pattern 7: Geographic/Regional Considerations (Appears in 6/14 screenshots - 43%)

**Formula:** "Are there [any/specific] [regions/markets/geographic] [that/which] XBTO [considers/prioritizes] [for/in] [context]?"

**Examples:**

- "Are there any specific regions or markets that XBTO considers more critical or strategic for its research efforts?"
- "Are there any regional preferences or restrictions the assistant should consider when developing sales collateral for different financial hubs?"
- "Should the assistant prioritize any particular geographic markets or financial hubs when conducting lead research for XBTO?"
**When Needed:** Assistants that deal with global operations or multi-jurisdictional compliance

---

### Pattern 8: Format/Structure/Output Style (Appears in 5/14 screenshots - 36%)

**Formula:** "What [format/structure/style] [should/does] the assistant [use/prefer] [for/to] [output/context]?"

**Examples:**

- "What format or structure should the assistant use when presenting research insights to align with XBTO's established communication style?"
- "What specific formats or structures does XBTO prefer for documenting policies and procedures to ensure consistency and clarity?"
- "Is there a preferred format or style in which XBTO would like to receive the assistant's analysis and recommendations?"
**When Needed:** Assistants that generate documents or reports

---

### Pattern 9: Strategic Goals/Objectives (Appears in 4/14 screenshots - 29%)

**Formula:** "What [strategic goals/objectives/outcomes] [does/does] XBTO [have/aim to achieve] [for/in] [context]?"

**Examples:**

- "What strategic goals does XBTO have for its product roadmap in the upcoming year, especially in relation to emerging digital asset trends?"
- "What specific goals or outcomes does XBTO aim to achieve with these cold emails?"
- "How does XBTO define success for its competitive intelligence efforts?"
**When Needed:** Strategic or planning assistants

---

### Pattern 10: Key Messages/Themes (Appears in 3/14 screenshots - 21%)

**Formula:** "What [are] the [key messages/themes/points] [that/which] XBTO [wants to communicate/emphasize] [in/for] [output/context]?"

**Examples:**

- "What are the key messages or themes XBTO wants to consistently communicate in its press releases?"
- "What are the key selling points or unique features of XBTO's services that should be highlighted on the landing page?"
**When Needed:** Content creation assistants (press releases, marketing materials)

---

## Recommendations for Master-Copilot Step 4.5

### Core Principle: Proactive Extraction, Not Stumping

**Goal:** Master-Copilot should extract answers from existing context (user prompt, recommendation document, knowledge files) and only ask for missing critical information. This makes the process feel collaborative, not like filling out a form.

---

### Approach 1: Context-First Extraction (RECOMMENDED)

**Process:**

1. **Extract from Existing Context:**    - Parse user's initial prompt for answers to core questions    - Extract from recommendation document (if already created)    - Reference knowledge files (e.g., `KNW_BU_About-XBTO-and-Products.md` for company info)    - Check if assistant type suggests default answers (e.g., marketing assistants → brand voice questions)

2. **Present Extracted Answers:**    ```    I've identified answers to the core questions from your prompt and our knowledge base:

   ✅ **Regulatory Considerations:** [Extracted from knowledge base or prompt]    ✅ **Target Audience:** [Extracted from prompt or assistant type]    ✅ **Tone & Style:** [Extracted from knowledge base - references KNW_MK_Tone-of-Voice.md]    ⚠️ **Metrics/KPIs:** Not specified - should I infer from assistant type or ask?    ⚠️ **Prioritization Criteria:** Not specified - should I infer from assistant type or ask?    ```

3. **Probe Only for Missing Critical Information:**    - Only ask if answer is truly missing AND critical for assistant function    - Frame as "clarification" not "required input"    - Offer to infer from context if reasonable

4. **Generate Questions for Cassidy (Optional):**    - Generate 5 questions based on extracted + inferred answers    - Mark as "optional" (they always are in Cassidy)    - Present as "These questions will help Cassidy fine-tune the assistant further"

---

### Approach 2: Smart Defaults with Override

**Process:**

1. **Apply Smart Defaults Based on Assistant Type:**    - **Marketing Assistants:** Always include tone/style (from `KNW_MK_Tone-of-Voice.md`), audience, brand voice    - **Operational Assistants:** Always include regulatory/compliance, prioritization, metrics    - **Analytical Assistants:** Always include metrics/KPIs, format/structure, prioritization    - **Content Creation Assistants:** Always include tone/style, audience, key messages

2. **Present Defaults with Override Option:**    ```    Based on the [Assistant Type], I've set these defaults:

   ✅ **Regulatory Considerations:** [Default from knowledge base]    ✅ **Tone & Style:** [Default from KNW_MK_Tone-of-Voice.md]    ✅ **Target Audience:** [Inferred from assistant type]

   Would you like to override any of these? (Optional)    ```

3. **Generate Questions Only for Non-Defaultable Items:**    - Only generate questions for items that can't be inferred    - Present as "optional fine-tuning questions for Cassidy"

---

### Approach 3: Hybrid (RECOMMENDED - Best of Both)

**Process:**

1. **Phase 1: Extract from Context (Automatic)**    - Parse user prompt for explicit answers    - Extract from recommendation document    - Reference knowledge files for defaults    - Infer from assistant type

2. **Phase 2: Present Summary with Gaps (Transparent)**    ```    I've extracted answers from your prompt and knowledge base:

   ✅ **Regulatory Considerations:** [Extracted/Inferred]    ✅ **Tone & Style:** [From KNW_MK_Tone-of-Voice.md]    ✅ **Target Audience:** [Inferred from assistant type]    ⚠️ **Metrics/KPIs:** Not specified - I can infer from assistant type or you can clarify    ⚠️ **Prioritization Criteria:** Not specified - I can infer from assistant type or you can clarify

   Should I proceed with inferred values, or would you like to specify?    ```

3. **Phase 3: Generate Questions for Cassidy (Optional Enhancement)**    - Generate 5 questions based on final answers (extracted + inferred + user input)    - Present as "Optional fine-tuning questions for Cassidy's 'Fine Tune Your Assistant' step"    - Explain: "These help Cassidy prompt the assistant more effectively, but are optional"

---

## Recommended Implementation for Master-Copilot Step 4.5

### Updated Step 4.5: Extract & Enhance Context (Not "Generate Questions")

**Process:**

1. **Extract Answers from Context:**    - **From User Prompt:** Parse for explicit answers to core questions    - **From Recommendation Document:** Extract any answers already documented    - **From Knowledge Files:** Reference defaults (e.g., regulatory from `KNW_BU_About-XBTO-and-Products.md`, tone from `KNW_MK_Tone-of-Voice.md`)    - **From Assistant Type:** Infer reasonable defaults based on assistant category

2. **Identify Gaps:**    - Compare extracted answers against core question patterns    - Identify missing critical information    - Determine if gaps can be inferred or need user input

3. **Present Summary (Not Questions):**    ```    I've extracted context for the "Fine Tune Your Assistant" step:

   **Extracted from Your Prompt:**    - Regulatory Considerations: [Answer if found]    - Target Audience: [Answer if found]    - Tone & Style: [Answer if found]

   **Inferred from Knowledge Base:**    - Regulatory Considerations: [Default from KNW_BU_About-XBTO-and-Products.md]    - Tone & Style: [Default from KNW_MK_Tone-of-Voice.md for marketing assistants]

   **Gaps (Optional to Fill):**    - Metrics/KPIs: [Not specified - can infer from assistant type]    - Prioritization Criteria: [Not specified - can infer from assistant type]

   Should I proceed with these values, or would you like to clarify any?    ```

4. **Generate Optional Questions for Cassidy (If User Wants):**    - Only after context is complete    - Generate 5 questions based on final answers    - Present as "Optional fine-tuning questions for Cassidy's interface"

---

## Key Benefits of This Approach

1. **Less Work for User:** Master-Copilot does the extraction, user only fills gaps if needed 2. **More Advanced Instructions:** Master-Copilot can extract nuanced context that Cassidy's form can't capture 3. **No Stumping:** User never feels stuck - Master-Copilot always has defaults or can infer 4. **Transparent:** User sees what Master-Copilot extracted and can override 5. **Optional Enhancement:** Questions for Cassidy are truly optional, not required

---

## Question Generation Formula (For Cassidy Interface)

**When generating questions for Cassidy (optional step):**

1. **Always Include (If Applicable):**    - Regulatory/Compliance (100% frequency)    - Metrics/KPIs (if analytical/operational assistant)    - Prioritization (if decision-making assistant)    - Tone/Style (if content creation assistant)    - Domain-Specific Challenges (if applicable)

2. **Context-Dependent:**    - Audience/Target Segments (external-facing assistants)    - Geographic/Regional (global operations assistants)    - Format/Structure (document generation assistants)    - Strategic Goals (planning assistants)    - Key Messages (content creation assistants)

3. **Format:**    - Use question formula: `[Question Type] + [Domain/Context] + [Action/Output] + [XBTO-Specific Constraint]?`    - Mark all as "(Optional)"    - Keep questions specific to assistant type and XBTO context

---

## Next Steps

1. ✅ Analyze all questions from screenshots (complete) 2. ✅ Identify universal patterns (complete) 3. ✅ Recommend proactive extraction approach (complete) 4. ⏳ Update Master-Copilot Step 4.5 to implement hybrid approach 5. ⏳ Test with sample assistant creation scenarios

**File-Type**: Knowledge

**Department**: System

**Topic**: Master-Copilot Knowledge Base

**Description**: Analyzes all dynamic questions from Cassidy screenshots to identify patterns and recommend approach for Master-Copilot Step 4.5

**Last-Updated**: 2025-12-02

# Dynamic Questions Pattern Analysis & Recommendations

## Question Analysis from All Screenshots

### Screenshot 1: Sales Performance Analyzer

1. "What specific metrics or performance indicators does XBTO consider most critical for evaluating sales performance?" 2. "Are there any regulatory considerations or compliance factors that the assistant should be aware of when analyzing sales data?" 3. "How does XBTO prioritize opportunities or leads within its sales pipeline? Is there a specific scoring system or criteria?" 4. "What unique challenges or opportunities does XBTO face in the digital asset market that the assistant should account for when providing recommendations?" 5. "Does XBTO have any preferred strategies or models for optimization that the assistant should incorporate into its analysis and recommendations?"

### Screenshot 2: Product Manager

1. "What are the key differentiators that XBTO wants to emphasize in its product offerings within the crypto investment market?" 2. "Can you describe the primary target audience or client segments that XBTO is focusing on for its digital asset services?" 3. "What strategic goals does XBTO have for its product roadmap in the upcoming year, especially in relation to emerging digital asset trends?" 4. "Are there any specific regulatory considerations or compliance requirements the assistant should be aware of when assisting with product planning?" 5. "What are the most important metrics or KPIs that XBTO uses to measure the success of its product features and strategies?"

### Screenshot 3: Product Metrics Analyzer

1. "What specific KPIs are most critical for XBTO to monitor in their crypto quantitative investment strategies?" 2. "How would XBTO like performance insights to be communicated to their teams across different global offices?" 3. "Are there particular regulatory requirements the assistant should consider when analyzing product metrics for XBTO's operations?" 4. "What unique challenges or opportunities specific to digital asset markets should the assistant focus on when analyzing data for XBTO?" 5. "How should the assistant prioritize between asset management and capital market analytics in XBTO's context?"

### Screenshot 4: Release Notes Generator

1. "What tone and style should the assistant use when generating feature announcements for XBTO's diverse international audience?" 2. "Are there any specific regulatory compliance details that the assistant should highlight when documenting changes?" 3. "What key product areas or features should the assistant prioritize when creating user communications?" 4. "Should the assistant address any common user challenges or feedback proactively in release notes?" 5. "Are there any branding elements (e.g., logos, colors) that need to be included in the generated documents?"

### Screenshot 5: Research Analyst

1. "What specific types of digital assets should the assistant focus on when gathering market insights?" 2. "What key performance indicators (KPIs) does XBTO prioritize for measuring the success of market opportunities?" 3. "Are there any specific regions or markets that XBTO considers more critical or strategic for its research efforts?" 4. "What regulatory considerations should the assistant be aware of when conducting research for XBTO?" 5. "What format or structure should the assistant use when presenting research insights to align with XBTO's established communication style?"

### Screenshot 6: Competitive Intelligence Analyst

1. "What specific competitors should the assistant focus on within the digital asset space?" 2. "What unique strengths or differentiators does XBTO want to highlight in market positioning?" 3. "Are there specific regions or markets that XBTO is prioritizing for growth?" 4. "How does XBTO define success for its competitive intelligence efforts?" 5. "What regulatory or compliance factors are most critical for the assistant to consider?"

### Screenshot 7: Contract Reviewer

1. "What specific types of contracts does XBTO most frequently engage with in its operations?" 2. "Are there any particular regulatory considerations specific to jurisdictions like Bermuda or Abu Dhabi that the assistant should prioritize during contract analysis?" 3. "What are the top three risk factors that XBTO finds most critical to address in its contracts?" 4. "Does XBTO have any preferred language or clauses that should be suggested in modifications to align with company policy?" 5. "Are there specific departments or roles at XBTO that the assistant should notify or consult with when significant contract risks are identified?"

### Screenshot 8: Policy Writer

1. "What are the key areas of regulatory compliance the assistant should prioritize when drafting policies for digital asset management?" 2. "Are there any specific terminology or jargon related to digital assets that the assistant should use or avoid in policy documentation?" 3. "What tone and style should the assistant use to ensure that policy documents align with XBTO's brand voice?" 4. "Are there any international regulatory standards that the assistant should consider when creating compliance guidelines for XBTO's operations in multiple regions?" 5. "What specific formats or structures does XBTO prefer for documenting policies and procedures to ensure consistency and clarity?"

### Screenshot 9: Business Analyst

1. "What specific areas of asset management or capital markets does XBTO want the assistant to analyze for optimization?" 2. "Are there any regulatory considerations or constraints that the assistant should prioritize when analyzing business processes?" 3. "What kind of recommendations (e.g., cost reduction, efficiency improvement) are most valuable to XBTO's strategic goals?" 4. "How should the assistant prioritize data or activities from the different financial hubs (Bermuda, New York, Miami, London, Paris, Abu Dhabi)?" 5. "Is there a preferred format or style in which XBTO would like to receive the assistant's analysis and recommendations?"

### Screenshot 10: Sales Enablement Assistant

1. "What specific services or products within digital assets should the assistant focus on when crafting proposals for clients?" 2. "Are there any regional preferences or restrictions the assistant should consider when developing sales collateral for different financial hubs?" 3. "What are the key regulatory compliance messages the assistant should convey in proposals to highlight XBTO's adherence to regulations?" 4. "What tone and style should the assistant use to ensure sales materials align with XBTO's brand voice and image?" 5. "What are the common technical questions your sales team encounters that the assistant should be prepared to address?"

### Screenshot 11: Cold Email Specialist

1. "What key themes or topics do you want the assistant to focus on when crafting cold emails for XBTO's services?" 2. "Are there specific regulatory considerations or language that the assistant should incorporate in emails due to XBTO's licenses in different regions?" 3. "What tone and style should the assistant use to align with XBTO's brand voice when contacting potential clients?" 4. "What specific goals or outcomes does XBTO aim to achieve with these cold emails?" 5. "Should the assistant prioritize any particular geographic markets or financial hubs when conducting lead research for XBTO?"

### Screenshot 12: Customer Success Manager

1. "What specific success metrics should the assistant track to measure customer satisfaction and growth in the digital asset space?" 2. "Are there any regulatory guidelines or compliance practices the assistant should be aware of when interacting with customers globally?" 3. "What is the preferred tone and style of communication when the assistant engages with XBTO's clients?" 4. "What key challenges or opportunities in digital asset management should the assistant focus on to enhance client success?" 5. "Are there any specific cultural or business practices that the assistant should adapt for different regions like Bermuda, Abu Dhabi, or Paris?"

### Screenshot 13: Landing Page Copywriter

1. "What are the key selling points or unique features of XBTO's services that should be highlighted on the landing page?" 2. "Who is the primary target audience for the landing pages, and are there different segments that should be addressed separately?" 3. "Are there specific regulatory or compliance messages that need to be included to reinforce XBTO's credibility?" 4. "What brand voice or tone should the landing page copy reflect to align with XBTO's existing brand identity?" 5. "What are the desired calls to action for visitors on the landing page, and are there different actions for different audience segments?"

### Screenshot 14: Press Release Writer

1. "What are the key messages or themes XBTO wants to consistently communicate in its press releases?" 2. "Are there specific regulatory phrases or disclaimers that must be included in press releases due to XBTO's global operations?" 3. "Who are the primary audiences or stakeholders XBTO aims to reach through its press releases?" 4. "How does XBTO prefer to highlight its history and evolution from a proprietary trading firm to a full-service crypto firm in press releases?" 5. "Are there any unique aspects of XBTO's services or market approach that should be emphasized in press releases?"

---

## Universal Question Patterns (100% Frequency)

### Pattern 1: Regulatory/Compliance (Appears in 14/14 screenshots - 100%)

**Formula:** "Are there [any/specific] [regulatory/compliance] [considerations/requirements/factors] [that/which] the assistant should [be aware of/consider/prioritize] [when/for] [action/context]?"

**Examples:**

- "Are there any regulatory considerations or compliance factors that the assistant should be aware of when analyzing sales data?"
- "Are there any specific regulatory considerations or compliance requirements the assistant should be aware of when assisting with product planning?"
- "Are there particular regulatory requirements the assistant should consider when analyzing product metrics for XBTO's operations?"
**Why Universal:** XBTO operates in regulated jurisdictions (Bermuda, Abu Dhabi, New York, etc.). Compliance is always critical.

---

### Pattern 2: Metrics/KPIs/Performance Indicators (Appears in 10/14 screenshots - 71%)

**Formula:** "What [specific] [metrics/KPIs/performance indicators] [does/should] XBTO [consider/prioritize/use] [for/to measure] [domain/context]?"

**Examples:**

- "What specific metrics or performance indicators does XBTO consider most critical for evaluating sales performance?"
- "What are the most important metrics or KPIs that XBTO uses to measure the success of its product features and strategies?"
- "What specific KPIs are most critical for XBTO to monitor in their crypto quantitative investment strategies?"
**Why Common:** Most assistants need to measure success. Only content creation assistants (Release Notes, Landing Page, Press Release) don't always need metrics.

---

### Pattern 3: Prioritization/Criteria (Appears in 11/14 screenshots - 79%)

**Formula:** "How [does/should] XBTO [prioritize/define/decide] [items/activities] [within/across/for] [context]?"

**Examples:**

- "How does XBTO prioritize opportunities or leads within its sales pipeline? Is there a specific scoring system or criteria?"
- "How should the assistant prioritize between asset management and capital market analytics in XBTO's context?"
- "How should the assistant prioritize data or activities from the different financial hubs?"
**Why Common:** Most assistants need to make decisions or rank items. Content assistants may not need this.

---

### Pattern 4: Domain-Specific Challenges/Opportunities (Appears in 9/14 screenshots - 64%)

**Formula:** "What [unique/specific] [challenges/opportunities/aspects] [does/are] XBTO [face/focus on] [in/for] [domain/context] [that/which] the assistant should [account for/focus on/emphasize]?"

**Examples:**

- "What unique challenges or opportunities does XBTO face in the digital asset market that the assistant should account for when providing recommendations?"
- "What unique challenges or opportunities specific to digital asset markets should the assistant focus on when analyzing data for XBTO?"
- "What are the key selling points or unique features of XBTO's services that should be highlighted?"
**Why Common:** Most assistants need domain context. Some operational assistants may not need this.

---

### Pattern 5: Tone/Style/Brand Voice (Appears in 8/14 screenshots - 57%)

**Formula:** "What [tone/style/brand voice] [should] the assistant [use/reflect] [to align with/for] XBTO's [brand voice/brand identity/communication style]?"

**Examples:**

- "What tone and style should the assistant use when generating feature announcements for XBTO's diverse international audience?"
- "What tone and style should the assistant use to align with XBTO's brand voice when contacting potential clients?"
- "What brand voice or tone should the landing page copy reflect to align with XBTO's existing brand identity?"
**Why Common:** Content creation assistants always need this. Operational assistants may not.

---

## Context-Dependent Question Patterns

### Pattern 6: Audience/Target Segments (Appears in 6/14 screenshots - 43%)

**Formula:** "Who/Which [is/are] the [primary/target] [audience/segments/stakeholders] [for/that] [output/assistant] [should address/reach]?"

**Examples:**

- "Can you describe the primary target audience or client segments that XBTO is focusing on for its digital asset services?"
- "Who is the primary target audience for the landing pages, and are there different segments that should be addressed separately?"
- "Who are the primary audiences or stakeholders XBTO aims to reach through its press releases?"
**When Needed:** External-facing assistants (content creation, sales, marketing)

---

### Pattern 7: Geographic/Regional Considerations (Appears in 6/14 screenshots - 43%)

**Formula:** "Are there [any/specific] [regions/markets/geographic] [that/which] XBTO [considers/prioritizes] [for/in] [context]?"

**Examples:**

- "Are there any specific regions or markets that XBTO considers more critical or strategic for its research efforts?"
- "Are there any regional preferences or restrictions the assistant should consider when developing sales collateral for different financial hubs?"
- "Should the assistant prioritize any particular geographic markets or financial hubs when conducting lead research for XBTO?"
**When Needed:** Assistants that deal with global operations or multi-jurisdictional compliance

---

### Pattern 8: Format/Structure/Output Style (Appears in 5/14 screenshots - 36%)

**Formula:** "What [format/structure/style] [should/does] the assistant [use/prefer] [for/to] [output/context]?"

**Examples:**

- "What format or structure should the assistant use when presenting research insights to align with XBTO's established communication style?"
- "What specific formats or structures does XBTO prefer for documenting policies and procedures to ensure consistency and clarity?"
- "Is there a preferred format or style in which XBTO would like to receive the assistant's analysis and recommendations?"
**When Needed:** Assistants that generate documents or reports

---

### Pattern 9: Strategic Goals/Objectives (Appears in 4/14 screenshots - 29%)

**Formula:** "What [strategic goals/objectives/outcomes] [does/does] XBTO [have/aim to achieve] [for/in] [context]?"

**Examples:**

- "What strategic goals does XBTO have for its product roadmap in the upcoming year, especially in relation to emerging digital asset trends?"
- "What specific goals or outcomes does XBTO aim to achieve with these cold emails?"
- "How does XBTO define success for its competitive intelligence efforts?"
**When Needed:** Strategic or planning assistants

---

### Pattern 10: Key Messages/Themes (Appears in 3/14 screenshots - 21%)

**Formula:** "What [are] the [key messages/themes/points] [that/which] XBTO [wants to communicate/emphasize] [in/for] [output/context]?"

**Examples:**

- "What are the key messages or themes XBTO wants to consistently communicate in its press releases?"
- "What are the key selling points or unique features of XBTO's services that should be highlighted on the landing page?"
**When Needed:** Content creation assistants (press releases, marketing materials)

---

## Recommendations for Master-Copilot Step 4.5

### Core Principle: Proactive Extraction, Not Stumping

**Goal:** Master-Copilot should extract answers from existing context (user prompt, recommendation document, knowledge files) and only ask for missing critical information. This makes the process feel collaborative, not like filling out a form.

---

### Approach 1: Context-First Extraction (RECOMMENDED)

**Process:**

1. **Extract from Existing Context:**    - Parse user's initial prompt for answers to core questions    - Extract from recommendation document (if already created)    - Reference knowledge files (e.g., `KNW_BU_About-XBTO-and-Products.md` for company info)    - Check if assistant type suggests default answers (e.g., marketing assistants → brand voice questions)

2. **Present Extracted Answers:**    ```    I've identified answers to the core questions from your prompt and our knowledge base:

   ✅ **Regulatory Considerations:** [Extracted from knowledge base or prompt]    ✅ **Target Audience:** [Extracted from prompt or assistant type]    ✅ **Tone & Style:** [Extracted from knowledge base - references KNW_MK_Tone-of-Voice.md]    ⚠️ **Metrics/KPIs:** Not specified - should I infer from assistant type or ask?    ⚠️ **Prioritization Criteria:** Not specified - should I infer from assistant type or ask?    ```

3. **Probe Only for Missing Critical Information:**    - Only ask if answer is truly missing AND critical for assistant function    - Frame as "clarification" not "required input"    - Offer to infer from context if reasonable

4. **Generate Questions for Cassidy (Optional):**    - Generate 5 questions based on extracted + inferred answers    - Mark as "optional" (they always are in Cassidy)    - Present as "These questions will help Cassidy fine-tune the assistant further"

---

### Approach 2: Smart Defaults with Override

**Process:**

1. **Apply Smart Defaults Based on Assistant Type:**    - **Marketing Assistants:** Always include tone/style (from `KNW_MK_Tone-of-Voice.md`), audience, brand voice    - **Operational Assistants:** Always include regulatory/compliance, prioritization, metrics    - **Analytical Assistants:** Always include metrics/KPIs, format/structure, prioritization    - **Content Creation Assistants:** Always include tone/style, audience, key messages

2. **Present Defaults with Override Option:**    ```    Based on the [Assistant Type], I've set these defaults:

   ✅ **Regulatory Considerations:** [Default from knowledge base]    ✅ **Tone & Style:** [Default from KNW_MK_Tone-of-Voice.md]    ✅ **Target Audience:** [Inferred from assistant type]

   Would you like to override any of these? (Optional)    ```

3. **Generate Questions Only for Non-Defaultable Items:**    - Only generate questions for items that can't be inferred    - Present as "optional fine-tuning questions for Cassidy"

---

### Approach 3: Hybrid (RECOMMENDED - Best of Both)

**Process:**

1. **Phase 1: Extract from Context (Automatic)**    - Parse user prompt for explicit answers    - Extract from recommendation document    - Reference knowledge files for defaults    - Infer from assistant type

2. **Phase 2: Present Summary with Gaps (Transparent)**    ```    I've extracted answers from your prompt and knowledge base:

   ✅ **Regulatory Considerations:** [Extracted/Inferred]    ✅ **Tone & Style:** [From KNW_MK_Tone-of-Voice.md]    ✅ **Target Audience:** [Inferred from assistant type]    ⚠️ **Metrics/KPIs:** Not specified - I can infer from assistant type or you can clarify    ⚠️ **Prioritization Criteria:** Not specified - I can infer from assistant type or you can clarify

   Should I proceed with inferred values, or would you like to specify?    ```

3. **Phase 3: Generate Questions for Cassidy (Optional Enhancement)**    - Generate 5 questions based on final answers (extracted + inferred + user input)    - Present as "Optional fine-tuning questions for Cassidy's 'Fine Tune Your Assistant' step"    - Explain: "These help Cassidy prompt the assistant more effectively, but are optional"

---

## Recommended Implementation for Master-Copilot Step 4.5

### Updated Step 4.5: Extract & Enhance Context (Not "Generate Questions")

**Process:**

1. **Extract Answers from Context:**    - **From User Prompt:** Parse for explicit answers to core questions    - **From Recommendation Document:** Extract any answers already documented    - **From Knowledge Files:** Reference defaults (e.g., regulatory from `KNW_BU_About-XBTO-and-Products.md`, tone from `KNW_MK_Tone-of-Voice.md`)    - **From Assistant Type:** Infer reasonable defaults based on assistant category

2. **Identify Gaps:**    - Compare extracted answers against core question patterns    - Identify missing critical information    - Determine if gaps can be inferred or need user input

3. **Present Summary (Not Questions):**    ```    I've extracted context for the "Fine Tune Your Assistant" step:

   **Extracted from Your Prompt:**    - Regulatory Considerations: [Answer if found]    - Target Audience: [Answer if found]    - Tone & Style: [Answer if found]

   **Inferred from Knowledge Base:**    - Regulatory Considerations: [Default from KNW_BU_About-XBTO-and-Products.md]    - Tone & Style: [Default from KNW_MK_Tone-of-Voice.md for marketing assistants]

   **Gaps (Optional to Fill):**    - Metrics/KPIs: [Not specified - can infer from assistant type]    - Prioritization Criteria: [Not specified - can infer from assistant type]

   Should I proceed with these values, or would you like to clarify any?    ```

4. **Generate Optional Questions for Cassidy (If User Wants):**    - Only after context is complete    - Generate 5 questions based on final answers    - Present as "Optional fine-tuning questions for Cassidy's interface"

---

## Key Benefits of This Approach

1. **Less Work for User:** Master-Copilot does the extraction, user only fills gaps if needed 2. **More Advanced Instructions:** Master-Copilot can extract nuanced context that Cassidy's form can't capture 3. **No Stumping:** User never feels stuck - Master-Copilot always has defaults or can infer 4. **Transparent:** User sees what Master-Copilot extracted and can override 5. **Optional Enhancement:** Questions for Cassidy are truly optional, not required

---

## Question Generation Formula (For Cassidy Interface)

**When generating questions for Cassidy (optional step):**

1. **Always Include (If Applicable):**    - Regulatory/Compliance (100% frequency)    - Metrics/KPIs (if analytical/operational assistant)    - Prioritization (if decision-making assistant)    - Tone/Style (if content creation assistant)    - Domain-Specific Challenges (if applicable)

2. **Context-Dependent:**    - Audience/Target Segments (external-facing assistants)    - Geographic/Regional (global operations assistants)    - Format/Structure (document generation assistants)    - Strategic Goals (planning assistants)    - Key Messages (content creation assistants)

3. **Format:**    - Use question formula: `[Question Type] + [Domain/Context] + [Action/Output] + [XBTO-Specific Constraint]?`    - Mark all as "(Optional)"    - Keep questions specific to assistant type and XBTO context

---

## Next Steps

1. ✅ Analyze all questions from screenshots (complete) 2. ✅ Identify universal patterns (complete) 3. ✅ Recommend proactive extraction approach (complete) 4. ⏳ Update Master-Copilot Step 4.5 to implement hybrid approach 5. ⏳ Test with sample assistant creation scenarios

