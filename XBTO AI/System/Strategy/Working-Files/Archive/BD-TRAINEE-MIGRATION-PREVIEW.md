# BD Trainee Copilot - Migration Preview

**Purpose:** Show exactly what happens to BD Trainee files during Phase 1 migration

**Date:** November 16, 2025

---

## 📂 BEFORE: Current Structure

```
Main/01_Spoke_BD-and-Client-Services/BD_Trainee-Copilot/
│
├── Copilot Product Docs/
│   ├── 01_Initial-Brief.md
│   └── 02_PRD.md
│
├── Z_Inputs/
│   ├── Karl __ MC BD Trainee Recording - 2025_11_12 12_16 CET - Notes by Gemini.md
│   ├── XBTO - DDQ_v202507 (1).pdf
│   ├── XBTO Overview Deck - 202510.pdf
│   └── XBTO_Sales Operations Process & OKRs.pdf
│
├── Instructions_BD-Trainee-Copilot.md
├── Instructions_BD-Trainee-Copilot_STREAMLINED.md
│
├── Knowledge_00_BD-Onboarding-Curriculum.md
├── Knowledge_BD_HubSpot-Pipeline-Guide.md
├── Knowledge_BD_Professional-Standards.md
├── Knowledge_BD_Quick-Reference-FAQs.md
├── Knowledge_BD_Role-and-KPIs.md
├── Knowledge_BD_Sales-Collateral-Library.md
├── Knowledge_BD_Team-and-Collaboration.md
│
├── QUICK_FIX_GUIDE.md
└── README_Hub-Knowledge-References.md
```

**Total:** 17 files in one folder

---

## 📂 AFTER: New Structure

### Knowledge Files → `/Knowledge/BD_Sales/`

```
Knowledge/BD_Sales/
│
├── Knowledge_BD_Onboarding-Curriculum.md          ← MOVED from copilot folder
├── Knowledge_BD_HubSpot-Pipeline-Guide.md         ← MOVED from copilot folder
├── Knowledge_BD_Professional-Standards.md         ← MOVED from copilot folder
├── Knowledge_BD_Quick-Reference-FAQs.md           ← MOVED from copilot folder
├── Knowledge_BD_Role-and-KPIs.md                  ← MOVED from copilot folder
├── Knowledge_BD_Sales-Collateral-Library.md       ← MOVED from copilot folder
├── Knowledge_BD_Team-and-Collaboration.md         ← MOVED from copilot folder
│
└── Z_Inputs/                                       ← MOVED from copilot folder
    ├── Karl __ MC BD Trainee Recording - 2025_11_12 12_16 CET - Notes by Gemini.md
    ├── XBTO - DDQ_v202507 (1).pdf
    ├── XBTO Overview Deck - 202510.pdf
    └── XBTO_Sales Operations Process & OKRs.pdf
```

**Total:** 7 knowledge files + 4 source input files

**Note:** These files are now in a centralized location and can be used by OTHER copilots too (e.g., CS might reference BD team structure).

---

### Copilot Configuration → `/Copilots/BD-Trainee/`

```
Copilots/BD-Trainee/
│
├── Product-Docs/                                   ← MOVED & RENAMED from "Copilot Product Docs"
│   ├── 01_Initial-Brief.md
│   └── 02_PRD.md
│
├── Instructions_BD-Trainee-Copilot.md             ← MOVED from copilot folder
├── Instructions_BD-Trainee-Copilot_STREAMLINED.md ← MOVED from copilot folder
│
├── Knowledge-Manifest.md                           ← NEW FILE (created by script)
│
├── QUICK_FIX_GUIDE.md                             ← MOVED from copilot folder
└── README_Hub-Knowledge-References.md             ← MOVED from copilot folder
```

**Total:** 7 files (lean, config-focused)

**Note:** This folder is now ONLY about "how to configure the BD Trainee copilot," not about the knowledge itself.

---

## 📄 NEW FILE: Knowledge-Manifest.md

**Location:** `/Copilots/BD-Trainee/Knowledge-Manifest.md`

```markdown
# BD Trainee Copilot: Knowledge Manifest

**Copilot:** BD Trainee  
**Last Updated:** November 16, 2025  
**Purpose:** Defines which knowledge files this copilot uses

---

## Knowledge Files Required

### From Knowledge/BU_Business/ (3 files)

1. `Knowledge_BU_About-XBTO-and-Products.md`
   - Purpose: Company/product overview
   - Path: `/Knowledge/BU_Business/Knowledge_BU_About-XBTO-and-Products.md`

2. `Knowledge_BU_Corporate-Structure.md`
   - Purpose: Entity/licensing reference
   - Path: `/Knowledge/BU_Business/Knowledge_BU_Corporate-Structure.md`

3. `Knowledge_BU_Strategic-Priorities.md`
   - Purpose: 2025 priorities
   - Path: `/Knowledge/BU_Business/Knowledge_BU_Strategic-Priorities.md`

---

### From Knowledge/BD_Sales/ (7 files)

4. `Knowledge_BD_Onboarding-Curriculum.md`
5. `Knowledge_BD_HubSpot-Pipeline-Guide.md`
6. `Knowledge_BD_Professional-Standards.md`
7. `Knowledge_BD_Quick-Reference-FAQs.md`
8. `Knowledge_BD_Role-and-KPIs.md`
9. `Knowledge_BD_Sales-Collateral-Library.md`
10. `Knowledge_BD_Team-and-Collaboration.md`

---

## Total: 10 files

**Breakdown:**
- BU_Business: 3 files (shared across copilots)
- BD_Sales: 7 files (BD-specific)

---

## CustomGPT Upload Instructions

When configuring this copilot in CustomGPT:

1. Upload all 10 knowledge files listed above
2. Use `Instructions_BD-Trainee-Copilot_STREAMLINED.md` for instructions
3. (Optional) Add Master-Retrieval.md for retrieval optimization

---

## Future: Notion/Drive Links

When migrating to Notion-based retrieval:
- Replace file paths with Notion page IDs
- Update this manifest with direct links
- No manual uploads needed
```

