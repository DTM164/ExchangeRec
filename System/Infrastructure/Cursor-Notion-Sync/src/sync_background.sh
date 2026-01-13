#!/bin/bash
# Background sync wrapper - runs sync without blocking Cursor
# This prevents Cursor timeout issues while sync runs for 30+ minutes

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$SCRIPT_DIR/sync_background.log"
PID_FILE="$SCRIPT_DIR/.sync_background.pid"

# Default config
CONFIG="${1:-../config/harper_notion_config.json}"
WORKSPACE="${2:-harperOS}"

cd "$SCRIPT_DIR"

# Check if sync is already running
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if ps -p "$OLD_PID" > /dev/null 2>&1; then
        echo "⚠ Sync already running (PID: $OLD_PID)"
        echo "   Check status: tail -f $LOG_FILE"
        exit 1
    else
        # Stale PID file, remove it
        rm -f "$PID_FILE"
    fi
fi

# Start sync in background
echo "🚀 Starting background sync for workspace: $WORKSPACE"
echo "   Log file: $LOG_FILE"
echo "   Config: $CONFIG"
echo ""

nohup python3 cursor_to_notion_sync.py --config "$CONFIG" --yes > "$LOG_FILE" 2>&1 &
SYNC_PID=$!

# Save PID
echo $SYNC_PID > "$PID_FILE"

echo "✓ Sync started (PID: $SYNC_PID)"
echo "   Monitor progress: tail -f $LOG_FILE"
echo "   Check status: python3 cursor_to_notion_sync.py --config $CONFIG --status"
echo "   Stop sync: kill $SYNC_PID"
echo ""
echo "Sync is running in background. Cursor command will complete immediately."


