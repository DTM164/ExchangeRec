---
Type: DOCUMENTATION
Purpose: Document the background execution pattern for long-running operations in Cursor
Date: 2025-12-15
Status: Complete
---

# Background Execution Pattern for Long-Running Operations

## Problem Statement

**Issue:** Cursor's `run_terminal_cmd` has a timeout (30-60 seconds). When executing long-running operations (30+ minutes), Cursor reports "failed" even though the process completes successfully in the background.

**Symptoms:**
- Cursor shows "Command failed" or timeout errors
- Process continues running successfully (verified via `ps`)
- Files are updated correctly
- Heartbeat confirms activity
- Status shows progress

**Root Cause:** Mismatch between Cursor's execution model (expects quick responses) and long-running operations (30+ minutes by design).

## Solution: Background Wrapper Pattern

### Implementation

**File:** `sync_background.sh`

**How it works:**
1. Runs command in background with `nohup`
2. Returns immediately (no Cursor timeout)
3. Logs output to file
4. Tracks PID for monitoring/stopping

**Usage:**
```bash
./sync_background.sh [config_path] [workspace]
```

**Example:**
```bash
./sync_background.sh ../config/harper_notion_config.json harper
```

### Benefits

1. **No Cursor timeout** - Returns immediately
2. **Process continues** - Runs to completion in background
3. **Monitorable** - Log file tracks progress
4. **Stoppable** - PID tracking allows graceful shutdown

### Monitoring

**Check progress:**
```bash
tail -f sync_background.log
```

**Check status:**
```bash
python3 cursor_to_notion_sync.py --config [config] --status
```

**Stop sync:**
```bash
kill $(cat .sync_background.pid)
```

## When to Use This Pattern

**Use background wrapper for:**
- ✅ Full syncs (30+ minutes)
- ✅ Long-running batch operations
- ✅ Any operation expected to take > 60 seconds

**Use direct execution for:**
- ✅ Status checks (fast)
- ✅ Dry-run operations (fast)
- ✅ Pull operations (fast)
- ✅ Any operation expected to take < 60 seconds

## Integration with Cursor Rules

**Updated:** `.cursor/rules/PROMPT_notion-sync.mdc`

**Changes:**
- Sync operations now use `sync_background.sh` by default
- Direct Python calls reserved for fast operations (status, check, dry-run)
- Documentation added about execution model mismatch

## Testing

**Tested:** 2025-12-15
- Background wrapper starts successfully
- Process runs in background
- Log file created and updated
- PID tracking works
- No Cursor timeout errors

## Future Considerations

**Potential improvements:**
1. Add progress reporting to log file
2. Add completion notification (when sync finishes)
3. Add error handling and retry logic
4. Add workspace detection (auto-detect config)

## Related Files

- `sync_background.sh` - Background wrapper implementation
- `.cursor/rules/PROMPT_notion-sync.mdc` - Updated Cursor rules
- `cursor_to_notion_sync.py` - Main sync script (unchanged)

