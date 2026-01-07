---
Type: STRATEGY
Purpose: Systematic file placement system based on naming taxonomy
Date: 2025-12-10
Status: Active
---

# File Placement System: Automatic Organization by Naming Taxonomy

## Core Principle

**File naming conventions contain all information needed to determine correct file location.**

The naming taxonomy automatically maps files to their correct destinations without manual intervention.

---

## Taxonomy Extraction Rules

### 1. Prefix Detection
Files are categorized by their prefix:
- `Instructions_` → Instructions files
- `PRD_` → Product Requirements Documents
- `KNW_` → Knowledge files
- `WORKFLOW_` → Workflow specifications
- `ANALYSIS_` → Analysis documents
- `KAB_` → KAB-specific guides

### 2. Department Extraction
Department is extracted from filename patterns:
- `CS_` or `CS-` → Client Services
- `BD_` or `BD-` → Business Development
- `MK_` or `MK-` → Marketing
- `System_` or `All_System` → System
- (etc.)

### 3. Assistant Extraction
Assistant name extracted from Instructions/PRD patterns:
- `Instructions_Cassidy_[Dept]_[Assistant-Name]_v[N]_[Date]`
- `PRD_[Dept]_[Assistant-Name]_v[N]_[Date]`
- Handles both hyphens and underscores in assistant names

### 4. Platform Detection
Platform extracted from filename:
- `Cassidy` → Cassidy platform
- `CustomGPT` → CustomGPT platform
- `System` → System-level (for KAB)

---

## Placement Rules

### Instructions & PRD Files
**Pattern:** `Instructions_Cassidy_[Dept]_[Assistant]_v[N]_[Date].md`  
**Destination:** `2_Assistants-and-Agents/[Dept-Folder]/[Dept]_[Assistant]/Cassidy/`

**Example:**
- `Instructions_Cassidy_CS_Client-Services-Assistant_v1_2025-12-09.md`
- → `CS_Client-Services/CS_Client-Services-Assistant/Cassidy/`

### Knowledge Files (KNW_*)
**Pattern:** `KNW_[Dept]_[Topic]_[Name]_[Date].md`  
**Destination:** `1_Knowledge-Base/[Dept-Folder]/`

**Example:**
- `KNW_CS_Communication-Style-Guide_2025-12-09.md`
- → `1_Knowledge-Base/CS_Client Services/`

### Workflow Files (WORKFLOW_*)
**Pattern:** `WORKFLOW_[Dept]-[Name]_[Date].md`  
**Destination:** `[Dept-Folder]/[Assistant]/Cassidy/Working-Files/`

**Example:**
- `WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md`
- → `CS_Client-Services/CS_Client-Services-Assistant/Cassidy/Working-Files/`

### KAB Files
**Pattern:** `[Prefix]_KAB_*` or `KAB_*` or `Instructions_Cassidy_System_KAB_*`  
**Destination:** `All_System/System_Knowledge-Assistant-Builder-KAB/Cassidy/[Working-Files/]`

**Examples:**
- `Instructions_Cassidy_System_KAB_v2_*.md` → `.../Cassidy/`
- `KAB_V2_Merge_Guide_*.md` → `.../Cassidy/Working-Files/`
- `ANALYSIS_KAB_*` → `.../Cassidy/Working-Files/`

---

## Implementation

**Script:** `organize_cassidy_imports.py`

**Usage:**
```bash
# Dry run (preview)
python3 organize_cassidy_imports.py

# Execute moves
python3 organize_cassidy_imports.py --execute
```

**Process:**
1. Extract taxonomy from filename
2. Determine destination based on rules
3. Preview moves (dry run)
4. Execute moves (with --execute flag)

---

## Benefits

- **Automatic:** No manual file placement decisions
- **Predictable:** Same rules apply to all files
- **Systematic:** Naming convention drives placement
- **Scalable:** Works for any new assistant or file type

