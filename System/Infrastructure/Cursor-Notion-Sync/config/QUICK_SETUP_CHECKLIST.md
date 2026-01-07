# Quick Setup Checklist - Google Calendar & Email Access

## ✅ Pre-Flight Checklist

Before running the setup script, you need:

### 1. Google Cloud Console Setup (5 minutes)

**Step 1: Enable APIs**
- [ ] Go to: https://console.cloud.google.com/apis/library
- [ ] Search "Google Calendar API" → Click → Enable
- [ ] Search "Gmail API" → Click → Enable

**Step 2: Create OAuth Credentials**
- [ ] Go to: https://console.cloud.google.com/apis/credentials
- [ ] Click "Create Credentials" → "OAuth client ID"
- [ ] If prompted, configure OAuth consent screen:
  - User Type: External (or Internal if Google Workspace)
  - App name: "Next Actions Assistant"
  - Scopes: Add both:
    - `https://www.googleapis.com/auth/calendar`
    - `https://www.googleapis.com/auth/gmail`
  - Save and continue
- [ ] Create OAuth client ID:
  - Application type: **Desktop app**
  - Name: "Next Actions"
  - Click "Create"
- [ ] Download the JSON file
- [ ] Save as: `System/Infrastructure/Cursor-Notion-Sync/config/google_credentials.json`

**Step 3: Verify File Location**
```bash
# Check file exists
ls -la System/Infrastructure/Cursor-Notion-Sync/config/google_credentials.json
```

### 2. Python Libraries (Already installed ✅)

```bash
pip3 install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

### 3. Run Setup Script

Once credentials file is in place:

```bash
cd System/Infrastructure/Cursor-Notion-Sync/src
python3 setup_all_accounts.py
```

## What Happens During Setup

The script will:
1. Open your browser 6 times (once for each account × service)
2. Ask you to sign in to:
   - mc@harper.so (Calendar)
   - mc@harper.so (Gmail)
   - michael.chauliac@gmail.com (Calendar)
   - michael.chauliac@gmail.com (Gmail)
   - mc@xbto.com (Calendar)
   - mc@xbto.com (Gmail)
3. Grant permissions for each
4. Save tokens automatically

**Time required:** ~5-10 minutes (mostly clicking through browser prompts)

## Troubleshooting

**"Credentials file not found"**
- Make sure you downloaded the JSON from Google Cloud Console
- Verify it's saved as: `config/google_credentials.json`
- Check the file path is correct

**"Module not found"**
- Run: `pip3 install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client`

**"Access denied"**
- Check OAuth consent screen includes both Calendar and Gmail scopes
- Make sure you granted all permissions during authentication

## Ready to Go?

Once you have `google_credentials.json` in place, run:
```bash
python3 System/Infrastructure/Cursor-Notion-Sync/src/setup_all_accounts.py
```

