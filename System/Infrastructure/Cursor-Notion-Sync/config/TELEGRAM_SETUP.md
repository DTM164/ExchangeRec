# Telegram Bot Setup for EA

**Purpose:** Connect EA (Executive Assistant) to Telegram for mobile access to GTD workflow, tasks, calendar, and briefs.

---

## Step 1: Create Telegram Bot

1. **Open Telegram** and search for `@BotFather`
2. **Start a chat** with BotFather
3. **Send command:** `/newbot`
4. **Follow prompts:**
   - Choose a name: `EA Executive Assistant` (or your preferred name)
   - Choose a username: `YourEA_Bot` (must end in `_bot` or `Bot`)
5. **Save the token:** BotFather will give you a token like `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`
   - **Keep this token secure** - you'll need it in Step 2

---

## Step 2: Configure Bot Token

1. **Create config file:**
   ```bash
   cd "/Users/mcxbto/Documents/XBTO Copilots/System/Infrastructure/Cursor-Notion-Sync/config"
   ```

2. **Create `telegram_config.json`:**
   ```json
   {
     "bot_token": "YOUR_BOT_TOKEN_HERE",
     "allowed_user_ids": []
   }
   ```

3. **Replace `YOUR_BOT_TOKEN_HERE`** with the token from BotFather

4. **Optional - Restrict Access:**
   - To restrict bot to only your Telegram account:
   - Send `/start` to your bot in Telegram
   - Get your user ID (you can use a bot like `@userinfobot` to find it)
   - Add your user ID to `allowed_user_ids` array:
     ```json
     {
       "bot_token": "YOUR_BOT_TOKEN_HERE",
       "allowed_user_ids": [123456789]
     }
     ```
   - If `allowed_user_ids` is empty `[]`, anyone can use the bot

---

## Step 3: Install Python Dependencies

```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/System/Infrastructure/Cursor-Notion-Sync/src"
pip3 install python-telegram-bot
```

**Note:** If you get permission errors, use:
```bash
pip3 install --user python-telegram-bot
```

---

## Step 4: Test the Bot

1. **Start the bot:**
   ```bash
   cd "/Users/mcxbto/Documents/XBTO Copilots/System/Infrastructure/Cursor-Notion-Sync/src"
   python3 telegram_bot.py
   ```

2. **In Telegram:**
   - Search for your bot (the username you chose)
   - Send `/start` to begin
   - Try `/help` to see all commands
   - Try `/brief` to get a daily brief

3. **If it works:** You should see responses from EA!

---

## Step 5: Run Bot in Background (Optional)

To keep the bot running continuously, you can:

**Option A: Use `nohup` (simple)**
```bash
cd "/Users/mcxbto/Documents/XBTO Copilots/System/Infrastructure/Cursor-Notion-Sync/src"
nohup python3 telegram_bot.py > telegram_bot.log 2>&1 &
```

**Option B: Use `screen` or `tmux` (better for monitoring)**
```bash
screen -S ea_telegram
cd "/Users/mcxbto/Documents/XBTO Copilots/System/Infrastructure/Cursor-Notion-Sync/src"
python3 telegram_bot.py
# Press Ctrl+A then D to detach
# Use `screen -r ea_telegram` to reattach
```

**Option C: Create a launchd service (macOS - runs on startup)**
- Create `~/Library/LaunchAgents/com.xbto.ea.telegram.plist`
- Configure to run on login/startup

---

## Available Commands

**Organization & Focus:**
- `/brief` - Daily brief (Top 3 targets, calendar, tasks)
- `/tasks` - List open tasks by category
- `/add <task>` - Add a new task
- `/capture <text>` - Quick GTD inbox capture

**Calendar:**
- `/calendar` - Show today's calendar

**Help:**
- `/start` - Start the bot
- `/help` - Show all commands

---

## Example Usage

```
You: /brief
EA: 📅 Daily Brief - Thursday, December 12
    🎯 Top 3 Targets:
    1. Review Q4 strategy deck
    2. Meeting with John at 2pm
    3. Send proposal to client
    
    📆 Today's Calendar:
    • 14:00 - Meeting with John
    • 16:00 - Team standup
    
    ⚡ Quick Wins:
    • Reply to vendor email
    • Update project status

You: /add Review deck --category Harper --priority High --due 2025-12-15
EA: ✅ Task added: Review deck
    Category: Harper
    Priority: High
    Due: 2025-12-15

You: /capture Meeting with Sarah tomorrow at 3pm
EA: 📥 Captured: Meeting with Sarah tomorrow at 3pm
    Added to inbox. Process during your next review.
```

---

## Troubleshooting

**Bot not responding:**
- Check if bot is running: `ps aux | grep telegram_bot`
- Check logs: `tail -f telegram_bot.log` (if using nohup)
- Verify token is correct in `telegram_config.json`

**"Module not found" error:**
- Install dependencies: `pip3 install python-telegram-bot`

**"Notion API error":**
- Verify Notion integration is set up (see `manage_next_actions.py` setup)
- Check database is shared with integration

**"Calendar API error":**
- Verify Google Calendar API is set up (see `calendar_api.py` setup)
- Check OAuth tokens are valid

---

## Security Notes

- **Never commit `telegram_config.json`** to git (it contains your bot token)
- **Restrict access** using `allowed_user_ids` if bot is public
- **Keep token secure** - anyone with token can control your bot

---

## Next Steps

Once basic integration works:
1. Test all commands
2. Add more features (email drafts, meeting scheduling, etc.)
3. Set up background service for 24/7 operation
4. Customize responses and workflows

---

**Last Updated:** 2025-12-12

