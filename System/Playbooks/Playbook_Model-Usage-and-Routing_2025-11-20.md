- **Switch to gpt‑5.1 when**
  - You are defining a new copilot family (e.g. marketing copilots: social manager, researcher, content writer).   - You are designing knowledge architectures, retrieval strategies, or routing patterns across multiple copilots.   - You are writing or revising playbooks, SOPs, or operating‑system level docs.

- **Checklist**
  - Is the problem mostly about **strategy, structure, or tradeoffs**? → use gpt‑5.1.   - Is the problem mostly about **editing files to match a known spec**? → stay on codex.

#### 4.3 When To Bring In Claude‑4.5‑Sonnet‑Thinking

- **Use sparingly for**
  - Deep, high‑stakes architectural decisions.   - Long, nuanced critiques of copilot ecosystems, marketing systems, and operating‑system design.   - Complex root‑cause debugging where many files and concepts must be integrated.

- **Practical rule**
  - Limit to 1–3 heavy Claude‑thinking sessions per intense workday.   - Always come with a clear, focused question and minimal necessary context.

#### 4.4 When To Use Composer‑1 Or auto

- **Composer‑1**
  - Use for small, low‑risk tasks: quick refactor, tiny script, short explanation.   - Good choice when you want to move fast and do not need the “best possible” reasoning.

- **auto**
  - Use only when you intentionally want the platform to decide.   - Avoid for core copilot system work where you need consistent behavior and auditability.

### 5. Workflows: From Strategy To Implementation

#### 5.1 Standard Copilot Build Flow

For any new copilot (for example, a marketing social media manager):

1. **Define the role and system with gpt‑5.1**    - Describe the copilot’s responsibilities, guardrails, and its relationship to other copilots.    - Ask for:      - Objectives and constraints.      - Inputs and outputs.      - Handoffs to other agents (e.g. researcher, content writer). 2. **Design knowledge and retrieval with gpt‑5.1**    - Ask for:      - Knowledge folder structure (shared vs agent‑specific).      - File naming conventions.      - Retrieval strategy (which knowledge files, when, and how). 3. **Implement files and routing with gpt‑5.1 codex**    - Provide the design produced by gpt‑5.1.    - Have codex:      - Create knowledge files with headings and placeholders.      - Create instructions files that inherit from system‑level requirements.      - Create retrieval manifests and routing logic as needed. 4. **Review and stress‑test with Claude‑thinking or gpt‑5.1**    - Ask for critiques:      - Where will this architecture break?      - Where are responsibilities unclear?      - What scenarios are not covered? 5. **Refine and enforce with gpt‑5.1 codex**    - Apply revisions from the critique back into the repo.    - Ensure formatting, structure, and references match the existing standards.

#### 5.2 Marketing Copilot Family (Example)

For a marketing copilot ecosystem (social media manager, researcher, content writer):

1. **System design (gpt‑5.1)**    - Define:      - Social media manager: strategy and channel planning.      - Researcher: audience, competitor, and market research.      - Content writer: long‑form and short‑form content generation.    - Decide:      - Shared marketing knowledge vs agent‑specific knowledge.      - Hand‑off protocols between agents. 2. **Implementation (gpt‑5.1 codex)**    - Create:      - Shared `Marketing/Knowledge/` files (brand, ICP, offers, tone).      - Agent‑specific `Knowledge/` and `Instructions/` folders.      - Retrieval config so each copilot pulls the right knowledge. 3. **Strategic review (Claude‑thinking or gpt‑5.1)**    - Ask:      - Are responsibilities clean?      - Are we over‑ or under‑segmenting copilots?      - How will this scale as we add more marketing channels? 4. **Ongoing edits (gpt‑5.1 codex / composer‑1)**    - Use codex for structured changes and standards enforcement.    - Use composer‑1 for small, quick improvements or experiments.

### 6. Context Management And Chat Hygiene

#### 6.1 Within A Single Chat

- **Model swapping**
  - Swapping models inside a single Cursor chat shares the same conversation history (subject to context limits).   - You do not lose previous messages when changing from codex to gpt‑5.1 or Claude‑thinking.

