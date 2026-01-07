# Two-Way Sync Requirements & Implementation Plan

**Status:** Analysis & Planning  
**Created:** November 13, 2025  
**Author:** Michael Chauliac (AI Lead)

---

## Current State (One-Way Sync)

**What works:**
- ✅ Cursor → Notion: Markdown files sync to Notion pages
- ✅ Title-based matching: Finds existing pages, updates them
- ✅ Markdown → Notion blocks conversion (headings, paragraphs, lists)
- ✅ Frontmatter → Notion properties mapping

**What's missing:**
- ❌ Notion → Cursor: No pull functionality
- ❌ Notion blocks → Markdown conversion
- ❌ Conflict detection (both edited)
- ❌ Change tracking (what changed where)
- ❌ Merge strategies

---

## What's Required for Two-Way Sync

### 1. **Notion Blocks → Markdown Converter**

**Current:** `markdown_to_notion_blocks()` exists  
**Needed:** `notion_blocks_to_markdown()` - reverse conversion

**Challenges:**
- Notion blocks have rich text (bold, italic, links, colors)
- Markdown is simpler (needs to preserve formatting)
- Notion has more block types (callouts, toggles, tables, embeds)
- Rich text annotations need conversion (`**bold**`, `*italic*`, `[link](url)`)

**Implementation:**
```python
def notion_blocks_to_markdown(blocks):
    """Convert Notion blocks back to markdown"""
    markdown_lines = []
    
    for block in blocks:
        block_type = block.get('type')
        
        if block_type == 'heading_1':
            text = extract_rich_text(block['heading_1']['rich_text'])
            markdown_lines.append(f"# {text}\n")
        
        elif block_type == 'heading_2':
            text = extract_rich_text(block['heading_2']['rich_text'])
            markdown_lines.append(f"## {text}\n")
        
        elif block_type == 'paragraph':
            text = extract_rich_text(block['paragraph']['rich_text'])
            markdown_lines.append(f"{text}\n")
        
        elif block_type == 'bulleted_list_item':
            text = extract_rich_text(block['bulleted_list_item']['rich_text'])
            markdown_lines.append(f"- {text}\n")
        
        # ... handle other block types
    
    return ''.join(markdown_lines)

def extract_rich_text(rich_text_array):
    """Extract text from Notion rich_text array, preserving formatting"""
    result = []
    for item in rich_text_array:
        text = item.get('text', {}).get('content', '')
        annotations = item.get('annotations', {})
        
        # Apply formatting
        if annotations.get('bold'):
            text = f"**{text}**"
        if annotations.get('italic'):
            text = f"*{text}*"
        if annotations.get('code'):
            text = f"`{text}`"
        
        # Handle links
        if item.get('href'):
            text = f"[{text}]({item['href']})"
        
        result.append(text)
    
    return ''.join(result)
```

**Complexity:** Medium (2-3 days)

---

### 2. **Change Detection & Tracking**

**Problem:** Need to know what changed where to detect conflicts

**Options:**

**Option A: Timestamp-based (Simple)**
- Store `last_synced` timestamp in file frontmatter
- Compare Notion `last_edited_time` vs Cursor `last_modified`
- If both newer than `last_synced` → conflict

**Option B: Content hash (More reliable)**
- Store hash of last synced content
- Compare current hash vs stored hash
- If both changed → conflict

**Option C: Git-based (Most reliable)**
- Use git to track changes
- Compare git diff vs Notion changes
- Most accurate but requires git

**Recommended:** Option A (timestamp) + Option B (hash) hybrid

**Implementation:**
```python
def detect_changes(cursor_file, notion_page):
    """Detect if file/page changed since last sync"""
    # Get last sync time from frontmatter
    frontmatter = parse_frontmatter(cursor_file.read_text())
    last_synced = frontmatter.get('Last synced', '')
    
    # Get modification times
    cursor_mtime = cursor_file.stat().st_mtime
    notion_edited = notion_page.get('last_edited_time')
    
    # Compare
    if cursor_mtime > last_synced and notion_edited > last_synced:
        return 'conflict'  # Both changed
    elif cursor_mtime > last_synced:
        return 'cursor_newer'  # Cursor changed
    elif notion_edited > last_synced:
        return 'notion_newer'  # Notion changed
    else:
        return 'no_change'
```

