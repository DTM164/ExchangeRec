# Cursor → Notion Sync System

**Purpose:** Maintain XBTO AI HQ knowledge base at scale by syncing Cursor markdown files to Notion automatically.

**Status:** Production-ready  
**Team:** Michael Chauliac (AI Lead), Pierre Merzeau (Head of Market Data & MOBO), Ali Ansar (Quantitative Researcher), Olivier Chau (CPO & CTO)

---

## What This System Does

**Problem Solved:**
- Manual copy-paste from Cursor → Notion is time-consuming
- Knowledge base updates need to scale across 10+ copilots
- Multiple team members need to manage XBTO AI HQ
- Need single source of truth (Cursor) synced to Notion

**Solution:**
- One command syncs all markdown files: `python3 cursor_to_notion_sync.py`
- Converts markdown → Notion pages/databases
- Maps frontmatter → Notion properties
- Team-ready (Michael, Pierre, Ali, Olivier can all run it)
- Secure (tokens gitignored, never committed)

---

## Quick Start

**See:** `QUICK-START.md` (2-minute setup)

**TLDR:**
1. Add your Notion token to `notion_config.json`
2. Run: `python3 cursor_to_notion_sync.py --dry-run`
3. Run: `python3 cursor_to_notion_sync.py`

---

## Files in This Folder

### Core Files

**`cursor_to_notion_sync.py`** (400+ lines)
- Main sync script
- Tests Notion connection
- Finds markdown files in sync scope
- Converts markdown → Notion blocks
- Maps frontmatter → Notion properties
- Beautiful terminal output with progress

**`notion_config.template.json`**
- Template configuration (committed to git)
- Pre-configured with XBTO AI HQ page ID
- Sync scope and exclude patterns defined
- Team members listed

**`notion_config.json`** (gitignored - NEVER COMMIT THIS)
- Your actual configuration with token
- Created from template: `cp notion_config.template.json notion_config.json`
- Each team member has their own with their token

---

### Documentation

**`QUICK-START.md`**
- 2-minute setup guide
- Daily usage commands
- Share-with-team instructions

**`README-SYNC-SETUP.md`**
- Complete setup guide (5 minutes first-time)
- Troubleshooting
- Team collaboration
- Security best practices
- Advanced configuration

**`README.md`** (this file)
- Overview of the system
- File descriptions
- Design decisions

---

## How It Works

### Sync Flow

```
Cursor Workspace                    Notion XBTO AI HQ
─────────────────                   ─────────────────

Main/10_Spoke_BD-and-Client-Services/
└── BD-Trainee-Copilot/
    ├── 01_Product-Docs/
    │   ├── 01_Initial-Brief.md  ──→  BD Trainee Copilot
    │   └── 02_PRD.md            ──→    ├── Initial Brief (page)
    │                                   └── PRD (page)
    └── 02_CustomGPT.../Knowledge/
        ├── 00_BD-Onboarding...  ──→  BD Trainee Copilot
        └── BD_Role-and-KPIs.md  ──→    ├── Onboarding Curriculum
                                        └── Role and KPIs
```

### Markdown → Notion Mapping

**Frontmatter:**
```markdown
**File type:** Product Documentation  
**Source type:** Initial Brief  
**Last updated:** November 12, 2025  
**Owner:** Karl Naim (CCO)
```

**Becomes Notion Properties:**
- `File Type` → Select (Product Documentation, Knowledge Source, etc.)
- `Source Type` → Select (Initial Brief, PRD, etc.)
- `Last Updated` → Date
- `Owner` → Text

**Markdown Content:**
- `## Heading` → Notion Heading 2 block
- `### Subheading` → Notion Heading 3 block
- `- Bullet` → Notion Bulleted List Item
- Paragraphs → Notion Paragraph blocks

---

## Design Decisions

### Why Config File (Not Environment Variable)?

**Portability for team collaboration.**

**Config file approach:**
✅ Pierre clones repo, adds token to config, done  
✅ Ali does the same, instant setup  
✅ Clear documentation (README shows exact file)  
✅ Flexible (can store team member list, sync preferences)

**Environment variable approach:**
❌ Pierre needs to know shell profile editing  
❌ Invisible (easy to forget you set it)  
❌ Shell-specific (zsh vs bash)  
❌ Less portable for team handoff

### Why Template + Actual Config?

**Security + Git collaboration.**

**`notion_config.template.json`:**
- Committed to git
- Has placeholders: `"YOUR_TOKEN_HERE"`
- Team shares this (everyone gets same starting point)

**`notion_config.json`:**
- Gitignored (`.gitignore` blocks it)
- Each person has their own with their token
- Never committed, never shared