- **Best practice**
  - For multi‑day projects, keep a single “main thread” and switch models inside that thread.   - Use the thread as the narrative timeline for that project.

#### 6.2 Starting Fresh Chats

- **What you lose**
  - Conversation history and narrative.   - Any temporary decisions not written into files or summaries.

- **What you keep**
  - Full access to the repo and files through Cursor tools.   - All system‑level and copilot‑level knowledge encoded in the files.

- **Best practice**
  - When a thread becomes long or messy:     - Ask the model to create a concise spec + TODO summary of the entire project.     - Start a new chat and paste that summary as the starting context.

#### 6.3 File And Repo Context

- **Key principle**
  - The model does not “remember” your repo across chats; it reads files on demand.

- **Best practice**
  - Refer to files by path and let the model read them instead of pasting giant blocks repeatedly.   - When necessary, paste only relevant sections and describe the rest.

### 7. Cost And Token Efficiency

#### 7.1 What Consumes Tokens

- **Consumes tokens**
  - All text sent to and from the model (prompts, responses, tool results fed back into the model).   - Large logs, long code blocks, and repeated context.

- **Does not consume tokens**
  - You running terminal commands directly, outside of model‑initiated tools.   - Scripts or APIs running independently (e.g. Notion ↔ Cursor sync scripts themselves).

#### 7.2 Efficient Patterns

- **Keep context tight**
  - Include only necessary files or code sections.   - Summarize long histories instead of pasting them every time.

- **Separate planning from execution**
  - Use brain models (gpt‑5.1, Claude‑thinking) to produce plans and TODOs.   - Use hands models (codex, composer‑1) to execute the plan in the repo.

- **Batch work**
  - Prefer a few well‑scoped calls with clear objectives over many tiny, partially‑contextual calls.

#### 7.3 Simple Budget Guardrails

- **Per‑day**
  - Decide a target On‑Demand budget (for example, an approximate dollar range).   - Use Claude‑thinking only for the highest‑leverage questions inside that budget.

- **Per‑session**
  - Limit to 1–3 heavy Claude‑thinking calls per deep work session.   - Default to gpt‑5.1 codex for most file‑level work.

### 8. Designing Copilots As Strategic Thinkers

#### 8.1 Role Framing

- **Define each copilot as a strategist, not a task follower**
  - Example: “You are a senior social media strategist, not a content farm. Always set strategy, propose options, and then produce content.”

- **Require a thinking structure**
  - Objective and constraints.   - Options with pros and cons.   - Recommended plan.   - Only then: content, posts, or assets.

#### 8.2 Built‑In Self‑Critique

- **Add a mandatory self‑review section**
  - Require outputs to include “Risks and blindspots” where the copilot challenges its own answer.   - Encourage explicit tradeoff discussion, not just a single recommendation.

#### 8.3 Alignment With System‑Level Requirements

- **Ensure each copilot**
  - Inherits system‑level instructions and tone requirements.   - Respects file and routing standards defined in `System_XBTO-Copilot-Standards.md` and related docs.   - Uses shared knowledge files for cross‑copilot consistency (brand, tone, ICP, offers).

### 9. Daily Usage Ritual (Optional)

- **Start of day**
  - Clarify your top 1–3 system‑level goals for the session.   - Decide which work items need brain models vs hands models.

- **During the day**
  - Default to gpt‑5.1 codex for implementation.   - Escalate to gpt‑5.1 or Claude‑thinking only when strategic clarity is missing or stakes are high.

- **End of day**
  - Ask the model to summarize:     - What was built or changed.     - Open questions and risks.     - Next‑session TODOs.   - Store summaries in your knowledge system so future chats can start from them.

## Playbook: Model Usage And Routing In Cursor

### 1. Purpose And Scope

- **Purpose**: define how to route work between models (gpt‑5.1, gpt‑5.1 codex, claude‑4.5‑sonnet‑thinking, composer‑1, auto, gemini‑2.5‑pro) so you get senior‑level thinking, strong system design, and efficient costs.
- **Scope**: applies to all work in Cursor, especially copilot development (knowledge, instructions, routing, retrieval) and operating‑system level design.
- **Audience**: builders designing and implementing copilots, with a bias toward system thinking and architecture rather than one‑off answers.
### 2. Mental Model: Brain Vs Hands

