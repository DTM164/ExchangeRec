---
Type: KNW
Department: System
Topic: System
Description: Strategic overview of the Cursor rules system - why, what, and how we built it
Last-Updated: 2025-12-29
---

**Cursor Rules System Architecture**

# Cursor Rules System: Strategic Overview

**Purpose:** This document explains the strategic thinking, architecture, and mechanics of the Cursor rules system. Read this to understand WHY we built it this way, WHAT we built, and HOW it works.

**Audience:** Anyone trying to understand the system architecture, new team members, or external stakeholders evaluating the system.

---

## Executive Summary

**What We Built:**
A systematic, product-grade rules engine for Cursor that enforces consistency, prevents errors, and ensures predictable AI behavior across all operations.

**Why It Matters:**
Cursor rules are the most strategic component of our operating system. They define how AI behaves, how files are managed, how assistants are created, and how the entire workspace maintains integrity. Without systematic rules, we get chaos, duplication, and errors.

**How It Works:**
Two-tier enforcement system (AUTO + PROMPT) with 19 rules covering all critical operations, activated through a master prompt system, with clear boundaries and mutual exclusivity to prevent confusion.

---

## Strategic Philosophy: Why We Built It This Way

### The Golden Rule: SIMPLE · PREDICTABLE · SYSTEMATIC

**Every rule, every operation, every decision follows this principle:**

- **SIMPLE** - No unnecessary complexity, clear structure, essential elements only
- **PREDICTABLE** - Consistent patterns, same behavior every time, obvious next steps
- **SYSTEMATIC** - Repeatable workflow, validation checkpoints, automated checks

**Why This Matters:**
- **SIMPLE** prevents confusion and makes rules easy to follow
- **PREDICTABLE** ensures consistent outcomes (user and AI know what to expect)
- **SYSTEMATIC** enables automation and prevents errors (checklists, validation gates)

**This is not just a principle—it's the foundation of every rule.**

---

### The Problem We Solved

**Before the rules system:**
- ❌ Inconsistent file creation (files in wrong locations)
- ❌ Duplicate content (same information in multiple places)
- ❌ No systematic validation (errors caught too late)
- ❌ Unclear boundaries (which rule applies when?)
- ❌ Mechanical duplication (same principle repeated 10+ times)
- ❌ No single source of truth (conflicting guidance)

**After the rules system:**
- ✅ Systematic file creation (pre-flight checklist prevents errors)
- ✅ Single source of truth (no duplication, clear references)
- ✅ Validation gates (errors caught before deployment)
- ✅ Clear boundaries (mutual exclusivity, precedence rules)
- ✅ Consolidated principles (one rule references another)
- ✅ Predictable behavior (same process every time)

---

### Design Principles

**1. Single Source of Truth**
- Every principle appears once, in the right place
- Other rules reference it, don't duplicate it
- Example: `PROMPT_never-assume-always-verify.mdc` is referenced by 10 rules, not duplicated