**Complexity:** Medium (1-2 days)

---

### 3. **Conflict Resolution**

**Problem:** What happens when both Cursor and Notion changed?

**Strategies:**

**Strategy 1: Manual Merge (Safest)**
- Detect conflict
- Show diff to user
- User manually merges
- Then sync

**Strategy 2: Auto-merge (Risky)**
- Cursor wins (overwrite Notion)
- Notion wins (overwrite Cursor)
- Smart merge (try to combine changes)

**Strategy 3: Three-way merge (Best)**
- Show: Original → Cursor changes → Notion changes
- User chooses what to keep
- Auto-merge non-conflicting sections

**Recommended:** Strategy 1 (Manual merge) initially, Strategy 3 (Three-way) later

**Implementation:**
```python
def resolve_conflict(cursor_content, notion_content, base_content):
    """Resolve conflict between Cursor and Notion changes"""
    print("⚠ CONFLICT DETECTED")
    print("=" * 60)
    print("Cursor changes:")
    print(diff(base_content, cursor_content))
    print("\nNotion changes:")
    print(diff(base_content, notion_content))
    print("\nOptions:")
    print("1. Keep Cursor version (overwrite Notion)")
    print("2. Keep Notion version (overwrite Cursor)")
    print("3. Manual merge (open in editor)")
    
    choice = input("Choose (1/2/3): ")
    
    if choice == '1':
        return cursor_content, 'cursor'
    elif choice == '2':
        return notion_content, 'notion'
    else:
        # Open merge tool
        return manual_merge(cursor_content, notion_content)
```

**Complexity:** High (3-5 days for full implementation)

---

### 4. **Pull Function (Notion → Cursor)**

**New function needed:** `pull_from_notion()`

**Steps:**
1. List all pages in Notion (under parent)
2. For each page:
   - Get page blocks
   - Convert blocks → markdown
   - Find corresponding Cursor file (by title)
   - Check for conflicts
   - Update Cursor file if safe

**Implementation:**
```python
def pull_from_notion(config, dry_run=False):
    """Pull changes from Notion back to Cursor"""
    parent_id = config['xbto_ai_hq_page_id']
    
    # Get all child pages
    pages = list_notion_pages(config, parent_id)
    
    for page in pages:
        title = extract_page_title(page)
        cursor_file = find_cursor_file_by_title(title)
        
        if not cursor_file:
            print_warning(f"No Cursor file found for '{title}', skipping")
            continue
        
        # Get Notion content
        notion_blocks = get_page_blocks(config, page['id'])
        notion_content = notion_blocks_to_markdown(notion_blocks)
        
        # Check for conflicts
        change_status = detect_changes(cursor_file, page)
        
        if change_status == 'conflict':
            if not dry_run:
                resolve_conflict(...)
        elif change_status == 'notion_newer':
            if not dry_run:
                update_cursor_file(cursor_file, notion_content)
                print_success(f"Pulled: {title}")
```

**Complexity:** Medium (2-3 days)

---

### 5. **Bidirectional Sync Workflow**

**New command:** `python cursor_to_notion_sync.py --bidirectional`

**Workflow:**
1. **Pull phase:** Notion → Cursor (get Notion changes)
2. **Conflict resolution:** Handle any conflicts
3. **Push phase:** Cursor → Notion (send Cursor changes)
4. **Update metadata:** Store sync timestamps

**Implementation:**
```python
def bidirectional_sync(config, dry_run=False):
    """Full bidirectional sync"""
    print("=" * 60)
    print("Bidirectional Sync")
    print("=" * 60)
    
    # Phase 1: Pull from Notion
    print("\nPhase 1: Pulling from Notion...")
    pull_results = pull_from_notion(config, dry_run)
    
    # Phase 2: Push to Notion
    print("\nPhase 2: Pushing to Notion...")
    push_results = push_to_notion(config, dry_run)
    
    # Phase 3: Update sync metadata
    if not dry_run:
        update_sync_metadata(config, pull_results, push_results)
    
    print("\n" + "=" * 60)
    print("Sync Complete")
    print("=" * 60)
```

**Complexity:** Low (1 day, mostly orchestration)

---

## Implementation Estimate