- **Brain models**: best at strategy, system design, tradeoffs, critique, and long‑form reasoning.
  - gpt‑5.1   - claude‑4.5‑sonnet‑thinking

- **Hands models**: best at implementation, code edits, structured formats, and enforcement.
  - gpt‑5.1 codex   - composer‑1

- **Specialists**: alternative viewpoints or vendor diversity when needed.
  - gemini‑2.5‑pro   - auto (Cursor’s routing) when you explicitly want the platform to choose

Use brain models to design the system. Use hands models to implement the design. Use specialists when you want a second opinion or vendor diversity.

### 3. Model Roles And Primary Use Cases

#### 3.1 gpt‑5.1 (Architect / Strategist)

- **Use when**
  - Designing copilot ecosystems (multiple agents, handoffs, routing logic).   - Defining knowledge architectures, retrieval strategies, and file structures.   - Writing or refining high‑level specs, playbooks, SOPs, and strategy documents.

- **Strengths**
  - Strong at system thinking, tradeoffs, and structured written outputs.   - Good at turning fuzzy ideas into clear frameworks and step‑by‑step plans.   - Reliable for long‑form writing and rewriting with consistent tone.

- **Avoid when**
  - You already have a precise spec and just need to modify many files.   - You are doing repetitive mechanical edits or boilerplate generation.

#### 3.2 gpt‑5.1 Codex (Implementation Engineer / Enforcer)

- **Use when**
  - Creating or editing copilot instruction files, knowledge files, and routing manifests.   - Implementing changes across the repo: code, scripts, configs, JSON, YAML.   - Enforcing standards: file structure, naming, schemas, and protocol compliance.

- **Strengths**
  - Excellent at following explicit instructions and applying precise patches.   - Strong at generating syntactically valid code and structured documents.   - Great fit for Cursor workflows: read files, apply patches, keep everything consistent.

- **Avoid when**
  - You are still exploring problem space or need high‑level strategy.   - You want creative reframing of the overall system or operating‑model.

#### 3.3 claude‑4.5‑sonnet‑thinking (Deep Systems Advisor)

- **Use when**
  - You need deep, multi‑angle reasoning on a complex architecture or strategy.   - You want a long, careful critique of a design, playbook, or copilot ecosystem.   - You are making company‑level decisions where a “board conversation” style is helpful.

- **Strengths**
  - Very strong at long‑context, step‑by‑step thinking and self‑critique.   - Good at spotting risks, edge cases, and hidden assumptions.   - Useful as an external advisor a few times per day for heavy lifts.

- **Cost note**
  - Tends to generate large, thoughtful responses; can consume significant tokens.   - Treat as a scalpel, not a hammer: high‑leverage strategic calls only.

#### 3.4 composer‑1 (Everyday Helper)

- **Use when**
  - Performing small refactors, quick edits, and simple script changes.   - Asking for short explanations, clarifications, or targeted code help.   - You want a light, inexpensive assistant for day‑to‑day work.

- **Strengths**
  - Fast, capable general coding model.   - Often included or lower‑cost in typical setups.   - Good default for low‑risk, high‑frequency tasks.

- **Avoid when**
  - You are designing large systems or complex cross‑copilot routing.   - You need strict adherence to intricate system‑level standards.

#### 3.5 gemini‑2.5‑pro (Alternative Perspective)

- **Use when**
  - You want a different vendor’s view on reasoning, strategy, or content.   - You need model diversity to cross‑check answers on important questions.   - You are exploring content or writing where a different “voice” might help.

- **Strengths**
  - Different training and reasoning patterns can expose blindspots.   - Useful for cross‑validation of critical outputs.

- **Avoid when**
  - You want tight integration with existing Cursor workflows and patches.   - You need strict adherence to existing XBTO system patterns.

#### 3.6 auto (Platform Routing)

- **Use when**
  - You want Cursor to choose model based on its own heuristics.   - You are running quick experiments and do not care which model runs.

