---
File-Type: Reference
Source-Type: Other
Last-Updated: 2025-11-06
Owner: MC
---

## Strategy Docs — Rules & Structure (XBTO)

### Purpose

- Provide a simple, repeatable formula for writing strategy documents that are clear, scannable, and executive-ready.
- Standardize structure, tone, and formatting across Strategy.

### Document Header (mandatory)

- Version: X.Y
- Date: YYYY-MM-DD
- Owner: Name / Team
- Status: Draft / Review / Approved
- Audience: Who is this for

### Structure (H2/H3)

- Use Heading 2 (##) for major sections
- Use Heading 3 (###) for subsections
- Keep paragraphs short (1–3 sentences). One idea per paragraph.
- Prefer bullet lists over long prose where possible.
- Structure ideas in sets of three where helpful.

### Formatting

- Title Case for titles and section headers
- Start bullets with a **bold 1–2 word anchor**; keep the rest plain text
- Use bold sparingly, only for key anchors
- Use plain text only: no emojis, no decorative dividers, no em dashes (use colons/commas)
- Use consistent terminology (e.g., Copilot, RAG, Central Agent Hub)
- Put links on their own line or at the end of a bullet for scannability
- Tables only when they add clear value

### Tone

- Confident, precise, pragmatic; sound like a trusted colleague
- Plain, spoken language; short paragraphs that read naturally aloud
- Vary sentence length to keep a natural rhythm
- State outcomes before details; avoid filler and buzzwords

### Core Content Blocks (recommended order)

1. **Vision** (why this matters; one short paragraph)
2. **Approach in one sentence** (how we do it)
3. **How it works** (the building blocks)
   - Company-wide knowledge & guidance
   - Departmental SME & training
   - Departmental workflows & tasks
   - Individual & team productivity
4. **Copilot Framework** (3 formulas: Light Retrieval, Large Retrieval, Action-Based)
5. **Architecture** (Hub & Spoke; platform clarity: Gemini = company-wide; ChatGPT = departments)
6. **Centralized Access** (XBTO HQ as router; Central Agent Hub as end-state)
7. **Knowledge Base Structure** (Google Drive — Hub + Spokes)
8. **Timing & Deliverables** (near-term milestones; put detailed steps in a separate Implementation doc)
9. **Key Principles** (simple, predictable, product-like)

### Must-Haves

- **Platform clarity**: Gemini for company-wide copilots; ChatGPT for departmental copilots and actions
- **Department Trainee Copilot** is mandatory for every department
- **Link, don’t paste** detailed plans — point to the Implementation Roadmap
- **Metrics where possible** when claiming impact (speed, headcount, cost)
- **Modify only what’s requested** when revising shared docs; do not change unrelated text
- **When updating a document in Cursor**, return the complete revised file (no excerpts)

### Do / Don’t

- Do: write for scanning (short paragraphs, bullets, bold anchors)
- Do: resolve comments/italics into final copy before sharing
- Do: ensure naming consistency across copilots and sections
- Don’t: mix strategy with detailed execution steps
- Don’t: duplicate content across docs; link to canonical sources (Roadmap, Registry, Knowledge Base)

### Templates

- Use this skeleton:

```
## Vision

[one short paragraph]

## Approach in one sentence

[one sentence]

## How it works

### 1. Company-Wide Knowledge & Guidance
[scope, delivered via, access]

### 2. Departmental SME & Trainer
[scope, delivered via, access]

### 3. Departmental Workflows & Tasks
[scope, delivered via, access]

### 4. Individual & Team Productivity
[scope, delivered via, access]

## Copilot Framework: Three Proven Formulas
[light retrieval, large retrieval, action-based]

## Knowledge Base Core Architecture: Hub & Spoke
[hub + spokes]

## Centralized Access: XBTO HQ (The Router)
[role today; path to Central Agent Hub]

## Knowledge Base Structure (Google Drive)
[tree]

## Timing & Deliverables
[near-term milestones; link to Roadmap]

## Key Principles
[simple, predictable, product-like]
```

### Review Checklist

- Section order follows the structure above
- H2/H3 hierarchy correct; Title Case used for headers
- Italic comments removed; decisions resolved
- Metrics included where available
- Links to Implementation Roadmap, Copilot Registry, and Knowledge Base present

### File Location & Naming

- Place in `Main/90_Strategy/`
- Use descriptive, versioned names (e.g., `MC_AI-Native XBTO HQ Architecture`)

---

End of Strategy-Docs_Rules.
