#!/usr/bin/env python3
"""
Cursor to Notion Sync Script
Syncs markdown files from Cursor workspace to Notion pages in folder hierarchy

Usage:
    python cursor_to_notion_sync.py [--dry-run] [--full-sync]

Author: Michael Chauliac (AI Lead)
Team: Pierre Merzeau (Head of Market Data & MOBO), Ali Ansar (Quantitative Researcher), Olivier Chau (CPO & CTO)
Created: 2025-11-13
"""

import os
import json
import sys
import hashlib
import shutil
import tempfile
import time
import requests
from pathlib import Path, PurePath
from datetime import datetime
import re

# Optional: PyYAML for frontmatter parsing
try:
    import yaml  # type: ignore[reportMissingModuleSource]
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

# ANSI color codes for terminal output
# BASE_PATH is the workspace root (5 levels up from file)
# file -> src/ -> Cursor-Notion-Sync/ -> Infrastructure/ -> System/ -> WORKSPACE_ROOT
# Note: System/ is at workspace root (consolidated from harperOS/System/ and XBTO AI/System/)
BASE_PATH = Path(__file__).parent.parent.parent.parent.parent.resolve()
MANIFEST_PATH = Path(__file__).parent / "sync_manifest.json"
LOCK_PATH = Path(__file__).parent / ".cursor_notion_sync.lock"
HEARTBEAT_PATH = Path(__file__).parent / ".cursor_notion_sync.heartbeat"
MANIFEST_VERSION = "1.0"
MANIFEST_BACKUP_LIMIT = 5
LOCK_TIMEOUT_SECONDS = 3600  # 1 hour - treat locks older than this as stale
HEARTBEAT_TIMEOUT_SECONDS = 300  # 5 minutes - treat heartbeats older than this as stale


class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_success(msg):
    print(f"{Colors.OKGREEN}✓ {msg}{Colors.ENDC}")

def print_error(msg):
    print(f"{Colors.FAIL}✗ {msg}{Colors.ENDC}")

def print_info(msg):
    print(f"{Colors.OKCYAN}ℹ {msg}{Colors.ENDC}")

def print_warning(msg):
    print(f"{Colors.WARNING}⚠ {msg}{Colors.ENDC}")


def log_structured(action, file_path, detail=None, status="info", notion_id=None):
    """Emit structured log entry for observability."""
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "file": str(file_path),
        "status": status,
        "detail": detail,
    }
    if notion_id:
        entry["notion_page_id"] = notion_id
    print(json.dumps(entry))


def normalize_markdown_content(text):
    """Normalize markdown content to avoid meaningless hash changes."""
    if not text:
        return ""
    normalized_lines = [line.rstrip() for line in text.splitlines()]
    return "\n".join(normalized_lines).strip()


def calculate_file_hash(file_path):
    """Calculate SHA-256 hash for the file."""
    file_path = Path(file_path)
    sha256 = hashlib.sha256()
    
    try:
        if file_path.suffix.lower() == '.md':
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            normalized = normalize_markdown_content(content).encode('utf-8')
            sha256.update(normalized)
        else:
            with file_path.open('rb') as f:
                for chunk in iter(lambda: f.read(8192), b''):
                    sha256.update(chunk)
    except Exception as exc:
        print_warning(f"Failed to hash {file_path.name}: {exc}. Falling back to mtime.")
        return f"mtime:{file_path.stat().st_mtime}"
    
    return f"sha256:{sha256.hexdigest()}"


def get_file_mtime(file_path):
    """Get file modification time (fast, no file read)."""
    file_path = Path(file_path)
    try:
        return file_path.stat().st_mtime
    except (FileNotFoundError, OSError):
        return None


def get_file_metadata(file_path):
    """Collect metadata used for manifest comparisons.
    
    WARNING: This reads the entire file to calculate hash.
    Use get_file_mtime() for fast checks first.
    """
    file_path = Path(file_path)
    try:
        mtime = file_path.stat().st_mtime
    except FileNotFoundError:
        mtime = None
    
    return {
        "hash": calculate_file_hash(file_path),
        "mtime": mtime,
        "file_type": file_path.suffix.lower().lstrip('.') or 'md'
    }


def build_page_title(file_path):
    """Derive Notion page title based on filename patterns."""
    filename = Path(file_path).stem
    title = filename
    if filename.startswith('Instructions_'):
        title = 'Instructions ' + filename.replace('Instructions_', '', 1)
    elif filename.startswith('Knowledge_'):
        title = 'Knowledge ' + filename.replace('Knowledge_', '', 1)
    elif filename.startswith('README_'):
        title = 'README ' + filename.replace('README_', '', 1)
    return title


class ManifestManager:
    """Persistent manifest tracking Notion page IDs per file."""
    
    def __init__(self, manifest_path=MANIFEST_PATH, backup_limit=MANIFEST_BACKUP_LIMIT):
        self.manifest_path = Path(manifest_path)
        self.backup_dir = self.manifest_path.with_suffix('.backups')
        self.backup_limit = backup_limit
        self.data = self._load_manifest()
    
    def _default_manifest(self):
        return {
            "version": MANIFEST_VERSION,
            "last_sync": None,
            "last_pull": None,
            "files": {},
            "folders": {}
        }
    
    def _load_manifest(self):
        if not self.manifest_path.exists():
            return self._default_manifest()
        
        try:
            with self.manifest_path.open('r', encoding='utf-8') as f:
                data = json.load(f)
            if data.get("version") != MANIFEST_VERSION:
                print_warning("Manifest version mismatch. Initializing new manifest.")
                return self._default_manifest()
            return data
        except json.JSONDecodeError:
            corrupt_path = self.manifest_path.with_suffix('.corrupt')
            shutil.move(self.manifest_path, corrupt_path)
            print_warning(f"Manifest corrupted. Backup saved to {corrupt_path.name}")
            return self._default_manifest()
        except Exception as exc:
            print_warning(f"Unable to load manifest: {exc}")
            return self._default_manifest()
    
    def _write_backup(self):
        if not self.manifest_path.exists():
            return
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
        backup_file = self.backup_dir / f"{self.manifest_path.name}.{timestamp}.bak"
        shutil.copy2(self.manifest_path, backup_file)
        
        backups = sorted(self.backup_dir.glob(f"{self.manifest_path.name}.*.bak"))
        if len(backups) > self.backup_limit:
            for old_backup in backups[:-self.backup_limit]:
                old_backup.unlink(missing_ok=True)
    
    def save_manifest(self):
        self.manifest_path.parent.mkdir(parents=True, exist_ok=True)
        if self.manifest_path.exists():
            self._write_backup()
        
        tmp_fd, tmp_path = tempfile.mkstemp(dir=self.manifest_path.parent, prefix="manifest_", suffix=".tmp")
        try:
            with os.fdopen(tmp_fd, 'w', encoding='utf-8') as tmp_file:
                json.dump(self.data, tmp_file, indent=2)
            os.replace(tmp_path, self.manifest_path)
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
    
    def _path_key(self, file_path):
        path = Path(file_path).resolve()
        try:
            return str(path.relative_to(BASE_PATH))
        except ValueError:
            return str(path)
    
    def _normalize_path_for_manifest(self, path_str):
        """Normalize path for manifest lookup (handles folder name variations).
        
        Converts '1_Knowledge Base' to '1_Knowledge-Base' for matching.
        This handles folder renames and variations (spaces vs hyphens).
        Also handles word-level renames (e.g., '2_Assistants-and-Agents' → '2_Assistants-and-Workflows').
        """
        # Replace common variations (spaces vs hyphens)
        normalized = path_str.replace("1_Knowledge Base", "1_Knowledge-Base")
        
        # Handle folder renames (word-level changes)
        # Map old folder names to new folder names (both directions for matching)
        folder_rename_mappings = {
            '2_Assistants-and-Agents': '2_Assistants-and-Workflows',
            '2_Assistants-and-Workflows': '2_Assistants-and-Workflows',  # Canonical name
        }
        
        # Apply folder rename mappings (check if path contains old folder name)
        for old_name, new_name in folder_rename_mappings.items():
            if old_name in normalized:
                normalized = normalized.replace(old_name, new_name)
                break  # Only apply first match
        
        return normalized
    
    def get_file_state(self, file_path):
        """Get file state from manifest with normalized path fallback.
        
        First tries exact match, then normalized match (handles folder name variations).
        Auto-migrates manifest entry if normalized match found.
        """
        exact_key = self._path_key(file_path)
        files = self.data.get("files", {})
        
        # Try exact match first (fast path)
        if exact_key in files:
            return files[exact_key]
        
        # Fallback: normalized matching (handles folder name variations)
        normalized_key = self._normalize_path_for_manifest(exact_key)
        for manifest_key in list(files.keys()):
            normalized_manifest_key = self._normalize_path_for_manifest(manifest_key)
            if normalized_manifest_key == normalized_key:
                # Found match - migrate entry to new key (exact path)
                state = files.pop(manifest_key)
                files[exact_key] = state
                self.data["files"] = files
                self.save_manifest()
                print_info(f"Migrated manifest entry: {manifest_key[:60]}... → {exact_key[:60]}...")
                return state
        
        return None
    
    def update_file_state(self, file_path, notion_page_id, parent_page_id, status, metadata, notion_last_edit=None):
        file_key = self._path_key(file_path)
        self.data.setdefault("files", {})
        self.data["files"][file_key] = {
            "notion_page_id": notion_page_id,
            "parent_page_id": parent_page_id,
            "status": status,
            "hash": metadata.get("hash"),
            "mtime": metadata.get("mtime"),
            "file_type": metadata.get("file_type"),
            "last_synced": datetime.utcnow().isoformat(),
            "notion_last_edited": notion_last_edit
        }
        self.save_manifest()
    
    def mark_error(self, file_path, status_detail="error"):
        file_key = self._path_key(file_path)
        self.data.setdefault("files", {})
        entry = self.data["files"].get(file_key, {})
        entry.update({
            "status": status_detail,
            "last_synced": datetime.utcnow().isoformat()
        })
        self.data["files"][file_key] = entry
        self.save_manifest()
    
    def remove_file_state(self, file_path):
        file_key = self._path_key(file_path)
        if self.data.get("files", {}).pop(file_key, None) is not None:
            self.save_manifest()
    
    def touch_last_sync(self):
        self.data["last_sync"] = datetime.utcnow().isoformat()
        self.save_manifest()

    def touch_last_pull(self):
        self.data["last_pull"] = datetime.utcnow().isoformat()
        self.save_manifest()


