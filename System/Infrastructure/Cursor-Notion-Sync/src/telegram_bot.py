#!/usr/bin/env python3
"""
EA Telegram Bot
Telegram integration for EA (Executive Assistant) - GTD workflow, tasks, calendar, email

Usage:
    python telegram_bot.py

Commands:
    /start - Start the bot
    /help - Show available commands
    /brief - Daily brief (Top 3 targets, calendar, tasks)
    /tasks - List open tasks
    /add <task> - Add a new task
    /calendar - Show today's calendar
    /capture <text> - Capture task/note (GTD inbox)
"""

import json
import logging
import asyncio
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Import existing APIs
import sys
sys.path.append(str(Path(__file__).parent))

from manage_next_actions import (
    create_task, query_tasks, format_database_id,
    NEXT_ACTIONS_DB_ID, load_config
)
from calendar_api import get_calendar_service, get_events
from gmail_api import get_gmail_service, create_draft_reply, search_messages

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load Telegram bot token from config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "telegram_config.json"

def load_telegram_config():
    """Load Telegram bot token from config file."""
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"Telegram config not found at {CONFIG_PATH}\n"
            "See TELEGRAM_SETUP.md for setup instructions"
        )
    
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)
    
    token = config.get('bot_token')
    if not token:
        raise ValueError("bot_token not found in telegram_config.json")
    
    return token

# Load allowed user IDs (optional - for security)
def get_allowed_users():
    """Get list of allowed Telegram user IDs."""
    if not CONFIG_PATH.exists():
        return None
    
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)
    
    return config.get('allowed_user_ids', None)

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command."""
    welcome = """👋 Hello! I'm EA (Executive Assistant).

I help you stay organized and focused using the GTD framework.

**Available Commands:**
/brief - Daily brief (Top 3 targets, calendar, tasks)
/tasks - List open tasks
/add <task> - Add a new task
/calendar - Show today's calendar
/capture <text> - Capture task/note (GTD inbox)
/help - Show all commands

**Quick Examples:**
/add Review Q4 strategy deck
/capture Meeting with John tomorrow at 2pm
/brief

Let's get things done! 🚀"""
    
    await update.message.reply_text(welcome)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command."""
    help_text = """📋 **EA Commands:**

**Organization & Focus:**
/brief - Daily brief (Top 3 targets, calendar, tasks)
/tasks - List open tasks by category
/add <task> - Add a new task (GTD capture)
/capture <text> - Quick capture (will clarify later)

**Calendar:**
/calendar - Show today's calendar
/free - Find free time slots

**Tasks:**
/add <task> - Add task (use --category, --priority, --due)
/tasks [category] - List tasks (filter by category)
/done <task_id> - Mark task as done

**GTD Workflow:**
/capture - Quick inbox capture
/clarify - Process inbox items
/review - Weekly review checklist

