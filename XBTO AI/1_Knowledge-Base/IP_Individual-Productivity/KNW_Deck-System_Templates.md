# XBTO Deck System: Slide Components & Shortcodes
**Purpose:** Modular design system for slide construction.
**Shortcode Syntax:** `[Grid][Cols][Type]` (e.g., `3GP` = 3-Col Grid Paragraph)

---

## Selector Logic (Algorithm)
**Step 1: Determine Grid Class (Count)**
*   **3 Key Points?** → `Grid_3-Col`
*   **2 Key Points OR 4-6 List Items?** → `Grid_2-Col`
*   **Need a Diagram/Image?** → `Grid_2-Col_Visual` (`2GV`)
*   **Need a Table/Matrix?** → `Table_Standard` (`Table3` / `Table4`)

**Step 2: Determine Variant (Content Type)**
*   **Narrative / Themes?** → `_Paragraph` (`P`)
*   **Process / Steps?** → `_Bullets` (`B`)
*   **Problem & Solution?** → `_Callout` (`C`)
*   **Visual/Diagram?** → `_Visual` (`V`)

---

## Global Components
**Header**: [Title: 5-10 words] + [Subtitle: 20-30 words]
**Footer**: [Optional Callout: 15-20 words, rounded box] (Shortcode: `+Footer`)

---

## Class: Grid_3-Col
**Structure:** 3 Equal Columns

### Variant A: `3GP` (3-Grid Paragraph)
*   **Content:** 3x [Number + Heading + Paragraph]
*   **Constraints:** Heading (3-6 words), Body (30-40 words).
*   **Use Case:** Strategic themes, High-level concepts.

### Variant B: `3GB` (3-Grid Bullets)
*   **Content:** 3x [Icon + Heading + Bullets + Outcome]
*   **Constraints:** Heading (2-4 words), Body (2-3 Bullets).
*   **Use Case:** Process flows, Detailed breakdowns.

---

## Class: Grid_2-Col
**Structure:** 2 Equal Columns (Left / Right)

### Variant A: `2GP` (2-Grid Paragraph)
*   **Content:** 2x [Number + Heading + Paragraph]
*   **Constraints:** Heading (3-8 words), Body (40-60 words).
*   **Use Case:** Narrative comparison.

### Variant B: `2GB` (2-Grid Bullets)
*   **Content:** 2x [Icon + Heading + Bullets]
*   **Constraints:** Heading (3-8 words), Body (3-5 Bullets).
*   **Use Case:** Detailed lists, key priorities.

### Variant C: `2GC` (2-Grid Callout)
*   **Content:**
    *   **Left:** [Standard Content]
    *   **Right:** [Callout Box] (Bold, 40-60 words).
*   **Use Case:** Problem -> Solution, Context -> Insight.

### Variant D: `2GV` (2-Grid Visual)
*   **Content:**
    *   **Left:** [Heading + Bullet List] (Narrative).
    *   **Right:** [Image Placeholder / Diagram Description].
*   **Constraints:** Left side must be concise (3-4 bullets) to balance visual.
*   **Use Case:** "What It Does", Architecture Diagrams, Screen mockups.

---

## Class: Table_Standard
**Structure:** 3 or 4 Columns x 3 Rows (Grid Matrix)

### Variant A: `Table3` (3-Column Table)
*   **Headers:** [Col 1] | [Col 2] | [Col 3]
*   **Rows:** 3 Rows by default.
*   **Constraints:**
    *   **Col 1 (Label):** Bold, Short (2-5 words).
    *   **Col 2/3 (Data):** Descriptive (15-25 words).
*   **Use Case:** Phased rollouts, Option comparison.

### Variant B: `Table4` (4-Column Table)
*   **Headers:** [Stage] | [Deliverable] | [Timing] | [Investment/Owner]
*   **Rows:** 3 Rows by default.
*   **Constraints:** Tight text. Bullet points allowed inside cells.
*   **Use Case:** Detailed timelines, Project scoping, Pricing.

---

## Special Class: Agenda
**Shortcode:** `Agenda`
**Structure:** Numbered List with Owners & Time Allocations
**Best Use:** Opening slide of any All-Hands or meeting deck.

### Configuration
*   **Items:** 3-5 agenda points (numbered 1-5).
*   **Format:** [Agenda Item] ............... [Owner] ([Minutes])
*   **Each Item:**
    *   **Main Topic:** Bold or heading text.
    *   **Owner:** Name(s) of presenter(s).
    *   **Time:** Duration in minutes (in parentheses).
    *   **Sub-bullets (Optional):** 2-3 specific focus areas for that agenda item.

### Example Structure
> **1. Key highlights** ............................................. Phil (10)
>
> **2. Business & operations update** ................ Javi / Mimo (15)
> *   Where we are
> *   Focus for 2025 & KPIs
>
> **3. Regulatory update** .................................... Simon (5)
> *   BMA Reset & beyond
>
> **4. People update** ........................................... MC
> *   Welcome to new members
> *   Update on org structure
> *   Reviews & OKRs
>
> **5. Q&A** ........................................................... All (15)

### Usage
When user requests an Agenda slide, output the numbered list with the standard dotted-line formatting between item and owner.
