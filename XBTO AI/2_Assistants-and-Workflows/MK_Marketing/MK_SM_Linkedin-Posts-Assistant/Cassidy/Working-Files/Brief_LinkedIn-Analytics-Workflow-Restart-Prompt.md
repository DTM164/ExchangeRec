Brief: Starter prompt to restart LinkedIn analytics workflow work in Cassidy
Last updated: 2025-11-23

---

## How to use this

Paste the prompt below into your AI workspace (Cursor, Cassidy chat, or another assistant) when you’re ready to resume work on the LinkedIn analytics–enhanced post workflow. It gives just enough context so you don’t have to remember all the details.

---

## Starter prompt

You are helping me restart work on an in-progress LinkedIn analytics workflow in Cassidy.ai for XBTO.

Context:
- We already built a workflow called “LinkedIn-Analytics-Enhanced-Post-Generator” with 4 steps: Manual Trigger → Pull LinkedIn Analytics (Send API Request) → Summarize Analytics Insights (Generate Text) → Draft LinkedIn Posts (Cassidy Assistant) → Format Final Output (Generate Text).
- LinkedIn API integration is documented in `/System/Standards-and-Playbooks/Playbook_LinkedIn-API-Integration-Cassidy.md` and uses secrets: `LINKEDIN_API_TOKEN` and `LINKEDIN_ORG_ID`.
- The goal is SIMPLE: use high-level LinkedIn org stats as light “seasoning” to nudge post drafting (health check + 3–5 concise bullets), not to build a full analytics console.
- The Social Media – LinkedIn Assistant is already configured with XBTO tone, compliance rules, and archetypes (Market Pulse, Education, Crypto Quant, Wire Promos, Events, Announcements, People & Perspective) and audiences (Institutional, Crypto OG).

What I want from you now:
1) Quickly audit the current workflow design for simplicity and purpose-fit: does each step have one clear job, or are we trying to do too much in one place?
2) Propose a streamlined v2 workflow outline that:
   - Keeps the Manual Trigger inputs: Topic, Archetype, Audience (Institutional or Crypto OG only).
   - Keeps the LinkedIn API call, but limits analytics usage to a few clear signals that actually change how we draft the next post.
   - Ensures the analytics step returns at most 3–5 short bullets, or a clear “fix the API” message when data is unavailable (no generic LinkedIn best-practice fallback).
3) Write the exact prompts and Cassidy configuration I should use for each step (Trigger, API call, Summarize Analytics Insights, Draft LinkedIn Posts, Format Final Output), optimized for clarity and maintainability.
4) Identify which parts belong in the workflow vs. in the system playbook (`Playbook_LinkedIn-API-Integration-Cassidy.md`) so we don’t overload prompts with troubleshooting logic.

Constraints:
- Prioritize simplicity and robustness over cleverness.
- Assume LinkedIn API only gives org-level stats (impressions, likes, comments, shares, clicks), not per-archetype or per-topic breakdowns.
- No complex fallback behavior: if analytics are broken, stop and tell me exactly what to fix, don’t try to “be helpful” with generic advice.

Start by asking me to paste the latest version of the workflow (or screenshots) and then guide me step by step.


