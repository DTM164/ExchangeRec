# Quick Start: Cursor → Notion Sync

**Time to complete:** 2 minutes

---

## Step 1: Add Your Token

1. Open `notion_config.json` in Cursor
2. Find this line:
   ```json
   "notion_api_token": "YOUR_NOTION_INTEGRATION_TOKEN_HERE",
   ```
3. Replace `YOUR_NOTION_INTEGRATION_TOKEN_HERE` with your actual Notion token
4. Save the file (⌘S)

**Your token is in:** https://www.notion.so/my-integrations (click "Cursor" → copy token)

---

## Step 2: Test the Connection

Open terminal in Cursor (`` Ctrl+` ``) and run:

```bash
cd "System/Cursor-Notion-Sync"
python3 cursor_to_notion_sync.py --dry-run
```

**Expected output:**
```
✓ Connected as: [Your Name]
✓ Access confirmed to: XBTO AI HQ
ℹ Found X markdown files in sync scope
```

**If you see errors,** check README-SYNC-SETUP.md for troubleshooting.

---

## Step 3: Sync Your Files

```bash
cd "System/Cursor-Notion-Sync"
python3 cursor_to_notion_sync.py
```

This will:
1. Show you what will sync
2. Ask for confirmation
3. Sync to Notion

**Done!** View your synced docs at: https://www.notion.so/xbto/XBTO-AI-HQ-2a69a0d59e498004862edfe56a9ae749

---

## Daily Usage

**Sync all files:**
```bash
cd "System/Cursor-Notion-Sync"
python3 cursor_to_notion_sync.py
```

**Preview only (no changes):**
```bash
cd "System/Cursor-Notion-Sync"
python3 cursor_to_notion_sync.py --dry-run
```

---

## Share with Team

**Pierre or Ali setting up?**

1. They clone the repo
2. Run: `cp notion_config.template.json notion_config.json`
3. Add their token to `notion_config.json`
4. Run: `python3 cursor_to_notion_sync.py --dry-run`

**Full guide:** See `README-SYNC-SETUP.md`

---

## Security Note

✅ `notion_config.json` is gitignored (never committed)  
✅ Each team member uses their own token  
✅ Tokens are never shared in chat or committed to git

---

**Questions?** See `README-SYNC-SETUP.md` or ask in #ai-workspace Slack.

