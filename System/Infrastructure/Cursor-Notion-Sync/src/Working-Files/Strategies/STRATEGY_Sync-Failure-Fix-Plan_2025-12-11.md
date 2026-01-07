---
Type: STRATEGY
Purpose: Action plan to fix all sync failures systematically
Date: 2025-12-11
Status: Ready for Implementation
---

# Sync Failure Fix Plan

## Overview

**Goal:** Fix all sync failures by addressing root causes systematically, starting with highest-impact fixes.

**Approach:** Phase-based implementation (Immediate → Short-term → Long-term)

---

## Phase 1: Immediate Fixes (Do First - 30 minutes)

### Fix 1.1: Kill Hung Process and Clear Lock
**Action:**
```bash
kill 40288
rm System/Infrastructure/Cursor-Notion-Sync/src/.cursor_notion_sync.lock
```

**Validation:**
- Verify process is killed: `ps -p 40288` should return nothing
- Verify lock is removed: `ls .cursor_notion_sync.lock` should fail

---

### Fix 1.2: Add Lock Timeout Check
**Location:** `cursor_to_notion_sync.py`, `SyncLock._is_stale_lock()`

**Change:**
```python
def _is_stale_lock(self):
    """Check if lock file exists but process is dead or lock is too old."""
    if not self.lock_path.exists():
        return False
    try:
        with open(self.lock_path, 'r') as f:
            data = json.load(f)
            pid = data.get('pid')
            timestamp_str = data.get('timestamp')
            
            # Check if lock is too old (> 1 hour)
            if timestamp_str:
                from datetime import datetime
                lock_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                age = datetime.utcnow() - lock_time.replace(tzinfo=None)
                if age.total_seconds() > 3600:  # 1 hour
                    return True  # Lock is stale
            
            if pid:
                # Check if process is still running
                try:
                    os.kill(pid, 0)  # Signal 0 just checks if process exists
                    return False  # Process is alive, lock is valid
                except OSError:
                    return True  # Process is dead, lock is stale
    except (json.JSONDecodeError, KeyError, IOError):
        return True  # Corrupted lock file, treat as stale
    return False
```

**Validation:**
- Create test lock file with old timestamp
- Verify `_is_stale_lock()` returns `True`
- Verify lock is auto-cleared

---

### Fix 1.3: Add Heartbeat Mechanism
**Location:** `cursor_to_notion_sync.py`, add heartbeat file writing in main loop

**Change:**
```python
HEARTBEAT_PATH = Path(__file__).parent / ".cursor_notion_sync.heartbeat"

def write_heartbeat():
    """Write heartbeat timestamp to indicate process is alive."""
    try:
        with open(HEARTBEAT_PATH, 'w') as f:
            json.dump({"timestamp": datetime.utcnow().isoformat()}, f)
    except:
        pass

def is_heartbeat_stale():
    """Check if heartbeat is too old (> 5 minutes)."""
    if not HEARTBEAT_PATH.exists():
        return True
    try:
        with open(HEARTBEAT_PATH, 'r') as f:
            data = json.load(f)
            timestamp_str = data.get('timestamp')
            if timestamp_str:
                from datetime import datetime
                heartbeat_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                age = datetime.utcnow() - heartbeat_time.replace(tzinfo=None)
                return age.total_seconds() > 300  # 5 minutes
    except:
        return True
    return False
```

**In main loop:**
```python
# Write heartbeat every 30 seconds
if time.time() - last_heartbeat > 30:
    write_heartbeat()
    last_heartbeat = time.time()
```

**In `_is_stale_lock()`:**
```python
# Also check heartbeat if process exists
if pid:
    try:
        os.kill(pid, 0)
        # Process exists, but check heartbeat
        if is_heartbeat_stale():
            return True  # Process is hung, lock is stale
        return False
    except OSError:
        return True
```

**Validation:**
- Start sync, verify heartbeat file is created
- Stop writing heartbeat, verify lock is treated as stale after 5 minutes

---

## Phase 2: Short-term Fixes (This Week - 2-3 hours)

### Fix 2.1: Add Explicit Timeout Handling
**Location:** All API call functions

**Change:** Wrap all `requests.get/post` calls with explicit timeout handling:

```python
import signal

class TimeoutError(Exception):
    pass

def timeout_handler(signum, frame):
    raise TimeoutError("API call timed out")

def safe_api_call(func, timeout=10):
    """Execute API call with explicit timeout."""
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(timeout)
    try:
        result = func()
        signal.alarm(0)  # Cancel alarm
        return result
    except TimeoutError:
        signal.alarm(0)
        raise requests.exceptions.Timeout("API call exceeded timeout")
    except Exception as e:
        signal.alarm(0)
        raise
```

**Note:** `signal.SIGALRM` only works on Unix. For cross-platform, use `threading.Timer`:

