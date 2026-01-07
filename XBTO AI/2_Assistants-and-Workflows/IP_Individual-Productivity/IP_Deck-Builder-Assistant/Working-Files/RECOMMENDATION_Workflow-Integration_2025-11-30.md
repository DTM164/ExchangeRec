---
Type: RECOMMENDATION
Purpose: Optimize Deck Builder Assistant for Cassidy Workflow Integration
Date: 2025-11-30
Status: For Review
---

# Recommendation: Deck Builder Workflow Integration

## Executive Summary

The current Deck Builder assistant supports 9 template types, but the Cassidy workflow only supports **one template** (2-column layout). 

**Key Decision:** Create a **separate assistant** dedicated to workflow automation, rather than modifying the existing Deck Builder.

**Solution:**
1. **Deck Builder Assistant (Existing):** Maintains current flexible template system for manual copy-paste
2. **Deck Writer Workflow Assistant (New):** Specialized assistant that outputs ONLY workflow-compatible 2-column format for automated Google Slides generation

This separation provides:
- Clear separation of concerns (manual vs. automated)
- No regression in existing Deck Builder capabilities
- Focused, optimized assistant for workflow use case

---

## Current State Analysis

### Assistant Capabilities (Current)
- ✅ 9 template types: Agenda, 3GP, 3GB, 2GP, 2GB, 2GC, 2GV, Table3, Table4
- ✅ Flexible "Lego block" system
- ✅ Single-slide output format
- ✅ Manual copy-paste workflow

### Workflow Capabilities (Cassidy)
- ✅ **Only supports:** 2-column layout (Column 2 optional)
- ✅ **Requires:** Exact format markers (`[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`)
- ✅ **Handles:** Multiple slides in one run (1-20+ slides)
- ✅ **Automates:** Google Slides generation via template merge

### Critical Mismatches

| Assistant Feature | Workflow Support | Impact |
|------------------|------------------|--------|
| 3-Column layouts (3GP, 3GB) | ❌ Not supported | **HIGH** - Must convert to 2-column |
| Tables (Table3, Table4) | ❌ Not supported | **MEDIUM** - Must convert to bullets |
| Agenda slide | ❌ No specific template | **LOW** - Can use 2-column format |
| Single-slide output | ⚠️ Works but inefficient | **MEDIUM** - Should output multiple slides |
| Format markers | ⚠️ Close but not exact | **HIGH** - Must match exactly |

---

## Recommended Solution: Separate Workflow Assistant

### Assistant 1: Deck Builder Assistant (EXISTING - UNCHANGED)

**Purpose:** Flexible manual deck building with full template variety

**Behavior:**
- Maintains current flexible template system (9 template types)
- Outputs single slides with full template variety
- Uses current format (labeled templates, flexible structure)
- User manually copies into Google Slides/PowerPoint
- **No changes needed** - continues to serve manual use cases

### Assistant 2: Deck Writer Workflow Assistant (NEW)

**Purpose:** Specialized workflow automation for 2-column Google Slides generation

**Behavior:**
- Outputs **ONLY workflow-compatible format** (exact markers required)
- **Converts any content** to 2-column layout:
  - `3GP`/`3GB` requests → Split into 2 columns or create 2 slides
  - `Table3`/`Table4` requests → Convert rows to bullet lists in 2 columns
  - `Agenda` requests → Use 2-column format (items left, owners/times right)
  - Any other content → Convert to 2-column layout
- **Outputs multiple slides** in one response when requested
- **Strict format compliance** with workflow markers
- **No template variety** - everything becomes 2-column

**Output Format:**
```
[Header]
Title: [exact 5-10 words]
Subtitle: [exact 20-30 words]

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

## Implementation Plan

### Phase 1: Create New Workflow Assistant (COMPLETE)

**Created:**
- New folder: `IP_Deck-Writer-Workflow-Assistant/`
- Instructions file: `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md`
- Focused on workflow-only output (2-column format)

**Key Features:**
1. **No Template Variety:** Everything converts to 2-column layout
2. **Content Conversion Rules:**
   - **3-Column → 2-Column:** Split 3 items into 2 columns (2 left, 1 right) OR create 2 slides
   - **Tables → Bullets:** Convert table rows to bullet lists, use Column 1 for rows 1-3, Column 2 for rows 4-6
   - **Agenda → 2-Column:** Items/descriptions in Column 1, Owners/Times in Column 2
   - **Any content → 2-Column:** Always converts to 2-column format

3. **Format Compliance:**
   - **Exact markers:** `[Header]`, `Title:`, `Subtitle:`, `[Column 1]`, `[Column 2]`, `[Footer]`
   - **No variations:** Don't use `[Column 3]`, `[Table]`, or other unsupported markers
   - **Word count enforcement:** Strict limits (Title: 5-10, Subtitle: 20-30, etc.)

4. **Multi-Slide Output:**
   - When user requests multiple slides, output ALL in one response
   - Separate each slide with `[Header]` marker
   - Number slides in output: "Slide 1 of 5", "Slide 2 of 5", etc.

### Phase 2: Keep Deck Builder Assistant Unchanged

**No changes needed:**
- Maintains current flexible template system
- Continues to serve manual use cases
- No regression in capabilities

### Phase 3: User Guidance

**Documentation needed:**
- When to use Deck Builder Assistant (manual, flexible templates)
- When to use Deck Writer Workflow Assistant (automated, workflow integration)
- Clear distinction between the two assistants

---

## Example: Workflow Mode Output

**User Request:** "Create 3 slides: Q4 results (3GP), 2025 priorities (2GB), and team updates (Agenda)"

**Assistant Output (Workflow Mode):**

```
[Header]
Title: Q4 2024 Performance Summary
Subtitle: Strong execution across all metrics demonstrates operational excellence and market leadership.

