---
Type: HANDOFF
Purpose: Complete setup instructions for Dan Peterson to clone and access XBTO AI Workspace
Date: 2025-01-07
Status: Ready for Use
---

**XBTO AI Workspace Setup Guide**

**For:** Dan Peterson (Head of FinOps)  
**Prepared by:** Michael Chauliac  
**Date:** January 7, 2025

---

# Quick Start

**Repository:** https://github.com/XBTOAI/xbto-ai-workspace.git  
**Access:** Private repository (requires XBTOAI organization access)

---

## Step 1: Clone the Repository

### Prerequisites

- **Git** installed on your machine
- **GitHub access** to XBTOAI organization
- **Cursor IDE** (recommended) or any code editor

### Clone Command

```bash
cd ~/Documents  # or your preferred location
git clone https://github.com/XBTOAI/xbto-ai-workspace.git
cd xbto-ai-workspace
```

### Verify Clone

```bash
# Check repository status
git status

# Verify files are present
ls -la
```

**Expected:** You should see folders like `XBTO AI/`, `System/`, etc.

---

## Step 2: Configure Git (Workspace-Specific)

**Important:** This workspace uses XBTO email for commits.

```bash
cd ~/Documents/xbto-ai-workspace

# Set workspace-specific Git config
git config user.email "dan.peterson@xbto.com"
git config user.name "Dan Peterson"

# Verify configuration
git config user.email
git config user.name
```

**Note:** This only affects this workspace. Your global Git config remains unchanged.

---

## Step 2.5: Set Up Git Authentication (Required for Push/Pull)

**Why:** GitHub requires authentication to push/pull code. You need to connect your Git account to GitHub.

### Option A: Personal Access Token (Recommended - Simplest)

**Step 1: Create Personal Access Token**

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Name: "XBTO AI Workspace - Cursor Git Access"
4. Expiration: 1 year (or your preference)
5. Scopes: Check `repo` (full control of private repositories)
6. Click "Generate token"
7. **Copy the token immediately** (starts with `ghp_...`) - you won't see it again!

**Step 2: Configure Git Credential Helper**

```bash
# Configure Git to store credentials securely
git config --global credential.helper osxkeychain  # macOS
# OR
git config --global credential.helper wincred      # Windows
```

**Step 3: Test Authentication**

```bash
cd ~/Documents/xbto-ai-workspace

# Try to fetch (will prompt for credentials)
git fetch origin
```