---

## 🗺️ Where Everything Lives Now

### Knowledge That BD Trainee USES (but doesn't OWN)

```
Knowledge/BU_Business/
├── Knowledge_BU_About-XBTO-and-Products.md        ← From Business-and-Brand copilot
├── Knowledge_BU_Corporate-Structure.md            ← From Business-and-Brand copilot
└── Knowledge_BU_Strategic-Priorities.md           ← From Business-and-Brand copilot
```

**Why this matters:**
- BD Trainee copilot can reference company overview without duplicating it
- If Business team updates these files, BD automatically has latest info
- True hub-and-spoke architecture

---

## 📊 File Count Comparison

| Location | BEFORE | AFTER |
|----------|--------|-------|
| **Copilot Folder** | 17 files | 7 files |
| **Knowledge (BD_Sales)** | N/A | 7 files + 4 inputs |
| **Knowledge (BU_Business)** | N/A | 3 files (shared) |
| **Total Files** | 17 | 21 (but organized & reusable) |

---

## ✅ Benefits You Get

### 1. Clarity
- **Knowledge folder:** "What does the BD team know?"
- **Copilot folder:** "How do I configure the BD Trainee copilot?"

### 2. Reusability
- CS team needs BD team structure? → Use `Knowledge/BD_Sales/Knowledge_BD_Team-and-Collaboration.md`
- No duplication, single source of truth

### 3. Scalability
- Add new BD copilot (e.g., "BD Manager Dashboard")? → Just reference same `Knowledge/BD_Sales/` files
- Don't need to copy files

### 4. Maintenance
- Update a BD knowledge file? → All copilots using it automatically have latest version
- Clear who owns what (BD owns BD_Sales knowledge)

### 5. Future-Proof
- When Notion/Drive integration is ready, just update Knowledge-Manifest with page IDs
- No copilot reconfiguration needed

---

## 🚀 What Happens When You Run The Script

**Step-by-step:**

1. ✅ Creates `/Knowledge/BD_Sales/` folder
2. ✅ Creates `/Copilots/BD-Trainee/` folder
3. ✅ Moves 7 `Knowledge_BD_*.md` files → `/Knowledge/BD_Sales/`
4. ✅ Moves `Z_Inputs/` folder → `/Knowledge/BD_Sales/Z_Inputs/`
5. ✅ Moves `Instructions_*.md` files → `/Copilots/BD-Trainee/`
6. ✅ Moves `Copilot Product Docs/` → `/Copilots/BD-Trainee/Product-Docs/`
7. ✅ Moves other `.md` files (README, QUICK_FIX) → `/Copilots/BD-Trainee/`
8. ✅ Creates `Knowledge-Manifest.md` → `/Copilots/BD-Trainee/`
9. ✅ Leaves old folder structure intact (for rollback safety)

**Safety:**
- Creates migration log with timestamp
- All moves are logged
- Old folders remain (you can delete after validation)

---

## 🔍 Quick Validation Checklist

After migration, verify:

- [ ] All 7 BD knowledge files are in `/Knowledge/BD_Sales/`
- [ ] `Z_Inputs/` folder is in `/Knowledge/BD_Sales/Z_Inputs/`
- [ ] All instructions are in `/Copilots/BD-Trainee/`
- [ ] `Knowledge-Manifest.md` exists and lists all 10 files
- [ ] `Product-Docs/` folder has both brief and PRD
- [ ] No files were lost (check migration log)

---

## 📝 Post-Migration Action Items

1. **Update Notion Sync Config:**
   - Change `sync_scope` from `Main/01_Spoke_BD-and-Client-Services/BD_Trainee-Copilot/` to `Copilots/BD-Trainee/`
   - OR update to sync from `Knowledge/BD_Sales/` for knowledge files

2. **Test BD Trainee Copilot:**
   - Upload all 10 knowledge files from manifest to CustomGPT
   - Use `Instructions_BD-Trainee-Copilot_STREAMLINED.md`
   - Validate all information is accessible

3. **Update Documentation:**
   - Update any internal docs referencing old file paths
   - Update README files to point to new structure

4. **Clean Up (Optional):**
   - Once validated, delete old `Main/01_Spoke_BD-and-Client-Services/BD_Trainee-Copilot/` folder
   - Archive migration log

---

## 🎯 Ready to Migrate?

**To run the script:**

```bash
cd "/Users/mcxbto/Documents/XBTO Copilots"
chmod +x PHASE-1-MIGRATION-SCRIPT.sh
./PHASE-1-MIGRATION-SCRIPT.sh
```

**To do a DRY RUN first (recommended):**

1. Open `PHASE-1-MIGRATION-SCRIPT.sh`
2. Change `DRY_RUN=false` to `DRY_RUN=true`
3. Run the script
4. Review what WOULD happen (no files moved)
5. Set `DRY_RUN=false` and run for real

---

**This migration sets you up for seamless scaling to 50+ copilots!** 🚀

---

**End of Preview**