class SyncLock:
    """Simple filesystem lock to prevent concurrent sync runs."""
    
    def __init__(self, lock_path=LOCK_PATH):
        self.lock_path = Path(lock_path)
        self.acquired = False
    
    def _is_stale_lock(self):
        """Check if lock file exists but process is dead, lock is too old, or heartbeat is stale."""
        if not self.lock_path.exists():
            return False
        try:
            with open(self.lock_path, 'r') as f:
                data = json.load(f)
                pid = data.get('pid')
                timestamp_str = data.get('timestamp')
                
                # Check if lock is too old (> 1 hour)
                if timestamp_str:
                    try:
                        lock_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                        # Remove timezone for comparison (assume UTC)
                        if lock_time.tzinfo:
                            lock_time = lock_time.replace(tzinfo=None)
                        age = (datetime.utcnow() - lock_time).total_seconds()
                        if age > LOCK_TIMEOUT_SECONDS:
                            return True  # Lock is too old, treat as stale
                    except (ValueError, TypeError):
                        # Invalid timestamp, treat as stale
                        return True
                
                if pid:
                    # Check if process is still running
                    try:
                        os.kill(pid, 0)  # Signal 0 just checks if process exists
                        # Process exists, but check heartbeat if available
                        if HEARTBEAT_PATH.exists():
                            if self._is_heartbeat_stale():
                                return True  # Process exists but heartbeat is stale (hung process)
                        return False  # Process is alive, lock is valid
                    except OSError:
                        return True  # Process is dead, lock is stale
        except (json.JSONDecodeError, KeyError, IOError):
            return True  # Corrupted lock file, treat as stale
        return False
    
    def _is_heartbeat_stale(self):
        """Check if heartbeat file is too old (> 5 minutes)."""
        if not HEARTBEAT_PATH.exists():
            return True  # No heartbeat, treat as stale
        try:
            with open(HEARTBEAT_PATH, 'r') as f:
                data = json.load(f)
                timestamp_str = data.get('timestamp')
                if timestamp_str:
                    try:
                        heartbeat_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                        if heartbeat_time.tzinfo:
                            heartbeat_time = heartbeat_time.replace(tzinfo=None)
                        age = (datetime.utcnow() - heartbeat_time).total_seconds()
                        return age > HEARTBEAT_TIMEOUT_SECONDS
                    except (ValueError, TypeError):
                        return True  # Invalid timestamp, treat as stale
        except (json.JSONDecodeError, KeyError, IOError):
            return True  # Corrupted heartbeat, treat as stale
        return False
    
    def acquire(self):
        if self.acquired:
            return True
        # Check for stale lock first
        if self._is_stale_lock():
            print_warning("Found stale lock file from dead process, removing...")
            try:
                self.lock_path.unlink()
            except OSError:
                pass
        try:
            fd = os.open(self.lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, 'w') as lock_file:
                payload = {
                    "pid": os.getpid(),
                    "timestamp": datetime.utcnow().isoformat()
                }
                lock_file.write(json.dumps(payload))
            self.acquired = True
            return True
        except FileExistsError:
            return False
    
    def release(self):
        if self.acquired and self.lock_path.exists():
            try:
                self.lock_path.unlink()
            except FileNotFoundError:
                pass
            self.acquired = False
    
    def __enter__(self):
        if not self.acquire():
            raise RuntimeError("Another sync is already running.")
        return self
    
    def __exit__(self, exc_type, exc, tb):
        self.release()
        # Clean up heartbeat on exit
        if HEARTBEAT_PATH.exists():
            try:
                HEARTBEAT_PATH.unlink()
            except:
                pass


def write_heartbeat():
    """Write heartbeat timestamp to indicate process is alive."""
    try:
        with open(HEARTBEAT_PATH, 'w') as f:
            json.dump({"timestamp": datetime.utcnow().isoformat()}, f)
    except:
        pass  # Don't fail if heartbeat write fails


def path_has_z_folder(relative_path: PurePath) -> bool:
    """Return True if any component is a Z_* or Z.* working folder."""
    for part in relative_path.parts:
        lower = part.lower()
        if lower.startswith("z_") or lower.startswith("z.") or lower.startswith("z-"):
            return True
    return False


def should_exclude(file_path, exclude_patterns):
    """Check if file path matches any exclusion glob or Z_* folder (except Z_Inputs)."""
    try:
        relative_path = PurePath(Path(file_path).resolve().relative_to(BASE_PATH))
    except ValueError:
        return False
    for pattern in exclude_patterns:
        if relative_path.match(pattern):
            return True
    # Exclude Z_* folders EXCEPT Z_Inputs (which we want to sync as placeholders)
    if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
        return True
    return False


def find_files_to_sync(config):
    """Return sorted list of files within sync scope respecting excludes.
    
    Syncs:
    - .md files: Full content
    - .pdf, .docx, .csv, .xlsx, .zip: Placeholder pages (title + location)
    - Z_Inputs/*: All files as placeholders with [Input] prefix
    
    Logic: Sync ALL files with syncable extensions in sync_scope, EXCEPT those
    matching exclude_patterns. No include_patterns needed - simpler and less error-prone.
    """
    sync_scope = config.get('sync_settings', {}).get('sync_scope', [])
    exclude_patterns = config.get('sync_settings', {}).get('exclude_patterns', [])
    
    # File extensions to sync (full content or placeholder)
    SYNCABLE_EXTENSIONS = ('.md', '.pdf', '.docx', '.csv', '.xlsx', '.zip')
    
    files = []
    for scope_path in sync_scope:
        full_path = BASE_PATH / scope_path
        if not full_path.exists():
            print_warning(f"Sync scope path does not exist: {scope_path}")
            continue
        
        for file_path in full_path.rglob('*'):
            if not file_path.is_file():
                continue
            if file_path.suffix.lower() not in SYNCABLE_EXTENSIONS:
                continue
            
            # Only check excludes - sync everything else
            try:
                if should_exclude(file_path, exclude_patterns):
                    continue
            except ValueError:
                # Path outside base path - skip
                continue
            files.append(file_path)
    
    return sorted(files)


def is_z_input_file(file_path):
    """Check if file is in a Z_Inputs folder."""
    path_str = str(file_path)
    return 'Z_Inputs' in path_str or 'Z_inputs' in path_str


def is_binary_file(file_path):
    """Check if file is a binary type that needs placeholder."""
    return file_path.suffix.lower() in ('.pdf', '.docx', '.csv', '.xlsx', '.zip')


def build_placeholder_content(file_path, metadata):
    """Create placeholder Notion content for binary files or Z_Inputs.
    
    Types:
    - Z_Inputs files: Prefixed with [Input], shows as source material
    - REF_ files: Shows as reference document
    - Other binary: Shows as document placeholder
    """
    timestamp = datetime.fromtimestamp(metadata.get("mtime") or 0).strftime("%Y-%m-%d")
    
    # Determine file type and location
    try:
        relative_path = file_path.relative_to(BASE_PATH)
        location = str(relative_path.parent)
    except ValueError:
        location = str(file_path.parent)
    
    is_input = is_z_input_file(file_path)
    is_ref = file_path.name.startswith('REF_')
    
    if is_input:
        doc_type = "Source Input"
        icon = "📥"
        description = "This file was used as source material to create the knowledge base."
    elif is_ref:
        doc_type = "Reference Document"
        icon = "📄"
        description = "This is a reference document."
    else:
        doc_type = "Document"
        icon = "📄"
        description = "This document is stored in Cursor."
    
    return (
        f"**Type:** {doc_type}\n\n"
        f"**Filename:** {file_path.name}\n\n"
        f"**Location:** {location}\n\n"
        f"**Last Modified:** {timestamp}\n\n"
        f"---\n\n"
        f"{description}\n\n"
        f"To access the original file, search for this filename in Cursor or contact the relevant team."
    )


def build_page_title_with_prefix(file_path):
    """Build page title, adding [Input] prefix for Z_Inputs files."""
    base_title = build_page_title(file_path)
    
    if is_z_input_file(file_path):
        return f"[Input] {file_path.name}"
    
    return base_title


def build_pdf_placeholder(file_path, metadata):
    """Create placeholder Notion content for PDF references.
    DEPRECATED: Use build_placeholder_content instead.
    """
    return build_placeholder_content(file_path, metadata)


def file_changed(metadata, state):
    """Determine if the file content has changed since last sync."""
    if not state:
        return True
    return metadata.get("hash") != state.get("hash")


def filter_changed_files(manifest, all_files):
    """Filter files to only those that need syncing (changed or new).
    
    Uses manifest + local file checks. NO API calls.
    Returns list of files that need syncing.
    """
    changed_files = []
    manifest_data = manifest.data.get("files", {})
    
    print_info("Filtering changed files (manifest + local checks only, no API calls)...")
    print()
    
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        relative_key = str(relative_path)
        
        # Skip excluded files
        if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
            continue
        
        # Skip files that don't exist
        if not file_path.exists():
            continue
        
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
                # mtime changed, check hash to confirm
                metadata = get_file_metadata(file_path)
                if file_changed(metadata, file_state):
                    changed_files.append(file_path)
            # else: mtime unchanged, file unchanged, skip it
    
    return changed_files


class RateLimiter:
    """PHASE 3 FIX: Rate limiter to ensure max 3 requests/second (Notion API limit)."""
    def __init__(self, max_requests=3, time_window=1.0):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
    
    def wait_if_needed(self):
        """Wait if we've exceeded rate limit."""
        now = time.time()
        # Remove old requests outside time window
        self.requests = [req_time for req_time in self.requests if now - req_time < self.time_window]
        
        # If at limit, wait
        if len(self.requests) >= self.max_requests:
            sleep_time = self.time_window - (now - self.requests[0])
            if sleep_time > 0:
                time.sleep(sleep_time)
                now = time.time()
                # Re-filter after sleep
                self.requests = [req_time for req_time in self.requests if now - req_time < self.time_window]
        
        # Record this request
        self.requests.append(now)

# Global rate limiter instance
_rate_limiter = RateLimiter(max_requests=3, time_window=1.0)