```python
import threading

def safe_api_call(func, timeout=10):
    """Execute API call with explicit timeout using threading."""
    result = [None]
    exception = [None]
    
    def target():
        try:
            result[0] = func()
        except Exception as e:
            exception[0] = e
    
    thread = threading.Thread(target=target)
    thread.daemon = True
    thread.start()
    thread.join(timeout)
    
    if thread.is_alive():
        # Thread is still running, timeout occurred
        raise requests.exceptions.Timeout("API call exceeded timeout")
    
    if exception[0]:
        raise exception[0]
    
    return result[0]
```

**Apply to:**
- `fetch_page_metadata()`
- `fetch_page_blocks()`
- `get_or_create_folder_page()`
- `get_cached_pages()`
- All other API call functions

**Validation:**
- Test with artificially slow API (mock)
- Verify timeout is raised after 10 seconds

---

### Fix 2.2: Filter Changed Files BEFORE Sync Loop
**Location:** `cursor_to_notion_sync.py`, `main()` function

**Change:** Add filtering step before main loop:

```python
# Filter changed files first (before any API calls)
print_info("Filtering changed files (manifest + local checks only)...")
changed_files = []
manifest_data = manifest.data.get("files", {})

for file_path in files_to_sync:
    relative_path = file_path.relative_to(BASE_PATH)
    relative_key = str(relative_path)
    
    file_state = manifest_data.get(relative_key)
    
    if not file_state:
        # Not in manifest - needs sync
        changed_files.append(file_path)
    elif file_state.get('status') != 'synced':
        # In manifest but not synced - needs sync
        changed_files.append(file_path)
    else:
        # Check if file changed (fast mtime check first)
        current_mtime = get_file_mtime(file_path)
        stored_mtime = file_state.get('mtime')
        
        if current_mtime is None or stored_mtime is None:
            # Can't compare, assume changed
            changed_files.append(file_path)
        elif abs(current_mtime - stored_mtime) >= 0.001:
            # mtime changed, check hash
            metadata = get_file_metadata(file_path)
            if file_changed(metadata, file_state):
                changed_files.append(file_path)

print_success(f"Found {len(changed_files)} files to sync (out of {len(files_to_sync)} total)")
print()

# Now sync only changed files
for idx, file_path in enumerate(changed_files, start=1):
    # ... existing sync logic ...
```

**Validation:**
- Run with manifest containing 300 files, only 10 changed
- Verify only 10 files are processed

---

### Fix 2.3: Add Progress Visibility
**Location:** `cursor_to_notion_sync.py`, main loop

**Change:** Show file name BEFORE processing:

```python
for idx, file_path in enumerate(changed_files, start=1):
    relative_path = file_path.relative_to(BASE_PATH)
    
    # Show file being processed BEFORE any API calls
    print_info(f"[{idx}/{len(changed_files)}] Processing: {relative_path}")
    sys.stdout.flush()
    
    try:
        # ... existing sync logic ...
        
        # Log each API operation
        print(f"   → Looking up parent page...")
        sys.stdout.flush()
        
        # ... API calls ...
        
        print_success(f"   ✓ Synced successfully")
        sys.stdout.flush()
    except Exception as exc:
        print_error(f"   ✗ Failed: {exc}")
        sys.stdout.flush()
```

**Validation:**
- Run sync, verify file names are shown before processing
- Verify can see which file is causing hang

---

### Fix 2.4: Add Max Runtime Limit
**Location:** `cursor_to_notion_sync.py`, `main()` function

**Change:** Add max runtime check:

```python
MAX_RUNTIME = 2 * 3600  # 2 hours in seconds
start_time = time.time()

# In main loop:
for idx, file_path in enumerate(changed_files, start=1):
    # Check max runtime
    elapsed = time.time() - start_time
    if elapsed > MAX_RUNTIME:
        print_warning(f"Max runtime ({MAX_RUNTIME/3600:.1f} hours) exceeded. Stopping gracefully.")
        print_info(f"Synced {idx-1}/{len(changed_files)} files before stopping.")
        break
    
    # ... existing sync logic ...
```

**Validation:**
- Set MAX_RUNTIME to 10 seconds for testing
- Verify sync stops after 10 seconds

---

## Phase 3: Long-term Fixes (Next Week - 4-6 hours)

### Fix 3.1: Implement Two-Phase Sync
**Location:** `sync_with_prebuild.py` (already exists, needs refinement)

**Changes:**
1. **Pre-build all folders first** (Phase 1)
2. **Cache folder mappings** (avoid repeated lookups)
3. **Then sync files** (Phase 2, using cached mappings)

**Validation:**
- Run pre-build phase, verify all folders created
- Run sync phase, verify uses cached mappings (no folder lookups)

---

### Fix 3.2: Add Rate Limiting
**Location:** `cursor_to_notion_sync.py`, all API call functions

**Change:** Add rate limiter:

