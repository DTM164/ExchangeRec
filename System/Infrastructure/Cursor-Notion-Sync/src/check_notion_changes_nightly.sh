#!/bin/bash
# Nightly check for Notion changes
# Run via cron: 0 2 * * * /path/to/check_notion_changes_nightly.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$SCRIPT_DIR/../logs"
LOG_FILE="$LOG_DIR/notion_check_$(date +%Y%m%d).log"

mkdir -p "$LOG_DIR"

cd "$SCRIPT_DIR"

# Run check and log results
python3 cursor_to_notion_sync.py --check >> "$LOG_FILE" 2>&1

# Check if there are changes
if grep -q "Notion has newer changes:" "$LOG_FILE"; then
    # Extract count
    COUNT=$(grep "Notion has newer changes:" "$LOG_FILE" | grep -oE '[0-9]+')
    if [ "$COUNT" -gt 0 ]; then
        echo "" >> "$LOG_FILE"
        echo "⚠️  ACTION REQUIRED: $COUNT file(s) have changes in Notion" >> "$LOG_FILE"
        echo "Run: python3 cursor_to_notion_sync.py --pull" >> "$LOG_FILE"
    fi
fi

# Keep only last 7 days of logs
find "$LOG_DIR" -name "notion_check_*.log" -mtime +7 -delete