def run_with_retries(operation, *args, max_attempts=3, **kwargs):
    """PHASE 3 FIX: Retry helper for Notion API calls with exponential backoff.
    
    Handles:
    - 429 (rate limit): Exponential backoff up to 60s
    - 5xx (server error): Exponential backoff up to 30s
    - Timeout: Exponential backoff up to 30s
    - Other errors: Retry with backoff
    """
    import requests
    
    for attempt in range(1, max_attempts + 1):
        try:
            result = operation(*args, **kwargs)
            if result:
                return result
        except requests.exceptions.HTTPError as e:
            if hasattr(e, 'response') and e.response is not None:
                status_code = e.response.status_code
                if status_code == 429:  # Rate limited
                    sleep_time = min(60, 2 ** attempt)
                    if attempt < max_attempts:
                        print_warning(f"Rate limited, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                        time.sleep(sleep_time)
                        continue
                    else:
                        raise
                elif status_code >= 500:  # Server error
                    sleep_time = min(30, 2 ** attempt)
                    if attempt < max_attempts:
                        print_warning(f"Server error {status_code}, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                        time.sleep(sleep_time)
                        continue
                    else:
                        raise
                else:
                    # Client error, don't retry
                    raise
            else:
                raise
        except requests.exceptions.Timeout:
            sleep_time = min(30, 2 ** attempt)
            if attempt < max_attempts:
                print_warning(f"Timeout, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
            else:
                raise
        except Exception as e:
            sleep_time = min(30, 2 ** attempt)
            if attempt < max_attempts:
                print_warning(f"Error: {e}, waiting {sleep_time}s before retry {attempt}/{max_attempts}...")
                time.sleep(sleep_time)
            else:
                raise
        
        if attempt < max_attempts:
            sleep_for = min(8, 2 ** attempt)
            time.sleep(sleep_for)
    
    return None


def fetch_page_metadata(config, page_id):
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.get(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
    except Exception as exc:
        print_warning(f"Failed to fetch page metadata for {page_id[:8]}: {exc}")
    return None


def fetch_page_blocks(config, page_id):
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    blocks = []
    start_cursor = None
    while True:
        params = {"page_size": 100}
        if start_cursor:
            params["start_cursor"] = start_cursor
        try:
            _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
            response = requests.get(
                f"https://api.notion.com/v1/blocks/{page_id}/children",
                headers=headers,
                params=params,
                timeout=10
            )
            if response.status_code != 200:
                print_warning(f"Failed to fetch blocks for {page_id[:8]}: {response.status_code}")
                break
            data = response.json()
            blocks.extend(data.get("results", []))
            if not data.get("has_more"):
                break
            start_cursor = data.get("next_cursor")
        except Exception as exc:
            print_warning(f"Error fetching blocks: {exc}")
            break
    return blocks


def notion_rich_text_to_markdown(rich_text_array):
    pieces = []
    for item in rich_text_array:
        text = item.get("text", {}).get("content", "")
        annotations = item.get("annotations", {})
        href = item.get("href")
        if annotations.get("code"):
            text = f"`{text}`"
        if annotations.get("bold"):
            text = f"**{text}**"
        if annotations.get("italic"):
            text = f"*{text}*"
        if annotations.get("strikethrough"):
            text = f"~~{text}~~"
        if href:
            text = f"[{text}]({href})"
        pieces.append(text)
    return ''.join(pieces)


def notion_blocks_to_markdown(blocks):
    markdown = []
    for block in blocks:
        block_type = block.get("type")
        data = block.get(block_type, {})
        if block_type == "heading_1":
            markdown.append(f"# {notion_rich_text_to_markdown(data.get('rich_text', []))}\n\n")
        elif block_type == "heading_2":
            markdown.append(f"## {notion_rich_text_to_markdown(data.get('rich_text', []))}\n\n")
        elif block_type == "heading_3":
            markdown.append(f"### {notion_rich_text_to_markdown(data.get('rich_text', []))}\n\n")
        elif block_type == "paragraph":
            text = notion_rich_text_to_markdown(data.get("rich_text", []))
            if text.strip():
                markdown.append(f"{text}\n\n")
        elif block_type == "bulleted_list_item":
            markdown.append(f"- {notion_rich_text_to_markdown(data.get('rich_text', []))}\n")
        elif block_type == "numbered_list_item":
            markdown.append(f"1. {notion_rich_text_to_markdown(data.get('rich_text', []))}\n")
        elif block_type == "quote":
            text = notion_rich_text_to_markdown(data.get("rich_text", []))
            markdown.append(f"> {text}\n\n")
        elif block_type == "code":
            text = notion_rich_text_to_markdown(data.get("rich_text", []))
            language = data.get("language", "")
            markdown.append(f"```{language}\n{text}\n```\n\n")
        elif block_type == "callout":
            text = notion_rich_text_to_markdown(data.get("rich_text", []))
            markdown.append(f"> [!NOTE] {text}\n\n")
        # For unsupported block types, skip but could add placeholders.
    return ''.join(markdown)


def pull_notion_changes(config, manifest, dry_run=False):
    files_data = manifest.data.get("files", {})
    if not files_data:
        print_warning("Manifest is empty. Run a push sync first.")
        return
    
    updated = 0
    skipped = 0
    for relative_key, state in files_data.items():
        notion_id = state.get("notion_page_id")
        if not notion_id:
            continue
        relative_path = PurePath(relative_key)
        if path_has_z_folder(relative_path):
            continue
        file_path = BASE_PATH / relative_path
        if file_path.suffix.lower() == '.pdf':
            continue  # PDFs remain local-only placeholders
        
        page_meta = fetch_page_metadata(config, notion_id)
        if not page_meta:
            manifest.mark_error(file_path, status_detail='notion_page_missing')
            continue
        notion_last_edit = page_meta.get("last_edited_time")
        if notion_last_edit and notion_last_edit == state.get("notion_last_edited"):
            skipped += 1
            continue
        
        blocks = fetch_page_blocks(config, notion_id)
        markdown = notion_blocks_to_markdown(blocks)
        if not markdown.strip():
            continue
        
        local_exists = file_path.exists()
        local_changed = False
        if local_exists and state.get("hash"):
            try:
                current_metadata = get_file_metadata(file_path)
                local_changed = current_metadata.get("hash") != state.get("hash")
            except Exception:
                local_changed = True
        
        if dry_run:
            status = "missing" if not local_exists else ("conflict" if local_changed else "update")
            log_structured('pull-preview', file_path, status, status='info', notion_id=notion_id)
            continue
        
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if local_exists and local_changed:
            backup_path = file_path.with_suffix(file_path.suffix + ".local_backup")
            shutil.copy2(file_path, backup_path)
            print_warning(f"Conflict detected. Local backup saved to {backup_path.name}")
        
        file_path.write_text(markdown, encoding='utf-8')
        metadata = get_file_metadata(file_path)
        manifest.update_file_state(file_path, notion_id, state.get("parent_page_id"), 'synced', metadata, notion_last_edit)
        log_structured('pull', file_path, 'updated_from_notion', status='success', notion_id=notion_id)
        updated += 1
    
    manifest.touch_last_pull()
    print()
    print("=" * 60)
    print(f"Pull complete: {updated} updated, {skipped} up-to-date")
    print("=" * 60)


def check_notion_changes(config, manifest, report_only=True):
    """Check for Notion changes without pulling (lightweight detection).
    
    Args:
        config: Configuration dict
        manifest: ManifestManager instance
        report_only: If True, only report changes. If False, return change list.
    
    Returns:
        dict with counts: {'notion_newer': N, 'conflicts': N, 'up_to_date': N, 'changed_files': [...]}
    """
    files_data = manifest.data.get("files", {})
    if not files_data:
        print_warning("Manifest is empty. Run a push sync first.")
        return {'notion_newer': 0, 'conflicts': 0, 'up_to_date': 0, 'changed_files': []}
    
    notion_newer = []
    conflicts = []
    up_to_date = 0
    errors = []
    
    for relative_key, state in files_data.items():
        notion_id = state.get("notion_page_id")
        if not notion_id:
            continue
        
        relative_path = PurePath(relative_key)
        if path_has_z_folder(relative_path):
            continue
        
        file_path = BASE_PATH / relative_path
        if file_path.suffix.lower() == '.pdf':
            continue  # PDFs are placeholders only
        
        # Fetch only metadata (fast, no content)
        page_meta = fetch_page_metadata(config, notion_id)
        if not page_meta:
            errors.append(relative_key)
            continue
        
        notion_last_edit = page_meta.get("last_edited_time")
        stored_notion_edit = state.get("notion_last_edited")
        
        # Check if Notion changed
        notion_changed = notion_last_edit and notion_last_edit != stored_notion_edit
        
        # Check if local changed
        local_changed = False
        local_hash = None
        if file_path.exists() and state.get("hash"):
            try:
                current_metadata = get_file_metadata(file_path)
                local_hash = current_metadata.get("hash")
                local_changed = local_hash != state.get("hash")
            except Exception:
                local_changed = True
        
        # Categorize
        if not notion_changed:
            up_to_date += 1
        elif local_changed and notion_changed:
            conflicts.append({
                'file': str(relative_path),
                'notion_edit': notion_last_edit,
                'local_hash': local_hash[:8] if local_hash else None
            })
        elif notion_changed:
            notion_newer.append({
                'file': str(relative_path),
                'notion_edit': notion_last_edit,
                'stored_edit': stored_notion_edit
            })
    
    result = {
        'notion_newer': len(notion_newer),
        'conflicts': len(conflicts),
        'up_to_date': up_to_date,
        'errors': len(errors),
        'changed_files': notion_newer + conflicts
    }
    
    if report_only:
        print()
        print("=" * 60)
        print("Notion Change Check")
        print("=" * 60)
        print()
        print(f"Up-to-date: {up_to_date}")
        print(f"Notion has newer changes: {len(notion_newer)}")
        print(f"Conflicts (both changed): {len(conflicts)}")
        if errors:
            print(f"Errors: {len(errors)}")
        print()
        
        if notion_newer:
            print("Files with Notion changes (run --pull to sync):")
            for item in notion_newer[:10]:
                print(f"  - {item['file']}")
            if len(notion_newer) > 10:
                print(f"  ... and {len(notion_newer) - 10} more")
            print()
        
        if conflicts:
            print("⚠️  CONFLICTS (both Cursor and Notion changed):")
            for item in conflicts[:5]:
                print(f"  - {item['file']}")
            if len(conflicts) > 5:
                print(f"  ... and {len(conflicts) - 5} more")
            print()
            print("Resolve conflicts manually or run --pull (creates .local_backup)")
            print()
        
        print("=" * 60)
    
    return result


def show_sync_status(config, manifest, files_to_sync):
    """Show comprehensive sync status across all 4 folders.
    
    Reports:
    - Files in Cursor but not synced (need sync)
    - Files synced but changed locally (need update)
    - Files with Notion changes (need pull)
    - Files with conflicts (both changed)
    - Files up to date
    - Organized by folder (Knowledge Base, Assistants, Strategy, System)
    """
    print()
    print("=" * 60)
    print("Sync Status Report: Cursor ↔ Notion")
    print("=" * 60)
    print()
    
    # Organize files by folder (canonical: hyphen, normalized matching handles both)
    folder_mapping = {
        "1_Knowledge-Base": "Knowledge Base",  # Canonical: hyphen (matches Cursor rules)
        "2_Assistants-and-Workflows": "Assistants",
        "3_Strategy": "Strategy",  # For XBTO AI and other brands
        "3_Commercial": "Strategy",  # For harperOS (renamed from 3_Strategy)
        "1_Governance": "System"
    }
    
    files_by_folder = {folder: [] for folder in folder_mapping.values()}
    files_by_folder["Other"] = []
    
    # Categorize all files using normalized matching (handles spaces vs hyphens)
    for file_path in files_to_sync:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        parts = relative_path.parts
        
        folder_key = None
        # Try exact match first (fast path)
        for key in folder_mapping:
            if key in parts:
                folder_key = folder_mapping[key]
                break
        
        # If no exact match, try normalized matching (handles variations)
        if not folder_key:
            for part in parts:
                matched_key = find_config_key_by_normalized_match(part, folder_mapping)
                if matched_key:
                    folder_key = folder_mapping[matched_key]
                    break
        
        if not folder_key:
            folder_key = "Other"
        
        files_by_folder[folder_key].append(file_path)
    
    # Get manifest data
    manifest_data = manifest.data.get("files", {})
    
    # Status categories
    status_by_folder = {}
    for folder_name in folder_mapping.values():
        status_by_folder[folder_name] = {
            "not_synced": [],
            "needs_update": [],
            "notion_newer": [],
            "conflicts": [],
            "up_to_date": []
        }
    
    # Check each file
    for folder_name, file_list in files_by_folder.items():
        if folder_name == "Other":
            continue
            
        for file_path in file_list:
            relative_path = Path(file_path).relative_to(BASE_PATH)
            relative_key = str(relative_path)
            
            # Skip excluded files
            if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
                continue
            
            # Skip files that don't exist (stale manifest entries)
            if not file_path.exists():
                continue
            
            file_state = manifest_data.get(relative_key)
            metadata = get_file_metadata(file_path)
            
            if not file_state:
                # Not synced
                status_by_folder[folder_name]["not_synced"].append(relative_path)
            else:
                # Check if changed locally
                local_changed = file_changed(metadata, file_state)
                
                # Check if changed in Notion (if we have notion_id)
                notion_id = file_state.get("notion_page_id")
                notion_changed = False
                if notion_id and not is_binary_file(file_path):
                    page_meta = fetch_page_metadata(config, notion_id)
                    if page_meta:
                        notion_last_edit = page_meta.get("last_edited_time")
                        stored_notion_edit = file_state.get("notion_last_edited")
                        notion_changed = notion_last_edit and notion_last_edit != stored_notion_edit
                
                if local_changed and notion_changed:
                    status_by_folder[folder_name]["conflicts"].append(relative_path)
                elif notion_changed:
                    status_by_folder[folder_name]["notion_newer"].append(relative_path)
                elif local_changed:
                    status_by_folder[folder_name]["needs_update"].append(relative_path)
                else:
                    status_by_folder[folder_name]["up_to_date"].append(relative_path)
    
    # Print summary by folder
    total_not_synced = 0
    total_needs_update = 0
    total_notion_newer = 0
    total_conflicts = 0
    total_up_to_date = 0
    
    for folder_name in folder_mapping.values():
        stats = status_by_folder[folder_name]
        not_synced = len(stats["not_synced"])
        needs_update = len(stats["needs_update"])
        notion_newer = len(stats["notion_newer"])
        conflicts = len(stats["conflicts"])
        up_to_date = len(stats["up_to_date"])
        
        total_not_synced += not_synced
        total_needs_update += needs_update
        total_notion_newer += notion_newer
        total_conflicts += conflicts
        total_up_to_date += up_to_date
        
        total = not_synced + needs_update + notion_newer + conflicts + up_to_date
        if total == 0:
            continue
        
        print(f"📁 {folder_name}")
        print(f"   Up-to-date: {up_to_date}")
        if not_synced > 0:
            print(f"   ⚠ Not synced: {not_synced}")
        if needs_update > 0:
            print(f"   ⚠ Needs update (Cursor changed): {needs_update}")
        if notion_newer > 0:
            print(f"   ⚠ Notion newer (run --pull): {notion_newer}")
        if conflicts > 0:
            print(f"   ⚠ Conflicts (both changed): {conflicts}")
        print()
        
        # Show details for issues
        if not_synced > 0 and not_synced <= 5:
            print(f"   Not synced files:")
            for path in stats["not_synced"][:5]:
                print(f"     - {path}")
            if not_synced > 5:
                print(f"     ... and {not_synced - 5} more")
            print()
        
        if needs_update > 0 and needs_update <= 3:
            print(f"   Needs update:")
            for path in stats["needs_update"][:3]:
                print(f"     - {path}")
            if needs_update > 3:
                print(f"     ... and {needs_update - 3} more")
            print()
        
        if conflicts > 0:
            print(f"   ⚠️  CONFLICTS:")
            for path in stats["conflicts"][:3]:
                print(f"     - {path}")
            if conflicts > 3:
                print(f"     ... and {conflicts - 3} more")
            print()
    
    # Overall summary
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    print(f"Up-to-date: {total_up_to_date}")
    print(f"Not synced: {total_not_synced}")
    print(f"Needs update (Cursor → Notion): {total_needs_update}")
    print(f"Notion newer (Notion → Cursor): {total_notion_newer}")
    print(f"Conflicts: {total_conflicts}")
    print()
    
    if total_not_synced > 0 or total_needs_update > 0:
        print("💡 Run sync to push Cursor changes: python3 cursor_to_notion_sync.py --yes")
    if total_notion_newer > 0:
        print("💡 Run pull to get Notion changes: python3 cursor_to_notion_sync.py --pull")
    if total_conflicts > 0:
        print("⚠️  Resolve conflicts manually before syncing")
    print()


def repair_manifest_state(config, manifest, files_to_sync):
    """Rebuild manifest entries by reconciling local files with existing Notion pages."""
    print_info("Starting manifest repair (read-only, no Notion writes).")
    repaired = 0
    missing = 0
    for idx, file_path in enumerate(files_to_sync, start=1):
        try:
            relative_path = Path(file_path).resolve().relative_to(BASE_PATH)
        except ValueError:
            relative_path = Path(file_path).resolve()
        print_info(f"[Repair {idx}/{len(files_to_sync)}] {relative_path}")
        parent_id = get_folder_hierarchy(config, file_path, create_missing=False)
        if not parent_id:
            manifest.mark_error(file_path, status_detail='missing_parent')
            log_structured('repair', file_path, 'missing_parent', status='warning')
            missing += 1
            continue
        
        title = build_page_title(file_path)
        page_id = search_existing_page(config, title, parent_id)
        if page_id:
            metadata = get_file_metadata(file_path)
            manifest.update_file_state(file_path, page_id, parent_id, 'synced', metadata)
            log_structured('repair', file_path, 'linked_existing_page', status='success', notion_id=page_id)
            repaired += 1
        else:
            manifest.mark_error(file_path, status_detail='not_found')
            log_structured('repair', file_path, 'page_not_found', status='warning')
            missing += 1
    
    manifest.touch_last_sync()
    print()
    print_info(f"Manifest repair complete: {repaired} linked, {missing} missing")
    if missing:
        print_warning("Some files could not be matched. Run full sync to recreate missing pages.")

def load_config(config_file=None):
    """Load configuration from notion_config.json or specified config file"""
    config_dir = Path(__file__).parent.parent / "config"
    
    # Determine which config file to use
    if config_file:
        # Use specified config file (can be relative or absolute)
        if Path(config_file).is_absolute():
            config_path = Path(config_file)
        else:
            config_path = config_dir / config_file
    else:
        # Default: try to auto-detect or use notion_config.json
        # Check for workspace-specific configs first
        config_path = config_dir / "notion_config.json"
        if not config_path.exists():
            # Fallback to xbto config if default doesn't exist
            config_path = config_dir / "xbto_notion_config.json"
    
    if not config_path.exists():
        print_error(f"Config file not found: {config_path}")
        print_info(f"Available configs:")
        for cfg in config_dir.glob("*_notion_config.json"):
            print_info(f"  - {cfg.name}")
        print_info("")
        print_info("Usage: python cursor_to_notion_sync.py --config <config_file>")
        print_info("Example: python cursor_to_notion_sync.py --config xbto_notion_config.json")
        sys.exit(1)
    
    with open(config_path, 'r') as f:
        config = json.load(f)
    
    if not config.get('notion_api_token') or config.get('notion_api_token', '').startswith('YOUR_'):
        print_error(f"Please add your Notion API token to {config_path.name}")
        sys.exit(1)
    
    # Workspace-aware validation
    workspace = config.get('workspace', 'xbto')
    sync_scope = config.get('sync_settings', {}).get('sync_scope', [])
    
    if workspace == 'xbto':
        # Validate XBTO AI folders (canonical: hyphen, normalized matching handles both)
        required_xbto_folders = [
            "XBTO AI/1_Knowledge-Base/",  # Canonical: hyphen (matches Cursor rules)
            "XBTO AI/2_Assistants-and-Workflows/",
            "XBTO AI/3_Strategy/"
        ]
        required_system_folders = [
            "System/Playbooks/",
            "System/Standards/",
            "System/References/",
            "System/Strategy/",
            "System/Templates/",
            "System/Assets/"
        ]
        
        # Check for required folders using normalized matching (handles spaces vs hyphens)
        missing_xbto = []
        for required_folder in required_xbto_folders:
            # Try exact match first
            if required_folder in sync_scope:
                continue
            # Then try normalized matching
            found = False
            normalized_required = normalize_title_for_matching(required_folder)
            for scope_folder in sync_scope:
                if normalize_title_for_matching(scope_folder) == normalized_required:
                    found = True
                    break
            if not found:
                missing_xbto.append(required_folder)
        present_system = [f for f in required_system_folders if f in sync_scope]
        
        if missing_xbto:
            print_error("CRITICAL: sync_scope is missing required XBTO AI root folders!")
            print_error("Missing folders:")
            for folder in missing_xbto:
                print_error(f"  - {folder}")
            sys.exit(1)
        
        if not present_system:
            print_warning("WARNING: No System subfolders found in sync_scope!")
    
    elif workspace == 'harperOS':
        # Validate harperOS folders (canonical: hyphen, Commercial structure)
        required_harperos_folders = [
            "harperOS/1_Knowledge-Base/",  # Canonical: hyphen (matches Cursor rules)
            "harperOS/2_Assistants-and-Workflows/",
            "harperOS/3_Commercial/"  # CRITICAL: Commercial, NOT Strategy
        ]
        present_harperos = [f for f in required_harperos_folders if any(f in scope for scope in sync_scope)]
        if len(present_harperos) < len(required_harperos_folders):
            print_error("ERROR: Missing required harperOS folders in sync_scope!")
            print_error("Required:")
            for folder in required_harperos_folders:
                if folder not in present_harperos:
                    print_error(f"  - {folder}")
            sys.exit(1)
        
        # Validate brand folders
        brand_root_pages = config.get('brand_root_pages', {})
        if not brand_root_pages:
            print_warning("WARNING: No brand_root_pages configured for harperOS workspace")
        
        # Check that sync_scope includes at least one brand
        expected_brands = ['harperOS', 'Sanofi', 'Uniswap']
        present_brands = [b for b in expected_brands if any(b in scope for scope in sync_scope)]
        if not present_brands:
            print_warning("WARNING: No brand folders found in sync_scope!")
    
    return config

def test_notion_connection(config):
    """Test connection to Notion API and verify page/database access"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    print_info("Testing Notion API connection...")
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.get("https://api.notion.com/v1/users/me", headers=headers, timeout=10)
        if response.status_code == 200:
            user = response.json()
            print_success(f"Connected as: {user.get('name', 'Unknown')}")
        else:
            print_error(f"API connection failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Connection error: {e}")
        return False
    
    # Test root page/database access (workspace-aware)
    workspace = config.get('workspace', 'xbto')
    if workspace == 'xbto':
        page_id = config.get('xbto_ai_root_page_id') or config.get('xbto_ai_hq_page_id')
        if not page_id:
            print_error("xbto_ai_root_page_id not configured")
            return False
        page_name = "XBTO AI HQ"
    elif workspace == 'harperOS':
        # For harperOS workspace, use first brand root page for test
        brand_root_pages = config.get('brand_root_pages', {})
        if not brand_root_pages:
            print_error("brand_root_pages not configured for harperOS workspace")
            return False
        page_id = list(brand_root_pages.values())[0]
        page_name = list(brand_root_pages.keys())[0]
    else:
        print_error(f"Unknown workspace: {workspace}")
        return False
    
    if page_id:
        try:
            # First try as page
            _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
            response = requests.get(f"https://api.notion.com/v1/pages/{page_id}", headers=headers, timeout=10)
            if response.status_code == 200:
                page = response.json()
                page_title = page['properties'].get('title', {}).get('title', [{}])[0].get('plain_text', page_name)
                print_success(f"Access confirmed to page: {page_title}")
            elif response.status_code == 400 and 'database' in response.text.lower():
                # It's a database, try database endpoint
                _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                response = requests.get(f"https://api.notion.com/v1/databases/{page_id}", headers=headers, timeout=10)
                if response.status_code == 200:
                    db = response.json()
                    db_title = db.get('title', [{}])[0].get('plain_text', page_name)
                    print_success(f"Access confirmed to database: {db_title}")
                else:
                    print_error(f"Cannot access database (ID: {page_id})")
                    print_warning("Make sure you've shared the database with your Notion integration!")
                    return False
            else:
                # For harperOS workspace, make this a warning (pages might be created during sync)
                if workspace == 'harperOS':
                    print_warning(f"Cannot access {page_name} (ID: {page_id})")
                    print_warning("This is OK - pages will be created/accessed during sync if needed")
                    return True  # Allow sync to proceed
                else:
                    print_error(f"Cannot access {page_name} (ID: {page_id})")
                    print_warning("Make sure you've shared the page/database with your Notion integration!")
                    return False
        except Exception as e:
            print_error(f"Access error: {e}")
            return False
    
    return True

def parse_frontmatter(content):
    """Extract frontmatter from markdown content"""
    frontmatter = {}
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            if HAS_YAML:
                try:
                    frontmatter = yaml.safe_load(parts[1]) or {}
                except:
                    pass
    return frontmatter

def parse_markdown_to_rich_text(text):
    """Parse markdown bold syntax (**text**) and convert to Notion rich_text format"""
    if not text:
        return []
    
    rich_text = []
    current_pos = 0
    
    # Find all **bold** patterns
    import re
    pattern = r'\*\*([^\*]+)\*\*'
    
    for match in re.finditer(pattern, text):
        # Add text before bold as plain text
        if match.start() > current_pos:
            plain_text = text[current_pos:match.start()]
            if plain_text:
                rich_text.append({
                    "type": "text",
                    "text": {"content": plain_text}
                })
        
        # Add bold text with annotation
        bold_text = match.group(1)
        rich_text.append({
            "type": "text",
            "text": {"content": bold_text},
            "annotations": {"bold": True}
        })
        
        current_pos = match.end()
    
    # Add remaining text after last bold
    if current_pos < len(text):
        remaining_text = text[current_pos:]
        if remaining_text:
            rich_text.append({
                "type": "text",
                "text": {"content": remaining_text}
            })
    
    # If no bold found, return plain text
    if not rich_text:
        rich_text = [{"type": "text", "text": {"content": text}}]
    
    return rich_text

def split_long_text(text, max_length=2000):
    """Split text into chunks that fit Notion's 2000 char limit"""
    if len(text) <= max_length:
        return [text]
    
    chunks = []
    current_chunk = ""
    
    # Try to split at sentence boundaries first
    sentences = text.split('. ')
    for sentence in sentences:
        if len(current_chunk) + len(sentence) + 2 <= max_length:
            current_chunk += sentence + '. '
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            # If single sentence is too long, split by words
            if len(sentence) > max_length:
                words = sentence.split(' ')
                temp_chunk = ""
                for word in words:
                    if len(temp_chunk) + len(word) + 1 <= max_length:
                        temp_chunk += word + ' '
                    else:
                        if temp_chunk:
                            chunks.append(temp_chunk.strip())
                        temp_chunk = word + ' '
                current_chunk = temp_chunk
            else:
                current_chunk = sentence + '. '
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks

def markdown_to_notion_blocks(content):
    """Convert markdown content to Notion blocks with proper formatting"""
    blocks = []
    
    # Handle frontmatter - preserve it as formatted text blocks
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            # Skip YAML-style frontmatter, but preserve **bold** style frontmatter
            content = parts[2].strip()
    
    # Check if content starts with **Key**: value format (our frontmatter style)
    lines = content.split('\n')
    frontmatter_lines = []
    content_start_idx = 0
    
    for i, line in enumerate(lines):
        # Detect frontmatter pattern: **Key**: value
        if line.strip().startswith('**') and ':' in line and not line.strip().startswith('##'):
            frontmatter_lines.append(line)
            content_start_idx = i + 1
        elif line.strip() == '' and frontmatter_lines:
            # Empty line after frontmatter
            content_start_idx = i + 1
            continue
        elif line.strip() == '---' and frontmatter_lines:
            # Separator after frontmatter
            content_start_idx = i + 1
            break
        elif frontmatter_lines and line.strip() and not line.strip().startswith('**'):
            # Non-empty line that's not frontmatter, stop collecting
            break
    
    # Add frontmatter as separate single-line paragraphs
    for fm_line in frontmatter_lines:
        if fm_line.strip():
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": parse_markdown_to_rich_text(fm_line.strip())
                }
            })
    
    # Add separator after frontmatter if it existed
    if frontmatter_lines:
        blocks.append({
            "object": "block",
            "type": "divider",
            "divider": {}
        })
    
    # Process remaining content
    lines = lines[content_start_idx:]
    current_paragraph = []
    
    for line in lines:
        line = line.rstrip()
        
        # Headings
        if line.startswith('# '):
            if current_paragraph:
                para_text = ' '.join(current_paragraph)
                for chunk in split_long_text(para_text):
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": parse_markdown_to_rich_text(chunk)
                        }
                    })
                current_paragraph = []
            blocks.append({
                "object": "block",
                "type": "heading_1",
                "heading_1": {
                    "rich_text": parse_markdown_to_rich_text(line[2:].strip())
                }
            })
        elif line.startswith('## '):
            if current_paragraph:
                para_text = ' '.join(current_paragraph)
                for chunk in split_long_text(para_text):
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": parse_markdown_to_rich_text(chunk)
                        }
                    })
                current_paragraph = []
            blocks.append({
                "object": "block",
                "type": "heading_2",
                "heading_2": {
                    "rich_text": parse_markdown_to_rich_text(line[3:].strip())
                }
            })
        elif line.startswith('### '):
            if current_paragraph:
                para_text = ' '.join(current_paragraph)
                for chunk in split_long_text(para_text):
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": parse_markdown_to_rich_text(chunk)
                        }
                    })
                current_paragraph = []
            blocks.append({
                "object": "block",
                "type": "heading_3",
                "heading_3": {
                    "rich_text": parse_markdown_to_rich_text(line[4:].strip())
                }
            })
        elif line.startswith('- ') or line.startswith('* '):
            if current_paragraph:
                para_text = ' '.join(current_paragraph)
                for chunk in split_long_text(para_text):
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": parse_markdown_to_rich_text(chunk)
                        }
                    })
                current_paragraph = []
            list_text = line[2:].strip()
            # Split long list items too
            for chunk in split_long_text(list_text):
                blocks.append({
                    "object": "block",
                    "type": "bulleted_list_item",
                    "bulleted_list_item": {
                        "rich_text": parse_markdown_to_rich_text(chunk)
                    }
                })
        elif line.strip() == '':
            if current_paragraph:
                para_text = ' '.join(current_paragraph)
                for chunk in split_long_text(para_text):
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": parse_markdown_to_rich_text(chunk)
                        }
                    })
                current_paragraph = []
        else:
            current_paragraph.append(line)
    
    if current_paragraph:
        para_text = ' '.join(current_paragraph)
        for chunk in split_long_text(para_text):
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": parse_markdown_to_rich_text(chunk)
                }
            })
    
    # Return all blocks (will be batched in upload function)
    return blocks

