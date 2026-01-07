# Cursor → Notion Sync Setup Guide

**Purpose:** Sync markdown files from Cursor workspace to Notion XBTO AI HQ automatically.

**Team:** Michael Chauliac, Pierre, Ali (or any future team member)

---

## First-Time Setup (5 Minutes)

### Step 1: Install Python Dependencies

```bash
# From the XBTO Copilots directory
pip install requests
```

*That's it! The script only needs the `requests` library.*

---

### Step 2: Create Your Config File

```bash
# Copy the template
cp notion_config.template.json notion_config.json
```

---

### Step 3: Add Your Notion Token

1. Go to: https://www.notion.so/my-integrations
2. Find the **"Cursor"** integration (or create one if it doesn't exist)
3. Copy the **Internal Integration Token** (starts with `secret_...`)
4. Open `notion_config.json` in your editor
5. Replace `YOUR_NOTION_INTEGRATION_TOKEN_HERE` with your actual token
6. Save the file

**Important:** `notion_config.json` is gitignored and will NEVER be committed. Your token is safe.

---

### Step 4: Share Notion Page with Integration

1. Go to Notion → XBTO AI HQ page: https://www.notion.so/xbto/XBTO-AI-HQ-2a69a0d59e498004862edfe56a9ae749
2. Click **"Share"** (top right)
3. Click **"Invite"**
4. Select **"Cursor"** integration
5. Click **"Invite"**

*This gives the script permission to read/write to XBTO AI HQ.*

---

### Step 5: Test the Connection

```bash
python cursor_to_notion_sync.py --dry-run
```

**Expected output:**
```
============================================================
Cursor → Notion Sync
============================================================

ℹ Testing Notion API connection...
✓ Connected as: [Your Name]
✓ Access confirmed to: XBTO AI HQ

ℹ Found X markdown files in sync scope

Files to sync:
  1. Main/10_Spoke_BD-and-Client-Services/BD-Trainee-Copilot/01_Product-Docs/01_Initial-Brief.md
  2. Main/10_Spoke_BD-and-Client-Services/BD-Trainee-Copilot/01_Product-Docs/02_PRD.md
  ... and more

[DRY RUN] Would sync: Initial Brief
[DRY RUN] Would sync: PRD
...
```

**If you see errors:**
- `notion_config.json not found` → Run Step 2
- `API connection failed` → Check your token in Step 3
- `Cannot access XBTO AI HQ page` → Complete Step 4

---

## Daily Usage

### Sync All Files

```bash
python cursor_to_notion_sync.py
```

This will:
1. Find all markdown files in `Main/` folders
2. Show you a preview of what will sync
3. Ask for confirmation
4. Sync to Notion

---

### Dry Run (Preview Only)

```bash
python cursor_to_notion_sync.py --dry-run
```

Shows what would sync without making changes.

---

## What Gets Synced?

**Included:**
- All `.md` files in:
  - `Main/00_Hub_Company-Wide/`
  - `Main/10_Spoke_BD-and-Client-Services/`
  - `Main/12_Spoke_Marketing/`

**Excluded:**
- `Working-Files/` folders
- `Z_Inputs/` folders
- `.DS_Store` files
- Python cache files

*You can adjust this in `notion_config.json` → `sync_settings` → `sync_scope` and `exclude_patterns`.*

---

## How It Works

### Markdown → Notion Mapping

**Frontmatter (top of markdown files):**
```markdown
**File type:** Product Documentation  
**Source type:** Initial Brief  
**Last updated:** November 12, 2025  
**Owner:** Karl Naim (CCO)
```

**Becomes Notion Properties:**
- File Type → Select property
- Source Type → Select property
- Last Updated → Date property
- Owner → Text property

**Markdown Content:**
- `## Heading` → Notion Heading 2
- `### Subheading` → Notion Heading 3
- `- Bullet` → Notion Bulleted List
- Paragraphs → Notion Paragraph blocks

---

## Team Collaboration

### Each Team Member:

1. **Pierre clones the repo:**
   ```bash
   git clone [repo-url]
   cd XBTO\ Copilots
   ```

2. **Pierre runs setup:**
   ```bash
   cp notion_config.template.json notion_config.json
   # Add his token to notion_config.json
   pip install requests
   ```

3. **Pierre syncs:**
   ```bash
   python cursor_to_notion_sync.py
   ```

**Same process for Ali or any future team member.**

---

## Troubleshooting

### "notion_config.json not found"

**Fix:**
```bash
cp notion_config.template.json notion_config.json
# Then add your token
```

---

### "Please add your Notion API token"

**Fix:**
1. Open `notion_config.json`
2. Replace `YOUR_NOTION_INTEGRATION_TOKEN_HERE` with your actual token
3. Save

---

### "Cannot access XBTO AI HQ page"

**Fix:**
1. Go to Notion → XBTO AI HQ page
2. Click "Share" → "Invite" → Select "Cursor" integration
3. Click "Invite"

---

### "API connection failed: 401"

**Fix:** Your token is invalid or expired.
1. Go to https://www.notion.so/my-integrations
2. Find "Cursor" integration
3. Click "Show" to reveal token
4. Copy the token (starts with `secret_...`)
5. Update `notion_config.json` with new token

---

## Security Best Practices

✅ **NEVER commit `notion_config.json`** (it's gitignored)  
✅ **NEVER share your token in chat/email** (each person gets their own)  
✅ **Rotate tokens quarterly** (Notion integrations settings)  
✅ **Revoke tokens immediately if compromised** (Notion integrations settings)

---

## Advanced Configuration

### Change Sync Scope

Edit `notion_config.json`:

```json
"sync_scope": [
  "Main/00_Hub_Company-Wide/",
  "Main/10_Spoke_BD-and-Client-Services/",
  "Main/12_Spoke_Marketing/",
  "Main/13_Spoke_New-Department/"  ← Add new folders here
]
```

---

### Exclude Additional Patterns

Edit `notion_config.json`:

```json
"exclude_patterns": [
  "**/Working-Files/**",
  "**/Z_Inputs/**",
  "**/DRAFT_*",  ← Add new patterns here
  "**/*.CONFLICT.md"
]
```

---

## Support

**Questions?** Ask in #ai-workspace Slack channel or contact:
- Michael Chauliac (builder)
- Pierre (engineer)
- Ali (engineer)

---

## Changelog

**2025-11-13:** Initial release
- Basic markdown → Notion sync
- Frontmatter → Notion properties mapping
- Team-ready config file approach

