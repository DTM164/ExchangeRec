---
Type: BRIEF
Purpose: Summary of Deck Writer Workflow Assistant creation
Date: 2025-11-30
Status: Complete
---

# Brief: Deck Writer Workflow Assistant

## What Was Created

A new **specialized assistant** for automated Google Slides generation via Cassidy workflow integration.

**Location:** `XBTO AI/2_Assistants-and-Agents/IP_Individual-Productivity/IP_Deck-Writer-Workflow-Assistant/`

**Instructions File:** `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md`

---

## Purpose

**Deck Writer Workflow Assistant** is designed specifically for the "Create Deck from Assistant Content" Cassidy workflow. It outputs content in the exact 2-column format required by the workflow, enabling automated Google Slides generation.

**Key Distinction:**
- **Deck Builder Assistant (Existing):** Flexible manual deck building with 9 template types
- **Deck Writer Workflow Assistant (New):** Specialized workflow automation with 2-column output only

---

## Key Features

1. **2-Column Only:** Converts any content request into 2-column layout
2. **Workflow-Compatible Format:** Uses exact markers (`[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`)
3. **Multi-Slide Output:** Generates multiple slides in one response
4. **Content Conversion:** Automatically converts 3-column, tables, agendas, etc. to 2-column format
5. **Strict Constraints:** Enforces word count limits required by workflow

---

## Content Conversion Rules

| User Request | Conversion Strategy |
|--------------|-------------------|
| 3-column content | Split to 2 columns (2 left, 1 right) OR create 2 slides |
| Table with rows | Convert rows to bullets: Column 1 = rows 1-3, Column 2 = rows 4-6 |
| Agenda items | Column 1 = items/descriptions, Column 2 = owners/times |
| Problem & Solution | Column 1 = problem/context, Column 2 = solution |
| Visual/Diagram | Column 1 = text, Column 2 = `[Diagram: description]` |
| Any other content | Always converts to 2-column layout |

---

## Output Format

```
[Header]
Title: [5-10 words]
Subtitle: [20-30 words]

[Column 1]
[Heading - 1-6 words]

- [Bullet point]
- [Bullet point]

[Column 2]
[Heading - 1-6 words]

- [Bullet point]
- [Bullet point]

[Footer]
[Optional 15-20 words]
```

---

## Usage Flow

1. **User:** Requests slide(s) from Deck Writer Workflow Assistant
2. **Assistant:** Outputs workflow-compatible format (2-column)
3. **User:** Copies entire output, pastes into "Create Deck from Assistant Content" workflow
4. **Workflow:** Automatically generates formatted Google Slides presentation
5. **Result:** Complete deck ready in minutes (90% complete automatically)

---

## Next Steps

1. **Deploy to Cassidy:**
   - Upload Instructions file to Cassidy platform
   - Connect to Knowledge Base (if needed)
   - Test with sample content

2. **User Training:**
   - Document when to use Deck Builder vs. Deck Writer Workflow
   - Show copy-paste workflow process
   - Provide examples of good requests

3. **Testing:**
   - Multi-slide deck (5+ slides)
   - 3-column content conversion
   - Table conversion
   - Agenda conversion
   - Verify format marker compliance

---

## Related Documents

- **Recommendation:** `IP_Deck-Builder-Assistant/Working-Files/RECOMMENDATION_Workflow-Integration_2025-11-30.md`
- **Instructions:** `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md`

---

**End of Brief**



