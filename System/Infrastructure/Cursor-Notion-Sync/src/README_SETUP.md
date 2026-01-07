# Setup Script - Ready to Run

## ✅ Status Check

**Python Libraries:** ✅ Installed
**Setup Script:** ✅ Ready
**Credentials File:** ⏳ Need to create

## Next Steps

### 1. Get Google Credentials (5 minutes)

**Option A: Quick Links**
- Enable Calendar API: https://console.cloud.google.com/apis/library/calendar-json.googleapis.com
- Enable Gmail API: https://console.cloud.google.com/apis/library/gmail.googleapis.com
- Create Credentials: https://console.cloud.google.com/apis/credentials

**Option B: Step-by-Step**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select or create a project
3. Enable APIs:
   - Search "Google Calendar API" → Enable
   - Search "Gmail API" → Enable
4. Create OAuth credentials:
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"
   - Configure consent screen (if first time):
     - User Type: External
     - App name: "Next Actions Assistant"
     - Add scopes:
       - `https://www.googleapis.com/auth/calendar`
       - `https://www.googleapis.com/auth/gmail`
   - Create OAuth client ID:
     - Application type: **Desktop app**
     - Name: "Next Actions"
   - Download JSON file
5. Save file as: `config/google_credentials.json`

### 2. Run Setup Script

Once credentials file is in place:

```bash
cd System/Infrastructure/Cursor-Notion-Sync/src
python3 setup_all_accounts.py
```

The script will:
- Open browser 6 times
- Ask you to sign in to each account (harper, personal, xbto)
- Grant calendar and email access
- Save tokens automatically

**Time:** ~5-10 minutes

## What You'll Authenticate

1. **mc@harper.so** - Calendar access
2. **mc@harper.so** - Gmail access
3. **michael.chauliac@gmail.com** - Calendar access
4. **michael.chauliac@gmail.com** - Gmail access
5. **mc@xbto.com** - Calendar access
6. **mc@xbto.com** - Gmail access

## After Setup

Once complete, you'll have:
- ✅ Full calendar access (read, write, edit, delete) for all 3 accounts
- ✅ Full email access (read, send, reply, delete) for all 3 accounts
- ✅ Ready for tomorrow's Next Actions session

## Need Help?

See detailed guides:
- `config/MULTI_ACCOUNT_SETUP.md` - Complete setup guide
- `config/QUICK_SETUP_CHECKLIST.md` - Quick checklist

