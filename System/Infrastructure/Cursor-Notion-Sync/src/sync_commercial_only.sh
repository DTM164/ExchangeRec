#!/bin/bash
# Sync only harperOS/3_Commercial/ folder to Notion
# This script filters files to only Commercial before syncing

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="$1"
WORKSPACE="$2"

if [ -z "$CONFIG_FILE" ] || [ -z "$WORKSPACE" ]; then
    echo "Usage: $0 <config_file> <workspace>"
    echo "Example: $0 ../config/harper_notion_config.json harperOS"
    exit 1
fi

cd "$SCRIPT_DIR"

# Create temporary Python script that filters to Commercial only
cat > /tmp/sync_commercial_filtered.py << 'PYTHON_EOF'
import sys
from pathlib import Path

# Add script directory to path
sys.path.insert(0, str(Path(__file__).parent))

from cursor_to_notion_sync import (
    load_config, test_notion_connection, ManifestManager,
    find_files_to_sync, filter_changed_files, sync_file,
    BASE_PATH, print_info, print_success, print_error
)

def main():
    config_file = sys.argv[1] if len(sys.argv) > 1 else None
    config = load_config(config_file)
    
    if not test_notion_connection(config):
        sys.exit(1)
    
    manifest = ManifestManager()
    
    # Get all files in sync scope
    all_files = find_files_to_sync(config)
    
    # Filter to only Commercial files
    commercial_files = [
        f for f in all_files 
        if 'harperOS/3_Commercial/' in str(f.relative_to(BASE_PATH))
    ]
    
    print_info(f"Found {len(commercial_files)} files in harperOS/3_Commercial/ (out of {len(all_files)} total)")
    print()
    
    if not commercial_files:
        print_info("No Commercial files to sync")
        return
    
    # Filter to changed files only
    changed_files = filter_changed_files(manifest, commercial_files)
    
    if not changed_files:
        print_success("No Commercial files need syncing - all up to date")
        return
    
    print_success(f"Syncing {len(changed_files)} Commercial files...")
    print()
    
    # Sync each file
    success_count = 0
    failed_count = 0
    
    for file_path in changed_files:
        try:
            if sync_file(config, manifest, file_path, dry_run=False):
                success_count += 1
            else:
                failed_count += 1
        except Exception as e:
            print_error(f"Error syncing {file_path}: {e}")
            failed_count += 1
    
    print()
    print_success(f"Commercial sync complete: {success_count} succeeded, {failed_count} failed")
    
    # Save manifest
    manifest.save()

if __name__ == '__main__':
    main()
PYTHON_EOF

# Run the filtered sync
python3 /tmp/sync_commercial_filtered.py "$CONFIG_FILE"

# Cleanup
rm -f /tmp/sync_commercial_filtered.py



