"""
Convert markdown to Notion blocks (properly formatted)
"""

import re

def parse_rich_text(text):
    """Parse markdown formatting (bold, italic, code) into Notion rich text"""
    if not text:
        return []
    
    rich_text = []
    remaining = text
    
    # Pattern to match markdown formatting
    # Matches: **bold**, *italic*, `code`, __underline__
    pattern = r'(\*\*.*?\*\*|\*.*?\*|`.*?`|__.*?__|[^*`_]+)'
    
    for match in re.finditer(pattern, remaining):
        segment = match.group(0)
        
        if not segment:
            continue
        
        # Determine formatting
        annotations = {
            "bold": False,
            "italic": False,
            "code": False,
            "underline": False
        }
        
        content = segment
        
        # Bold: **text**
        if segment.startswith('**') and segment.endswith('**') and len(segment) > 4:
            annotations["bold"] = True
            content = segment[2:-2]
        # Italic: *text* (but not ** which is bold)
        elif segment.startswith('*') and segment.endswith('*') and len(segment) > 2 and not segment.startswith('**'):
            annotations["italic"] = True
            content = segment[1:-1]
        # Code: `text`
        elif segment.startswith('`') and segment.endswith('`') and len(segment) > 2:
            annotations["code"] = True
            content = segment[1:-1]
        # Underline: __text__
        elif segment.startswith('__') and segment.endswith('__') and len(segment) > 4:
            annotations["underline"] = True
            content = segment[2:-2]
        
        # Notion has a 2000 character limit per rich text object
        if len(content) > 2000:
            content = content[:2000]
        
        if content:
            rich_text.append({
                "type": "text",
                "text": {"content": content},
                "annotations": annotations
            })
    
    return rich_text if rich_text else [{"type": "text", "text": {"content": ""}}]

def markdown_to_notion_blocks(content):
    """Convert markdown content to Notion blocks"""
    blocks = []
    lines = content.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            i += 1
            continue
        
        # Headers
        if stripped.startswith('###'):
            text = stripped[3:].strip()
            blocks.append({
                "object": "block",
                "type": "heading_3",
                "heading_3": {
                    "rich_text": parse_rich_text(text)
                }
            })
        elif stripped.startswith('##'):
            text = stripped[2:].strip()
            blocks.append({
                "object": "block",
                "type": "heading_2",
                "heading_2": {
                    "rich_text": parse_rich_text(text)
                }
            })
        elif stripped.startswith('#'):
            text = stripped[1:].strip()
            blocks.append({
                "object": "block",
                "type": "heading_1",
                "heading_1": {
                    "rich_text": parse_rich_text(text)
                }
            })
        
        # Bullet lists
        elif stripped.startswith('- ') or stripped.startswith('* '):
            text = stripped[2:].strip()
            blocks.append({
                "object": "block",
                "type": "bulleted_list_item",
                "bulleted_list_item": {
                    "rich_text": parse_rich_text(text)
                }
            })
        
        # Numbered lists
        elif re.match(r'^\d+\.\s', stripped):
            text = re.sub(r'^\d+\.\s', '', stripped)
            blocks.append({
                "object": "block",
                "type": "numbered_list_item",
                "numbered_list_item": {
                    "rich_text": parse_rich_text(text)
                }
            })
        
        # Code blocks
        elif stripped.startswith('```'):
            # Find closing ```
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            
            code_text = '\n'.join(code_lines)
            if code_text.strip():
                blocks.append({
                    "object": "block",
                    "type": "code",
                    "code": {
                        "rich_text": [{"type": "text", "text": {"content": code_text[:2000]}}],
                        "language": "plain text"
                    }
                })
        
        # Regular paragraphs
        else:
            blocks.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": parse_rich_text(stripped)
                }
            })
        
        i += 1
    
    return blocks

def split_blocks_for_api(blocks, max_per_batch=100):
    """Split blocks into batches (Notion API limit: 100 blocks per request)"""
    batches = []
    for i in range(0, len(blocks), max_per_batch):
        batches.append(blocks[i:i + max_per_batch])
    return batches

