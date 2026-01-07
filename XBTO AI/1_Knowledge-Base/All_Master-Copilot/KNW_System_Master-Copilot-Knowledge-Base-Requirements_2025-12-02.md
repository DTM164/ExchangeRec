---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Determines which System files need to be in Master-Copilot knowledge base and ensures they are optimal for workflow
Last-Updated: 2025-12-02
---
# Master-Copilot Knowledge Base Requirements Analysis

## Objective

Identify which System files should be in Master-Copilot knowledge base and ensure they're optimal for Master-Copilot's workflow.

---

## MANDATORY Files (Core Workflow)

### 1. Playbooks (MANDATORY)

**Purpose:** Core operational procedures for assistant creation

**Files:**

- `Playbook_Copilot-Development_2025-12-04.md` - **PRIMARY REFERENCE** (complete workflow Steps 0-9)
- `Playbook_Instructions_(General-and-Cassidy)_2025-12-04.md` - Instructions file standards and structure
- `Playbook_Knowledge_2025-11-29.md` - Knowledge file creation and management
- `Playbook_File-Management_2025-11-29.md` - File naming, folder structure, taxonomy

**Why Required:**

- Master-Copilot must follow systematic workflow (Steps 0-9)
- Master-Copilot must understand instructions file structure
- Master-Copilot must understand knowledge file creation
- Master-Copilot must understand file naming conventions and folder structure

**Optimization Status:** ✅ All playbooks have dates, well-structured

---

### 2. Cursor Rules (MANDATORY)

**Purpose:** System-level rules and standards

**Files:**

- `.cursor/rules/copilot-development.mdc` - Copilot development workflow rules
- `.cursor/rules/file-management.mdc` - File management, naming conventions, PRD rules
- `.cursor/rules/instructions-naming.mdc` - Instructions file naming conventions
- `.cursor/rules/knowledge-files.mdc` - Knowledge file naming conventions
- `.cursor/rules/documentation-discipline.mdc` - Documentation creation rules
- `.cursor/rules/communication-style.mdc` - Communication and behavior standards

**Why Required:**

- Master-Copilot must enforce naming conventions
- Master-Copilot must understand PRD requirements
- Master-Copilot must understand documentation discipline
- Master-Copilot must apply communication standards

**Optimization Status:** ✅ All rules have dates, well-structured

---

### 3. Templates (MANDATORY)

**Purpose:** Template structures for outputs

**Files:**

- `Template_Recommendation-with-PRD-Sections_2025-12-04.md` - **PRIMARY REFERENCE** (recommendation structure with PRD sections)
- `Template_PRD-Template_2025-11-20.md` - PRD template structure (reference)
- `Template_Initial-Brief-Template_2025-11-20.md` - Initial brief template (if needed)

**Why Required:**

- Master-Copilot must generate recommendations following template structure
- Master-Copilot must understand PRD sections and requirements
- Master-Copilot must follow systematic template application

**Optimization Status:** ✅ All templates have dates, well-structured

---

## REFERENCE Files (Pattern Matching)

### 4. Example PRDs (MANDATORY)

**Purpose:** Pattern matching for PRD creation

**Files (5-7 complete examples):**

- `PRD_MK_SEO_Copywriter_v1_2025-12-02.md` - Marketing assistant example
- `PRD_MK_SM_Newsletter-Copywriter_v1_2025-12-02.md` - Marketing assistant example
- `PRD_CS_Client-Servicing-Assistant_v1_2025-12-02.md` - Operations assistant example
- `PRD_HR_People-and-Culture-Assistant_v1_2025-12-02.md` - HR assistant example
- `PRD_BD_Sales_Trainee_v1_2025-12-02.md` - BD assistant example
- `PRD_IP_MC-Personal-Assistant-Advanced_v1_2025-12-02.md` - Personal productivity example
- `PRD_IP_Deck-Writer-Workflow-Assistant_v1_2025-12-02.md` - Workflow integration example

**Why Required:**

- Master-Copilot must understand PRD structure and depth
- Master-Copilot must match patterns across different assistant types
- Master-Copilot must ensure PRD completeness

**Optimization Status:** ✅ All PRDs have dates, follow template structure

---

### 5. Example Instructions Files (MANDATORY)

**Purpose:** Pattern matching for Instructions creation

**Files (5-7 complete examples):**