- **Avoid when**
  - Working on core copilot system files, where determinism and consistency matter.   - You need clear cost control and model‑specific behavior.

### 4. Default Routing Rules

#### 4.1 Default Model For Copilot Development

- **Default**: gpt‑5.1 codex
- **Rationale**
  - Most copilot work is implementation: editing instructions, knowledge, routing files.   - Codex is tuned for structured outputs and enforcing formats and standards.

- **Practical rule**
  - For any change touching repo files, start with gpt‑5.1 codex unless you explicitly need high‑level design first.

#### 4.2 When To Switch To gpt‑5.1 (Architect)

- **Switch to gpt‑5.1 when**
  - You are defining a new copilot family (e.g. marketing copilots: social manager, researcher, content writer).   - You are designing knowledge architectures, retrieval strategies, or routing patterns across multiple copilots.   - You are writing or revising playbooks, SOPs, or operating‑system level docs.

- **Checklist**
  - Is the problem mostly about **strategy, structure, or tradeoffs**? → use gpt‑5.1.   - Is the problem mostly about **editing files to match a known spec**? → stay on codex.

#### 4.3 When To Bring In Claude‑4.5‑Sonnet‑Thinking

- **Use sparingly for**
  - Deep, high‑stakes architectural decisions.   - Long, nuanced critiques of copilot ecosystems, marketing systems, and operating‑system design.   - Complex root‑cause debugging where many files and concepts must be integrated.

- **Practical rule**
  - Limit to 1–3 heavy Claude‑thinking sessions per intense workday.   - Always come with a clear, focused question and minimal necessary context.

#### 4.4 When To Use Composer‑1 Or auto

- **Composer‑1**
  - Use for small, low‑risk tasks: quick refactor, tiny script, short explanation.   - Good choice when you want to move fast and do not need the “best possible” reasoning.

- **auto**
  - Use only when you intentionally want the platform to decide.   - Avoid for core copilot system work where you need consistent behavior and auditability.

### 5. Workflows: From Strategy To Implementation

#### 5.1 Standard Copilot Build Flow

For any new copilot (for example, a marketing social media manager):

1. **Define the role and system with gpt‑5.1**    - Describe the copilot’s responsibilities, guardrails, and its relationship to other copilots.    - Ask for:      - Objectives and constraints.      - Inputs and outputs.      - Handoffs to other agents (e.g. researcher, content writer). 2. **Design knowledge and retrieval with gpt‑5.1**    - Ask for:      - Knowledge folder structure (shared vs agent‑specific).      - File naming conventions.      - Retrieval strategy (which knowledge files, when, and how). 3. **Implement files and routing with gpt‑5.1 codex**    - Provide the design produced by gpt‑5.1.    - Have codex:      - Create knowledge files with headings and placeholders.      - Create instructions files that inherit from system‑level requirements.      - Create retrieval manifests and routing logic as needed. 4. **Review and stress‑test with Claude‑thinking or gpt‑5.1**    - Ask for critiques:      - Where will this architecture break?      - Where are responsibilities unclear?      - What scenarios are not covered? 5. **Refine and enforce with gpt‑5.1 codex**    - Apply revisions from the critique back into the repo.    - Ensure formatting, structure, and references match the existing standards.

#### 5.2 Marketing Copilot Family (Example)

For a marketing copilot ecosystem (social media manager, researcher, content writer):

1. **System design (gpt‑5.1)**    - Define:      - Social media manager: strategy and channel planning.      - Researcher: audience, competitor, and market research.      - Content writer: long‑form and short‑form content generation.    - Decide:      - Shared marketing knowledge vs agent‑specific knowledge.      - Hand‑off protocols between agents. 2. **Implementation (gpt‑5.1 codex)**    - Create:      - Shared `Marketing/Knowledge/` files (brand, ICP, offers, tone).      - Agent‑specific `Knowledge/` and `Instructions/` folders.      - Retrieval config so each copilot pulls the right knowledge. 3. **Strategic review (Claude‑thinking or gpt‑5.1)**    - Ask:      - Are responsibilities clean?      - Are we over‑ or under‑segmenting copilots?      - How will this scale as we add more marketing channels? 4. **Ongoing edits (gpt‑5.1 codex / composer‑1)**    - Use codex for structured changes and standards enforcement.    - Use composer‑1 for small, quick improvements or experiments.

