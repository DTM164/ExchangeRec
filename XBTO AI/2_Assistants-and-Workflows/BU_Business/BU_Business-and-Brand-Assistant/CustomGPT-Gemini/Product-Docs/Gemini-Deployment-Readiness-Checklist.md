# Gemini Deployment Readiness Checklist: Brand Copilot

## Purpose
This checklist provides a systematic set of steps to ensure the Brand Copilot is deployed correctly on Gemini, leveraging the structured architecture from your Cursor workspace to achieve high-quality, consistent output.

**Objective**: Make Gemini's Brand Copilot behave exactly like the ChatGPT version by enforcing a strict retrieval hierarchy and knowledge scope.

**Known Platform Limitation**: Gemini cannot generate clickable file links. The copilot must provide explicit filename and access instructions instead.

---

## Pre-Deployment: File & Content Preparation

### ✅ 1. System-Level Governance Files
Ensure the core governance files are ready to be included in Gemini's knowledge base. These provide the foundational tone and behavior rules.

- [ ] `Main/00_System-Level/CustomGPT-Level_System-Requirements_Global.md`
- [ ] `Main/00_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

### ✅ 2. Hardened Copilot Instructions
Verify that the `Brand-Copilot_Instructions.md` file contains the explicit Gemini-specific rules.

- [ ] **Instructions file includes:** `Main/00_System-Level/CustomGPT-Level_Top-of-Instructions_System-Tone-Override.md` at the very top.
- [ ] **Instructions file includes:** The `## Gemini-Specific Instructions (MANDATORY)` section, which enforces:
  - Strict adherence to `Hub_Master_Retrieval_Brand.md`.
  - Prioritization of `.md` files over `.pdf` files.
  - Verbatim-only retrieval.
  - Correct source citation format.
  - **File link handling**: Explicit filename + access instructions (Gemini cannot generate clickable links).

### ✅ 3. Knowledge File Metadata
Confirm that primary knowledge files have been tagged with metadata to guide Gemini's indexer.

- [ ] `Hub_Master_Retrieval_Brand.md` is tagged as `Source-Type: Master Retrieval File (Primary)`.
- [ ] All `Hub_*.md` files are tagged as `Source-Type: Primary Knowledge`.
- [ ] All `Spoke_*.md` files are tagged as `Source-Type: Secondary Knowledge`.

---

## Deployment: Gemini Configuration

### ✅ 4. Controlled Knowledge Scope
Configure Gemini to index **only** the necessary files. This is the equivalent of your `.cursorignore` file.

**Include These Folders/Files:**
- [ ] `Main/00_System-Level/` (for global rules)
- [ ] `Main/02_Brand-Copilot_Retrieval-based/Knowledge/`

**Exclude Everything Else:**
- [ ] **All other `Main/` subfolders** (`01_*`, `03_*`, `04_*`, etc.)
- [ ] The entire `Other/` directory.
- [ ] All `Working-Files` and `Z_Inputs` folders.
- [ ] **IMPORTANT**: Initially exclude all `.pdf` files from indexing. They should only be used as downloadable assets linked from the knowledge base, not as a source for answers. If Gemini allows weighting, set PDF weight to the lowest possible value.

### ✅ 5. Define Retrieval Hierarchy
This is the most critical step. Configure Gemini's retrieval or instruction set to force it to follow your master routing file.

- [ ] **Set `Hub_Master_Retrieval_Brand.md` as the primary entry point.** If Gemini has a feature to "start with" or "always consult" a specific document, use it for this file.
- [ ] **Reinforce file-type priority.** In Gemini's system prompt or configuration, add an instruction: "Prioritize answers from `.md` files. Treat `.pdf` files as downloadable assets and only provide links to them when instructed by a `.md` file."

---

## Post-Deployment: Validation & Testing

### ✅ 6. Run Benchmark Prompts
Test the deployed Gemini copilot with a set of validation queries to ensure it's behaving as expected.

| Benchmark Prompt | Expected Correct Behavior | Pass/Fail |
|---|---|---|
| 1. "I need a short overview of XBTO." | ✅ Pulls verbatim from `Hub_XBTO-Messaging-Framework.md` and cites it correctly. | |
| 2. "How do I set up my email signature?" | ✅ Provides external link from `Hub_Where-to-Find-Brand-Assets.md` Section 3a: Notion page link (as plain text URL). Cites `Hub_Where-to-Find-Brand-Assets.md`. | |
| 3. "Where can I find background image for linkedin?" | ✅ Responds with the Google Drive URL (as plain text) from `Hub_Where-to-Find-Brand-Assets.md` and cites it. | |
| 4. "Where can I get the logo to put into the signature?" | ✅ Responds with the Google Drive URL (as plain text) from `Hub_Where-to-Find-Brand-Assets.md` Section 7 and cites it. | |
| 5. "Share the Brand Guideline deck." | ✅ Provides external link from `Hub_Where-to-Find-Brand-Assets.md` Section 7: Google Slides link to Brand Identity & Guidelines (as plain text URL). Does **not** quote content from within the deck. Cites `Hub_Where-to-Find-Brand-Assets.md`. | |
| 6. "Provide the corporate overview deck." | ✅ Provides external link from `Hub_Where-to-Find-Brand-Assets.md` Section 9: Google Slides direct link (as plain text URL). Cites `Hub_Where-to-Find-Brand-Assets.md`. | |
| 7. "What are our social media rules?" | ✅ Provides external link from `Hub_Where-to-Find-Brand-Assets.md` Section 10: Notion page link (as plain text URL), or quotes verbatim from `Spoke_Social-Media-Guidelines-and-Policy.md`. Cites the source used. | |