```python
import time
from collections import deque

class RateLimiter:
    def __init__(self, max_requests=3, time_window=1.0):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = deque()
    
    def wait_if_needed(self):
        """Wait if we've exceeded rate limit."""
        now = time.time()
        # Remove old requests outside time window
        while self.requests and now - self.requests[0] > self.time_window:
            self.requests.popleft()
        
        # If at limit, wait
        if len(self.requests) >= self.max_requests:
            sleep_time = self.time_window - (now - self.requests[0])
            if sleep_time > 0:
                time.sleep(sleep_time)
                now = time.time()
        
        # Record this request
        self.requests.append(now)

# Global rate limiter
_rate_limiter = RateLimiter(max_requests=3, time_window=1.0)

# In all API call functions:
def fetch_page_metadata(config, page_id):
    _rate_limiter.wait_if_needed()
    # ... existing code ...
```

**Validation:**
- Monitor API calls, verify max 3 requests/second
- Test with high file count, verify no rate limit errors

---

### Fix 3.3: Add Retry Logic with Exponential Backoff
**Location:** `cursor_to_notion_sync.py`, all API call functions

**Change:** Use existing `run_with_retries()` but improve it:

```python
def run_with_retries(operation, *args, max_attempts=3, **kwargs):
    """Retry helper for Notion API calls with exponential backoff."""
    for attempt in range(1, max_attempts + 1):
        try:
            result = operation(*args, **kwargs)
            if result:
                return result
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:  # Rate limited
                # Exponential backoff for rate limits
                sleep_time = min(60, 2 ** attempt)
                print_warning(f"Rate limited, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
                continue
            elif e.response.status_code >= 500:  # Server error
                # Retry with backoff
                sleep_time = min(30, 2 ** attempt)
                print_warning(f"Server error, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
                continue
            else:
                # Client error, don't retry
                raise
        except requests.exceptions.Timeout:
            if attempt < max_attempts:
                sleep_time = min(30, 2 ** attempt)
                print_warning(f"Timeout, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
            else:
                raise
        except Exception as e:
            if attempt < max_attempts:
                sleep_time = min(30, 2 ** attempt)
                print_warning(f"Error: {e}, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
            else:
                raise
    
    return None
```

**Validation:**
- Test with rate limit errors, verify retry with backoff
- Test with timeout errors, verify retry with backoff

---

### Fix 3.4: Add Resume Capability
**Location:** `cursor_to_notion_sync.py`, add progress tracking

**Change:** Save progress after each file:

```python
PROGRESS_FILE = Path(__file__).parent / ".cursor_notion_sync.progress"

def save_progress(synced_files):
    """Save list of synced files for resume capability."""
    try:
        with open(PROGRESS_FILE, 'w') as f:
            json.dump({
                "synced_files": [str(f) for f in synced_files],
                "timestamp": datetime.utcnow().isoformat()
            }, f)
    except:
        pass

def load_progress():
    """Load list of synced files for resume."""
    if not PROGRESS_FILE.exists():
        return []
    try:
        with open(PROGRESS_FILE, 'r') as f:
            data = json.load(f)
            return [Path(f) for f in data.get("synced_files", [])]
    except:
        return []

# In main loop:
synced_files = load_progress()
changed_files = [f for f in changed_files if f not in synced_files]

for idx, file_path in enumerate(changed_files, start=1):
    # ... sync logic ...
    if result is True:
        synced_files.append(file_path)
        save_progress(synced_files)
```

**Validation:**
- Start sync, interrupt it
- Resume sync, verify skipped already-synced files

---

## Implementation Order

1. **Phase 1 (Immediate):** Fix 1.1, 1.2, 1.3 (30 minutes)
2. **Phase 2 (Short-term):** Fix 2.1, 2.2, 2.3, 2.4 (2-3 hours)
3. **Phase 3 (Long-term):** Fix 3.1, 3.2, 3.3, 3.4 (4-6 hours)

**Total estimated time:** 7-10 hours

---

## Testing Plan

### Test 1: Small Scope (10-20 files)
- Run sync on single folder
- Verify completes successfully
- Verify no hung processes

### Test 2: Medium Scope (50-100 files)
- Run sync on department folder
- Verify completes in < 10 minutes
- Verify progress visibility

### Test 3: Large Scope (300+ files)
- Run sync on full workspace
- Verify completes in < 30 minutes
- Verify no timeouts or hangs

### Test 4: Error Scenarios
- Network disconnection
- API rate limiting
- Invalid file paths
- Verify graceful error handling

---

## Success Criteria

**Sync is considered "fixed" when:**
- ✅ Completes in < 30 minutes for 300 files
- ✅ No hung processes (heartbeat works)
- ✅ Lock files are cleared after completion
- ✅ Progress is visible (can see which file is processing)
- ✅ Errors are logged clearly
- ✅ Can resume after interruption
- ✅ Rate limiting is respected
- ✅ Timeouts are handled gracefully

---

**Status:** Ready for implementation