[Column 1]
Growth Results

- Revenue: $47M (15% above target)
- Trading volume: $2.3B (22% YoY growth)
- Client growth: 45 new institutional accounts

[Column 2]
Operational Excellence

- Zero incidents across all trading platforms
- Team expansion: 85 employees across six offices
- 92% employee satisfaction score

[Footer]
Best quarterly performance since company founding in 2015

[Header]
Title: Strategic Priorities for 2025
Subtitle: Focusing on growth and operational efficiency to drive sustainable scale across business units.

[Column 1]
Growth Initiatives

- Expand into new geographic markets
- Build strategic partnerships in APAC and EMEA
- Develop three new institutional service lines
- Double client base to 350 accounts by year-end

[Column 2]
Efficiency Focus

- Streamline operations to reduce overhead by 20%
- Automate key trading and settlement processes
- Optimize resource allocation across all teams
- Consolidate technology stack to reduce complexity

[Footer]
Target: 30% revenue growth while improving operating margins

[Header]
Title: Team Updates and Agenda
Subtitle: Key organizational changes and meeting structure for Q1 2025.

[Column 1]
Meeting Agenda

- Key highlights and Q4 results
- Business & operations update
- Regulatory update
- People and organizational updates
- Q&A and open discussion

[Column 2]
Owners & Timing

- Phil (10 minutes)
- Javi / Mimo (15 minutes)
- Simon (5 minutes)
- MC (10 minutes)
- All (15 minutes)
```

---

## Critical Constraints for Assistant

### Format Markers (MANDATORY in Workflow Mode)

- ✅ `[Header]` - Starts each new slide (REQUIRED)
- ✅ `Title:` - Must be on line immediately after `[Header]` (REQUIRED)
- ✅ `Subtitle:` - Must be on line immediately after `Title:` (REQUIRED)
- ✅ `[Column 1]` - Required for all slides (REQUIRED)
- ✅ `[Column 2]` - Optional (omit for single-column slides)
- ✅ `[Footer]` - Optional (only include if needed)

### Word Count Constraints (STRICT)

- **Title:** 5-10 words MAX (workflow will truncate if longer)
- **Subtitle:** 20-30 words MAX
- **Headings:** 1-6 words MAX
- **Bullets:** 1-2 lines each when displayed
- **Footer:** 15-20 words MAX (if included)

### Content Structure Rules

- **First line after `[Column 1]` or `[Column 2]` = Heading**
- **Subsequent lines = Bullets** (start with `-` or `•`)
- **No nested bullets** (workflow doesn't support)
- **Paragraph text supported** (no bullets needed, but bullets preferred)

---

## User Experience Flow (Optimized)

### Scenario 1: Multi-Slide Deck (Workflow Mode - Default)

1. **User:** "Create a 5-slide deck on our Q4 strategy"
2. **Assistant:** Outputs all 5 slides in workflow-compatible format
3. **User:** Copies entire output, pastes into workflow
4. **Workflow:** Generates complete Google Slides deck automatically
5. **Result:** 90% complete deck in minutes

### Scenario 2: Single Slide (Workflow Mode - Default)

1. **User:** "Create a slide on our 3 priorities using 3GP"
2. **Assistant:** Converts 3GP to 2-column, outputs workflow format
3. **User:** Copies output, pastes into workflow
4. **Workflow:** Generates single slide
5. **Result:** Formatted slide ready

### Scenario 3: Manual Mode (Opt-In)

1. **User:** "Create a 3-column slide in manual mode"
2. **Assistant:** Outputs full 3-column template (current format)
3. **User:** Manually copies into Google Slides
4. **Result:** Full template flexibility, manual work required

---

## Success Metrics

**Workflow Mode Success:**
- ✅ User creates 10-slide deck in 5 minutes (vs. 2 hours manual)
- ✅ Zero format errors when pasting into workflow
- ✅ 100% of slides generate correctly in Google Slides
- ✅ Template conversions are intuitive and preserve content meaning

**Manual Mode Success:**
- ✅ Maintains current flexibility for edge cases
- ✅ Users can opt-in when needed
- ✅ No regression in current capabilities

---

## Next Steps

1. **Deploy New Workflow Assistant:**
   - ✅ Created folder structure
   - ✅ Created Instructions file
   - ⏳ Deploy to Cassidy platform
   - ⏳ Connect to Knowledge Base (if needed)

2. **Test Scenarios:**
   - Multi-slide deck (5+ slides)
   - 3-column content conversion
   - Table conversion
   - Agenda conversion
   - Single-slide workflow output
   - Verify format marker compliance

3. **User Training:**
   - Document when to use Deck Builder vs. Deck Writer Workflow
   - Show copy-paste workflow process
   - Provide examples of good requests
   - Create quick reference guide

4. **Registry Update:**
   - Add Deck Writer Workflow Assistant to Cassidy Agent Registry
   - Document purpose and use cases

---

## Risk Mitigation

**Risk:** Users expect 3-column layouts but get 2-column
**Mitigation:** Assistant explains conversion: "Converting 3GP to 2-column layout for workflow compatibility. Creating 2 slides to preserve all content."

**Risk:** Format markers don't match exactly
**Mitigation:** Strict validation in instructions, test with workflow before launch

**Risk:** Word count violations break workflow
**Mitigation:** Hard enforcement in instructions, assistant must condense if over limit

---

**End of Recommendation**