- `Instructions_Cassidy_MK_SEO_Copywriter_v1_2025-11-28.md` - Marketing assistant example
- `Instructions_Cassidy_MK_SM_Newsletter-Copywriter_v1_2025-11-28.md` - Marketing assistant example
- `Instructions_Cassidy_CS_Client-Servicing_v1_2025-11-25.md` - Operations assistant example
- `Instructions_Cassidy_HR_People-and-Culture-Assistant_v1_2025-11-25.md` - HR assistant example
- `Instructions_Cassidy_BD_Sales_Trainee_v1_2025-11-23.md` - BD assistant example
- `Instructions_Cassidy_IP_MC-Personal-Assistant-Advanced_v1_2025-12-02.md` - Personal productivity example
- `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md` - Workflow integration example

**Why Required:**

- Master-Copilot must understand instructions file structure and depth
- Master-Copilot must match patterns across different assistant types
- Master-Copilot must ensure instructions completeness

**Optimization Status:** ✅ All instructions have dates (except Deck-Writer-Workflow - needs date), follow structure

---

### 6. Example Knowledge Files (MANDATORY)

**Purpose:** Pattern matching for Knowledge file creation

**Files (5-7 complete examples):**

- `KNW_MK_SEO_Article-Examples-and-Structure_2025-11-28.md` - Marketing knowledge example
- `KNW_MK_SM_Wire-Newsletter-Examples-and-Structure_2025-11-28.md` - Marketing knowledge example
- `KNW_CS_Onboarding-Eligibility_2025-11-25.md` - Operations knowledge example
- `KNW_HR_Employee-Onboarding-Essentials.md` - HR knowledge example (needs date)
- `KNW_BD_Onboarding-Curriculum_2025-11-15.md` - BD knowledge example
- `KNW_IP_Personal-Writer_Style-Guide_2025-12-02.md` - Personal productivity knowledge example
- `KNW_System_Communication-and-Behavior-Standards_2025-11-20.md` - System knowledge example

**Why Required:**

- Master-Copilot must understand knowledge file structure and depth
- Master-Copilot must match patterns across different knowledge types
- Master-Copilot must ensure knowledge file completeness

**Optimization Status:** ⚠️ Some knowledge files missing dates (need to add)

---

## OPTIONAL Files (Context & Reference)

### 7. Strategy Documents (OPTIONAL)

**Purpose:** Strategic context for assistant creation

**Files:**

- `KNW_System_Knowledge-Assistant-Builder-Master-Copilot-Feasibility_2025-12-02.md` - Master-Copilot feasibility analysis (useful context)

**Why Optional:**

- Provides context but not required for workflow
- Can be referenced if needed

**Optimization Status:** ✅ Has date, well-structured

---

### 8. Other Playbooks (OPTIONAL)

**Purpose:** Additional context for specific scenarios

**Files:**

- `Playbook_Model-Usage-and-Routing_2025-11-20.md` - Model selection guidance (useful for Master-Copilot)
- `Playbook_Platform-Selection_2025-11-20.md` - Platform selection guidance (useful for Master-Copilot)
- `Playbook_Deployment-Validation_2025-11-29.md` - Deployment validation (useful for Master-Copilot)

**Why Optional:**

- Provides additional guidance but not required for core workflow
- Can be referenced if needed

**Optimization Status:** ✅ All have dates, well-structured

---

## Knowledge Base Collections Structure

### Collection 1: System Core (MANDATORY)

- All playbooks (4 files)
- All cursor rules (6 files)
- Templates (3 files)
- **Total:** ~13 files

### Collection 2: Examples - PRDs (MANDATORY)

- 7 example PRDs
- **Total:** 7 files

### Collection 3: Examples - Instructions (MANDATORY)

- 7 example Instructions files
- **Total:** 7 files

### Collection 4: Examples - Knowledge (MANDATORY)

- 7 example Knowledge files
- **Total:** 7 files

### Collection 5: Context (OPTIONAL)

- Strategy documents
- Additional playbooks
- **Total:** ~4 files

**Total Mandatory Files:** ~34 files **Total Optional Files:** ~4 files **Grand Total:** ~38 files

---

## Optimization Checklist

### Files Needing Dates Added

- [ ] `Instructions_Cassidy_IP_Deck-Writer-Workflow_v1.md` → Add date suffix
- [ ] `KNW_HR_Employee-Onboarding-Essentials.md` → Add date suffix (check if exists with date first)

### Files Already Optimized

- ✅ All playbooks have dates
- ✅ All cursor rules have dates
- ✅ All templates have dates
- ✅ All PRDs have dates
- ✅ Most instructions have dates
- ✅ Most knowledge files have dates

---

## Recommendations

1. **Add missing dates** to files identified above 2. **Create Master-Copilot knowledge base collections** with structure above 3. **Test Master-Copilot** with sample brief to ensure all files are accessible 4. **Validate** that Master-Copilot can reference all required patterns

---

**Last Updated:** 2025-12-02