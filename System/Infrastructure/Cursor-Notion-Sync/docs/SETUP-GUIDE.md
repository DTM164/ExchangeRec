# Setup Guide: Clean Start

## Step 1: Clean Notion (DO THIS FIRST)
1. Go to your Notion workspace
2. Delete/archive ALL test pages we created
3. Start with empty "XBTO AI HQ" page

## Step 2: Find Parent Page ID

Your existing CS copilot is under:
`02_CustomGPT-Files-...` folder

We need that folder's page ID.

**Get it by:**
1. Open that page in Notion
2. Look at URL: `https://notion.so/.../{PAGE_ID}?...`
3. Copy the long ID (32 characters with dashes)

## Step 3: Configure

Edit `copilot_config.json`:
```json
{
  "CS-Client-Servicing-Copilot": {
    "notion_parent_id": "PASTE_ID_HERE",
    "folders_to_sync": [
      "02_CustomGPT-Files-and-Instructions"
    ]
  }
}
```

## Step 4: Check Your Filenames

Make sure your CS copilot files have clean, systematic names:
- `Instructions_CS-Client-Servicing.md`
- `Knowledge_CS-Master-Retrieval.md`
- etc.

Use _ and - exactly as you want them in Notion.

## Step 5: Dry Run

```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/System/Cursor-Notion-Sync"
python3 sync_copilot.py "CS-Client-Servicing-Copilot"
```

Shows what WOULD happen (no changes).

## Step 6: Execute

```bash
python3 sync_copilot.py "CS-Client-Servicing-Copilot" --execute
```

Actually syncs the files.

---

## What It Does

✅ Creates pages with proper formatting (headers, lists)
✅ Uses exact Cursor filenames as titles
✅ Updates existing pages (no duplicates)
✅ Archives deleted files