**Result:** Team shares infrastructure, keeps secrets local.

### Why Manual Command (Not Auto-Sync)?

**Control + reliability.**

**Manual command:**
✅ You decide when to sync  
✅ Preview changes with `--dry-run`  
✅ Confirm before pushing to Notion  
✅ Batch multiple file edits into one sync  
✅ No background process to manage

**Auto-sync on file save:**
❌ Every ⌘S triggers API call (noisy)  
❌ No chance to review before pushing  
❌ Background process must run (overhead)  
❌ Can't batch multiple edits

**Future:** Can add auto-sync as optional flag if needed.

---

## Sync Scope

**What gets synced:**
- `Main/00_Hub_Company-Wide/` (Brand, company-wide copilots)
- `Main/10_Spoke_BD-and-Client-Services/` (BD, CS copilots)
- `Main/12_Spoke_Marketing/` (Marketing copilots)

**What's excluded:**
- `**/Working-Files/**` (archived files)
- `**/Z_Inputs/**` (raw input files like PDFs)
- `**/.DS_Store` (macOS system files)
- Python cache, node_modules, etc.

**Customizable:** Edit `notion_config.json` → `sync_settings` → `sync_scope` and `exclude_patterns`

---

## Team Collaboration

### Each Team Member Setup:

**MC (already done):**
1. ✅ Created config from template
2. ✅ Added token to `notion_config.json`
3. ✅ Shared XBTO AI HQ page with Cursor integration
4. ✅ Can sync anytime

**Pierre (when he joins):**
1. Clone repo: `git clone [repo]`
2. Navigate: `cd "XBTO Copilots/System/Cursor-Notion-Sync"`
3. Create config: `cp notion_config.template.json notion_config.json`
4. Add his token to `notion_config.json`
5. Test: `python3 cursor_to_notion_sync.py --dry-run`
6. Sync: `python3 cursor_to_notion_sync.py`

**Ali (same process as Pierre)**

**Future team members:** Same process, documented in `README-SYNC-SETUP.md`

---

## Security

### What's Protected:

✅ **Tokens never committed** (`.gitignore` blocks `notion_config.json`)  
✅ **Each person has their own token** (no shared secrets)  
✅ **Template is safe to commit** (has placeholders, not real tokens)  
✅ **Clear documentation** (everyone knows tokens = local only)

### Best Practices:

1. **Never share tokens in Slack/email** (each person gets their own)
2. **Rotate tokens quarterly** (Notion integrations settings)
3. **Revoke immediately if compromised** (Notion integrations settings)
4. **Use separate tokens per person** (easier to revoke if one is compromised)

### If Token Leaks:

1. Go to: https://www.notion.so/my-integrations
2. Click "Cursor" integration
3. Click "Regenerate token"
4. Update `notion_config.json` with new token

---

## Troubleshooting

**See:** `README-SYNC-SETUP.md` for detailed troubleshooting.

**Common issues:**

| Error | Fix |
|-------|-----|
| `notion_config.json not found` | Run: `cp notion_config.template.json notion_config.json` |
| `Please add your Notion API token` | Edit `notion_config.json`, replace `YOUR_TOKEN_HERE` |
| `Cannot access XBTO AI HQ page` | Share page with Cursor integration in Notion |
| `API connection failed: 401` | Token invalid, regenerate in Notion integrations |

---

## Future Enhancements

### Planned Features:

**Two-Way Sync:**
- Pull Notion edits back to Cursor
- Conflict resolution (if both edited)
- Merge strategies

**Auto-Sync Mode:**
- Optional background process
- Syncs on file save (⌘S)
- Configurable delay (debounce multiple saves)

**Advanced Mapping:**
- Support for tables, images, embeds
- Code blocks with syntax highlighting
- Callouts, toggles, dividers

**Notion Structure Builder:**
- Auto-create folder hierarchy
- Build databases with proper schemas
- Set up permissions per department

**Validation Tools:**
- Check frontmatter completeness
- Verify Notion formatting rules
- Detect broken cross-references

---

## Support

**Infrastructure questions:**
- Slack: #ai-workspace
- Michael Chauliac (AI Lead)
- Pierre Merzeau (Head of Market Data & MOBO)
- Ali Ansar (Quantitative Researcher)
- Olivier Chau (Chief Product & Technology Officer)

**Copilot content questions:**
- See specific copilot README (in `Main/` folders)
- Contact copilot owner

---

## Changelog

**2025-11-13:** Initial release
- Basic markdown → Notion sync
- Frontmatter → properties mapping
- Team-ready config approach
- Comprehensive documentation
- Security best practices

