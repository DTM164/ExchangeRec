# Cursor ↔ Notion Sync System Overview

**Created:** November 13, 2025  
**Team:** Michael Chauliac (AI Lead), Pierre Merzeau (Head of Market Data & MOBO), Ali Ansar (Quantitative Researcher), Olivier Chau (CPO & CTO)  
**Purpose:** Scale XBTO AI HQ knowledge base management across the team

---

## The Big Picture

**Problem:**
- XBTO AI HQ (Notion) is the single source of truth for all copilot knowledge
- Cursor is where we write and maintain markdown files
- Manual copy-paste doesn't scale (10+ copilots, 3+ team members, 100+ knowledge files)

**Solution:**
- **Cursor = Source of Truth** (where we edit)
- **Notion = Published Version** (where team accesses)
- **Sync Script = Bridge** (one command: Cursor → Notion)

**Result:**
- Edit in Cursor (markdown, git, version control)
- Sync to Notion (one command)
- Team accesses via Notion (beautiful, searchable, linked to Custom GPTs)

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    XBTO Copilots Workflow                   │
└─────────────────────────────────────────────────────────────┘

Cursor Workspace                         Notion XBTO AI HQ
(Source of Truth)                        (Published Version)
─────────────────                        ──────────────────────

Main/
├── 00_Hub_Company-Wide/
│   └── 01_Brand/
│       └── Brand-Copilot/
│           ├── Knowledge/              
│           │   ├── About-XBTO.md  ──┐
│           │   └── Messaging.md   ──┼──→  Notion Pages
│           └── Instructions.md    ──┘     with Properties
│
├── 10_Spoke_BD-and-Client-Services/
│   └── BD-Trainee-Copilot/
│       ├── 01_Product-Docs/
│       │   ├── Initial-Brief.md   ──┐
│       │   └── PRD.md             ──┼──→  Notion Database
│       └── 02_CustomGPT.../         ──┘   (Product Docs)
│           └── Knowledge/
│               ├── Curriculum.md  ──┐
│               └── Role-KPIs.md   ──┼──→  Notion Database
│                                   ──┘   (Knowledge Base)
└── 12_Spoke_Marketing/
    └── Competitive-Positioning-Agent/
        └── [same pattern]

                    ↕
           [Sync Script Bridge]
                    ↕

System/Cursor-Notion-Sync/
├── cursor_to_notion_sync.py       ← Main script
├── notion_config.json             ← Your config (gitignored)
└── notion_config.template.json    ← Team shares this