When prompted:
- **Username:** Your GitHub username (or `XBTOAI` if that's your account)
- **Password:** Paste your Personal Access Token (NOT your GitHub password)

**Step 4: Verify Authentication**

```bash
# Try a simple operation that requires auth
git pull origin main
```

If successful, your token is saved securely in macOS Keychain (or Windows Credential Manager) and you won't need to enter it again.

### Option B: SSH Keys (Alternative - More Secure)

**Step 1: Generate SSH Key**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "dan.peterson@xbto.com"

# Press Enter to accept default location (~/.ssh/id_ed25519)
# Enter a passphrase (optional but recommended)
```

**Step 2: Add SSH Key to GitHub**

1. Copy your public key:
   ```bash
   cat ~/.ssh/id_ed25519.pub
   # Copy the entire output
   ```

2. Go to: https://github.com/settings/keys
3. Click "New SSH key"
4. Title: "XBTO AI Workspace - Cursor"
5. Paste your public key
6. Click "Add SSH key"

**Step 3: Update Remote URL to Use SSH**

```bash
cd ~/Documents/xbto-ai-workspace
git remote set-url origin git@github.com:XBTOAI/xbto-ai-workspace.git
```

**Step 4: Test SSH Connection**

```bash
ssh -T git@github.com
```

You should see: "Hi XBTOAI! You've successfully authenticated..."

---

### How Cursor Uses Git Authentication

**Important:** Cursor uses your system's Git configuration and credential storage:

- **Git config:** Cursor reads your Git config (user.email, user.name)
- **Credential helper:** Cursor uses the same credential helper (osxkeychain/wincred)
- **Authentication:** When you push/pull in Cursor, it uses your saved credentials

**To verify in Cursor:**

1. Open Source Control panel (Cmd+Shift+G)
2. Make a small change (add a comment to a file)
3. Stage and commit the change
4. Click "..." → "Push"
5. If authentication works, push succeeds. If not, you'll be prompted for credentials.

**Troubleshooting:**

- **"Authentication failed"** → Check your Personal Access Token is valid and has `repo` scope
- **"Repository not found"** → Verify you have access to XBTOAI organization
- **"Permission denied"** → Check your GitHub account has access to the repository

---

## Step 3: Set Up Cursor IDE (Recommended)

### Install Cursor

1. Download Cursor: https://cursor.sh/
2. Install following standard macOS/Windows installation steps
3. Sign in with your XBTO account (or create one if needed)

### Open Workspace in Cursor

1. Open Cursor
2. File → Open Folder
3. Select: `~/Documents/xbto-ai-workspace`
4. Cursor will automatically load workspace settings and rules

### Verify Cursor Setup

- Check bottom-right corner: Should show your XBTO account
- Check `.cursor/rules/` folder: Should contain rule files
- Check workspace settings: Should be configured for XBTO AI Workspace

### How Cursor Account and Git Account Work Together

**Important distinction:**

- **Cursor Account** (`michael.chauliac@xbto.com` or `dan.peterson@xbto.com`):
  - Used for AI token usage and billing
  - Shown in bottom-right corner of Cursor
  - Managed in Cursor Settings → Account
  - **This determines which account pays for AI usage**

- **Git Account** (configured in Step 2):
  - Used for Git commits (author name/email)
  - Configured via `git config user.email` and `git config user.name`
  - **This determines who authored the commits**

**They are separate:**
- Your Cursor account can be `dan.peterson@xbto.com` (for AI billing)
- Your Git config can be `dan.peterson@xbto.com` (for commit attribution)
- Both should use your XBTO email for this workspace

**To verify both are correct:**

1. **Check Cursor account:**
   - Look at bottom-right corner → Should show `dan.peterson@xbto.com`
   - Or: Cursor Settings → Check account shown at top of sidebar

2. **Check Git config:**
   ```bash
   cd ~/Documents/xbto-ai-workspace
   git config user.email  # Should show: dan.peterson@xbto.com
   git config user.name    # Should show: Dan Peterson
   ```

**If Cursor shows wrong account:**
- Sign out: Cmd+Shift+P → "Sign Out"
- Sign in: Cmd+Shift+P → "Sign In" → Use `dan.peterson@xbto.com`

---

## Step 4: Notion Sync Setup (Optional)

**Note:** Notion sync requires Notion API token. Only set up if you need to sync files to Notion.

### Prerequisites

- Notion account with access to XBTO AI HQ workspace
- Notion integration token (get from Michael or create your own)

### Setup Steps

1. **Copy template config:**
   ```bash
   cd System/Infrastructure/Cursor-Notion-Sync/config
   cp notion_config.template.json xbto_notion_config.json
   ```

2. **Get Notion API Token:**
   - Go to: https://www.notion.so/my-integrations
   - Find or create "Cursor" integration
   - Copy Internal Integration Token (starts with `secret_...`)

3. **Edit config file:**
   - Open `xbto_notion_config.json`
   - Replace `YOUR_NOTION_INTEGRATION_TOKEN_HERE` with your token
   - Save file

4. **Share Notion page with integration:**
   - Go to Notion → XBTO AI HQ page
   - Click "Share" → "Invite"
   - Select "Cursor" integration
   - Click "Invite"

5. **Test connection:**
   ```bash
   cd System/Infrastructure/Cursor-Notion-Sync/src
   python3 cursor_to_notion_sync.py --config ../config/xbto_notion_config.json --dry-run
   ```

**Important:** `xbto_notion_config.json` is gitignored and will never be committed. Each team member has their own config file.

---

## Step 5: Python Dependencies (If Using Notion Sync)

**Only needed if you plan to use Notion sync scripts.**

```bash
# Install Python dependencies
pip3 install requests

# Verify installation
python3 --version
pip3 list | grep requests
```

---

## Step 6: Verify Setup

### Checklist

- [ ] Repository cloned successfully
- [ ] Git configured with XBTO email (workspace-specific)
- [ ] Cursor IDE installed and workspace opened
- [ ] Cursor account shows XBTO account (`michael.chauliac@xbto.com`)
- [ ] Files visible in workspace (XBTO AI/, System/, etc.)
- [ ] Notion sync configured (if needed)

---

## Workspace Structure

**Key Folders:**

- `XBTO AI/` - XBTO AI brand workspace
  - `0_Inputs/` - Temporary input files
  - `1_Knowledge-Base/` - Knowledge files (KNW_*.md)
  - `2_Assistants-and-Workflows/` - Assistant Instructions and PRDs
  - `3_Strategy/` - Strategy documents
- `System/` - System-level infrastructure and playbooks
  - `Infrastructure/` - Sync scripts, integrations
  - `Playbooks/` - Operational procedures
  - `References/` - Reference documents
  - `Templates/` - Document templates

**Important Files:**

- `.gitignore` - Excludes sensitive config files (Notion tokens, etc.)
- `.cursor/rules/` - Cursor AI rules (automatically applied)
- `System/Infrastructure/Cursor-Notion-Sync/` - Notion sync scripts

---

## Security Notes

**Sensitive Files (Gitignored):**

- `System/Infrastructure/Cursor-Notion-Sync/config/*.json` - Contains Notion API tokens
- `System/Infrastructure/Cursor-Notion-Sync/config/Archive/*.json` - Archived configs
- Template files (`*.template.json`) ARE committed (safe, no tokens)

**Never commit:**
- Any `*_notion_config.json` files (except templates)
- Any files containing API tokens or credentials
- Personal access tokens or secrets

---

## Getting Help

**Questions or Issues:**

- **Git/Repository:** Contact Michael Chauliac (michael.chauliac@xbto.com)
- **Cursor Setup:** Check Cursor documentation or contact Michael
- **Notion Sync:** See `System/Infrastructure/Cursor-Notion-Sync/docs/README-SYNC-SETUP.md`
- **Workspace Structure:** See `.cursor/rules/AUTO_file-management.mdc` for folder structure rules

---

## Next Steps

1. **Explore the workspace** - Familiarize yourself with folder structure
2. **Review Cursor rules** - Check `.cursor/rules/` for workspace conventions
3. **Set up Notion sync** (if needed) - Follow Step 4 above
4. **Start working** - Create files, make changes, commit to Git

**Welcome to the XBTO AI Workspace!**

---

**Last Updated:** January 7, 2025  
**Repository:** https://github.com/XBTOAI/xbto-ai-workspace.git