Type /start to begin!"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def brief_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /brief command - Daily brief."""
    try:
        # Get today's date
        today = datetime.now()
        today_str = today.strftime("%Y-%m-%d")
        
        # Get tasks from Notion
        token = load_config()
        all_tasks = query_tasks(token, done=False)
        
        # Format tasks for display
        tasks = []
        for task in all_tasks:
            task_dict = {
                'task': task.get('properties', {}).get('Task', {}).get('title', [{}])[0].get('plain_text', 'N/A'),
                'priority': task.get('properties', {}).get('Priority', {}).get('select', {}).get('name', ''),
                'due': task.get('properties', {}).get('Due', {}).get('date', {}).get('start', ''),
                'category': task.get('properties', {}).get('Category', {}).get('select', {}).get('name', '')
            }
            tasks.append(task_dict)
        
        # Filter high priority + due today
        high_priority_today = [
            t for t in tasks 
            if t.get('priority') == 'High' and t.get('due', '').startswith(today_str)
        ]
        
        # Get today's calendar
        try:
            calendar_service = get_calendar_service(account='harper')
            events = get_events(
                calendar_service,
                time_min=today,
                time_max=today + timedelta(days=1),
                max_results=10
            )
        except Exception as e:
            logger.warning(f"Could not fetch calendar: {e}")
            events = []
        
        # Build brief
        brief = f"📅 **Daily Brief - {today.strftime('%A, %B %d')}**\n\n"
        
        # Top 3 Targets
        brief += "🎯 **Top 3 Targets:**\n"
        if high_priority_today[:3]:
            for i, task in enumerate(high_priority_today[:3], 1):
                brief += f"{i}. {task.get('task', 'N/A')}\n"
        else:
            brief += "No high-priority tasks due today.\n"
        brief += "\n"
        
        # Today's Calendar
        brief += "📆 **Today's Calendar:**\n"
        if events:
            for event in events[:5]:
                start = event.get('start', {}).get('dateTime', event.get('start', {}).get('date', ''))
                summary = event.get('summary', 'No title')
                brief += f"• {start[:16] if 'T' in start else start} - {summary}\n"
        else:
            brief += "No meetings scheduled.\n"
        brief += "\n"
        
        # Quick Wins (< 15 min)
        brief += "⚡ **Quick Wins (< 15 min):**\n"
        quick_tasks = [t for t in tasks if t.get('priority') == 'Low'][:3]
        if quick_tasks:
            for task in quick_tasks:
                brief += f"• {task.get('task', 'N/A')}\n"
        else:
            brief += "No quick wins available.\n"
        
        await update.message.reply_text(brief, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Error generating brief: {e}")
        await update.message.reply_text(f"❌ Error generating brief: {e}")

async def tasks_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /tasks command - List open tasks."""
    try:
        token = load_config()
        all_tasks = query_tasks(token, done=False)
        
        # Format tasks for display
        tasks = []
        for task in all_tasks:
            task_dict = {
                'task': task.get('properties', {}).get('Task', {}).get('title', [{}])[0].get('plain_text', 'N/A'),
                'priority': task.get('properties', {}).get('Priority', {}).get('select', {}).get('name', ''),
                'due': task.get('properties', {}).get('Due', {}).get('date', {}).get('start', ''),
                'category': task.get('properties', {}).get('Category', {}).get('select', {}).get('name', '')
            }
            tasks.append(task_dict)
        
        if not tasks:
            await update.message.reply_text("✅ No open tasks! You're all caught up.")
            return
        
        # Group by category
        by_category = {}
        for task in tasks:
            category = task.get('category', 'Uncategorized')
            if category not in by_category:
                by_category[category] = []
            by_category[category].append(task)
        
        # Build response
        response = "📋 **Open Tasks:**\n\n"
        
        # Focus order: Harper > XBTO > Superkind > Personal
        focus_order = ['Harper', 'XBTO', 'Superkind', 'Personal']
        for category in focus_order:
            if category in by_category:
                response += f"**{category}:**\n"
                for task in by_category[category][:5]:  # Limit to 5 per category
                    priority = task.get('priority', '')
                    due = task.get('due', '')
                    task_name = task.get('task', 'N/A')
                    response += f"• {task_name}"
                    if priority:
                        response += f" [{priority}]"
                    if due:
                        response += f" (due: {due})"
                    response += "\n"
                if len(by_category[category]) > 5:
                    response += f"... and {len(by_category[category]) - 5} more\n"
                response += "\n"
        
        # Other categories
        for category, task_list in by_category.items():
            if category not in focus_order:
                response += f"**{category}:**\n"
                for task in task_list[:3]:
                    response += f"• {task.get('task', 'N/A')}\n"
                response += "\n"
        
        await update.message.reply_text(response, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Error listing tasks: {e}")
        await update.message.reply_text(f"❌ Error listing tasks: {e}")

async def add_task_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /add command - Add a new task."""
    try:
        # Parse command: /add <task> [--category X] [--priority Y] [--due Z]
        args = context.args
        if not args:
            await update.message.reply_text(
                "Usage: /add <task> [--category X] [--priority Y] [--due YYYY-MM-DD]\n\n"
                "Example: /add Review deck --category Harper --priority High --due 2025-12-15"
            )
            return
        
        # Parse task name and options
        task_parts = []
        category = None
        priority = None
        due = None
        
        i = 0
        while i < len(args):
            if args[i] == '--category' and i + 1 < len(args):
                category = args[i + 1]
                i += 2
            elif args[i] == '--priority' and i + 1 < len(args):
                priority = args[i + 1]
                i += 2
            elif args[i] == '--due' and i + 1 < len(args):
                due = args[i + 1]
                i += 2
            else:
                task_parts.append(args[i])
                i += 1
        
        task_name = ' '.join(task_parts)
        if not task_name:
            await update.message.reply_text("❌ Task name cannot be empty.")
            return
        
        # Add task to Notion
        token = load_config()
        result = create_task(
            token,
            task_name,
            category=category or 'Personal',
            priority=priority,
            due=due
        )
        
        if result:
            response = f"✅ Task added: **{task_name}**\n"
            if category:
                response += f"Category: {category}\n"
            if priority:
                response += f"Priority: {priority}\n"
            if due:
                response += f"Due: {due}\n"
            await update.message.reply_text(response, parse_mode='Markdown')
        else:
            await update.message.reply_text("❌ Failed to add task.")
            
    except Exception as e:
        logger.error(f"Error adding task: {e}")
        await update.message.reply_text(f"❌ Error adding task: {e}")

async def capture_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /capture command - Quick GTD inbox capture."""
    try:
        args = context.args
        if not args:
            await update.message.reply_text(
                "Usage: /capture <text>\n\n"
                "Example: /capture Meeting with John tomorrow at 2pm\n\n"
                "This captures to your GTD inbox. You can clarify and organize later."
            )
            return
        
        text = ' '.join(args)
        
        # For now, add as task in "Inbox" category (or Personal if no Inbox)
        # In full GTD, this would go to a separate inbox list
        token = load_config()
        result = create_task(
            token,
            f"INBOX: {text}",
            category='Personal',
            priority=None,
            due=None
        )
        
        if result:
            await update.message.reply_text(
                f"📥 Captured: **{text}**\n\n"
                "Added to inbox. Process during your next review."
            )
        else:
            await update.message.reply_text("❌ Failed to capture.")
            
    except Exception as e:
        logger.error(f"Error capturing: {e}")
        await update.message.reply_text(f"❌ Error capturing: {e}")

async def calendar_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /calendar command - Show today's calendar."""
    try:
        today = datetime.now()
        
        # Get calendar events
        calendar_service = get_calendar_service(account='harper')
        events = get_events(
            calendar_service,
            time_min=today,
            time_max=today + timedelta(days=1),
            max_results=20
        )
        
        if not events:
            await update.message.reply_text("📅 No events scheduled for today.")
            return
        
        response = f"📅 **Today's Calendar - {today.strftime('%A, %B %d')}**\n\n"
        
        for event in events:
            start = event.get('start', {}).get('dateTime', event.get('start', {}).get('date', ''))
            summary = event.get('summary', 'No title')
            location = event.get('location', '')
            
            # Format time
            if 'T' in start:
                time_str = datetime.fromisoformat(start.replace('Z', '+00:00')).strftime('%H:%M')
            else:
                time_str = "All day"
            
            response += f"**{time_str}** - {summary}\n"
            if location:
                response += f"📍 {location}\n"
            response += "\n"
        
        await update.message.reply_text(response, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Error fetching calendar: {e}")
        await update.message.reply_text(f"❌ Error fetching calendar: {e}")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular text messages (natural language task capture)."""
    try:
        text = update.message.text
        
        # Simple natural language parsing
        # If it looks like a task, offer to add it
        if len(text) > 5 and not text.startswith('/'):
            # Ask user if they want to add as task
            await update.message.reply_text(
                f"📝 Did you want to add this as a task?\n\n"
                f"**{text}**\n\n"
                f"Reply with /add {text} to add it, or use /capture for quick inbox capture."
            )
        else:
            await update.message.reply_text(
                "I didn't understand that. Use /help to see available commands."
            )
            
    except Exception as e:
        logger.error(f"Error handling message: {e}")

def check_user_allowed(update: Update) -> bool:
    """Check if user is allowed to use the bot."""
    allowed_users = get_allowed_users()
    if allowed_users is None:
        return True  # No restriction
    
    user_id = update.effective_user.id
    return user_id in allowed_users

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors."""
    logger.error(f"Update {update} caused error {context.error}")
    if update and update.message:
        await update.message.reply_text(
            "❌ An error occurred. Please try again or use /help for commands."
        )

def main():
    """Start the Telegram bot."""
    try:
        # Load bot token
        token = load_telegram_config()
        
        # Create application
        application = Application.builder().token(token).build()
        
        # Add command handlers
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("brief", brief_command))
        application.add_handler(CommandHandler("tasks", tasks_command))
        application.add_handler(CommandHandler("add", add_task_command))
        application.add_handler(CommandHandler("capture", capture_command))
        application.add_handler(CommandHandler("calendar", calendar_command))
        
        # Add message handler for natural language
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        # Add error handler
        application.add_error_handler(error_handler)
        
        # Start bot
        logger.info("Starting EA Telegram bot...")
        application.run_polling(allowed_updates=Update.ALL_TYPES)
        
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Error starting bot: {e}")
        raise

if __name__ == "__main__":
    main()