**2. Mutual Exclusivity**
- Each rule has clear boundaries (what it covers, what it doesn't)
- Precedence rules clarify which rule applies when multiple rules could apply
- No confusion about which rule to follow

**3. Two-Tier Enforcement**
- **AUTO rules:** Patterns that can be automatically validated (naming, structure)
- **PROMPT rules:** Workflows that require AI judgment (file creation, content quality)
- Clear distinction prevents enforcement gaps

**4. Activation System**
- Master prompt activates all rules at once (comprehensive coverage)
- Individual rule activation for specific tasks (targeted enforcement)
- Shortcodes for common operations ("run master sync")

**5. Physical Verification**
- Never assume operations succeeded—always verify physically
- Logical verification (command success) ≠ Physical verification (files actually exist)
- Mandatory checkpoints prevent silent failures

---

## System Architecture: What We Built

### Rule Categories

**Total Rules: 20**
- **5 AUTO Rules** - Auto-enforced patterns (naming, structure)
- **14 PROMPT Rules** - Require AI compliance (workflows, judgment)
- **1 MASTER-PROMPT** - Activation system

### AUTO Rules (Pattern Enforcement)

**Purpose:** Enforce patterns that can be automatically validated (naming conventions, structure definitions).

**Rules:**
1. **AUTO_acronym-spelling.mdc** - Enforces acronym spelling pattern (Full Name (Acronym))
2. **AUTO_brand-naming.mdc** - Enforces brand name consistency (harperOS, not harper)
3. **AUTO_file-management.mdc** - Defines folder structure and naming conventions
4. **AUTO_instructions-naming.mdc** - Enforces Instructions file naming conventions
5. **AUTO_knowledge-files.mdc** - Enforces Knowledge file naming and structure

**Key Characteristic:** These rules define WHAT exists (structure, naming patterns), not HOW to use them (workflows).

---

### PROMPT Rules (Workflow Enforcement)

**Purpose:** Enforce workflows and judgment calls that require AI compliance (file creation, content quality, validation).

**Core Principles:**
1. **PROMPT_never-assume-always-verify.mdc** - Single source of truth for physical verification
2. **PROMPT_file-management.mdc** - File creation workflow, pre-flight checklist, documentation discipline
3. **PROMPT_document-editing.mdc** - ONE CHANGE AT A TIME protocol for editing existing files
4. **PROMPT_archiving-protocol.mdc** - Preserve-first archiving (content review before archiving)
5. **PROMPT_output-optimization.mdc** - 50% verbosity reduction, no repetition rule
6. **PROMPT_communication-style.mdc** - Tone, language principles, never invent rule
7. **PROMPT_assistant-development.mdc** - Systematic assistant creation workflow
8. **PROMPT_assistant-validation-audit.mdc** - Mandatory validation before deployment
9. **PROMPT_assistant-activation-system.mdc** - Assistant activation protocol
10. **PROMPT_debugging-and-root-cause-analysis.mdc** - Root cause methodology
11. **PROMPT_notion-sync.mdc** - Notion sync operations and scope rules
12. **PROMPT_rule-codification-detection.mdc** - Automatic detection when requirements should be codified
13. **PROMPT_folder-structure-changes.mdc** - Complete update protocol for folder structure changes
14. **PROMPT_master-sync-update.mdc** - Master protocol for sync updates (includes CTO Audit)

**Key Characteristic:** These rules define HOW to do things (workflows, checklists, protocols), not WHAT exists (structure).

---

### Activation System

**MASTER-PROMPT_Activate-Cursor-Rules.mdc**

**Purpose:** Single point of activation for all PROMPT rules.

**How It Works:**
- User says "activate Master-prompt" → All 14 PROMPT rules become MANDATORY and BLOCKING
- Individual rule activation also available (e.g., "@PROMPT_file-management")
- Shortcodes for common operations ("run master sync")

**Why This Matters:**
- Ensures comprehensive coverage (all rules enforced together)
- Prevents rule drift (can't skip rules when all are active)
- Makes activation simple (one command, not 14)

---

## Rule Structure: How Each Rule Is Organized

### Standard Sections (All Rules)

**1. Frontmatter (YAML)**
- `description` - What the rule does
- `globs` - Which files it applies to
- `alwaysApply` - Whether it's always active or requires activation

**2. Enforcement Type**
- `[AUTO]` or `[PROMPT]` - Clear classification
- Explanation of what this means (what can/can't be automatically enforced)

**3. When to Use This Rule** (NEW - Added in optimization)
- Clear use cases (when this rule applies)
- When NOT to use this rule
- Which other rules work together
- Precedence when multiple rules apply

**4. Boundaries** (NEW - Added in optimization)
- What this rule covers (clear scope)
- What it doesn't cover (explicit exclusions)
- When to use related rules instead

**5. Related Rules** (NEW - Added in optimization)
- Which rules work together (complementary)
- Which rules are alternatives (mutually exclusive)
- Precedence when multiple rules apply

**6. Golden Rule Section**
- How this rule enforces SIMPLE · PREDICTABLE · SYSTEMATIC
- Specific mechanisms (checklists, validation gates, etc.)

**7. Core Content**
- Rule-specific sections (workflows, principles, examples)

**8. Quick Reference** (For long rules)
- Key principles (3-5 bullets)
- Critical checkpoints
- Related rules

---

## Key Mechanisms: How It Works

### 1. Pre-Flight Checklist (File Creation)

**Rule:** PROMPT_file-management.mdc

**Process:**
1. Should this document exist? (Documentation discipline)
2. Determine correct location (Reference AUTO_file-management.mdc)
3. Determine correct naming (Prefix, description, date suffix)
4. Final validation (All checks pass before creating)

**Why This Works:**
- BLOCKING requirement (cannot create file until checklist passes)
- Visible announcement (user sees checklist completion before file creation)
- Prevents errors (wrong location, wrong naming, unnecessary files)

---

### 2. Physical Verification (All Operations)

**Rule:** PROMPT_never-assume-always-verify.mdc (referenced by 10 rules)

**Process:**
- Never assume operations succeeded
- Always verify physically (files exist, folders exist, system works)
- Mandatory checkpoints (cannot proceed without verification)

**Why This Works:**
- Prevents silent failures (operations may report success while actually failing)
- Catches errors early (before they compound)
- Ensures system integrity (physical state matches logical state)

---

### 3. Single Source of Truth (No Duplication)

**Rule:** PROMPT_never-assume-always-verify.mdc

**Pattern:**
- Core principle defined once (in dedicated rule)
- Other rules reference it (don't duplicate it)
- Context-specific applications kept in each rule (verification checklist)

**Why This Works:**
- Easier maintenance (update once, not 10 times)
- Clearer for AI (one authoritative version)
- Prevents inconsistency (all rules reference same source)

---

### 4. Mutual Exclusivity (Clear Boundaries)

**Pattern:**
- Each rule has "When to Use" and "Boundaries" sections
- Precedence rules clarify which rule applies when multiple rules could apply
- Related rules section shows how rules work together

**Example:**
- Creating new file → PROMPT_file-management (pre-flight) + PROMPT_output-optimization (verbosity) + PROMPT_communication-style (tone)
- Editing existing file → PROMPT_document-editing (ONE CHANGE AT A TIME) + PROMPT_communication-style (tone)

**Why This Works:**
- No confusion about which rule applies
- Clear precedence (user and AI know what to expect)
- Systematic behavior (same process every time)

---

### 5. Validation Gates (Error Prevention)

**Pattern:**
- Mandatory checkpoints at critical steps
- Cannot proceed without passing validation
- Physical verification required after operations

**Examples:**
- File creation: Pre-flight checklist (BLOCKING)
- Assistant deployment: Validation audit (BLOCKING)
- Folder structure changes: CTO Audit (BLOCKING)

**Why This Works:**
- Catches errors before they compound
- Prevents deployment of broken systems
- Ensures quality (validation gates enforce standards)

---

## Rule Relationships: How Rules Work Together

### Complementary Rules (Work Together)

**File Creation Workflow:**
- PROMPT_file-management (pre-flight checklist)
- PROMPT_output-optimization (verbosity reduction, if working file)
- PROMPT_communication-style (tone, language)
- AUTO_file-management (structure definitions)

**Assistant Development:**
- PROMPT_assistant-development (creation workflow)
- PROMPT_assistant-validation-audit (validation before deployment)
- PROMPT_file-management (file creation for Instructions, PRD, Knowledge)
- PROMPT_communication-style (tone in Instructions files)

**Sync Operations:**
- PROMPT_master-sync-update (complete update protocol)
- PROMPT_folder-structure-changes (folder structure updates)
- PROMPT_notion-sync (sync operations)
- PROMPT_never-assume-always-verify (physical verification)

---

### Mutually Exclusive Rules (Alternatives)

**File Operations:**
- Creating new file → PROMPT_file-management
- Editing existing file → PROMPT_document-editing
- Archiving individual file → PROMPT_file-management
- Archiving folder → PROMPT_archiving-protocol

**Assistant Operations:**
- Creating assistant → PROMPT_assistant-development
- Validating assistant → PROMPT_assistant-validation-audit
- Activating assistant → PROMPT_assistant-activation-system

**Why This Matters:**
- Clear boundaries prevent confusion
- Precedence rules clarify which rule applies
- Systematic behavior (same process every time)

---

## Activation Patterns: How Rules Are Enforced

### Pattern 1: Master Activation (Comprehensive)

**Command:** "activate Master-prompt"

**Result:**
- All 14 PROMPT rules become MANDATORY and BLOCKING
- Comprehensive coverage (all rules enforced together)
- Prevents rule drift (can't skip rules)

**When to Use:**
- Start of new chat where you want full compliance
- Complex tasks requiring multiple rules
- When you want systematic, product-grade output

---

### Pattern 2: Individual Activation (Targeted)

**Command:** "@PROMPT_file-management" or "Follow file-management rules"

**Result:**
- Only that specific rule is activated
- Targeted enforcement for specific tasks
- Faster for simple operations

**When to Use:**
- Simple, one-off tasks
- When only one specific rule applies
- Quick operations (don't need all rules)

---

### Pattern 3: Shortcodes (Convenience)

**Commands:**
- "run master sync" → Triggers PROMPT_master-sync-update.mdc
- "activate Master-prompt" → Activates all PROMPT rules

**Result:**
- Convenient shortcuts for common operations
- Easy to remember and use
- Consistent behavior

---

## Evolution: How We Got Here

### Phase 1: Foundation (Initial Rules)

**What We Built:**
- Basic file management rules
- Communication style guidelines
- Assistant development workflow

**Gaps Identified:**
- No systematic validation
- Duplication across rules
- Unclear boundaries

---

### Phase 2: Optimization (December 2025)

**What We Fixed:**
- Consolidated "NEVER ASSUME" principle (single source of truth)
- Separated AUTO vs PROMPT file management (structure vs workflow)
- Added "When to Use" and "Boundaries" to all rules
- Added "Quick Reference" to long rules
- Added "Related Rules" sections
- Updated MASTER-PROMPT to include all rules

**Result:**
- Zero duplication (single source of truth)
- Clear boundaries (mutual exclusivity)
- Better AI followability (clear structure, quick reference)
- Better end-user clarity (when to use which rule)

---

## Best Practices: How to Use the System

### For End Users

**1. Start with Master Activation**
- Use "activate Master-prompt" at start of new chat
- Ensures comprehensive coverage
- Prevents rule drift

**2. Use Shortcodes**
- "run master sync" for sync updates
- "@PROMPT_[rule-name]" for specific rules
- Convenient and consistent

**3. Understand Rule Boundaries**
- Read "When to Use" section in each rule
- Check "Related Rules" to see how rules work together
- Follow precedence when multiple rules apply

---

### For AI (System Behavior)

**1. Always Check "When to Use"**
- Before applying any rule, check if it applies
- Check boundaries to ensure you're using the right rule
- Check related rules to see if multiple rules apply together

**2. Follow Precedence Rules**
- When multiple rules apply, follow precedence (defined in "When to Use")
- Don't skip rules—apply all that apply
- Use "Related Rules" to understand how rules work together

**3. Reference, Don't Duplicate**
- If a principle exists in another rule, reference it (don't duplicate)
- Use "See [Rule] § [Section]" format
- Keep context-specific applications in your rule

---

## Key Metrics: System Health

### Coverage

**Total Rules:** 20
- 5 AUTO rules (pattern enforcement)
- 14 PROMPT rules (workflow enforcement)
- 1 MASTER-PROMPT (activation system)

**Coverage Areas:**
- ✅ File creation and management
- ✅ Document editing
- ✅ Assistant development and validation
- ✅ Archiving operations
- ✅ Notion sync operations
- ✅ Content quality (verbosity, repetition)
- ✅ Communication style (tone, language)
- ✅ Debugging and root cause analysis
- ✅ Rule codification detection

---

### Quality Indicators

**Mutual Exclusivity:**
- ✅ All rules have "When to Use" and "Boundaries" sections
- ✅ Precedence rules defined for overlapping scenarios
- ✅ Related rules documented (complementary and alternatives)

**Single Source of Truth:**
- ✅ "NEVER ASSUME" principle consolidated (referenced by 10 rules, not duplicated)
- ✅ Structure definitions in AUTO_file-management (referenced by PROMPT_file-management)
- ✅ No mechanical duplication (only contextual duplication when necessary)

**AI Followability:**
- ✅ Long rules have "Quick Reference" sections
- ✅ Clear section hierarchy (H1 → H2 → H3 → Bold)
- ✅ Standardized structure across all rules

**End-User Clarity:**
- ✅ Clear purpose statements
- ✅ "When to Use" sections explain use cases
- ✅ "Boundaries" sections explain scope
- ✅ "Related Rules" sections show relationships

---

## Strategic Value: Why This System Matters

### For the Organization

**1. Consistency**
- Same process every time (predictable outcomes)
- No ad-hoc decisions (systematic approach)
- Quality standards enforced (validation gates)

**2. Efficiency**
- Prevents errors (pre-flight checklists catch issues early)
- Reduces rework (validation before deployment)
- Enables automation (systematic processes can be automated)

**3. Scalability**
- New team members can understand the system (clear documentation)
- Rules can be extended (add new rules following same pattern)
- System maintains integrity as it grows (validation gates prevent drift)

---

### For AI Behavior

**1. Predictable**
- Same rules applied = same behavior
- Clear boundaries = no confusion about which rule applies
- Systematic processes = consistent outcomes

**2. Reliable**
- Validation gates prevent errors
- Physical verification catches silent failures
- Single source of truth prevents inconsistency

**3. Extensible**
- New rules follow same pattern
- Related rules documented (easy to find dependencies)
- Activation system scales (add new rules to MASTER-PROMPT)

---

## Future Evolution: How to Extend the System

### Adding New Rules

**Process:**
1. Check if requirement meets Golden Rule criteria (SIMPLE · PREDICTABLE · SYSTEMATIC)
2. Determine enforcement type (AUTO vs PROMPT)
3. Check for existing rules that cover this (avoid duplication)
4. Create rule following standard structure:
   - Frontmatter (description, globs, alwaysApply)
   - Enforcement Type
   - When to Use (use cases, boundaries, related rules)
   - Boundaries (what it covers, what it doesn't)
   - Golden Rule section
   - Core content
   - Quick Reference (if long rule)
5. Update MASTER-PROMPT if PROMPT rule
6. Add to audit document

**Key Principles:**
- Reference existing rules (don't duplicate)
- Define clear boundaries (mutual exclusivity)
- Follow standard structure (consistency)

---

### Optimizing Existing Rules

**When to Optimize:**
- Rule is too long (add Quick Reference)
- Unclear boundaries (add "When to Use" and "Boundaries")
- Duplication found (consolidate into single source of truth)
- AI not following rule (improve structure, add checkpoints)

**Process:**
1. Identify optimization need (length, clarity, duplication)
2. Apply optimization (add sections, consolidate, restructure)
3. Update related rules (if consolidation occurred)
4. Update audit document

---

## Conclusion: The Strategic Value

**What We Built:**
A systematic, product-grade rules engine that enforces consistency, prevents errors, and ensures predictable AI behavior.

**Why It Matters:**
Cursor rules are the most strategic component of our operating system. They define how everything works, from file creation to assistant deployment to Notion sync.

**How It Works:**
Two-tier enforcement (AUTO + PROMPT), single source of truth (no duplication), clear boundaries (mutual exclusivity), and systematic activation (master prompt system).

**The Result:**
A system that is SIMPLE (clear structure), PREDICTABLE (consistent behavior), and SYSTEMATIC (repeatable processes). A system that scales, maintains integrity, and enables both humans and AI to work effectively.

---

**This is not just a set of rules—it's the operating system for how we work.**

---

**Last Updated:** 2025-12-29

