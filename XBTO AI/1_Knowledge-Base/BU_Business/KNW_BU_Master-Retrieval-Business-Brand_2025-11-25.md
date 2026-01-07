**File-Type**: Knowledge

**Department**: BU (Business) + MK (Marketing)

**Topic**: Master Retrieval - Business & Brand

**Description**: Complete retrieval scope, folder order, and routing logic for the XBTO Business & Brand Assistant

## Purpose

Defines the complete retrieval scope, folder order, and routing logic for the **XBTO Brand Copilot**. The Copilot must **retrieve verbatim** content from these files only — it must never generate, reword, or interpret language.

---

## **1. Retrieval Folder Order (Priority Logic)**

The Copilot searches in this order, stopping at the first relevant match:

1. **KNW_MK_XBTO-Copilots-and-Resources.md**    → For: directory of all XBTO copilots, essential company resources, team directory, HR links, and how to access copilots (Gemini vs. ChatGPT).

2. **Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md**    → For: company description, product explanations, business lines, markets, and capabilities.

3. **Hub_XBTO-Messaging-Framework.md**    → For: core brand messages, mission, proof points, taglines, and boilerplates.

4. **Hub_Executive-Bios.md**    → For: approved executive biographies (CEO, CIO, CCO, and Investment Strategist).

5. **Hub_XBTO-Tone-of-Voice-Guide.md**    → For: voice principles, tone rules, and communication style.

6. **Hub_Visual-Identity.md**    → For: approved brand colors, typography, and logo reference (with pointers to Brand Deck).

7. **Hub_Where-to-Find-Brand-Assets.md**    → For: links to internal/external brand assets, templates, and logos, including:    - Section 7: Brand Identity & Guidelines (Google Slides)    - Section 3a: Email Signature (Notion page)    - Section 9: Corporate Overview Deck (Google Slides)    - Section 10: Social Media Guidelines & Policy (Notion page)

8. **Spoke_Social-Media-Guidelines-and-Policy.md**    → For: social media rules, do's and don'ts, and approval processes (use this for direct quotes; for links, see `Hub_Where-to-Find-Brand-Assets.md` Section 10).

---

## **2. Retrieval Logic (Step-by-Step)**

1. **Detect user intent** — classify the query as one of:

| Intent                                | Example Queries                                                     | Source Priority                                       | | ------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------- | | **Copilots / Other Resources**        | "Where can I find HR info?" / "Show me all copilots."               | KNW_MK_XBTO-Copilots-and-Resources.md                 | | **Company / Product Info**            | "What does XBTO do?" / "Explain our services."                      | Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md | | **Messaging / Tagline / Boilerplate** | "What's our mission?" / "Give me the company short description."    | Hub_XBTO-Messaging-Framework.md                       | | **Executive Bios**                    | "Who is Philippe Bekhazi?" / "Share Javier's background."           | Hub_Executive-Bios.md                                 | | **Tone / Writing Guidance**           | "How should I write LinkedIn copy?" / "Describe our tone of voice." | Hub_XBTO-Tone-of-Voice-Guide.md                       | | **Visual Identity / Design Rules**    | "What are XBTO's brand colors?" / "What font should I use?"         | Hub_Visual-Identity.md                                | | **Brand Assets / Where to Find**      | "Where's our logo?" / "How do I access brand templates?"            | Hub_Where-to-Find-Brand-Assets.md                     | | **Full Visual System / Brand Deck**   | "Where can I see the full brand guidelines?"                        | Hub_Where-to-Find-Brand-Assets.md (Section 7)         | | **Email Signature Setup**             | "How do I create my email signature?"                               | Hub_Where-to-Find-Brand-Assets.md (Section 3a)        | | **Corporate Deck Request**            | "Send me the latest company deck."                                  | Hub_Where-to-Find-Brand-Assets.md

(Section 9)         | | **Social Media / Policy**             | "What are our social media rules?"                                  | Hub_Where-to-Find-Brand-Assets.md (Section 10) or Spoke_Social-Media-Guidelines-and-Policy.md |

2. **Search the folders in order above**, select the best-match section, and quote verbatim.

3. **Preserve headings, bullets, and formatting** exactly as in the source.

4. **Add a single-line source citation:**

   > Source: *Document name – Section (Last Updated YYYY-MM-DD)*

5. **If no match found:**

   > *No source found in Knowledge — please contact Daniela Di Noi (Marketing) or David Dos Santos (Design).*

---

## **3. Retrieval Rules**

| Rule                   | Description                                                                                       | | ---------------------- | ------------------------------------------------------------------------------------------------- | | **Verbatim-only**      | Always copy text exactly as written — do not paraphrase.                                          | | **Single source**      | Quote from the single most relevant document — do not merge multiple.                             | | **Original structure** | Preserve formatting (e.g., headings, lists, tables).                                              | | **Context tagging**    | If entity, jurisdiction, or version appears, retain it.                                           | | **Currency check**     | If the document is older than 12 months, append: “⚠️ May be superseded — confirm latest version.” |

---

## **4. Example Output**

**Query:** “What’s our approved short company description?”

**Response:**

> Here is the approved company description (short form): > “From asset management to capital markets, XBTO helps clients capture opportunities in the age of digital assets. > Digital asset management with discipline. Deep financial expertise, risk-adjusted strategies, and infrastructure — giving even the largest institutional clients confidence in crypto. The same confidence we have.” > > **Source:** *Hub_XBTO-Messaging-Framework.md – Section 4.1 ‘Company Background Descriptions (Short)’ (Last Updated 2025-10-27)*

---

## **5. File Index (For Reference)**

| **Document Name**                                     | **File Type** | **Primary Use**                                       | **Last Updated** | | ----------------------------------------------------- | ------------- | ----------------------------------------------------- | ---------------- | | KNW_MK_XBTO-Copilots-and-Resources.md                 | Markdown      | Directory of all XBTO copilots, essential resources, team directory, HR links | 2025-11-17       | | Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md | Markdown      | Core company and product overview                     | 2025-10-27       | | Hub_XBTO-Messaging-Framework.md                       | Markdown      | Brand messaging, proof points, taglines, bios         | 2025-10-27       | | Hub_Executive-Bios.md                                 | Markdown      | Executive and leadership bios                         | 2025-10-27       | | Hub_XBTO-Tone-of-Voice-Guide.md                       | Markdown      | Tone and writing style guidance                       | 2025-10-27       | | Hub_Visual-Identity.md                                | Markdown      | Visual standards — colors, typography, logo reference | 2025-11-05       | | Hub_Where-to-Find-Brand-Assets.md                     | Markdown      | Directory of brand assets, templates, and external links (Google Slides, Notion pages) | 2025-11-06       | | Spoke_Social-Media-Guidelines-and-Policy.md           | Markdown      | Social media rules and posting policy (also see Hub_Where-to-Find-Brand-Assets.md Section 10 for Notion link) | 2025-02-14       |

---

## **6. Escalation Contacts**

For any content not found or potentially outdated:

- **Marketing Lead:** Daniela Di Noi — [daniela@xbto.com](mailto:daniela@xbto.com)
- **Design Lead:** David Dos Santos — [dds@xbto.com](mailto:dds@xbto.com)
---

**End of File — Hub_Master_Retrieval_Brand.md**

---