def get_cached_pages(config, parent_page_id, retry_count=3):
    """Get all pages in a folder, with caching and retry logic to avoid timeouts"""
    global _pages_cache
    
    if parent_page_id in _pages_cache:
        return _pages_cache[parent_page_id]
    
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28"
    }
    
    pages = []
    for attempt in range(retry_count):
        try:
            response = requests.get(
                f"https://api.notion.com/v1/blocks/{parent_page_id}/children?page_size=100",
                headers=headers,
                timeout=10  # Reduced timeout, will retry
            )
            
            if response.status_code == 200:
                results = response.json().get('results', [])
                for child in results:
                    if child.get('type') == 'child_page':
                        child_title = child.get('child_page', {}).get('title', '')
                        pages.append({
                            'id': child['id'],
                            'title': child_title,
                            'normalized': normalize_title_for_matching(child_title)
                        })
                # Success - cache and return
                _pages_cache[parent_page_id] = pages
                return pages
            else:
                if attempt < retry_count - 1:
                    print_warning(f"API error {response.status_code}, retrying... ({attempt + 1}/{retry_count})")
                    import time
                    time.sleep(1)
        except requests.exceptions.Timeout:
            if attempt < retry_count - 1:
                print_warning(f"Timeout fetching pages, retrying... ({attempt + 1}/{retry_count})")
                import time
                time.sleep(1)
            else:
                print_error(f"Timeout after {retry_count} attempts")
        except Exception as e:
            if attempt < retry_count - 1:
                print_warning(f"Error fetching pages: {e}, retrying... ({attempt + 1}/{retry_count})")
                import time
                time.sleep(1)
            else:
                print_error(f"Error fetching pages after {retry_count} attempts: {e}")
    
    # Return empty list if all retries failed
    _pages_cache[parent_page_id] = pages
    return pages

