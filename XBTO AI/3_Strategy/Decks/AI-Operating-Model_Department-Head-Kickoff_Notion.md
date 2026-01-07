# AI Operating Model – Department Head Kickoff

**Last updated:** November 18, 2025  
**Audience:** Department heads (BD, CS, Marketing, HR, Risk & Compliance, Finance, AM, Tech, etc.)  
**Purpose:** Practical handover on how XBTO’s AI Operating Model works and what you own going forward.

---

# 1. Why we’re doing this

This document is your **practical guide to rolling out the AI Operating Model in your department**.  
It builds on the AI Initiative update shared with the Board and explains:

- Why we’re using AI for operations now  
- How the architecture works (knowledge base → copilots → automation)  
- What you, as a department head, own going forward

## 1.1 The goal

We are using AI to make XBTO **faster, leaner, and more predictable**:

- **Faster:** Key workflows complete in roughly half the time (e.g. CS onboarding, marketing campaigns).  
- **Leaner:** Where copilots are live, we see **around 2× output per person** – the same work with far less manual effort.  
- **More predictable and auditable:** Core processes are encoded in knowledge bases and copilots instead of living in people’s heads.

This phase is **about operations**, not about automating trading or core investment decisions.  
We are using AI to **run the firm better**, and only then, selectively, to support Asset Management research and modelling.

---

# 2. The architecture at a glance

## 2.1 One managed knowledge base

XBTO now runs on a **single managed knowledge base** that keeps Cursor and Notion in sync:

- **Cursor (backend):**  
  Our build workspace. This is where we bulk-manage `KNW_` knowledge files, `REF_` reference files, Master Retrieval files, and copilot instructions. One prompt can update many files at once – something Notion alone can’t do.

- **Notion (front end):**  
  Departmental knowledge pages that everyone can read. Each department has a **Knowledge Base** tile in Notion that mirrors the structure of the `KNW_` files. Changes made directly in Notion are brought back into Cursor so both stay aligned.

**Callout – Conceptually:** Cursor = “source of truth for the system and bulk edits”. Notion = “source of truth for humans and quick reading.”

**Callout – Deeper mechanics:** The AI/Operations team maintains a separate internal playbook that explains exactly what `KNW_`, `REF_`, Master Retrieval, and instructions files are. You don’t need that detail to use the system, but it’s available when you’re ready to go deeper.

## 2.2 Two copilot platforms

- **Gemini – company‑wide copilots (everyone)**  
  - People & Culture Copilot  
  - Business & Brand Copilot  
  - Risk & Compliance Copilot  
  - Access: via your XBTO Google account (no extra login).

  **Callout – Why Gemini?** Everyone already has it through Google Workspace, so it’s the lowest-friction way to give the whole firm access to company-wide copilots.

- **ChatGPT – department copilots (role‑based)**  
  - BD Trainee & SME copilots  
  - CS Onboarding & Subscription, CS Client Servicing  
  - Marketing copilots (Brand, PR/Newsjacking, Product Marketing)  
  - Other departmental copilots as they are launched  
  - Access: via **shared team accounts** (see login table below).

  **Callout – Why ChatGPT?** Custom GPTs are more flexible than Gemini Gems. They let us build richer departmental copilots and, over time, attach automation and agents – which is why we use ChatGPT for function-specific work.

## 2.3 The operating model

Across all departments we use the same pattern: **Capture → Codify → Automate**

1. **Capture:** Record how work is done (calls, Zoom/Meet, Loom, working sessions).  
2. **Codify:** Turn that into structured `KNW_` files + Master Retrieval in Cursor and surface it in Notion.  
3. **Automate:** Build or extend copilots (Gemini or ChatGPT) and, where appropriate, add agents / automation on top.

**Callout – Why this model?** A focused recorded session is the fastest way to feed new knowledge into the system: the model maps what you say against the existing knowledge base and updates multiple files at once — one action, many corrections/additions.

**Callout – Your department’s stack:** Knowledge Base (Cursor + Notion) → Copilots (Gemini/ChatGPT) → Optional agents/automation.

---

# 3. Your role as a department head

Going forward, each department head is the **owner of their AI Operating Model** for that function.

Concretely, this means you own:

- Your **departmental knowledge base** (Cursor + Notion) – what your team should know and how up to date it is.  
- Your **departmental ChatGPT account and copilots** – which copilots exist, who uses them, and what they are meant to do.  
- The **decisions on where automation is appropriate** – which workflows should be copilot‑led or agent‑driven vs. kept manual.