ChatGPT Custom GPTs
───────────────────
Each copilot links to its
Notion Knowledge Base
(read-only, for retrieval)
```

---

## Key Design Decisions

### 1. Why Cursor as Source of Truth?

**Cursor Benefits:**
✅ Git version control (track changes, revert, branch)  
✅ Markdown = portable, readable, diffable  
✅ Team collaboration via git (pull requests, reviews)  
✅ AI-assisted editing (Cursor's capabilities)  
✅ Search, find/replace at scale  
✅ Offline editing

**Notion Benefits:**
✅ Beautiful reading experience  
✅ Linked database views  
✅ Custom GPT integration (can read Notion as knowledge source)  
✅ Non-technical team access (HR, execs can read)  
✅ Comments and discussions

**Result:** Write in Cursor, publish to Notion. Best of both worlds.

---

### 2. Why One-Way Sync (Cursor → Notion)?

**Simpler, more reliable, clearer ownership.**

**One-way (current):**
✅ Cursor = always source of truth (no confusion)  
✅ Notion = read-only published version  
✅ No sync conflicts  
✅ No merge strategies needed  
✅ Git history is complete

**Two-way (future possibility):**
❌ Conflict resolution complex  
❌ Merge strategies needed  
❌ Git history incomplete (Notion edits not tracked)  
❌ Confusing ownership (where is source of truth?)

**If we need Notion edits:** Copy from Notion → paste into Cursor → commit to git → sync back. Manual but clear.

---

### 3. Why Config File (Not Environment Variables)?

**Team portability and ease of handoff.**

**Config file:**
✅ Pierre clones repo, copies template, adds token, done  
✅ Clear documentation (README points to file)  
✅ Flexible (can store team prefs, sync scope)  
✅ Works across shells (zsh, bash, fish)

**Environment variable:**
❌ Each person must edit shell profile  
❌ Invisible (easy to forget)  
❌ Shell-specific setup  
❌ Harder to document

**Result:** `notion_config.json` (local, gitignored) + `notion_config.template.json` (committed, shared).

---

### 4. Why Manual Command (Not Auto-Sync)?

**Control, batching, and reliability.**

**Manual command:**
✅ You decide when to sync  
✅ Preview with `--dry-run`  
✅ Batch multiple edits  
✅ Confirm before pushing  
✅ No background process

**Auto-sync:**
❌ Every file save triggers API call  
❌ No preview before push  
❌ Background process overhead  
❌ Hard to debug

**Result:** `python3 cursor_to_notion_sync.py` when ready to publish.

---

## What Gets Synced

### Scope (Configurable in `notion_config.json`)

**Included:**
- `Main/00_Hub_Company-Wide/` (Brand, company-wide copilots)
- `Main/10_Spoke_BD-and-Client-Services/` (BD, CS copilots)
- `Main/12_Spoke_Marketing/` (Marketing copilots)

**Excluded:**
- `**/Working-Files/**` (archived content)
- `**/Z_Inputs/**` (raw input files like PDFs, transcripts)
- `**/.DS_Store` (macOS system files)
- Python/Node cache files

**Why exclude archives/inputs?**
- Notion is for published knowledge, not raw materials
- Keeps Notion clean and focused
- Reduces API calls and sync time

---

## Markdown → Notion Conversion

### Frontmatter → Properties

**Markdown frontmatter:**
```markdown
**File type:** Product Documentation  
**Source type:** Initial Brief  
**Last updated:** November 12, 2025  
**Owner:** Karl Naim (CCO)

[content starts here]
```

**Notion properties:**
| Property | Type | Value |
|----------|------|-------|
| File Type | Select | Product Documentation |
| Source Type | Select | Initial Brief |
| Last Updated | Date | November 12, 2025 |
| Owner | Text | Karl Naim (CCO) |

**Why this matters:**
- Filterable in Notion (show all PRDs, all Knowledge files, etc.)
- Sortable by last updated
- Owner attribution
- Professional documentation standards

---

### Content → Blocks

**Markdown:**
```markdown
## Heading Level 2

This is a paragraph with **bold** and *italic*.

- Bullet point 1
- Bullet point 2

### Heading Level 3