def search_existing_page(config, title, parent_page_id, debug=False):
    """Search for an existing page using normalized title matching"""
    normalized_title = normalize_title_for_matching(title)
    
    if debug:
        print_info(f"[DEBUG] Searching for page: '{title}' (normalized: '{normalized_title}') under parent: {parent_page_id[:8]}...")
    
    # Get cached pages for this folder
    pages = get_cached_pages(config, parent_page_id)
    
    # Find matches by normalized title
    matches = []
    for page in pages:
        if page['normalized'] == normalized_title:
            matches.append({
                'id': page['id'],
                'title': page['title'],
                'is_exact_match': page['title'] == title
            })
    
    if matches:
        # Prefer exact match if available
        exact_match = next((m for m in matches if m['is_exact_match']), None)
        if exact_match:
            if debug:
                print_info(f"[DEBUG] Found exact match: '{exact_match['title']}' ({exact_match['id'][:8]}...)")
            return exact_match['id']
        
        # Otherwise use first normalized match
        if len(matches) > 1:
            print_warning(f"Found {len(matches)} pages matching '{title}' (normalized), updating: '{matches[0]['title']}'")
        if debug:
            print_info(f"[DEBUG] Found normalized match: '{matches[0]['title']}' ({matches[0]['id'][:8]}...)")
        return matches[0]['id']
    
    return None

def update_notion_page(config, page_id, title, content):
    """Update an existing Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    blocks = markdown_to_notion_blocks(content)
    
    # Delete all existing blocks
    try:
        # Get all blocks
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{page_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            existing_blocks = response.json().get('results', [])
            for block in existing_blocks:
                try:
                    _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                    requests.delete(
                        f"https://api.notion.com/v1/blocks/{block['id']}",
                        headers=headers,
                        timeout=10
                    )
                except:
                    pass  # Skip archived blocks
    except:
        pass
    
    # Append new blocks in batches of 100
    if blocks:
        try:
            # Upload in batches of 100 blocks (Notion API limit)
            for i in range(0, len(blocks), 100):
                batch = blocks[i:i+100]
                _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                response = requests.patch(
                    f"https://api.notion.com/v1/blocks/{page_id}/children",
                    headers=headers,
                    json={"children": batch},
                    timeout=10
                )
                if response.status_code != 200:
                    print_warning(f"Failed to append blocks {i}-{i+len(batch)}: {response.status_code}")
                    return None
            return True  # Success if all batches uploaded
        except Exception as e:
            print_error(f"Error updating blocks: {e}")
            return None
    
    return None

def unarchive_page(config, page_id):
    """Unarchive a Notion page"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json={"archived": False},
            timeout=10
        )
        return response.status_code == 200
    except:
        return False

