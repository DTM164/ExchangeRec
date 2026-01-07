#!/bin/bash
# Daily sync: harperOS workspace brands (Cursor → Notion)
# Runs automatically via cron to keep Notion in sync incrementally

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$SCRIPT_DIR/../logs"
LOG_FILE="$LOG_DIR/harper_sync_$(date +%Y%m%d).log"

mkdir -p "$LOG_DIR"

cd "$SCRIPT_DIR"

# Run sync and log results
echo "============================================================" >> "$LOG_FILE"
echo "harperOS Workspace Daily Sync: $(date)" >> "$LOG_FILE"
echo "============================================================" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"

python3 cursor_to_notion_sync.py --config harper_notion_config.json --yes >> "$LOG_FILE" 2>&1

EXIT_CODE=$?

# Check results
if [ $EXIT_CODE -eq 0 ]; then
    echo "" >> "$LOG_FILE"
    echo "✅ harperOS workspace sync completed successfully" >> "$LOG_FILE"
    
    # Extract summary
    SUCCESS=$(grep -oE "Sync complete: [0-9]+ succeeded" "$LOG_FILE" | grep -oE "[0-9]+" | head -1)
    FAILED=$(grep -oE "[0-9]+ failed" "$LOG_FILE" | grep -oE "[0-9]+" | head -1)
    
    if [ -n "$SUCCESS" ] && [ -n "$FAILED" ]; then
        echo "Summary: $SUCCESS succeeded, $FAILED failed" >> "$LOG_FILE"
    fi
else
    echo "" >> "$LOG_FILE"
    echo "❌ harperOS workspace sync failed with exit code: $EXIT_CODE" >> "$LOG_FILE"
fi

# Keep only last 7 days of logs
find "$LOG_DIR" -name "harper_sync_*.log" -mtime +7 -delete

exit $EXIT_CODE