### **Phase 1: Basic Pull (Notion → Cursor)**
- Notion blocks → Markdown converter: **2-3 days**
- Pull function: **2-3 days**
- Testing: **1 day**
- **Total: 5-7 days**

### **Phase 2: Conflict Detection**
- Change detection: **1-2 days**
- Timestamp tracking: **1 day**
- Testing: **1 day**
- **Total: 3-4 days**

### **Phase 3: Conflict Resolution**
- Manual merge UI: **2-3 days**
- Auto-merge strategies: **2-3 days**
- Testing: **2 days**
- **Total: 6-8 days**

### **Phase 4: Full Bidirectional Sync**
- Workflow orchestration: **1 day**
- Metadata tracking: **1 day**
- Edge case handling: **2 days**
- Testing: **2 days**
- **Total: 6 days**

---

## **Total Estimate: 20-25 days (4-5 weeks)**

---

## **Recommended Approach: Phased Rollout**

### **Phase 1: Basic Pull (Week 1-2)**
- Build Notion → Markdown converter
- Implement pull function
- **No conflict detection** (just overwrite)
- **Manual command:** `python sync.py --pull`

**Use case:** "I edited in Notion, pull my changes to Cursor"

### **Phase 2: Conflict Detection (Week 3)**
- Add change detection
- Warn on conflicts (don't auto-resolve)
- **Manual command:** `python sync.py --pull --check-conflicts`

**Use case:** "Check if there are conflicts before pulling"

### **Phase 3: Conflict Resolution (Week 4-5)**
- Add merge strategies
- Interactive conflict resolution
- **Full bidirectional:** `python sync.py --bidirectional`

**Use case:** "Full two-way sync with conflict handling"

---

## **Dependencies & Prerequisites**

### **Technical:**
- ✅ Notion API access (already have)
- ✅ Python requests library (already have)
- ✅ File system access (already have)
- ⚠️ Rich text parsing library (might need `notion-py` or custom)
- ⚠️ Diff library for conflict visualization (`difflib` built-in)

### **Design Decisions:**
- **Conflict strategy:** Manual merge vs auto-merge?
- **Change tracking:** Timestamps vs content hash vs git?
- **Pull scope:** All pages vs selected pages?
- **Sync direction:** Always bidirectional vs separate commands?

---

## **Risks & Considerations**

### **Data Loss Risk:**
- ⚠️ Overwriting Cursor files could lose work
- ⚠️ Need backup before pull operations
- ✅ Mitigation: Always show diff before overwriting

### **Performance:**
- ⚠️ Pulling all pages could be slow (100+ API calls)
- ✅ Mitigation: Incremental sync (only changed pages)

### **Complexity:**
- ⚠️ Two-way sync is significantly more complex
- ⚠️ More edge cases to handle
- ✅ Mitigation: Phased rollout, extensive testing

### **User Experience:**
- ⚠️ Conflicts need clear UI/UX
- ⚠️ Users need to understand sync direction
- ✅ Mitigation: Clear documentation, interactive prompts

---

## **Alternative: Simpler "Pull" Command**

**Instead of full bidirectional sync, just add:**

```bash
python sync.py --pull [page-title]
```

**What it does:**
- Pulls ONE page from Notion → Cursor
- No conflict detection (just overwrites)
- User manually chooses which pages to pull

**Pros:**
- Much simpler (2-3 days vs 20-25 days)
- Lower risk (user controls what to pull)
- Faster to implement

**Cons:**
- Not automatic
- No conflict handling
- User must remember to pull

**Recommendation:** Start with this simpler approach, then build full bidirectional later if needed.

---

## **Decision Needed**

**Option 1: Full Bidirectional Sync (20-25 days)**
- Complete two-way sync
- Conflict detection & resolution
- Automatic sync workflow
- **Best for:** Production-ready system

**Option 2: Simple Pull Command (2-3 days)**
- Manual pull from Notion
- No conflict detection
- User-controlled
- **Best for:** Quick solution, test demand

**Option 3: Hybrid (Phased)**
- Start with simple pull (2-3 days)
- Add conflict detection later (3-4 days)
- Add full bidirectional later (6-8 days)
- **Best for:** Iterative development

---

**Which approach do you prefer?**