def get_or_create_folder_page(config, folder_name, parent_id, create_missing=True):
    """Get or create a folder page (regular page)."""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # First, ensure parent is not archived
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        parent_response = requests.get(
            f"https://api.notion.com/v1/pages/{parent_id}",
            headers=headers,
            timeout=10
        )
        if parent_response.status_code == 200:
            parent_data = parent_response.json()
            if parent_data.get('archived'):
                print_info(f"Unarchiving parent page: {parent_id[:8]}...")
                unarchive_page(config, parent_id)
    except:
        pass
    
    # Search for existing folder page using normalized matching
    # OPTION 1 FIX: Use normalized matching to find existing folders regardless of naming (hyphens vs spaces)
    # This prevents duplicates when folders were created with different naming conventions
    normalized_search_name = normalize_title_for_matching(folder_name)
    
    # Handle folder renames (word-level changes that normalized matching can't handle)
    # Map old folder names to new folder names for matching
    folder_rename_mappings = {
        '2_Assistants-and-Agents': '2_Assistants-and-Workflows',
        '2_Assistants-and-Workflows': '2_Assistants-and-Workflows',  # Canonical name
    }
    
    # Get alternative search names (old folder names that map to this folder)
    alternative_search_names = set([normalize_title_for_matching(folder_name)])
    for old_name, new_name in folder_rename_mappings.items():
        if folder_name == new_name:
            # We're looking for new name, also search for old name
            alternative_search_names.add(normalize_title_for_matching(old_name))
        elif folder_name == old_name:
            # We're looking for old name, also search for new name
            alternative_search_names.add(normalize_title_for_matching(new_name))
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.get(
            f"https://api.notion.com/v1/blocks/{parent_id}/children?page_size=100",
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            results = response.json().get('results', [])
            for child in results:
                if child.get('type') == 'child_page':
                    child_title = child.get('child_page', {}).get('title', '')
                    # OPTION 1 FIX: Try exact match first (fast path), then normalized match (handles renames)
                    if child_title == folder_name:
                        # Exact match found - use it
                        page_id = child['id']
                    elif normalize_title_for_matching(child_title) in alternative_search_names:
                        # Normalized match found - folder exists with different naming (spaces vs hyphens) or old name
                        # Reuse existing folder to prevent duplicates
                        page_id = child['id']
                    else:
                        continue  # No match, check next child
                    
                    # Check if archived and unarchive if needed
                    try:
                        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                        page_response = requests.get(
                            f"https://api.notion.com/v1/pages/{page_id}",
                            headers=headers,
                            timeout=10
                        )
                        if page_response.status_code == 200:
                            page_data = page_response.json()
                            if page_data.get('archived'):
                                print_info(f"Unarchiving folder page: {child_title}")
                                unarchive_page(config, page_id)
                    except:
                        pass
                    return page_id
    except:
        pass
    
    if not create_missing:
        return None
    
    # Create folder page as child of parent page
    payload = {
        "parent": {"page_id": parent_id},
        "properties": {
            "title": {
                "title": [{"text": {"content": folder_name}}]
            }
        }
    }
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.post("https://api.notion.com/v1/pages", 
                                headers=headers, 
                                json=payload,
                                timeout=10)
        if response.status_code == 200:
            return response.json()['id']
        elif response.status_code == 400:
            # Might be archived ancestor issue - try unarchiving parent again
            error_data = response.json()
            error_msg = error_data.get('message', '')
            if 'archived ancestor' in error_msg.lower():
                print_info(f"Parent page archived, unarchiving: {parent_id[:8]}...")
                if unarchive_page(config, parent_id):
                    # Retry creation
                    _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                    response = requests.post("https://api.notion.com/v1/pages", 
                                            headers=headers, 
                                            json=payload,
                                            timeout=10)
                    if response.status_code == 200:
                        return response.json()['id']
            elif 'object_not_found' in error_msg.lower() or 'restricted' in error_msg.lower():
                print_error(f"Cannot access parent page {parent_id[:8]}... - page may not be shared with integration")
                print_info(f"Please share the root page with your Notion integration and try again")
        elif response.status_code == 404:
            print_error(f"Parent page not found: {parent_id[:8]}... - page may not be shared with integration")
            print_info(f"Please share the root page with your Notion integration and try again")
        else:
            error_data = response.json() if response.content else {}
            error_msg = error_data.get('message', f'HTTP {response.status_code}')
            print_warning(f"Could not create folder '{folder_name}': {error_msg}")
    except Exception as e:
        print_warning(f"Could not create folder page '{folder_name}': {e}")
    
    return None

# Cache for folder pages to avoid repeated API calls
_folder_cache = {}

# Cache for pages in each folder (to avoid repeated API calls and enable normalized matching)
_pages_cache = {}

# Progress tracking
_sync_progress = {
    'current': 0,
    'total': 0,
    'last_update': 0
}

def normalize_title_for_matching(title):
    """Normalize title for comparison - handles spaces, underscores, dashes, camelCase"""
    import re
    # Replace underscores and dashes with spaces
    text = title.replace('_', ' ').replace('-', ' ')
    # Split camelCase (but preserve existing spaces)
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    # Collapse multiple spaces to single space
    text = re.sub(r'\s+', ' ', text)
    # Lowercase and strip
    return text.strip().lower()

def find_config_key_by_normalized_match(folder_name, config_dict):
    """Find config key using normalized matching (handles spaces vs hyphens).
    
    Returns the actual config key if found, None otherwise.
    This prevents duplicates when folder names vary (e.g., '1_Knowledge Base' vs '1_Knowledge-Base').
    """
    # First try exact match (fast path)
    if folder_name in config_dict:
        return folder_name
    
    # Then try normalized matching
    normalized_search = normalize_title_for_matching(folder_name)
    for config_key in config_dict.keys():
        if normalize_title_for_matching(config_key) == normalized_search:
            return config_key
    
    return None

def get_folder_hierarchy(config, file_path, create_missing=True):
    """Build folder hierarchy and return the final parent page ID for file placement."""
    global _folder_cache
    
    relative_path = Path(file_path).resolve().relative_to(BASE_PATH)
    
    # Get folder parts (excluding filename)
    parts = relative_path.parts[:-1]  # Remove filename
    
    # Determine root page based on workspace
    workspace = config.get('workspace', 'xbto')
    root_page_id = None
    start_index = 0
    
    if workspace == 'harperOS':
        # For harperOS workspace, use brand_root_pages
        brand_root_pages = config.get('brand_root_pages', {})
        # Map harperOS folder to harperOS brand in Notion
        if len(parts) > 0 and parts[0] == 'harperOS':
            # harperOS/ folder maps to 'harperOS' brand in Notion
            root_page_id = brand_root_pages.get('harperOS')
            if not root_page_id:
                print_warning(f"DEBUG: brand_root_pages={brand_root_pages}, parts[0]={parts[0] if len(parts) > 0 else 'N/A'}")
            start_index = 1  # Skip harperOS, start from next folder
        elif len(parts) > 0 and parts[0] in brand_root_pages:
            # Direct brand folder (Sanofi, Uniswap)
            root_page_id = brand_root_pages[parts[0]]
            start_index = 1
        else:
            # Default to harperOS brand if no match
            root_page_id = brand_root_pages.get('harperOS')
    else:
        # XBTO workspace
        root_page_id = config.get('xbto_ai_hq_page_id')
    
    if not root_page_id:
        print_warning(f"No root folder mapping for: {relative_path}")
        return None
    
    current_parent_id = root_page_id
    
    # Build cache key path
    cache_path = []
    
    # Navigate/create folder structure (skip root folder parts already handled)
    for folder_name in parts[start_index:]:
        # Skip XBTO-specific folders (only for XBTO workspace)
        if workspace == 'xbto' and folder_name in ["Main", "XBTO", "Knowledge"]:
            continue
        
        # OPTION 1 FIX: Use original folder name (no normalization)
        # Map folder names only for legacy compatibility (if needed)
        folder_name_mapping = {
            '02_AI-Knowledge-Base_and_Instructions': '02_CustomGPT-Files-and-Instructions',
            '02_CustomGPT-Files-and-Instructions': '02_CustomGPT-Files-and-Instructions',
            '01_Product-Docs': '01_Product-Docs',
            'Z_Reference-and-Archive': 'Z_Reference-and-Archive'
        }
        
        # Use mapped name if available, otherwise use original folder name (no normalization)
        if folder_name in folder_name_mapping:
            display_name = folder_name_mapping[folder_name]
        else:
            display_name = folder_name  # OPTION 1 FIX: Use original name, no normalization
        cache_path.append(display_name)
        
        # Check cache first
        cache_key = '/'.join(cache_path)
        if cache_key in _folder_cache:
            current_parent_id = _folder_cache[cache_key]
            continue
        
        # Get or create folder page
        folder_page_id = get_or_create_folder_page(
            config,
            display_name,
            current_parent_id,
            create_missing=create_missing
        )
        
        if folder_page_id:
            current_parent_id = folder_page_id
            _folder_cache[cache_key] = folder_page_id  # Cache it
        else:
            if create_missing:
                print_warning(f"Could not create folder: {display_name}, using root")
            return None
    
    return current_parent_id


def get_category_for_file(config, file_path):
    """Determine the Category property value based on file path.
    
    Uses category_mapping from config to map folder names to categories.
    Returns: Knowledge, Assistants, Strategy, or System
    """
    relative_path = Path(file_path).resolve().relative_to(BASE_PATH)
    parts = relative_path.parts
    
    category_mapping = config.get('sync_settings', {}).get('category_mapping', {})
    
    # Check each part of the path against the mapping
    for part in parts:
        if part in category_mapping:
            return category_mapping[part]
    
    # Default fallback based on common patterns
    path_str = str(relative_path).lower()
    if 'knowledge' in path_str:
        return 'Knowledge'
    elif 'assistant' in path_str or 'agent' in path_str:
        return 'Assistants'
    elif 'strategy' in path_str:
        return 'Strategy'
    elif 'system' in path_str or 'governance' in path_str:
        return 'System'
    
    return 'Knowledge'  # Default


def create_database_entry(config, title, content, category, file_path=None):
    """Create a new entry in the XBTO AI database.
    
    Args:
        config: Configuration dict with API token and database ID
        title: Page title
        content: Markdown content to convert to Notion blocks
        category: Category property value (Knowledge, Assistants, Strategy, System)
        file_path: Optional file path for metadata
    
    Returns:
        Created page data dict or None on failure
    """
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    database_id = config.get('xbto_ai_database_id') or config.get('xbto_ai_hq_page_id')
    
    blocks = markdown_to_notion_blocks(content)
    
    # Database entry properties
    page_properties = {
        "Name": {
            "title": [{"text": {"content": title}}]
        },
        "Category": {
            "select": {"name": category}
        }
    }
    
    # Notion API limit: 100 blocks per request
    initial_blocks = blocks[:100]
    remaining_blocks = blocks[100:]
    
    payload = {
        "parent": {"database_id": database_id},
        "properties": page_properties,
        "children": initial_blocks
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            page_data = response.json()
            page_id = page_data['id']
            
            # Append remaining blocks in batches of 100
            if remaining_blocks:
                for i in range(0, len(remaining_blocks), 100):
                    batch = remaining_blocks[i:i+100]
                    try:
                        append_response = requests.patch(
                            f"https://api.notion.com/v1/blocks/{page_id}/children",
                            headers=headers,
                            json={"children": batch},
                            timeout=30
                        )
                        if append_response.status_code != 200:
                            print_warning(f"Failed to append blocks {i}-{i+len(batch)}: {append_response.status_code}")
                    except Exception as e:
                        print_warning(f"Error appending blocks: {e}")
            
            return page_data
        else:
            print_error(f"Failed to create database entry: {response.status_code}")
            print_error(response.text[:500])
            return None
    except Exception as e:
        print_error(f"Error creating database entry: {e}")
        return None


def update_database_entry(config, page_id, title, content, category):
    """Update an existing database entry.
    
    Args:
        config: Configuration dict
        page_id: Existing Notion page ID
        title: New title
        content: New markdown content
        category: Category property value
    
    Returns:
        True on success, False on failure
    """
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # Update properties
    properties_payload = {
        "properties": {
            "Name": {
                "title": [{"text": {"content": title}}]
            },
            "Category": {
                "select": {"name": category}
            }
        }
    }
    
    try:
        # Update properties
        response = requests.patch(
            f"https://api.notion.com/v1/pages/{page_id}",
            headers=headers,
            json=properties_payload,
            timeout=30
        )
        
        if response.status_code != 200:
            print_error(f"Failed to update properties: {response.status_code}")
            return False
        
        # Clear existing content and replace with new
        # First, get existing blocks
        existing_blocks = []
        start_cursor = None
        while True:
            params = {"page_size": 100}
            if start_cursor:
                params["start_cursor"] = start_cursor
            
            blocks_response = requests.get(
                f"https://api.notion.com/v1/blocks/{page_id}/children",
                headers=headers,
                params=params,
                timeout=30
            )
            
            if blocks_response.status_code != 200:
                break
            
            data = blocks_response.json()
            existing_blocks.extend(data.get("results", []))
            
            if not data.get("has_more"):
                break
            start_cursor = data.get("next_cursor")
        
        # Delete existing blocks
        for block in existing_blocks:
            try:
                requests.delete(
                    f"https://api.notion.com/v1/blocks/{block['id']}",
                    headers=headers,
                    timeout=10
                )
            except:
                pass
        
        # Add new content
        new_blocks = markdown_to_notion_blocks(content)
        for i in range(0, len(new_blocks), 100):
            batch = new_blocks[i:i+100]
            try:
                requests.patch(
                    f"https://api.notion.com/v1/blocks/{page_id}/children",
                    headers=headers,
                    json={"children": batch},
                    timeout=30
                )
            except Exception as e:
                print_warning(f"Error adding blocks: {e}")
        
        return True
    except Exception as e:
        print_error(f"Error updating database entry: {e}")
        return False


def search_database_entry(config, title):
    """Search for an existing entry in the database by title.
    
    Returns: Page ID if found, None otherwise
    """
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    database_id = config.get('xbto_ai_database_id') or config.get('xbto_ai_hq_page_id')
    
    payload = {
        "filter": {
            "property": "Name",
            "title": {
                "equals": title
            }
        }
    }
    
    try:
        response = requests.post(
            f"https://api.notion.com/v1/databases/{database_id}/query",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            results = response.json().get("results", [])
            if results:
                return results[0]["id"]
        return None
    except Exception as e:
        print_warning(f"Error searching database: {e}")
        return None


def create_notion_page(config, title, content, parent_page_id=None, properties=None):
    """Create a new page as child of folder page (regular page, not database entry)"""
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    frontmatter = parse_frontmatter(content)
    blocks = markdown_to_notion_blocks(content)
    
    # Use parent page (folder) if provided, otherwise use root
    if parent_page_id:
        parent = {"page_id": parent_page_id}
        # Ensure parent is not archived
        try:
            _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
            parent_response = requests.get(
                f"https://api.notion.com/v1/pages/{parent_page_id}",
                headers=headers,
                timeout=10
            )
            if parent_response.status_code == 200:
                parent_data = parent_response.json()
                if parent_data.get('archived'):
                    print_info(f"Unarchiving parent page: {parent_page_id[:8]}...")
                    unarchive_page(config, parent_page_id)
        except:
            pass
    else:
        parent = {"page_id": config.get('xbto_ai_hq_page_id')}
    
    # Regular page properties (not database entry)
    page_properties = {
        "title": {
            "title": [{"text": {"content": title}}]
        }
    }
    
    # Notion API limit: 100 blocks per request
    # Upload first 100 blocks, then append remaining in batches
    initial_blocks = blocks[:100]
    remaining_blocks = blocks[100:]
    
    payload = {
        "parent": parent,
        "properties": page_properties,
        "children": initial_blocks
    }
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.post("https://api.notion.com/v1/pages", 
                                headers=headers, 
                                json=payload,
                                timeout=10)
        if response.status_code == 200:
            page_data = response.json()
            page_id = page_data['id']
            
            # Append remaining blocks in batches of 100
            if remaining_blocks:
                for i in range(0, len(remaining_blocks), 100):
                    batch = remaining_blocks[i:i+100]
                    try:
                        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                        append_response = requests.patch(
                            f"https://api.notion.com/v1/blocks/{page_id}/children",
                            headers=headers,
                            json={"children": batch},
                            timeout=10
                        )
                        if append_response.status_code != 200:
                            print_warning(f"Failed to append blocks {i}-{i+len(batch)}: {append_response.status_code}")
                    except Exception as e:
                        print_warning(f"Error appending blocks: {e}")
            
            return page_data
        elif response.status_code == 400:
            error_data = response.json()
            if 'archived ancestor' in error_data.get('message', '').lower():
                # Try to find and unarchive the ancestor
                if parent_page_id:
                    print_info(f"Ancestor archived, attempting to unarchive parent: {parent_page_id[:8]}...")
                    if unarchive_page(config, parent_page_id):
                        # Retry creation
                        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
                        response = requests.post("https://api.notion.com/v1/pages", 
                                                headers=headers, 
                                                json=payload,
                                                timeout=10)
                        if response.status_code == 200:
                            return response.json()
            print_error(f"Failed to create page: {response.status_code}")
            print_error(response.text)
            return None
        else:
            print_error(f"Failed to create page: {response.status_code}")
            print_error(response.text)
            return None
    except Exception as e:
        print_error(f"Error creating page: {e}")
        return None

def append_placeholder_block(config, parent_page_id, filename, file_type="file"):
    """Append a plain text placeholder to a parent page.
    
    Instead of creating a child page for binary/input files,
    append inline text showing the filename with a 📄 prefix.
    
    Args:
        config: Configuration dict
        parent_page_id: The parent page to append to
        filename: The filename to display
        file_type: Type hint (pdf, docx, input, etc.)
    
    Returns:
        True on success, False on failure
    """
    headers = {
        "Authorization": f"Bearer {config['notion_api_token']}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # Create a simple paragraph with the filename (gray/muted color)
    block = {
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": [
                {
                    "type": "text",
                    "text": {"content": f"📄 {filename}"},
                    "annotations": {"color": "gray"}
                }
            ]
        }
    }
    
    payload = {"children": [block]}
    
    try:
        _rate_limiter.wait_if_needed()  # PHASE 3 FIX: Rate limiting
        response = requests.patch(
            f"https://api.notion.com/v1/blocks/{parent_page_id}/children",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return True
        else:
            print_warning(f"Failed to append placeholder: {response.status_code}")
            return False
    except Exception as e:
        print_warning(f"Error appending placeholder: {e}")
        return False


def get_root_parent_page(config, file_path):
    """Get the root Notion parent page ID based on file path.
    
    Maps Cursor root folders to pre-created Notion pages:
    - XBTO AI/1_Knowledge-Base/ → Knowledge Base page (canonical: hyphen)
    - XBTO AI/2_Assistants-and-Workflows/ → Assistants page
    - XBTO AI/3_Strategy/ → Strategy page
    - System/ → System page (at workspace root)
    
    Uses normalized matching to handle variations (spaces vs hyphens).
    """
    relative_path = Path(file_path).resolve().relative_to(BASE_PATH)
    parts = relative_path.parts
    
    root_folder_pages = config.get('root_folder_pages', {})
    
    # Check for matching root folder using normalized matching (handles spaces vs hyphens)
    for part in parts:
        matched_key = find_config_key_by_normalized_match(part, root_folder_pages)
        if matched_key:
            return root_folder_pages[matched_key], matched_key
    
    # Fallback to root page
    return config.get('xbto_ai_root_page_id'), None


def prebuild_folder_hierarchy(config, all_files):
    """PHASE 3 FIX: Pre-build all folder pages to avoid timeouts during sync.
    
    Collects unique folder paths from all files and creates them once.
    Populates _folder_cache for fast lookups during file sync.
    """
    global _folder_cache, _pages_cache
    
    print()
    print("=" * 60)
    print("Phase 1: Pre-building Folder Structure")
    print("=" * 60)
    print()
    
    # Collect unique folder paths
    folder_paths = set()
    for file_path in all_files:
        relative_path = Path(file_path).relative_to(BASE_PATH)
        parts = relative_path.parts[:-1]  # Exclude filename
        
        # Build folder path incrementally
        for i in range(1, len(parts) + 1):
            folder_path = Path(*parts[:i])
            folder_paths.add(folder_path)
    
    print_info(f"Found {len(folder_paths)} unique folder paths to create/verify")
    print()
    
    # Sort by depth (shallow first) - ensures parent folders created before children
    folder_paths = sorted(folder_paths, key=lambda p: len(p.parts))
    
    # Pre-build folders
    created = 0
    existing = 0
    errors = 0
    
    root_folder_pages = config.get('root_folder_pages', {})
    brand_root_pages = config.get('brand_root_pages', {})
    
    for folder_path in folder_paths:
        parts = folder_path.parts
        
        # Find root
        root_page_id = None
        start_index = 0
        
        if len(parts) >= 1 and parts[0] in brand_root_pages:
            root_page_id = brand_root_pages[parts[0]]
            start_index = 1
        else:
            # Use normalized matching for config lookup (handles spaces vs hyphens)
            for i, part in enumerate(parts):
                matched_key = find_config_key_by_normalized_match(part, root_folder_pages)
                if matched_key:
                    root_page_id = root_folder_pages[matched_key]
                    start_index = i + 1
                    break
            
            if not root_page_id and len(parts) >= 2 and parts[0] == "XBTO AI":
                matched_key = find_config_key_by_normalized_match(parts[1], root_folder_pages)
                if matched_key:
                    root_page_id = root_folder_pages[matched_key]
                    start_index = 2
            elif len(parts) >= 1 and parts[0] == "System":
                if "System" in root_folder_pages:
                    root_page_id = root_folder_pages["System"]
                    start_index = 1
        
        if not root_page_id:
            continue
        
        # Build hierarchy
        current_parent = root_page_id
        remaining = parts[start_index:]
        
        for folder_name in remaining:
            if folder_name.startswith('.') or folder_name == '__pycache__':
                continue
            
            # Check cache first
            cache_key = f"{current_parent}/{folder_name}"
            if cache_key in _folder_cache:
                current_parent = _folder_cache[cache_key]
                existing += 1
                continue
            
            try:
                folder_id = get_or_create_folder_page(config, folder_name, current_parent, create_missing=True)
                if folder_id:
                    _folder_cache[cache_key] = folder_id
                    current_parent = folder_id
                    created += 1
                    if created <= 10:
                        print(f"  [{created}] Created/verified: {'/'.join(parts[:parts.index(folder_name)+1])}")
                else:
                    errors += 1
            except Exception as e:
                errors += 1
                print_warning(f"  ✗ Error creating {folder_name}: {e}")
    
    print()
    print_success(f"Pre-build complete: {created} folders created/verified, {existing} existing, {errors} errors")
    print()
    return created, errors


def get_nested_parent_page(config, file_path):
    """Build nested folder hierarchy and return the parent page ID for the file.
    
    Uses cached folder mappings from prebuild_folder_hierarchy() for fast lookups.
    Only creates folders if not in cache (fallback for edge cases).
    
    Example: XBTO AI/1_Knowledge-Base/BD_Sales/KNW_file.md (canonical: hyphen)
    → Returns page ID for BD_Sales (from cache if pre-built)
    
    Uses normalized matching to handle variations (spaces vs hyphens).
    """
    global _folder_cache
    
    relative_path = Path(file_path).resolve().relative_to(BASE_PATH)
    parts = relative_path.parts[:-1]  # Exclude filename
    
    root_folder_pages = config.get('root_folder_pages', {})
    brand_root_pages = config.get('brand_root_pages', {})
    
    # Find which root folder this file belongs to
    root_page_id = None
    start_index = 0
    
    # Check for brand folders first (harperOS, Sanofi, Uniswap)
    # Map harperOS folder to harperOS brand
    if len(parts) >= 1 and parts[0] == 'harperOS':
        # harperOS files map to harperOS brand
        root_page_id = brand_root_pages.get('harperOS')
        start_index = 1  # Skip harperOS, start from next folder
    elif len(parts) >= 1 and parts[0] in brand_root_pages:
        brand_name = parts[0]
        root_page_id = brand_root_pages[brand_name]
        start_index = 1
    else:
        # Check for XBTO AI or System structure using normalized matching
        for i, part in enumerate(parts):
            matched_key = find_config_key_by_normalized_match(part, root_folder_pages)
            if matched_key:
                root_page_id = root_folder_pages[matched_key]
                start_index = i + 1
                break
        
        if not root_page_id:
            if len(parts) >= 2 and parts[0] == "XBTO AI":
                folder_key = parts[1]
                matched_key = find_config_key_by_normalized_match(folder_key, root_folder_pages)
                if matched_key:
                    root_page_id = root_folder_pages[matched_key]
                    start_index = 2
            elif len(parts) >= 1 and parts[0] == "System":
                if "System" in root_folder_pages:
                    root_page_id = root_folder_pages["System"]
                    start_index = 1
    
    if not root_page_id:
        print_warning(f"No root folder mapping for: {relative_path}")
        return None
    
    # Get remaining folder parts after root
    remaining_parts = parts[start_index:]
    
    if not remaining_parts:
        # File is directly in root folder
        return root_page_id
    
    # Build folder hierarchy using cache (fast path)
    current_parent_id = root_page_id
    
    for folder_name in remaining_parts:
        # Skip certain folder patterns
        if folder_name.startswith('.') or folder_name == '__pycache__':
            continue
        
        # Check cache first (fast path - no API call)
        cache_key = f"{current_parent_id}/{folder_name}"
        if cache_key in _folder_cache:
            current_parent_id = _folder_cache[cache_key]
            continue
        
        # Fallback: Get or create folder page (should rarely happen if prebuild worked)
        folder_page_id = get_or_create_folder_page(
            config,
            folder_name,
            current_parent_id,
            create_missing=True
        )
        
        if folder_page_id:
            _folder_cache[cache_key] = folder_page_id
            current_parent_id = folder_page_id
        else:
            print_warning(f"Could not create folder: {folder_name}")
            return None
    
    return current_parent_id


def sync_file(config, manifest, file_path, dry_run=False, metadata=None):
    """Sync a single file to Notion as nested pages.
    
    Creates pages under the appropriate parent folder, mirroring Cursor structure.
    
    Handles:
    - .md files: Full content sync as child page
    - Binary files (.pdf, .docx, etc.): Inline code block placeholder
    - Z_Inputs files: Inline code block with [Input] prefix
    
    Args:
        metadata: Optional pre-calculated metadata (avoids re-reading file)
    """
    file_path = Path(file_path)
    relative_path = file_path.resolve().relative_to(BASE_PATH)
    
    # Note: We no longer skip Z_Inputs - they get synced as placeholders
    # But we still skip other Z_ folders like Z_Archive
    if path_has_z_folder(relative_path) and not is_z_input_file(file_path):
        manifest.remove_file_state(file_path)
        log_structured('skip', file_path, 'excluded_z_folder', status='skipped')
        return True
    
    # Only read file if metadata not provided (optimization: avoid double read)
    if metadata is None:
        metadata = get_file_metadata(file_path)
    file_state = manifest.get_file_state(file_path)
    
    # Check if this is a placeholder file (binary or Z_Inputs)
    is_placeholder = is_binary_file(file_path)
    is_input = is_z_input_file(file_path)
    
    # For .md files in Z_Inputs, sync as full page (they have content)
    # For binary files anywhere, use inline placeholder
    use_inline_placeholder = is_placeholder
    
    # Use special title builder that adds [Input] prefix for Z_Inputs files
    title = build_page_title_with_prefix(file_path)
    
    # Get parent page ID (creates folder hierarchy if needed)
    parent_page_id = get_nested_parent_page(config, file_path)
    if not parent_page_id:
        manifest.mark_error(file_path, status_detail='missing_parent')
        log_structured('error', file_path, 'parent hierarchy missing', status='error')
        return False
    
    if file_state and file_state.get('status') == 'synced' and not file_changed(metadata, file_state):
        log_structured('skip', file_path, 'unchanged', status='skipped', notion_id=file_state.get('notion_page_id'))
        return True
    
    if dry_run:
        sync_type = "inline-placeholder" if use_inline_placeholder else "full"
        print_info(f"[DRY RUN] Would sync ({sync_type}): {title}")
        return True
    
    # Handle inline placeholders (binary files)
    if use_inline_placeholder:
        # Append code block to parent page instead of creating child page
        display_name = title if is_input else file_path.name
        success = append_placeholder_block(config, parent_page_id, display_name)
        
        if success:
            # Store in manifest with parent_page_id as the "notion_id" since there's no separate page
            manifest.update_file_state(file_path, f"inline:{parent_page_id}", parent_page_id, 'synced', metadata, datetime.utcnow().isoformat())
            log_structured('create', file_path, 'inline placeholder', status='success', notion_id=parent_page_id)
            print_success(f"Placeholder: {display_name}")
            return True
        else:
            manifest.mark_error(file_path, status_detail='placeholder_failed')
            log_structured('error', file_path, 'placeholder failed', status='error')
            print_error(f"Failed placeholder: {display_name}")
            return False
    
    # Full page sync for .md files
    content = file_path.read_text(encoding='utf-8')
    
    target_page_id = file_state.get('notion_page_id') if file_state else None
    # Skip if it was an inline placeholder before
    if target_page_id and target_page_id.startswith('inline:'):
        target_page_id = None
    
    action = "update"
    
    if not target_page_id:
        # Search for existing page under parent
        existing_page_id = search_existing_page(config, title, parent_page_id)
        if existing_page_id:
            target_page_id = existing_page_id
        else:
            action = "create"
    
    notion_id = target_page_id
    success = False
    
    if target_page_id:
        # Update existing page
        success = bool(run_with_retries(update_notion_page, config, target_page_id, title, content))
    else:
        # Create new page under parent folder
        page_result = run_with_retries(create_notion_page, config, title, content, parent_page_id)
        success = bool(page_result)
        if success:
            notion_id = page_result.get('id')
            # Clear cache for parent
            if parent_page_id in _pages_cache:
                _pages_cache.pop(parent_page_id, None)
    
    if success and notion_id:
        page_meta = fetch_page_metadata(config, notion_id)
        notion_last_edit = page_meta.get("last_edited_time") if page_meta else datetime.utcnow().isoformat()
        manifest.update_file_state(file_path, notion_id, parent_page_id, 'synced', metadata, notion_last_edit)
        log_structured(action, file_path, 'synced', status='success', notion_id=notion_id)
        print_success(f"{action.title()}: {title}")
        return True
    
    manifest.mark_error(file_path, status_detail='error')
    log_structured('error', file_path, 'Notion API failure', status='error')
    print_error(f"Failed to {action}: {title}")
    return False

def main():
    print("=" * 60)
    print("Cursor → Notion Sync")
    print("=" * 60)
    print()
    
    # Check for config file argument
    config_file = None
    if '--config' in sys.argv:
        idx = sys.argv.index('--config')
        if idx + 1 < len(sys.argv):
            config_file = sys.argv[idx + 1]
        else:
            print_error("--config requires a config file name")
            print_info("Example: --config xbto_notion_config.json")
            sys.exit(1)
    
    config = load_config(config_file)
    
    # Show which config is being used
    workspace = config.get('workspace', 'unknown')
    print_info(f"Using config for workspace: {workspace}")
    print()
    
    # Test connection
    if not test_notion_connection(config):
        sys.exit(1)
    
    # Check for watch mode
    watch_mode = '--watch' in sys.argv or config.get('sync_settings', {}).get('auto_sync_on_save', False)
    
    # Check for dry run
    dry_run = '--dry-run' in sys.argv
    repair_mode = '--repair' in sys.argv or '--repair-manifest' in sys.argv
    pull_mode = '--pull' in sys.argv or '--pull-notion' in sys.argv
    check_mode = '--check' in sys.argv or '--check-notion' in sys.argv
    status_mode = '--status' in sys.argv or '--sync-status' in sys.argv
    if dry_run:
        print()
        print_warning("⚠ DRY RUN MODE - No changes will be made")
        print()
    if (dry_run and repair_mode) or (repair_mode and pull_mode):
        print_error("Incompatible flags provided.")
        return
    
    # Check for auto-confirm
    auto_confirm = '--yes' in sys.argv or '-y' in sys.argv
    
    if watch_mode:
        print_warning("Watch mode is temporarily unavailable while manifest-based sync is active.")
        print_warning("Run manual syncs after batch edits until background locking is implemented.")
        return
    
    manifest = ManifestManager()
    
    # Manual sync mode
    files_to_sync = find_files_to_sync(config)
    
    if not files_to_sync:
        print_warning("No files found in sync scope")
        return

    if repair_mode:
        repair_manifest_state(config, manifest, files_to_sync)
        return
    if status_mode:
        show_sync_status(config, manifest, files_to_sync)
        return
    if check_mode:
        check_notion_changes(config, manifest, report_only=True)
        return
    
    if pull_mode:
        pull_notion_changes(config, manifest, dry_run)
        return
    
    print_info(f"Found {len(files_to_sync)} files in sync scope")
    print()
    print("Files to sync:")
    for i, file_path in enumerate(files_to_sync[:10], 1):
        relative_path = file_path.relative_to(BASE_PATH)
        print(f"  {i}. {relative_path}")
    if len(files_to_sync) > 10:
        print(f"  ... and {len(files_to_sync) - 10} more")
    print()
    
    if not dry_run and not auto_confirm:
        # Check for --yes flag to skip confirmation
        if '--yes' in sys.argv:
            response = 'yes'
        else:
            response = input("Proceed with sync? (yes/no): ")
        if response.lower() != 'yes':
            print_info("Sync cancelled")
            return
    elif not dry_run:
        print("Proceeding with sync (auto-confirmed)...")
    
    # PHASE 2 FIX: Filter changed files BEFORE sync loop (reduces API calls by 90-95%)
    print()
    print("=" * 60)
    print("Filtering Changed Files")
    print("=" * 60)
    print()
    changed_files = filter_changed_files(manifest, files_to_sync)
    
    if not changed_files:
        print_success("No files need syncing - all files are up to date")
        return
    
    print_success(f"Found {len(changed_files)} files to sync (out of {len(files_to_sync)} total)")
    if len(changed_files) <= 20:
        print()
        print("Files to sync:")
        for i, file_path in enumerate(changed_files, 1):
            relative_path = file_path.relative_to(BASE_PATH)
            print(f"  {i}. {relative_path}")
    print()
    
    success_count = 0
    error_count = 0
    skipped_count = len(files_to_sync) - len(changed_files)  # Files filtered out (unchanged)
    total_files = len(changed_files)
    
    global _pages_cache, _folder_cache
    _pages_cache = {}
    _folder_cache = {}  # Reset folder cache for this sync run
    
    # PHASE 3 FIX: Pre-build folder hierarchy first (reduces folder lookup API calls by 95%)
    if not dry_run:
        print()
        print("=" * 60)
        print("Pre-building Folder Structure")
        print("=" * 60)
        print()
        prebuild_folder_hierarchy(config, changed_files)
    
    # Progress tracking
    start_time = time.time()
    last_status_time = start_time
    last_heartbeat = start_time
    STATUS_UPDATE_INTERVAL = 30  # Show status every 30 seconds
    FILES_PER_STATUS = 10  # Or every 10 files
    HEARTBEAT_INTERVAL = 30  # Write heartbeat every 30 seconds
    MAX_RUNTIME = 2 * 3600  # 2 hours max runtime (prevents indefinite hangs)
    
    try:
        with SyncLock():
            print()
            print("=" * 60)
            print(f"Starting sync of {total_files} files...")
            print("=" * 60)
            print()
            sys.stdout.flush()
            
            for idx, file_path in enumerate(changed_files, start=1):
                relative_path = file_path.relative_to(BASE_PATH)
                current_time = time.time()
                elapsed = current_time - start_time
                
                # PHASE 2 FIX: Check max runtime (prevents indefinite hangs)
                if elapsed > MAX_RUNTIME:
                    print_warning(f"Max runtime ({MAX_RUNTIME/3600:.1f} hours) exceeded. Stopping gracefully.")
                    print_info(f"Synced {idx-1}/{total_files} files before stopping.")
                    break
                
                # PHASE 2 FIX: Show file name BEFORE processing (progress visibility)
                if idx == 1:
                    print_info(f"[{idx}/{total_files}] Starting sync...")
                    print_info(f"   Processing: {relative_path}")
                else:
                    avg_time_per_file = elapsed / (idx - 1)
                    remaining_files = total_files - idx
                    eta_seconds = avg_time_per_file * remaining_files
                    eta_minutes = int(eta_seconds / 60)
                    eta_seconds_remainder = int(eta_seconds % 60)
                    
                    elapsed_minutes = int(elapsed / 60)
                    elapsed_seconds = int(elapsed % 60)
                    
                    print_info(f"[{idx}/{total_files}] Processing: {relative_path}")
                    print(f"   ⏱  Elapsed: {elapsed_minutes}m {elapsed_seconds}s | ETA: {eta_minutes}m {eta_seconds_remainder}s | Success: {success_count} | Errors: {error_count}")
                sys.stdout.flush()
                
                try:
                    # Get metadata (file already filtered as changed, so we know it needs syncing)
                    metadata = get_file_metadata(file_path)
                    
                    result = sync_file(config, manifest, file_path, dry_run, metadata=metadata)
                    if result is True:
                        success_count += 1
                    elif result is False:
                        error_count += 1
                except Exception as exc:
                    error_count += 1
                    manifest.mark_error(file_path, status_detail='exception')
                    print_error(f"Unexpected error syncing {file_path.name}: {exc}")
                    sys.stdout.flush()
                
                # Write heartbeat every N seconds (indicates process is alive)
                if current_time - last_heartbeat >= HEARTBEAT_INTERVAL:
                    write_heartbeat()
                    last_heartbeat = current_time
                
                # Periodic status update (every N files or every N seconds)
                should_show_status = (
                    (idx % FILES_PER_STATUS == 0) or 
                    (current_time - last_status_time >= STATUS_UPDATE_INTERVAL)
                )
                
                if should_show_status and idx < total_files:
                    progress_pct = (idx / total_files) * 100
                    print()
                    print(f"📊 Progress: {progress_pct:.1f}% ({idx}/{total_files}) | ✅ {success_count} | ❌ {error_count} | ⏭️  {skipped_count} skipped")
                    print()
                    sys.stdout.flush()
                    last_status_time = current_time
                
                if not dry_run and idx < total_files:
                    time.sleep(0.2)
    except RuntimeError as lock_error:
        print_error(str(lock_error))
        return
    finally:
        # Clean up heartbeat on exit (success or failure)
        if HEARTBEAT_PATH.exists():
            try:
                HEARTBEAT_PATH.unlink()
            except:
                pass
    
    if not dry_run and error_count == 0:
        manifest.touch_last_sync()
    
    total_time = time.time() - start_time
    total_minutes = int(total_time / 60)
    total_seconds = int(total_time % 60)
    
    print()
    print("=" * 60)
    print(f"Sync complete: {success_count} succeeded, {skipped_count} skipped, {error_count} failed")
    print(f"Total time: {total_minutes}m {total_seconds}s")
    print("=" * 60)

if __name__ == "__main__":
    main()