You don’t need to “build AI” yourself, but you do own:

- **What “good” looks like in your area**  
  - Which policies, workflows, and playbooks must be captured and always up to date.  
  - Which questions your team should be able to answer instantly via copilot.

- **The state of your knowledge base**  
  - Ensuring your Notion knowledge pages remain accurate.  
  - Flagging gaps or outdated content so the AI team can codify new knowledge.

- **Where copilots and agents are most useful**  
  - Deciding the top 5–10 workflows that should be copilot‑led instead of manual.  
  - Approving where automation (agents, APIs) is appropriate and where humans must stay in the loop.

---

# 4. Managing your departmental knowledge base

## 4.1 Where to find it

In Notion, each department has:

- A **department tile** under the *Knowledge Base* page (e.g. `BD_Sales`, `CS_Operations`, `HR_People`, `MK_Marketing`, `RC_Risk-Compliance`).  
- Inside that tile you’ll see the core `KNW_` knowledge files (Onboarding, Processes, Policies, FAQs, etc.) and any `REF_` reference documents.

When you think **“what should my team know?”**, the answer should live in those pages.

## 4.2 How updates work (simple version)

When something changes (a policy, a process, a new product):

1. **Tell the story once**  
   - Run a short call, Loom, or voice note explaining the change “as you would to your team”.  
   - Make sure it’s recorded (Meet transcript, Zoom, or audio file).

2. **Send the transcript / recording to the AI team**  
   - We drop it into Cursor and use it to update the relevant `KNW_` files and Master Retrieval file.  
   - The same change is pushed to your Notion knowledge pages.

3. **Review & confirm**  
   - You or a delegate skim the updated Notion pages for accuracy.  
   - Once approved, copilots for your area are automatically working off the new information.

**Callout – Rule of thumb:** If you were willing to explain it out loud once, we can codify it and make it permanently available to your team and their copilots.

---

# 5. Codifying new knowledge via voice – step by step

Use this when you have **new content or a meaningful change** (policy, workflow, product, FAQ).

1. **Prepare a short session (15–30 minutes)**  
   - Audience = “future you + your team”.  
   - Explain the context, the change, and 2–3 examples.

2. **Record it**  
   - Use Google Meet (with transcription).  
   - At the end, quickly summarise “what should change in practice”.

3. **Send to AI Ops**  
   - Email or Slack the link to `[tbc]@xbto.com` with:  
     - Subject: `[KB UPDATE] Department – Topic`  
     - One line: “This should update X, Y, Z in the knowledge base.”

4. **We codify in Cursor**  
   - AI + human review turns the transcript into edits across the right `KNW_` files and Master Retrieval.  
   - We sync back to Notion and, if needed, adjust copilot prompts/behaviours.

5. **You approve**  
   - Quick review in Notion → “good to go”.  
   - From that point on, your team and copilots answer based on the new reality.

---

# 6. Your copilot toolkit (where to go)

## 6.1 Company‑wide copilots (Gemini)

Everyone at XBTO can access:

- **People & Culture Copilot** – HR, benefits, time off, travel, IT support, onboarding.  
- **Business & Brand Copilot** – About XBTO, business lines, brand voice, messaging, client materials.  
- **Risk & Compliance Copilot** – Policies, AML/KYC, regulatory requirements, SOPs.

Access (Gemini):  
- Go to `https://gemini.google.com/` using your XBTO Google account.  
- Click **“Explore Gems”** → XBTO copilots are pinned for you.

## 6.2 Department copilots (ChatGPT)

Each function has (or will have) **department‑specific copilots** under shared ChatGPT accounts, following a simple pattern:

- **One SME / Trainee copilot per department**  
  - Acts as the entry point into the department: “If I’m new here or have a broad question, where do I start?”  
  - Trains new joiners on fundamentals, tools, and expectations (BD Trainee, CS SME, Marketing SME, etc.).

- **A small set of task‑specific copilots**  
  - 5–10 copilots that each run one recurring workflow or role (e.g. CS Onboarding & Subscription, CS Client Servicing, Brand / PR / Product Marketing, RC Policies & SOPs).  
  - These are meant to feel like “virtual team members” for specific jobs.