### 6. Context Management And Chat Hygiene

#### 6.1 Within A Single Chat

- **Model swapping**
  - Swapping models inside a single Cursor chat shares the same conversation history (subject to context limits).   - You do not lose previous messages when changing from codex to gpt‑5.1 or Claude‑thinking.

- **Best practice**
  - For multi‑day projects, keep a single “main thread” and switch models inside that thread.   - Use the thread as the narrative timeline for that project.

#### 6.2 Starting Fresh Chats

- **What you lose**
  - Conversation history and narrative.   - Any temporary decisions not written into files or summaries.

- **What you keep**
  - Full access to the repo and files through Cursor tools.   - All system‑level and copilot‑level knowledge encoded in the files.

- **Best practice**
  - When a thread becomes long or messy:     - Ask the model to create a concise spec + TODO summary of the entire project.     - Start a new chat and paste that summary as the starting context.

#### 6.3 File And Repo Context

- **Key principle**
  - The model does not “remember” your repo across chats; it reads files on demand.

- **Best practice**
  - Refer to files by path and let the model read them instead of pasting giant blocks repeatedly.   - When necessary, paste only relevant sections and describe the rest.

### 7. Cost And Token Efficiency

#### 7.1 What Consumes Tokens

- **Consumes tokens**
  - All text sent to and from the model (prompts, responses, tool results fed back into the model).   - Large logs, long code blocks, and repeated context.

- **Does not consume tokens**
  - You running terminal commands directly, outside of model‑initiated tools.   - Scripts or APIs running independently (e.g. Notion ↔ Cursor sync scripts themselves).

#### 7.2 Efficient Patterns

- **Keep context tight**
  - Include only necessary files or code sections.   - Summarize long histories instead of pasting them every time.

- **Separate planning from execution**
  - Use brain models (gpt‑5.1, Claude‑thinking) to produce plans and TODOs.   - Use hands models (codex, composer‑1) to execute the plan in the repo.

- **Batch work**
  - Prefer a few well‑scoped calls with clear objectives over many tiny, partially‑contextual calls.

#### 7.3 Simple Budget Guardrails

- **Per‑day**
  - Decide a target On‑Demand budget (for example, an approximate dollar range).   - Use Claude‑thinking only for the highest‑leverage questions inside that budget.

- **Per‑session**
  - Limit to 1–3 heavy Claude‑thinking calls per deep work session.   - Default to gpt‑5.1 codex for most file‑level work.

### 8. Designing Copilots As Strategic Thinkers

#### 8.1 Role Framing

- **Define each copilot as a strategist, not a task follower**
  - Example: “You are a senior social media strategist, not a content farm. Always set strategy, propose options, and then produce content.”

- **Require a thinking structure**
  - Objective and constraints.   - Options with pros and cons.   - Recommended plan.   - Only then: content, posts, or assets.

#### 8.2 Built‑In Self‑Critique

- **Add a mandatory self‑review section**
  - Require outputs to include “Risks and blindspots” where the copilot challenges its own answer.   - Encourage explicit tradeoff discussion, not just a single recommendation.

#### 8.3 Alignment With System‑Level Requirements

- **Ensure each copilot**
  - Inherits system‑level instructions and tone requirements.   - Respects file and routing standards defined in `System_XBTO-Copilot-Standards.md` and related docs.   - Uses shared knowledge files for cross‑copilot consistency (brand, tone, ICP, offers).

### 9. Daily Usage Ritual (Optional)

- **Start of day**
  - Clarify your top 1–3 system‑level goals for the session.   - Decide which work items need brain models vs hands models.

- **During the day**
  - Default to gpt‑5.1 codex for implementation.   - Escalate to gpt‑5.1 or Claude‑thinking only when strategic clarity is missing or stakes are high.

- **End of day**
  - Ask the model to summarize:     - What was built or changed.     - Open questions and risks.     - Next‑session TODOs.   - Store summaries in your knowledge system so future chats can start from them.

