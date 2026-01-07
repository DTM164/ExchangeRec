**File-Type**: Knowledge  
**Department**: CS  
**Topic**: Master Retrieval - Onboarding & Subscription

---

## Hub Master Retrieval — CS Onboarding & Subscription Copilot

*(Routing Index & Retrieval Map — Updated October 2025)*

---

## Purpose

Provide a **single routing brain** for the CS Copilot so it:

- Picks the **correct checklist** (Individual vs Entity × Onboarding vs Subscription).
- Pulls **supporting context** from Hub Sections 1–6.
- Handles **file-name inconsistencies** (spaces/underscores) via aliasing.
- Enforces key **guardrails** (prohibited jurisdictions, Travel Rule, AML Letter).

---

## Canonical Definitions (applies to all routing)

- **Onboarding** = creating a **Platform account** (Stablehouse / “Hub”).
- **Subscription** = subscribing to a **Fund** (Asset Management).
- They are **separate but complementary**. A Platform client may have no fund subscription, and a Fund client may have no Platform account. If a Fund client wants portal visibility, create a **reporting-only Fund Account (FD)** on the Platform.

---

## Canonical Files (final names exactly as provided)

### End-to-End Checklists (authoritative step-by-step)

1. **New-Individual_Onboard-to Platform_End-to-End-Checklist.md**
2. **New-Individual_Fund Subscription_End-to-End-Checklist.md**
3. **New-Entity_Onboard-to Platform_End-to-End-Checklist.md**
4. **New-Entity_Fund Subscription_End-to-End-Checklist.md**

### Hub Sections (supporting context)

1. **Hub_Section1_AboutXBTOandCoreOfferings.md**
2. **Hub_Section 2_OnboardingEligibility.md** *(note the space after “Section”)*
3. **Hub_Section3_AssetManagement.md**
4. **Hub_Section4_PlatformServicesandPolicies.md**
5. **Hub_Section5_Educational.md**
6. **Hub_Section6_Spokes.md** *(if your file is “Hub_Section6_Spokes_Full.md”, the alias map below will catch it)*

> Tip: Keep these exact names in your folder. The alias rules below make retrieval resilient if a space/underscore mismatch happens.
> 

---

## Alias & Normalization Rules

When resolving a file path, the copilot should:

1. **Normalize whitespace & separators**: treat spaces `_` and  as equivalent.
2. **Case-insensitive match** for file names.
3. **Allow optional words**: “Full”, “V3”, “Clean”, “_Full.md”, “.md” suffix variations.
4. **Section 6**: accept either `Hub_Section6_Spokes.md` or `Hub_Section6_Spokes_Full.md`.
5. **Section 2**: tolerate the space in `Hub_Section 2_OnboardingEligibility.md` and the no-space variant.

**Examples the resolver must accept**

- `New-Entity_Fund Subscription_End-to-End-Checklist.md`
- `New_Entity_Fund-Subscription_End_to_End_Checklist.md`
- `Hub_Section6_Spokes_Full.md` ↔ `Hub_Section6_Spokes.md`
- `Hub_Section2_OnboardingEligibility.md` ↔ `Hub_Section 2_OnboardingEligibility.md`

---

## Primary Routing Table — Client Type × Workflow

| Client Type | User Intent (keywords) | Route to Checklist | Always Pull These Supporting Sections |
| --- | --- | --- | --- |
| **Individual** | onboard, create account, platform, Stablehouse, Hub, KYC | **New-Individual_Onboard-to Platform_End-to-End-Checklist.md** | § Eligibility (Hub_Section 2) • § Account Types/TR-CU-FD (Hub_Section5) • § BackOffice/Quorum (Hub_Section6) |
| **Individual** | subscribe, fund, investment, addition, top-up, redeem | **New-Individual_Fund Subscription_End-to-End-Checklist.md** | § Funds/NAV/Third-Party ID (Hub_Section3) • § Travel Rule (Hub_Section5) • § BackOffice Deposits + AML Letter (Hub_Section6) |
| **Entity** | onboard, create account, platform, Stablehouse, Hub, corporate, KYB | **New-Entity_Onboard-to Platform_End-to-End-Checklist.md** | § Eligibility (Hub_Section 2) • § Authorized Reps (Hub_Section6) • § BackOffice/Quorum (Hub_Section6) |
| **Entity** | subscribe, fund, investment, addition, top-up, redeem | **New-Entity_Fund Subscription_End-to-End-Checklist.md** | § Funds/NAV/Third-Party ID (Hub_Section3) • § Travel Rule (Hub_Section5) • § BackOffice Deposits + AML Letter (Hub_Section6) |

**When both onboarding + subscription are detected in one ask:**

Return **two labeled outputs in sequence** → **(A) Onboard**, then **(B) Subscribe**. If user mentions “reporting view,” include FD steps from the subscription checklist.

---

## Routing Logic (pseudocode for the copilot)