- **Standard patterns for building them**  
  - We use three core patterns: **Light** (small KB, Q&A), **Deep** (large KB, complex workflows) and **Action** (automation / agents).  
  - For any new copilot idea, Ops/AI will map it to the right pattern and support handling the build.

Access (ChatGPT): see the login table below.

---

# 7. ChatGPT access – shared logins by department

Passwords are managed via **1Password**. Activation codes are sent to the shared mailbox when logging in.

**Callout – Note:** Update the table as new copilots are added. This is meant to live in Notion as the single source of truth.

| Department         | ChatGPT login           | Key owners / users (short)                            | Example copilots                                   |
|--------------------|------------------------|--------------------------------------------------------|----------------------------------------------------|
| BD & Client Svcs   | `BDCS@xbto.com`        | Karl (head), Gabriel, Yasmine, Chloe, Daniela, MC     | BD Trainee & SME; CS Onboarding; CS Client Service |
| Marketing          | `marketing@xbto.com`   | Daniela (owner), Marketing, BD&CS, DDS, MC            | Brand; PR/Newsjacking; Product Marketing           |
| HR / People        | `HR@xbto.com`          | John (head), Anays, Lucie, Christophe, MC             | People & Culture / HR policies                     |
| Platform / Product | `platform@xbto.com`    | Arthur (head), Olivier, Hadrien, Benoit, Amine, Ricardo, Raph, MC | Platform/Product; engineering copilots             |
| Risk & Compliance  | `rc@xbto.com`          | Simon (head), Alexis, Anwar, Rami, Bobby, MC          | RC Policies & SOPs; RC copilots                    |
| FinOps             | `finops@xbto.com`      | John (head), Dan, Diana, Paul, Loic, MC               | DDQ; FinOps/AM support (in progress)               |
| Other departments  | *(TBD)*                | Relevant dept head + MC                               | New departmental copilots as rolled out            |

**How to log in:**

1. Open the shared email in your browser (e.g. `BDCS@xbto.com`).  
2. Log in to `https://chat.openai.com/` using the shared email address.  
3. Retrieve the one‑time code from the shared inbox and complete login.  
4. Copilots will appear under **“Explore GPTs → My GPTs / Team GPTs”** or pinned in the sidebar.

---

# 8. How ChatGPT and our copilots are organised

## 8.1 Custom GPTs vs Projects (high level)

When you log into ChatGPT with your departmental account, you’ll see:

- **Custom GPTs (your copilots):**  
  Pre‑configured assistants (e.g. “BD Trainee Copilot”, “CS Onboarding & Subscription Copilot”). Their instructions and knowledge are pulled from the managed knowledge base (Cursor + Notion), not from ad‑hoc uploads.

- **Company‑wide copilots:**  
  People & Culture, Business & Brand, Risk & Compliance and other shared copilots are also visible from your account – you can use them just like your department copilots.

- **Projects / Workspaces (for the AI team):**  
  These are used by AI/Operations to build and maintain copilots. You don’t need to work in them day‑to‑day; they’re the “engine room” behind what you see.

> **Why this matters:** When you open ChatGPT, you’re not starting from scratch – you’re sitting on top of a curated set of copilots that already know XBTO’s standards, tone, and knowledge base.

## 8.2 Using ChatGPT strategically (not just “ask anything”)

- **Accounts are pre‑primed with system standards.**  
  Each shared account already has system‑level instructions (tone, formatting, routing rules) so you get consistent, high‑quality answers by default.

- **Use the named copilots first.**  
  Start with the **named copilots** we’ve created for your function (e.g. “CS Onboarding & Subscription Copilot”), not generic “ChatGPT”. They’re wired to your knowledge base and operating model.

- **Treat uploads as part of the knowledge base, not one‑off hacks.**  
  Don’t upload random PDFs or private data into ChatGPT without coordinating with Ops/AI — new information should be captured once and added to the central knowledge base so everyone benefits.

- **If something is missing, assume it’s a knowledge gap.**  
  Flag gaps so we can update the `KNW_` files and Master Retrieval. The goal is to fix the system once, not answer the same question repeatedly.

**Callout – Want to go deeper?** The following internal playbooks are great resources: `Playbook_AI-Collaboration.md`, `Playbook_Copilot-Patterns.md`, `Playbook_Instructions.md`, `Playbook_Knowledge.md`, and the `Operating-System-Guide.md`. They’re our “how to use AI well at XBTO” manuals.

---

# 9. Requesting changes or new copilots