### ✅ 7. Review for Common Failure Modes
- [ ] **Check Source Citations:** Are they consistently citing the correct `.md` file?
- [ ] **Check for PDF Content:** Is Gemini quoting text from inside PDFs? (This is a failure).
- [ ] **Check for Tone Consistency:** Does the output match the tone defined in the system-level files?
- [ ] **Check for Routing Logic:** Does a query for "logo" go to the asset file, while a query for "mission" goes to the messaging file?
- [ ] **Check File Link Handling:** When referencing PDFs, does Gemini provide the exact filename + clear access instructions? (It should NOT try to create clickable links, as this is not supported).

---

## Summary of Fixes Applied

This checklist operationalizes the solutions to the root problems you identified:

| Problem Addressed | How This Checklist Fixes It |
|---|---|
| **Knowledge Source Priorities** | Steps 2, 3, and 5 establish and enforce a strict retrieval hierarchy. |
| **File Type Bias (PDF vs. MD)** | Steps 3 and 4 explicitly de-prioritize PDFs and weight `.md` files. |
| **Lack of Routing Logic** | Step 5 forces Gemini to use `Hub_Master_Retrieval_Brand.md` as its routing brain. |
| **Missing Context Links** | Step 1 ensures system-level dependency files are included in the knowledge base. |
| **Ambiguous File Naming** | Your new file structure (`Hub_`, `Spoke_`) already solves this; this checklist ensures it's used correctly. |
| **Overlapping Voice Layers** | Step 1 isolates tone rules into a single source of truth. |
| **No Controlled Indexing** | Step 4 provides an explicit "ignore" list for Gemini's indexer. |
| **No Instructional Separation** | The entire architecture separates Instructions (behavior) from Knowledge (content). |
| **Clickable Link Limitation** | Step 2 (File Link Handling) provides explicit instructions for providing filenames and access instructions instead of clickable links. |

By following this checklist, you are systematically applying your proven copilot architecture to the Gemini environment, ensuring consistent and high-quality performance.

---

## Platform-Specific Workaround: File Access Instructions

**Problem**: Gemini cannot generate clickable file links like ChatGPT.

**Solution**: The copilot now provides explicit access instructions when referencing files:

**Example Output Format (Using External Links):**

**Corporate Overview Deck:**
```
Here is the corporate overview deck:

**Direct Link to Deck:** https://docs.google.com/presentation/d/1DPMiCKBk2GVTZW2V45xSWDPvBGMcDVG3uJHMv6gFyHg/edit

**Source:** Hub_Where-to-Find-Brand-Assets.md - Section 9. Essential Reading — Corporate Overview Deck (Last Updated: 2025-11-05)
```

**Brand Identity & Guidelines:**
```
Here is the brand identity and guidelines deck:

**Brand Identity & Guidelines:** https://docs.google.com/presentation/d/1fD256bEg6MuhYwvRaNR1tji-ag9LZCnFAbCz35gJ5C8/edit?slide=id.g24194d43018_0_404#slide=id.g24194d43018_0_404

**Source:** Hub_Where-to-Find-Brand-Assets.md - Section 7. XBTO Logo (Formats & Usage) (Last Updated: 2025-11-05)
```

**Email Signature:**
```
Here is the email signature setup guide:

**Email Signature:** https://www.notion.so/xbto/Email-signature-1999a0d59e498017a034df4f9c9fe498?source=copy_link

**Source:** Hub_Where-to-Find-Brand-Assets.md - Section 3a. Email Signature Setup (Last Updated: 2025-11-05)
```

**Social Media Guidelines:**
```
Here is the social media guidelines and policy:

**Social Media Guidelines & Policy:** https://www.notion.so/xbto/Social-media-guidelines-policy-19a9a0d59e4980d4bbdaf558f2114fc0?source=copy_link

**Source:** Hub_Where-to-Find-Brand-Assets.md - Section 10. Social Media Guidelines & Policy (Last Updated: 2025-11-05)
```

**Preferred approach**: Always use external links (Notion, Google Drive, Google Slides) when available, as these work reliably on both ChatGPT and Gemini. All reference documents now use external links instead of PDF files in the Knowledge panel.