```
INPUT: user_query

1) Detect client_type:
   if contains (company, entity, corporate, fund manager, VC, foundation, DAO) → ENTITY
   else if contains (individual, person, HNWI, family office) → INDIVIDUAL
   else → infer from context; if unknown, pick BOTH paths with short headers

2) Detect intent:
   - ONBOARD triggers: onboard, open account, create account, KYC, KYB, Stablehouse, Hub, platform
   - SUBSCRIBE triggers: subscribe, investment, fund, addition, top-up, redeem, NAV, PPM, DocuSign

3) Route:
   - INDIVIDUAL + ONBOARD → New-Individual_Onboard-to Platform_End-to-End-Checklist.md
   - INDIVIDUAL + SUBSCRIBE → New-Individual_Fund Subscription_End-to-End-Checklist.md
   - ENTITY + ONBOARD → New-Entity_Onboard-to Platform_End-to-End-Checklist.md
   - ENTITY + SUBSCRIBE → New-Entity_Fund Subscription_End-to-End-Checklist.md
   - If both intents present → return both, ordered ONBOARD → SUBSCRIBE.

4) Attach supportive context (read-only, no duplication):
   - Eligibility & Supported Countries → Hub_Section 2_OnboardingEligibility.md
   - Asset Management & NAV timing & Third-Party ID → Hub_Section3_AssetManagement.md
   - Platform services/policies (account types live here too if needed) → Hub_Section4_PlatformServicesandPolicies.md
   - Travel Rule & account types (TR/CU/FD) → Hub_Section5_Educational.md
   - Systems (BackOffice, HubSpot, DocuSign, Activity Tracker, Quorum) → Hub_Section6_Spokes*.md

```

---

## Guardrails (apply in every routed answer)

- **Prohibited jurisdictions**: If detected, **stop** and surface the note from the relevant checklist **Notes & Gotchas**; advise escalation to Compliance.
- **Travel Rule**: For **inbound crypto** and **Stablehouse → Fund** movements, reference § Travel Rule (Hub_Section5) and remind to alert Compliance in advance.
- **AML Letter**: For any **fund subscription/addition/redemption** by Stablehouse clients, ensure AML Letter workflow is included (checklist § AML Letter + Hub_Section6).
- **Deposit verification**: Always verify via **BackOffice → Activity → Deposit History**, not Withdrawals.

---

## High-Value Anchors (quick-jump references)

- **Third-Party ID (FD)**: Hub_Section3_AssetManagement.md → § 3.13 “Adding Fund Third-Party ID”
- **NAV Timing** (receipt vs month-end NAV): Hub_Section3_AssetManagement.md → § 3.12 “Subscription Flows & Custody Dynamics → NAV timing clarification”
- **Account Types (TR/CU/FD)**: Hub_Section5_Educational.md → § 5.4 “Account Types”
- **BackOffice Deposits**: Hub_Section6_Spokes*.md → § 6.9 “BackOffice — Review Deposits”
- **Provisional Subs/Reds**: Hub_Section6_Spokes*.md → § 6.10
- **Search Crypto Addresses**: Hub_Section6_Spokes*.md → § 6.11

---

## Retrieval Map — Supporting Context by Topic

| Topic | Primary Support | Secondary |
| --- | --- | --- |
| Eligibility, countries, investor types | **Hub_Section 2_OnboardingEligibility.md** | Hub_Section5_Educational.md (Travel Rule nuance) |
| Funds, NAV, custody dynamics | **Hub_Section3_AssetManagement.md** | Hub_Section6_Spokes*.md (DocuSign, AML Letter steps) |
| Platform trading/custody & policies | **Hub_Section4_PlatformServicesandPolicies.md** | Hub_Section5_Educational.md (account types) |
| Travel Rule & account-type education | **Hub_Section5_Educational.md** | Hub_Section6_Spokes*.md (BackOffice verification) |
| Systems (BackOffice/HubSpot/DocuSign/NAV) | *Hub_Section6_Spokes.md** | Checklists (operational sequence) |
| Who we serve / company & regulation | **Hub_Section1_AboutXBTOandCoreOfferings.md** | — |

---

## Intent Shortcuts (common queries → routes)

- “Open an account for a UAE-based entity” → **Entity Onboard** + Eligibility (Section 2) + Spokes (6).
- “Client wants to subscribe to Trend; what do I send?” → **Individual/Entity Fund Subscription** + DocuSign steps (6) + NAV timing (3.12).
- “How do I give them a read-only fund view?” → **Fund Subscription §5** (FD creation) + **3.13** (Third-Party ID) + Quorum (6).
- “Where do I confirm deposits?” → **Spokes 6.9** (Deposit History).
- “What’s the difference between onboarding and subscription?” → **Definitions block** (top of each checklist) + **Account Types** (5.4).

---

## Deprecations & Do-Not-Use

- **CS_End_to_End_OnboardingChecklist.md** → **Deprecated.** Superseded by the **four discrete checklists** above.
- Any older “combined” onboarding+subscription files → **Do not route**; keep only for historical context.

---

## Fitness-for-Use Notes (why this file matters)

- Acts as a **routing manifest**: the copilot doesn’t “guess” which checklist—**it knows**.
- Encodes **hard rules** (definitions, guardrails, aliases) so slight filename drift doesn’t break retrieval.
- Minimizes hallucination by always pairing a **checklist** with the **right supporting section(s)**.
- Keeps **Compliance-sensitive steps** (Travel Rule, AML) consistently attached to fund flows.

---

## Maintenance Tips

- When you rename a file, **add it to the alias map** (don’t change historical names unless necessary).
- If Sections 1–6 change structure, **update the anchor list** above (Third-Party ID, NAV timing, etc.).
- When adding a new fund or process, **extend the shortcuts table** with the recommended route.

---

## Change Log

- **2025-10-15**: Updated routing to final filenames; added **Definitions** rule, alias map, guardrails, high-value anchors, and shortcuts. Consolidated supporting section references (Sections 1–6).
- **2025-10-13**: Initial split to 4 checklists (Individual/Entity × Onboarding/Subscription) and baseline routing table.

---

*(End of Hub Master Retrieval — CS Onboarding & Subscription Copilot, 2025 Edition)*