When you see an opportunity, here’s how we’ll work together – and how your role will evolve over time.

## 9.1 Phase 1 – Co‑design with AI Ops (now)

In this phase, AI/Operations (MC) is very hands‑on:

- Help you identify and prioritise the best copilot opportunities.  
- Design and build the first generation of copilots with you.  
- Troubleshoot and refine behaviour based on real usage.

1. **Identify the problem, not the tool.**  
   - Example: “We spend too much time answering the same onboarding questions.”  
   - Example: “Our AM team repeats the same analysis for every new strategy.”

2. **Use this simple request template (to operations@xbto.com):**

> **Subject:** `[COPILOT REQUEST] Department – Short name`  
> **1. Problem:** (2–3 sentences)  
> **2. Who it helps:** (team / roles)  
> **3. What ‘great’ would look like:** (1–3 bullet points)  
> **4. Priority:** (Now / Next quarter / Nice‑to‑have)

3. **We map it to a pattern (Light, Deep, Action, or Action+Retrieval)**  
   - Light = small knowledge base, Q&A.  
   - Deep = large knowledge base, complex workflows.  
   - Action = automation / APIs.  
   - Action+Retrieval = knowledge + automation combined.

4. **You stay the product owner.**  
   - We handle build + maintenance.  
   - You decide if the copilot is actually useful and when it’s “good enough” to roll out.

## 9.2 Phase 2 – Shared ownership (next)

Over time:

- You’ll have **more examples and playbooks** showing how we structure instructions, knowledge, and patterns.  
- We’ll add **short recorded sessions** to the knowledge base that walk through “how to organise and optimise your copilots” in practice.  
- Simple changes (e.g. adjusting prompts, spotting obvious gaps) will increasingly be things your team can do with light support from AI/Operations.

## 9.3 Phase 3 – Self‑sufficient departments (later)

The long‑term goal is that each department can:

- Identify and scope new copilots using the standard templates.  
- Keep their knowledge base and copilots current using the “record once → codify everywhere” pattern.  
- Call on AI/Operations mainly for cross‑departmental issues, automation/agents, or new platform capabilities.

**Callout – Training:** We’ll run training sessions for people who need access to the knowledge base in **VS Code** (company‑approved) or **Cursor** (for advanced users) so that those who want to go deeper into the build layer can do so safely.

---

# 10. Summary for department heads

- We now have a **simple, repeatable AI Operating Model**: Capture → Codify → Automate.  
- There is **one managed knowledge base (Cursor + Notion)** that powers **many copilots** (Gemini + ChatGPT).  
- Where copilots are live, we are already **leaner (~50% fewer people), faster, and more predictable.**

Your job is to:

1. **Own the knowledge** for your function (what must be true and current).  
2. **Use the tools** (Gemini + departmental copilots) as the default way to answer questions and run workflows.  
3. **Partner with the AI/Operations team** to extend copilots and automation where they have the biggest impact.

**Callout – If you do only one thing:** For any repeated explanation or decision in your team, assume it should be captured once and turned into knowledge + copilots.

---

# 11. Key references if you want to go deeper

You do **not** need to read all of these to start using the operating model.  
But when you’re ready to go deeper, these are the core documents behind everything in this page:

- **Strategy_AI-Operating-System-Vision.md** – Long‑term vision for how AI fits into XBTO’s operating model.  
- **Strategy_AI-Operating-System-Overview.md** – Shorter overview of the AI Operating System and why we built it.  
- **Operating-System-Guide.md** – Navigation guide to the whole system (playbooks, standards, folders).  
- **README_Standards-and-Playbooks.md** – Index of all system playbooks and how they fit together.

**Most relevant playbooks for department heads:**

- **Playbook_Instructions.md** – How we write instructions for copilots so they behave consistently.  
- **Playbook_Knowledge.md** – How `KNW_` and `REF_` files are structured and kept Notion‑ready.  
- **Playbook_File-Management.md** – Where files live, naming rules, and how we keep things clean.  
- **Playbook_Copilot-Patterns.md** – Patterns from existing copilots (BD Trainee, CS, HR, Brand) you can copy.  
- **Playbook_AI-Collaboration.md** – How to work with AI (and with me) in a systematic way.

> **Tip:** If you only have time for three: start with `Operating-System-Guide.md`, `Playbook_Copilot-Patterns.md`, and `Playbook_AI-Collaboration.md`.