Another paragraph.
```

**Notion blocks:**
- Heading 2 block
- Paragraph block (with bold/italic rich text)
- Bulleted list item block (×2)
- Heading 3 block
- Paragraph block

**Limitations (current):**
- Tables → converted to text (future: proper table blocks)
- Images → not synced (future: upload to Notion)
- Code blocks → converted to text (future: proper code blocks with syntax)

**Why good enough for now:**
- 90% of knowledge files are text, headings, lists
- Advanced formatting can be added in Notion after sync
- Future enhancements can improve this

---

## Security Model

### Three Layers of Protection

**1. Gitignore Protection**
```
# .gitignore
System/Cursor-Notion-Sync/notion_config.json
```
- Actual config file NEVER committed
- Git actively ignores it
- Safe to add token locally

**2. Template Pattern**
```
notion_config.template.json  ← Committed (has placeholders)
notion_config.json           ← Local only (has real token)
```
- Team shares template
- Each person creates their own actual config
- Clear separation: shared vs. secret

**3. Per-Person Tokens**
- MC has his own token
- Pierre will have his own token
- Ali will have his own token

**Benefits:**
- If one token compromised, revoke only that one
- Audit trail (who made which changes)
- No shared secrets to manage

---

## Team Workflow

### Michael Chauliac (AI Lead - Infrastructure Builder):
1. ✅ Created sync system
2. ✅ Documented for team
3. ✅ Added token to local config
4. ✅ Can sync anytime
5. Maintains and enhances system
6. Owns AI copilot architecture

### Pierre Merzeau (Head of Market Data & MOBO - Co-Manager):
1. Clones repo
2. Copies template → actual config
3. Adds his token
4. Can sync anytime
5. Co-maintains XBTO AI HQ
6. Manages data infrastructure integration

### Ali Ansar (Quantitative Researcher - Co-Manager):
1. Same as Pierre
2. Can sync anytime
3. Co-maintains XBTO AI HQ
4. Manages quant workflow integration

### Olivier Chau (CPO & CTO - Strategic Oversight):
1. Can sync if needed
2. Oversees product & technology strategy
3. Reviews infrastructure decisions
4. Ensures scalability and enterprise readiness

### Future Team Members:
1. Follow `QUICK-START.md` (2 minutes)
2. Instant contributor

**No bottlenecks. No single point of failure.**

---

## Failure Modes & Mitigations

### What If Michael Is Unavailable?

**Mitigation:** Pierre, Ali, and Olivier have full access.
- Same sync script
- Same Notion integration
- Same permissions
- Documented in README
- No single point of failure

---

### What If Token Leaks?

**Mitigation:** Revoke immediately, regenerate.
1. Go to: https://www.notion.so/my-integrations
2. Click "Cursor" integration
3. Click "Regenerate token"
4. Update local `notion_config.json`
5. Other team members unaffected (they have their own tokens)

---

### What If Sync Breaks?

**Mitigation:** Git history preserves everything.
- Cursor files never lost (in git)
- Revert Notion pages manually if needed
- Re-sync from Cursor (always source of truth)

---

### What If Notion API Changes?

**Mitigation:** Update sync script.
- Script is in git (version controlled)
- Team can fix collaboratively
- Notion API versioned (breaking changes rare)

---

## Future Enhancements

### Phase 2: Two-Way Sync
- Pull Notion edits back to Cursor
- Conflict resolution UI
- Merge strategies (Cursor wins vs. Notion wins vs. manual merge)

### Phase 3: Advanced Mapping
- Tables → proper Notion table blocks
- Images → upload to Notion, embed
- Code blocks → syntax-highlighted Notion code blocks
- Callouts, toggles, dividers

### Phase 4: Notion Structure Builder
- Auto-create folder hierarchy in Notion
- Build databases with schemas
- Set up views (by File Type, Owner, Last Updated)
- Department-level permissions

### Phase 5: Validation Tools
- Check frontmatter completeness before sync
- Verify Notion formatting rules (from best practices doc)
- Detect broken cross-references
- Pre-sync lint checks

---

## Metrics & Success Criteria

### Short-Term (Month 1):
✅ All copilot docs synced to Notion (Product Docs + Knowledge)  
✅ Pierre and Ali can sync independently  
✅ Zero manual copy-paste (100% automated)  
✅ Sync time <5 min for full sync

### Medium-Term (Quarter 1):
✅ 10+ copilots managed via this system  
✅ Team can add new copilots without MC's help  
✅ Notion search returns relevant results (knowledge base useful)  
✅ ChatGPT Custom GPTs link to Notion knowledge (end-to-end workflow)

### Long-Term (Year 1):
✅ Two-way sync implemented (Notion → Cursor)  
✅ Advanced formatting (tables, images, code) working  
✅ Notion structure auto-generated from Cursor folders  
✅ Company-wide adoption (all teams use XBTO AI HQ)

---

## Key Contacts

**Infrastructure:**
- **Michael Chauliac** - AI Lead (primary builder, sync system maintainer)
- **Pierre Merzeau** - Head of Market Data & MOBO (co-maintainer, data infrastructure)
- **Ali Ansar** - Quantitative Researcher (co-maintainer, quant workflows)
- **Olivier Chau** - Chief Product & Technology Officer (strategic oversight)

**Notion Admin:**
- Michael Chauliac (XBTO AI HQ owner)

**Questions:**
- Slack: #ai-workspace
- Direct message any of the above

---

## Documentation Index

**In this folder:**
- `SYSTEM-OVERVIEW.md` (this file) - Big picture, design decisions
- `QUICK-START.md` - 2-minute setup guide
- `README-SYNC-SETUP.md` - Complete setup guide (5 min)
- `README.md` - Folder overview, file descriptions

**Related:**
- `System/README.md` - Overall system folder overview
- `Main/99_Best-Practices/` - Notion formatting rules, best practices

---

**This system is production-ready, team-ready, and scale-ready. Let's keep XBTO AI HQ synchronized and growing! 🚀**

