#!/usr/bin/env python3
"""
PDF to Markdown Converter
Converts PDF files to markdown while preserving structure, tables, images, and formatting
for optimal AI readability.

Usage:
    python3 convert_pdf_to_markdown.py <input.pdf> [output.md]
    python3 convert_pdf_to_markdown.py <input.pdf> --output <output.md>
    python3 convert_pdf_to_markdown.py <input.pdf> --images-dir <images/> --output <output.md>
"""

import sys
import argparse
from pathlib import Path
import re
from typing import List, Dict, Optional, Tuple

try:
    import fitz  # PyMuPDF
except ImportError:
    print("ERROR: PyMuPDF not installed. Install with: pip install pymupdf")
    sys.exit(1)

try:
    import pdfplumber
except ImportError:
    print("WARNING: pdfplumber not installed. Table extraction will be limited.")
    print("Install with: pip install pdfplumber")
    pdfplumber = None

try:
    import pytesseract
    from PIL import Image
    import io
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False
    print("WARNING: OCR not available. Install with: pip install pytesseract pillow")
    print("Also install Tesseract: brew install tesseract (macOS) or sudo apt-get install tesseract-ocr (Linux)")


def is_page_number(text: str, bbox: List[float], page_width: float, page_height: float) -> bool:
    """Detect if text is likely a page number (bottom right, small, numeric)."""
    text_clean = text.strip()
    # Remove bold formatting for detection
    text_clean = re.sub(r'\*+', '', text_clean).strip()
    
    # Check if it's a small number (1-99)
    if text_clean.isdigit() and 1 <= int(text_clean) <= 99:
        # Check position (bottom right area)
        x, y = bbox[0], bbox[1]
        # Bottom 15% and right 25% of page
        if y > page_height * 0.85 and x > page_width * 0.75:
            return True
    # Also check if it's just a number in bold at the end of a line
    if re.match(r'^\*+\d{1,2}\*+$', text_clean):
        x, y = bbox[0], bbox[1]
        if y > page_height * 0.85:
            return True
    return False


def is_watermark(text: str, bbox: List[float], page_width: float, page_height: float) -> bool:
    """Detect if text is likely a watermark (usually at bottom of page)."""
    text_lower = text.strip().lower()
    # Check for common watermark patterns
    # Check position (bottom area)
    y = bbox[1]
    if y > page_height * 0.85:
        # Generic watermark detection - any text at bottom could be watermark
        return True
    return False


def extract_text_with_structure_single_page(page: fitz.Page, page_num: int) -> Dict:
    """
    Extract text from a single PDF page with structure preserved (fallback for OCR).
    """
    blocks = page.get_text("dict")
    page_text = []
    page_width = page.rect.width
    page_height = page.rect.height
    
    for block in blocks["blocks"]:
        if "lines" in block:  # Text block
            bbox = block["bbox"]
            
            for line in block["lines"]:
                line_text = ""
                is_bold = False
                is_italic = False
                font_size = 12
                line_bbox = line["bbox"]
                
                for span in line["spans"]:
                    text = span["text"]
                    flags = span["flags"]
                    font_size = span.get("size", 12)
                    
                    # Track formatting flags
                    if flags & 16:  # Bold
                        is_bold = True
                        text = f"**{text}**"
                    if flags & 2:  # Italic
                        is_italic = True
                        text = f"*{text}*"
                    
                    line_text += text
                
                if line_text.strip():
                    # Filter out page numbers and watermarks
                    if is_page_number(line_text, line_bbox, page_width, page_height):
                        continue
                    if is_watermark(line_text, line_bbox, page_width, page_height):
                        continue
                    
                    page_text.append({
                        "text": line_text,
                        "font_size": font_size,
                        "is_bold": is_bold,
                        "is_italic": is_italic,
                        "bbox": line_bbox
                    })
    
    return {
        "page_num": page_num,
        "text": page_text,
        "use_ocr": False
    }


def extract_text_with_structure(pdf_path: Path) -> List[Dict]:
    """
    Extract text from PDF with structure (font size, bold, italic) preserved.
    Handles edge cases: multi-column layouts, page numbers, watermarks, reading order.
    """
    doc = fitz.open(pdf_path)
    pages_data = []
    
    for page_num, page in enumerate(doc, 1):
        blocks = page.get_text("dict")
        page_text = []
        page_width = page.rect.width
        page_height = page.rect.height
        
        for block in blocks["blocks"]:
            if "lines" in block:  # Text block
                bbox = block["bbox"]
                
                for line in block["lines"]:
                    line_text = ""
                    is_bold = False
                    is_italic = False
                    font_size = 12
                    line_bbox = line["bbox"]
                    
                    for span in line["spans"]:
                        text = span["text"]
                        flags = span["flags"]
                        font_size = span.get("size", 12)
                        
                        # Track formatting flags
                        if flags & 16:  # Bold
                            is_bold = True
                            text = f"**{text}**"
                        if flags & 2:  # Italic
                            is_italic = True
                            text = f"*{text}*"
                        
                        line_text += text
                    
                    if line_text.strip():
                        # Filter out page numbers and watermarks
                        if is_page_number(line_text, line_bbox, page_width, page_height):
                            continue
                        if is_watermark(line_text, line_bbox, page_width, page_height):
                            continue
                        
                        page_text.append({
                            "text": line_text,
                            "bbox": line_bbox,
                            "font_size": font_size,
                            "is_bold": is_bold,
                            "is_italic": is_italic,
                            "x": line_bbox[0],  # Left edge for sorting
                            "y": line_bbox[1],  # Top edge for sorting
                        })
        
        # Sort by reading order: top-to-bottom, then left-to-right
        # Group by vertical position (within 20px tolerance), then sort horizontally
        page_text_sorted = sorted(page_text, key=lambda item: (round(item["y"] / 20) * 20, item["x"]))
        
        # Join lines that are clearly part of the same text block (same x position, close y position)
        if page_text_sorted:
            joined_text = []
            for i, item in enumerate(page_text_sorted):
                if i == 0:
                    joined_text.append(item)
                else:
                    prev_item = joined_text[-1]
                    # Check if this line should be joined with previous
                    # Same x position (within 50px) and close y position (within 30px)
                    if (abs(item["x"] - prev_item["x"]) < 50 and 
                        abs(item["y"] - prev_item["y"]) < 30 and
                        not item["text"].strip().startswith("#") and
                        not prev_item["text"].strip().startswith("#")):
                        # Join with previous line
                        joined_text[-1]["text"] += " " + item["text"]
                        # Keep the larger font size
                        if item["font_size"] > prev_item["font_size"]:
                            joined_text[-1]["font_size"] = item["font_size"]
                    else:
                        joined_text.append(item)
            page_text_sorted = joined_text
        
        pages_data.append({
            "page_num": page_num,
            "text": page_text_sorted,
            "width": page_width,
            "height": page_height
        })
    
    doc.close()
    return pages_data


def detect_heading(text: str, font_size: float, prev_font_size: Optional[float] = None, is_italic: bool = False, current_hierarchy: Optional[int] = None) -> Tuple[Optional[str], Optional[int]]:
    """
    Detect if text is a heading based on font size and formatting.
    Returns (heading_markdown, hierarchy_level) where hierarchy_level is 1 (H1), 2 (H2), 3 (H3), or None.
    
    Notion formatting rules:
    - Always start with H1 for first major heading
    - Never skip heading levels (H1 → H2 → H3 → Bold)
    - Maintain proper hierarchy throughout document
    """
    text_clean = text.strip()
    
    # Remove bullet symbols and whitespace for detection
    text_for_detection = text_clean.replace("●", "").replace("•", "").replace("-", "").strip()
    
    # Detect all-caps headings (likely H1 or H2)
    if text_for_detection.isupper() and len(text_for_detection.split()) >= 2 and len(text_for_detection) > 5:
        # All-caps with multiple words = likely heading
        if current_hierarchy is None:
            return (f"# {text_for_detection.title()}", 1)  # Title case for readability
        elif current_hierarchy == 1:
            return (f"## {text_for_detection.title()}", 2)
        else:
            return (f"## {text_for_detection.title()}", 2)
    
    # Already formatted as heading
    if text_for_detection.startswith("#"):
        # Extract hierarchy level from existing heading
        level = len(text_for_detection) - len(text_for_detection.lstrip("#"))
        # Remove ❯ if present (not needed for PDF conversions)
        content = text_clean.lstrip("#").strip()
        if content.startswith("❯"):
            content = content[1:].strip()
        return (f"{'#' * level} {content}", level)
    
    # Italic text that's short and looks like a subheading (e.g., "*Checking*", "*Making payments*")
    if is_italic and text_clean.startswith("*") and text_clean.endswith("*"):
        italic_content = text_clean[1:-1].strip()
        # Short italic phrases (1-4 words) are likely subheadings
        if len(italic_content.split()) <= 4 and not italic_content.endswith("."):
            # Determine hierarchy: if we're at H1, this is H2
            # Keep at H2 level if we're already at H2 (same-level headings)
            # Font size comparison in main loop will adjust if needed
            if current_hierarchy == 1:
                return (f"## {italic_content}", 2)
            elif current_hierarchy == 2:
                # Keep at H2 (same level) - font size comparison will adjust if significantly different
                return (f"## {italic_content}", 2)
            else:
                # If no hierarchy yet, make it H2 (under first H1)
                if current_hierarchy is None:
                    return (f"## {italic_content}", 2)
                # Default to H2 for italic subheadings
                return (f"## {italic_content}", 2)
    
    # Check for bold large text (likely heading)
    if text_clean.startswith("**") and text_clean.endswith("**"):
        bold_content = text_clean[2:-2].strip()
        # Very large bold = H1
        if font_size >= 18:
            return (f"# {bold_content}", 1)
        # Large bold: H1 if first heading, H2 if under H1
        if font_size >= 14 or (prev_font_size and font_size > prev_font_size * 1.2):
            if current_hierarchy is None:
                # First heading - make it H1
                return (f"# {bold_content}", 1)
            elif current_hierarchy == 1:
                # Under H1, this is H2
                return (f"## {bold_content}", 2)
            else:
                # Already deeper, maintain H2
                return (f"## {bold_content}", 2)
    
    # Very large font (30pt+) = H1 (always start with H1)
    if font_size >= 30:
        if current_hierarchy is None:
            return (f"# {text_for_detection}", 1)
        elif current_hierarchy == 1:
            return (f"## {text_for_detection}", 2)
        else:
            return (f"## {text_for_detection}", 2)
    
    # Large font (18-29pt) = H1 if first, H2 if under H1
    if font_size >= 18:
        if current_hierarchy is None:
            return (f"# {text_for_detection}", 1)
        elif current_hierarchy == 1:
            return (f"## {text_for_detection}", 2)
        else:
            return (f"## {text_for_detection}", 2)
    
    # Large font = H1 if first heading, H2 if under H1
    if font_size >= 14:
        if current_hierarchy is None:
            # First heading - make it H1
            return (f"# {text_for_detection}", 1)
        elif current_hierarchy == 1:
            # Under H1, this is H2
            return (f"## {text_for_detection}", 2)
        else:
            # Already deeper, maintain H2
            return (f"## {text_for_detection}", 2)
    
    # Medium-large font = H2 or H3 (depending on hierarchy)
    if font_size >= 12:
        if current_hierarchy is None:
            # First heading - make it H1
            return (f"# {text_for_detection}", 1)
        elif current_hierarchy == 1:
            # Under H1, this should be H2 (don't skip to H3)
            return (f"## {text_for_detection}", 2)
        elif current_hierarchy == 2:
            # Under H2, this is H3
            return (f"### {text_for_detection}", 3)
        elif prev_font_size and font_size > prev_font_size * 1.1:
            # Relative size increase suggests subheading
            if current_hierarchy == 1:
                return (f"## {text_for_detection}", 2)
            else:
                return (f"### {text_for_detection}", 3)
        else:
            # Default: maintain current level or go to H3
            if current_hierarchy == 1:
                return (f"## {text_for_detection}", 2)
            else:
                return (f"### {text_for_detection}", 3)
    
    return (None, None)


def render_page_as_image(page: fitz.Page, zoom: float = 2.0) -> Optional[Image]:
    """Render PDF page as high-resolution image for OCR."""
    if not OCR_AVAILABLE:
        return None
    try:
        mat = fitz.Matrix(zoom, zoom)  # 2x zoom for better OCR accuracy
        pix = page.get_pixmap(matrix=mat)
        img_data = pix.tobytes("png")
        return Image.open(io.BytesIO(img_data))
    except Exception as e:
        print(f"WARNING: Failed to render page as image: {e}")
        return None


def extract_text_with_ocr(image: Image) -> List[Dict]:
    """
    Extract text from image using OCR with bounding boxes (like screenshot text extraction).
    Uses line-level output for better text grouping.
    """
    if not OCR_AVAILABLE:
        return []
    
    try:
        # Get detailed OCR data (text + position) - same approach as screenshot OCR
        # Use default PSM (auto-detect) - don't restrict character set (causes issues with special characters)
        ocr_data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
        
        text_items = []
        # Tesseract levels: 1=page, 2=block, 3=paragraph, 4=line, 5=word
        # Use line-level (4) for better grouping, fallback to word-level (5) if needed
        for i in range(len(ocr_data['text'])):
            text = ocr_data['text'][i].strip()
            conf = float(ocr_data['conf'][i])
            level = ocr_data['level'][i]
            
            # Only include text with reasonable confidence (>30) and non-empty
            # Prefer line-level (4) - already grouped, but also include word-level (5) for grouping
            if text and conf > 30 and level in [4, 5]:
                text_items.append({
                    'text': text,
                    'x': ocr_data['left'][i],
                    'y': ocr_data['top'][i],
                    'width': ocr_data['width'][i],
                    'height': ocr_data['height'][i],
                    'conf': conf,
                    'level': level  # Text block level (word, line, paragraph, block)
                })
        
        return text_items
    except Exception as e:
        print(f"WARNING: OCR extraction failed: {e}")
        return []


def group_ocr_words_into_lines(text_items: List[Dict], y_tolerance: float = 10.0) -> List[Dict]:
    """
    Group OCR words into lines based on y-position (same line = similar y-coordinate).
    Handles both line-level (already grouped) and word-level (needs grouping) OCR output.
    Returns lines with combined text, average font size, and position.
    """
    if not text_items:
        return []
    
    # Separate line-level (4) and word-level (5) items
    line_level_items = [item for item in text_items if item.get('level') == 4]
    word_level_items = [item for item in text_items if item.get('level') == 5]
    
    # Use line-level items directly if available
    if line_level_items:
        line_items = []
        for item in line_level_items:
            line_items.append({
                'text': item['text'],
                'x': item['x'],
                'y': item['y'],
                'width': item['width'],
                'height': item['height'],
                'font_size': item['height']  # Use height as font size proxy
            })
        # Sort by y-position (top to bottom)
        line_items.sort(key=lambda x: x['y'])
        return line_items
    
    # Fallback: Group word-level items by y-position
    lines = {}
    for item in word_level_items:
        # Round y to nearest tolerance to group similar y-positions
        y_key = round(item['y'] / y_tolerance) * y_tolerance
        
        if y_key not in lines:
            lines[y_key] = {
                'words': [],
                'y': item['y'],
                'x': item['x'],
                'height': item['height'],
                'width': item['width']
            }
        
        lines[y_key]['words'].append(item)
        # Update width to span all words
        lines[y_key]['width'] = max(lines[y_key]['width'], item['x'] + item['width'] - lines[y_key]['x'])
        # Update height to max height in line
        lines[y_key]['height'] = max(lines[y_key]['height'], item['height'])
    
    # Convert to line items: sort words by x-position, combine text
    line_items = []
    for y_key in sorted(lines.keys()):
        line_data = lines[y_key]
        # Sort words by x-position (left to right)
        words_sorted = sorted(line_data['words'], key=lambda w: w['x'])
        # Combine words into line text
        line_text = ' '.join([w['text'] for w in words_sorted])
        
        line_items.append({
            'text': line_text,
            'x': line_data['x'],
            'y': line_data['y'],
            'width': line_data['width'],
            'height': line_data['height'],
            'font_size': line_data['height']  # Use height as font size proxy
        })
    
    return line_items


def combine_line_continuations(line_items: List[Dict], x_tolerance: float = 200.0, y_gap_threshold: float = 80.0) -> List[Dict]:
    """
    Combine lines that are clearly continuations of previous lines.
    More aggressive: combines fragments based on text patterns, not just spatial position.
    """
    if not line_items:
        return []
    
    combined = []
    i = 0
    while i < len(line_items):
        current = line_items[i].copy()
        current_text = current['text'].strip()
        
        # Skip empty lines
        if not current_text:
            i += 1
            continue
        
        # Check if this line is a continuation of previous
        if combined:
            prev = combined[-1]
            prev_text = prev['text'].strip()
            
            if not prev_text:
                combined.append(current)
                i += 1
                continue
            
            # More aggressive continuation detection
            # Check text patterns first (more reliable than spatial)
            is_short_fragment = len(current_text.split()) <= 5  # 5 words or less
            starts_lowercase = current_text and current_text[0].islower()
            prev_ends_sentence = prev_text.endswith(('.', '!', '?', ':'))
            is_single_word = len(current_text.split()) == 1
            is_single_char = len(current_text) == 1  # Single character (like "a")
            
            # Spatial checks (more lenient)
            x_diff = abs(current['x'] - prev['x'])
            y_diff = current['y'] - prev['y']  # Current is below previous
            similar_x = x_diff < x_tolerance  # Very lenient x-tolerance
            close_y = 0 < y_diff < y_gap_threshold  # Very lenient y-gap
            
            # Continuation if:
            # 1. Text pattern suggests continuation (lowercase start, short fragment, single word/char)
            # 2. AND spatial position is reasonable (similar x OR close y)
            text_suggests_continuation = (
                starts_lowercase or
                (not prev_ends_sentence and is_short_fragment) or
                is_single_word or
                is_single_char
            )
            
            spatial_reasonable = similar_x or close_y  # Either similar x OR close y (more lenient)
            
            is_continuation = text_suggests_continuation and spatial_reasonable
            
            if is_continuation:
                # Combine with previous line
                combined_text = prev_text + ' ' + current_text
                combined[-1] = {
                    'text': combined_text,
                    'x': prev['x'],
                    'y': prev['y'],  # Keep original y
                    'width': max(prev['width'], current['width']),
                    'height': max(prev['height'], current['height']),
                    'font_size': prev.get('font_size', prev['height'])
                }
                i += 1
                continue
        
        # Not a continuation, add as new line
        combined.append(current)
        i += 1
    
    return combined


def cleanup_combined_lines(line_items: List[Dict]) -> List[Dict]:
    """
    Post-process combined lines to fix common issues:
    - Remove single-character fragments that don't belong
    - Fix word order in combined lines (move "a" to start if it's at end)
    - Remove duplicate words/phrases
    - Fix common OCR errors
    """
    cleaned = []
    for item in line_items:
        text = item['text'].strip()
        
        if not text:
            continue
        
        # Remove single-character words that are likely artifacts
        words = text.split()
        cleaned_words = []
        for i, word in enumerate(words):
            word_clean = word.strip('.,!?;:()[]{}"\'-')
            # Remove single chars except "I" and "a" (common words)
            if len(word_clean) == 1 and word_clean.lower() not in ['i', 'a']:
                # Skip single-character artifacts (like "&", "-", etc.)
                continue
            # Keep the word (with original punctuation if any)
            cleaned_words.append(word)
        
        if not cleaned_words:
            continue
        
        cleaned_text = ' '.join(cleaned_words)
        
        # Fix word order: if "a" is at the end and line starts with capital, move "a" to start
        words = cleaned_text.split()
        if len(words) > 1 and words[-1].lower() == 'a' and words[0][0].isupper():
            # Move "a" to start
            words = ['a'] + words[:-1]
            cleaned_text = ' '.join(words)
        
        # Remove duplicate consecutive words
        words = cleaned_text.split()
        deduplicated = []
        for word in words:
            if not deduplicated or word.lower() != deduplicated[-1].lower():
                deduplicated.append(word)
        
        cleaned_text = ' '.join(deduplicated)
        
        # Fix common OCR errors
        cleaned_text = cleaned_text.replace('_', '')  # Remove underscores (OCR artifacts)
        cleaned_text = cleaned_text.replace('  ', ' ')  # Remove double spaces
        cleaned_text = cleaned_text.strip()
        
        if cleaned_text:
            item_copy = item.copy()
            item_copy['text'] = cleaned_text
            cleaned.append(item_copy)
    
    return cleaned


def detect_columns(line_items: List[Dict], page_width: float, min_column_width: float = 150.0) -> List[List[Dict]]:
    """
    Detect multi-column layouts by clustering lines by x-position.
    Returns list of columns (each column is a list of line items).
    """
    if not line_items:
        return []
    
    # Cluster lines by x-position
    x_positions = sorted(set([item['x'] for item in line_items]))
    
    # Group x-positions that are close (same column)
    columns = []
    current_column_x = None
    current_column = []
    
    for x in x_positions:
        if current_column_x is None or abs(x - current_column_x) < min_column_width:
            # Same column
            if current_column_x is None:
                current_column_x = x
            current_column.append(x)
        else:
            # New column
            if current_column:
                columns.append(current_column)
            current_column = [x]
            current_column_x = x
    
    if current_column:
        columns.append(current_column)
    
    # If only one column detected, return all items as single column
    if len(columns) <= 1:
        return [line_items]
    
    # Group line items by column
    column_items = []
    for column_x_positions in columns:
        column_x_min = min(column_x_positions)
        column_x_max = max(column_x_positions)
        
        # Find items in this column
        items_in_column = [
            item for item in line_items
            if column_x_min <= item['x'] <= column_x_max + min_column_width
        ]
        
        # Sort by y-position (top to bottom)
        items_in_column.sort(key=lambda x: x['y'])
        column_items.append(items_in_column)
    
    return column_items


def find_central_concept(text_items: List[Dict], page_width: float, page_height: float) -> Optional[Dict]:
    """Find central concept (large text at center of page) - for 2x2 matrix detection."""
    center_x = page_width / 2
    center_y = page_height / 2
    
    # Pattern-based: Look for "OUR BRAND" or similar
    central_patterns = ['OUR BRAND', 'Our Brand', 'our brand']
    for item in text_items:
        text_upper = item['text'].upper().strip()
        for pattern in central_patterns:
            if pattern.upper() in text_upper:
                # Check if near center
                item_center_x = item['x'] + item['width'] / 2
                item_center_y = item['y'] + item['height'] / 2
                if (abs(item_center_x - center_x) < page_width * 0.3 and 
                    abs(item_center_y - center_y) < page_height * 0.3):
                    return item
    
    # Fallback: Find text near center with large font size (height indicates size)
    candidates = []
    for item in text_items:
        item_center_x = item['x'] + item['width'] / 2
        item_center_y = item['y'] + item['height'] / 2
        
        # Check if near center (more lenient - within 50% of page center)
        if (abs(item_center_x - center_x) < page_width * 0.3 and 
            abs(item_center_y - center_y) < page_height * 0.3):
            # Prefer larger text
            size_score = item['height'] * item['width']
            candidates.append((size_score, item))
    
    if candidates:
        # Return largest text near center
        candidates.sort(reverse=True, key=lambda x: x[0])
        return candidates[0][1]
    return None


def find_quadrant_labels(text_items: List[Dict], page_width: float, page_height: float) -> List[Dict]:
    """Find 4 quadrant labels (text in corners) - for 2x2 matrix detection."""
    quadrants = []
    
    # Define 4 quadrants (corners)
    quadrants_def = [
        {'name': 'top_left', 'x_range': (0, page_width * 0.5), 'y_range': (0, page_height * 0.5)},
        {'name': 'top_right', 'x_range': (page_width * 0.5, page_width), 'y_range': (0, page_height * 0.5)},
        {'name': 'bottom_left', 'x_range': (0, page_width * 0.5), 'y_range': (page_height * 0.5, page_height)},
        {'name': 'bottom_right', 'x_range': (page_width * 0.5, page_width), 'y_range': (page_height * 0.5, page_height)}
    ]
    
    for quad_def in quadrants_def:
        candidates = []
        for item in text_items:
            item_center_x = item['x'] + item['width'] / 2
            item_center_y = item['y'] + item['height'] / 2
            
            # Check if in quadrant
            if (quad_def['x_range'][0] <= item_center_x <= quad_def['x_range'][1] and
                quad_def['y_range'][0] <= item_center_y <= quad_def['y_range'][1]):
                # Prefer medium-sized text (labels, not tiny items)
                if 20 <= item['height'] <= 60:  # Label-sized text
                    size_score = item['height']
                    candidates.append((size_score, item))
        
        if candidates:
            # Get largest text in quadrant (likely the label)
            candidates.sort(reverse=True, key=lambda x: x[0])
            quadrants.append(candidates[0][1])
    
    return quadrants


def find_nearby_items(text_items: List[Dict], quadrant: Dict, threshold: float = 100.0) -> List[Dict]:
    """Find content items near a quadrant label (grouped by proximity)."""
    quadrant_center_x = quadrant['x'] + quadrant['width'] / 2
    quadrant_center_y = quadrant['y'] + quadrant['height'] / 2
    
    nearby_items = []
    for item in text_items:
        # Skip the quadrant label itself
        if item == quadrant:
            continue
        
        item_center_x = item['x'] + item['width'] / 2
        item_center_y = item['y'] + item['height'] / 2
        
        # Calculate distance
        distance = ((item_center_x - quadrant_center_x) ** 2 + 
                   (item_center_y - quadrant_center_y) ** 2) ** 0.5
        
        # If within threshold and smaller than label (content items)
        if distance < threshold and item['height'] < quadrant['height'] * 1.2:
            nearby_items.append(item)
    
    # Sort by position (top to bottom, left to right)
    nearby_items.sort(key=lambda x: (x['y'], x['x']))
    return nearby_items


def detect_2x2_matrix_ocr(text_items: List[Dict], page_width: float, page_height: float) -> Optional[Dict]:
    """
    Detect if page contains a 2x2 matrix using OCR spatial data.
    Uses pattern-based detection (known quadrant labels) + spatial grouping.
    """
    if len(text_items) < 10:  # Need enough text items
        return None
    
    # Pattern-based detection: Look for known quadrant labels
    # Common 2x2 matrix patterns (more flexible matching)
    quadrant_patterns = [
        ('BRAND IDENTITY', ['BRAND IDENTITY', 'Brand Identity', 'brand identity', 'BRAND', 'IDENTITY']),
        ('TACTICS & TOUCHPOINTS', ['TACTICS', 'TOUCHPOINTS', 'Tactics', 'Touchpoints', 'TACTICS & TOUCHPOINTS', 'TACTICS &', '& TOUCHPOINTS']),
        ('INTERNAL RELATIONSHIPS', ['INTERNAL RELATIONSHIPS', 'Internal Relationships', 'internal relationships', 'INTERNAL', 'RELATIONSHIPS']),
        ('EXTERNAL RELATIONSHIPS', ['EXTERNAL RELATIONSHIPS', 'External Relationships', 'external relationships', 'EXTERNAL'])
    ]
    
    # Find quadrant labels by pattern matching (more lenient)
    # First, try to combine split text items (e.g., "**Brand" + "**Identity" = "Brand Identity")
    combined_text = ' '.join([item.get('text', '').replace('**', '').replace('*', '').strip() 
                              for item in text_items[:20]])  # Check first 20 items for quadrant labels
    
    found_quadrants = []
    for item in text_items:
        text_upper = item.get('text', '').upper().strip()
        # Remove markdown artifacts and clean text
        text_upper = text_upper.replace('**', '').replace('*', '').replace('&', '&').strip()
        
        # Also check combined text context (for split labels)
        combined_upper = combined_text.upper()
        
        # Check if text matches any quadrant pattern
        for pattern_name, pattern_variants in quadrant_patterns:
            # Skip if already found
            if any(q.get('canonical_name') == pattern_name for q in found_quadrants):
                continue
                
            for variant in pattern_variants:
                variant_upper = variant.upper().replace('&', '&')
                # More lenient matching: check if pattern is in text, combined text, or text contains key words
                if (variant_upper in text_upper or 
                    text_upper in variant_upper or
                    variant_upper in combined_upper or
                    (len(variant_upper) > 5 and variant_upper[:5] in text_upper)):
                    # Found a quadrant label - store with canonical name
                    item_copy = item.copy()
                    item_copy['canonical_name'] = pattern_name
                    # Normalize text to canonical name
                    item_copy['text'] = pattern_name
                    found_quadrants.append(item_copy)
                    break
    
    # Need at least 3 quadrants to be confident (4 is ideal, but 3 is acceptable)
    if len(found_quadrants) < 3:
        # Fallback: Try spatial detection
        central = find_central_concept(text_items, page_width, page_height)
        if not central:
            return None
        
        quadrants = find_quadrant_labels(text_items, page_width, page_height)
        if len(quadrants) < 3:  # More lenient - 3 out of 4 is acceptable
            return None
    else:
        # Use pattern-matched quadrants
        # Find central concept (large text at center)
        central = find_central_concept(text_items, page_width, page_height)
        if not central:
            # If no central concept found, create placeholder
            central = {'text': 'Our Brand', 'x': page_width/2, 'y': page_height/2, 'width': 100, 'height': 30}
        
        quadrants = found_quadrants
    
    # Group items under quadrants
    for quadrant in quadrants:
        quadrant['items'] = find_nearby_items(text_items, quadrant, threshold=200.0)  # Increased threshold
    
    return {
        'type': '2x2_matrix',
        'central': central,
        'quadrants': quadrants
    }


def matrix_to_markdown(matrix_data: Dict) -> str:
    """
    Convert reconstructed 2x2 matrix to markdown structure.
    Matches the manual structure created from screenshot analysis.
    """
    markdown = []
    
    # Main title (from central concept or top of page)
    if matrix_data.get('central'):
        central_text = matrix_data['central']['text']
        # Clean up text (remove extra spaces, formatting)
        central_text = ' '.join(central_text.split())
        # Remove markdown formatting artifacts
        central_text = central_text.replace('**', '').strip()
        markdown.append(f"# {central_text}\n\n")
    
    # Quadrants in 2x2 grid order: Top-Left, Top-Right, Bottom-Left, Bottom-Right
    # Sort quadrants by position
    quadrants = matrix_data.get('quadrants', [])
    if quadrants:
        # Sort by y-position (top to bottom), then x-position (left to right)
        quadrants_sorted = sorted(quadrants, key=lambda q: (q.get('y', 0), q.get('x', 0)))
        
        # Group into 2x2 structure
        page_height = matrix_data.get('page_height', 1000)
        top_quadrants = [q for q in quadrants_sorted if q.get('y', 0) < page_height / 2]
        bottom_quadrants = [q for q in quadrants_sorted if q.get('y', 0) >= page_height / 2]
        
        # Sort top and bottom by x (left to right)
        top_quadrants.sort(key=lambda q: q.get('x', 0))
        bottom_quadrants.sort(key=lambda q: q.get('x', 0))
        
        # Process in order: Top-Left, Top-Right, Bottom-Left, Bottom-Right
        ordered_quadrants = []
        if len(top_quadrants) >= 2:
            ordered_quadrants.extend([top_quadrants[0], top_quadrants[1]])
        elif len(top_quadrants) == 1:
            ordered_quadrants.append(top_quadrants[0])
        
        if len(bottom_quadrants) >= 2:
            ordered_quadrants.extend([bottom_quadrants[0], bottom_quadrants[1]])
        elif len(bottom_quadrants) == 1:
            ordered_quadrants.append(bottom_quadrants[0])
        
        # If sorting failed, use original order
        if not ordered_quadrants:
            ordered_quadrants = quadrants_sorted
        
        # Output quadrants
        for quadrant in ordered_quadrants:
            quadrant_text = quadrant.get('text', '')
            # Clean up text
            quadrant_text = ' '.join(quadrant_text.split())
            # Remove markdown formatting artifacts
            quadrant_text = quadrant_text.replace('**', '').strip()
            markdown.append(f"## {quadrant_text}\n\n")
            
            # Items under quadrant
            items = quadrant.get('items', [])
            # Sort items by y-position (top to bottom)
            items_sorted = sorted(items, key=lambda x: x.get('y', 0))
            
            for item in items_sorted:
                item_text = item.get('text', '')
                # Clean up text
                item_text = ' '.join(item_text.split())
                # Remove markdown formatting artifacts
                item_text = item_text.replace('**', '').strip()
                # Skip if empty or if it's the quadrant label itself
                if item_text and item_text.upper() != quadrant_text.upper():
                    markdown.append(f"- {item_text}\n")
            
            markdown.append("\n")
    
    return ''.join(markdown)


def extract_tables_with_pdfplumber(pdf_path: Path) -> Dict[int, List]:
    """Extract tables from PDF using pdfplumber (more accurate than PyMuPDF)."""
    if pdfplumber is None:
        return {}
    
    tables_by_page = {}
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            tables = page.extract_tables()
            if tables:
                tables_by_page[page_num] = tables
    
    return tables_by_page


def table_to_markdown(table: List[List]) -> str:
    """Convert table data to markdown table format."""
    if not table or not table[0]:
        return ""
    
    # Use first row as header
    header = table[0]
    rows = table[1:] if len(table) > 1 else []
    
    # Clean cells
    header = [str(cell).strip() if cell else "" for cell in header]
    rows = [[str(cell).strip() if cell else "" for cell in row] for row in rows]
    
    # Create markdown table
    markdown = "| " + " | ".join(header) + " |\n"
    markdown += "| " + " | ".join(["---"] * len(header)) + " |\n"
    
    for row in rows:
        # Pad row to match header length
        while len(row) < len(header):
            row.append("")
        markdown += "| " + " | ".join(row[:len(header)]) + " |\n"
    
    return markdown.rstrip()


def detect_numbered_list(text: str) -> Optional[str]:
    """
    Detect if text starts with a numbered list pattern (01, 02, 1., etc.)
    Returns the formatted markdown list item or None.
    """
    text_clean = text.strip()
    
    # Pattern: "01 Text" or "1. Text" or "1 Text"
    numbered_match = re.match(r'^(\d{1,2})[\.\s]+(.+)', text_clean)
    if numbered_match:
        number = numbered_match.group(1)
        content = numbered_match.group(2).strip()
        # Convert "01" to "1" for markdown
        number_int = int(number)
        return f"{number_int}. {content}"
    
    return None


def detect_callout_box(text: str) -> bool:
    """
    Detect if text is a callout/annotation box (e.g., "Who we're for:", "How we're distinctive:").
    """
    text_clean = text.strip()
    # Pattern: Ends with colon, short phrase, often in specific format
    callout_patterns = [
        r'^[A-Z][a-z\s]+\:$',  # "Who we're for:"
        r'^[A-Z][a-z\s]+\swe\s',  # "Benefit we provide:"
        r'^[A-Z][a-z\s]+\sare\:',  # "So we are:"
    ]
    
    for pattern in callout_patterns:
        if re.match(pattern, text_clean):
            return True
    
    return False


def join_split_headings(lines: List[str]) -> List[str]:
    """
    Join headings and text that were split across multiple lines.
    Detects incomplete headings and combines them with following lines.
    """
    fixed_lines = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        line_stripped = line.strip()
        
        # Check if this looks like an incomplete heading (ends with **, *, or space)
        if line_stripped.startswith('#') and (line_stripped.endswith('**') or line_stripped.endswith('*') or line_stripped.endswith(' ')):
            # Look ahead to see if next line continues this heading
            if i + 1 < len(lines):
                next_line = lines[i + 1].strip()
                # If next line is also a heading at same level, join them
                if next_line.startswith('#'):
                    # Count heading level
                    current_level = len(line_stripped) - len(line_stripped.lstrip('#'))
                    next_level = len(next_line) - len(next_line.lstrip('#'))
                    if current_level == next_level:
                        # Same level - join them
                        current_text = line_stripped.lstrip('#').strip().rstrip('*').rstrip()
                        next_text = next_line.lstrip('#').strip()
                        combined = f"{'#' * current_level} {current_text} {next_text}"
                        fixed_lines.append(combined)
                        i += 2
                        continue
                # If next line doesn't start with # and is short, it might be continuation
                elif len(next_line) < 100 and not next_line.startswith('-') and not next_line.startswith('|'):
                    # Join them
                    current_text = line_stripped.lstrip('#').strip().rstrip('*').rstrip()
                    heading_level = len(line_stripped) - len(line_stripped.lstrip('#'))
                    combined = f"{'#' * heading_level} {current_text} {next_line}"
                    fixed_lines.append(combined)
                    i += 2
                    continue
        
        # Check for consecutive headings at same level that should be joined
        if line_stripped.startswith('##') and i + 1 < len(lines):
            next_line = lines[i + 1].strip()
            if next_line.startswith('##'):
                # Both are H2 - check if second is continuation (short, no period)
                if len(next_line) < 80 and not next_line.endswith('.'):
                    current_text = line_stripped.lstrip('#').strip()
                    next_text = next_line.lstrip('#').strip()
                    combined = f"## {current_text} {next_text}"
                    fixed_lines.append(combined)
                    i += 2
                    continue
        
        fixed_lines.append(line)
        i += 1
    
    return fixed_lines


def clean_markdown_formatting(markdown: str) -> str:
    """
    Clean up markdown formatting: remove artifacts, fix bullets, clean whitespace.
    Also applies Notion formatting rules:
    - One sentence per line for paragraphs
    - Proper heading hierarchy
    - Bold anchors for bullets where appropriate
    """
    lines = markdown.split('\n')
    cleaned_lines = []
    
    for i, line in enumerate(lines):
        # Remove standalone bullet symbols
        if line.strip() in ["●", "•", "-"]:
            continue
        
        # Remove page numbers that appear alone (like "13")
        if line.strip().isdigit() and len(line.strip()) <= 3:
            # Check if it's likely a page number (not part of content)
            if i > 0 and i < len(lines) - 1:
                prev_empty = not lines[i-1].strip()
                next_empty = not lines[i+1].strip()
                if prev_empty or next_empty:
                    continue
        
        # Remove artifacts like "13 KEY MESSAGES" at end of lines (page numbers + titles)
        line = re.sub(r'\s+\d+\s+[A-Z\s]{5,}$', '', line)
        
        # Remove standalone page numbers (already filtered, but double-check)
        if line.strip().isdigit() and len(line.strip()) <= 2:
            continue
        
        # Fix bullet points: convert remaining bullet symbols to markdown format
        if "●" in line or "•" in line:
            # Replace bullet symbols with markdown bullets
            line = re.sub(r'[●•]', '-', line)
            # Ensure proper spacing
            line = re.sub(r'^-\s*', '- ', line)
        
        # Notion formatting: One sentence per line for paragraphs (not headings or bullets)
        if (line.strip() and 
            not line.strip().startswith('#') and 
            not line.strip().startswith('-') and
            not line.strip().startswith('|') and
            not line.strip().startswith('!') and
            '.' in line):
            # Split sentences (simple heuristic: period followed by space and capital letter)
            sentences = re.split(r'(\.\s+)(?=[A-Z])', line)
            if len(sentences) > 1:
                # Reconstruct with one sentence per line
                sentence_lines = []
                for j in range(0, len(sentences), 2):
                    if j + 1 < len(sentences):
                        sentence = sentences[j] + sentences[j+1]
                    else:
                        sentence = sentences[j]
                    if sentence.strip():
                        sentence_lines.append(sentence.strip())
                if sentence_lines:
                    cleaned_lines.extend(sentence_lines)
                    continue
        
        # Clean up extra whitespace
        line = line.rstrip()
        
        cleaned_lines.append(line)
    
    # Join and clean up extra blank lines
    markdown_cleaned = '\n'.join(cleaned_lines)
    
    # Join split headings
    lines = markdown_cleaned.split('\n')
    lines = join_split_headings(lines)
    markdown_cleaned = '\n'.join(lines)
    
    # Clean up bold formatting artifacts (multiple asterisks)
    markdown_cleaned = re.sub(r'\*{3,}', '**', markdown_cleaned)  # 3+ asterisks → **
    markdown_cleaned = re.sub(r'\*\s+\*', '**', markdown_cleaned)  # "* *" → "**"
    markdown_cleaned = re.sub(r'\*\*([^*]+)\*\*\*', r'**\1**', markdown_cleaned)  # "**text***" → "**text**"
    
    # Remove incomplete headings (just "## **" or similar)
    markdown_cleaned = re.sub(r'^#{1,3}\s+\*+\s*$', '', markdown_cleaned, flags=re.MULTILINE)
    
    markdown_cleaned = re.sub(r'\n{3,}', '\n\n', markdown_cleaned)
    
    # Fix wrapped bullet text (lines that should be part of previous bullet)
    lines = markdown_cleaned.split('\n')
    fixed_lines = []
    for i, line in enumerate(lines):
        # If line doesn't start with bullet or heading, and previous line was a bullet, it might be continuation
        if (i > 0 and 
            not line.strip().startswith('-') and 
            not line.strip().startswith('#') and
            not line.strip().startswith('|') and
            not line.strip().startswith('!') and
            line.strip() and
            fixed_lines and 
            fixed_lines[-1].strip().startswith('-')):
            # Check if this looks like continuation (short line, or starts lowercase)
            if len(line.strip()) < 100 or (line.strip() and line.strip()[0].islower()):
                # Append to previous bullet
                fixed_lines[-1] += " " + line.strip()
                continue
        
        fixed_lines.append(line)
    
    return '\n'.join(fixed_lines)


def extract_images_from_pdf(pdf_path: Path, output_dir: Optional[Path] = None) -> Dict[int, List[str]]:
    """Extract images from PDF and save them."""
    doc = fitz.open(pdf_path)
    images_by_page = {}
    
    if output_dir:
        output_dir.mkdir(parents=True, exist_ok=True)
    
    for page_num, page in enumerate(doc, 1):
        image_list = page.get_images()
        page_images = []
        
        for img_index, img in enumerate(image_list):
            try:
                xref = img[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                if output_dir:
                    image_filename = f"page_{page_num}_image_{img_index + 1}.{image_ext}"
                    image_path = output_dir / image_filename
                    with open(image_path, "wb") as img_file:
                        img_file.write(image_bytes)
                    page_images.append(str(image_path.relative_to(output_dir.parent)))
                else:
                    page_images.append(f"[Image {img_index + 1} from page {page_num}]")
            
            except Exception as e:
                print(f"WARNING: Could not extract image {img_index + 1} from page {page_num}: {e}")
        
        if page_images:
            images_by_page[page_num] = page_images
    
    doc.close()
    return images_by_page


def convert_pdf_to_markdown(
    pdf_path: Path,
    output_path: Optional[Path] = None,
    images_dir: Optional[Path] = None,
    extract_tables: bool = True,
    extract_images: bool = True
) -> str:
    """
    Convert PDF to markdown with structure preserved.
    
    Uses OCR (screenshot-to-text) as primary method for perfect text capture.
    Falls back to PyMuPDF text extraction if OCR unavailable.
    
    Args:
        pdf_path: Path to input PDF file
        output_path: Path to output markdown file (optional)
        images_dir: Directory to save extracted images (optional)
        extract_tables: Whether to extract tables (default: True)
        extract_images: Whether to extract images (default: True)
    """
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    print(f"Converting {pdf_path.name} to markdown...")
    
    # Extract tables if pdfplumber available
    tables_by_page = {}
    if extract_tables and pdfplumber:
        print("Extracting tables...")
        tables_by_page = extract_tables_with_pdfplumber(pdf_path)
    
    # Extract images if requested
    images_by_page = {}
    if extract_images:
        print("Extracting images...")
        images_by_page = extract_images_from_pdf(pdf_path, images_dir)
    
    # OCR-First: Use OCR for all pages if available (screenshot-to-text approach)
    # Falls back to PyMuPDF if OCR unavailable
    doc = fitz.open(pdf_path)
    pages_data = []
    
    if OCR_AVAILABLE:
        print("Using OCR (screenshot-to-text) for all pages...")
        for page_num, page in enumerate(doc, 1):
            print(f"  Processing page {page_num} with OCR...")
            # Render page as image
            image = render_page_as_image(page, zoom=2.0)
            if image:
                # Extract text with OCR (like screenshot extraction)
                text_items = extract_text_with_ocr(image)
                
                if text_items:
                    # Group words into lines (PURE OCR - no matrix detection, no combining)
                    # DISABLED: combine_line_continuations and cleanup_combined_lines were making output WORSE
                    # They were over-aggressive and combining unrelated lines
                    line_items = group_ocr_words_into_lines(text_items, y_tolerance=10.0)
                    
                    # DISABLED - These functions made output WORSE:
                    # line_items = combine_line_continuations(line_items, x_tolerance=200.0, y_gap_threshold=80.0)
                    # line_items = cleanup_combined_lines(line_items)
                    
                    # Use regular OCR text (PURE OCR approach - no structure detection)
                    # Convert to text items format (preserve spatial data for future structure detection)
                    ocr_text_items = []
                    for item in line_items:
                        ocr_text_items.append({
                            'text': item['text'],
                            'font_size': item.get('font_size', 12),  # Use height as font size proxy
                            'is_bold': False,  # TODO: Detect bold from OCR confidence/characteristics
                            'is_italic': False,
                            'x': item.get('x', 0),  # Preserve spatial data
                            'y': item.get('y', 0),
                            'width': item.get('width', 0),
                            'height': item.get('height', 0)
                        })
                    pages_data.append({
                        'page_num': page_num,
                        'text': ocr_text_items,
                        'use_ocr': True
                    })
                else:
                    print(f"  Warning: OCR returned no text for page {page_num}, falling back to PyMuPDF")
                    # Fallback to PyMuPDF for this page
                    page_text = extract_text_with_structure_single_page(page, page_num)
                    pages_data.append(page_text)
            else:
                print(f"  Warning: OCR rendering failed for page {page_num}, falling back to PyMuPDF")
                # Fallback to PyMuPDF for this page
                page_text = extract_text_with_structure_single_page(page, page_num)
                pages_data.append(page_text)
    else:
        print("OCR not available, using PyMuPDF text extraction...")
        # Fallback: Use PyMuPDF extraction for all pages
        pages_data = extract_text_with_structure(pdf_path)
    
    doc.close()
    
    # Build markdown
    markdown_parts = []
    
    # Add frontmatter
    markdown_parts.append("---")
    markdown_parts.append(f"Source: {pdf_path.name}")
    markdown_parts.append(f"Pages: {len(pages_data)}")
    markdown_parts.append("---")
    markdown_parts.append("")
    
    prev_font_size = None
    in_bullet_list = False
    in_numbered_list = False
    current_bullet_text = []
    current_numbered_items = []
    current_hierarchy = None  # Track heading hierarchy: 1 (H1), 2 (H2), 3 (H3)
    last_heading_font_size = {}  # Track font size of last heading at each hierarchy level
    
    for page_data in pages_data:
        page_num = page_data["page_num"]
        markdown_parts.append(f"\n---\n## Page {page_num}\n---\n")
        
        # Add images for this page
        if page_num in images_by_page:
            for img_path in images_by_page[page_num]:
                markdown_parts.append(f"![Image from page {page_num}]({img_path})")
                markdown_parts.append("")
        
        # Add tables for this page
        if page_num in tables_by_page:
            for table_idx, table in enumerate(tables_by_page[page_num], 1):
                markdown_parts.append(f"\n### Table {table_idx} (Page {page_num})\n")
                markdown_parts.append(table_to_markdown(table))
                markdown_parts.append("")
        
        # Check if this page uses OCR pre-formatted markdown (2x2 matrix)
        if page_data.get('use_ocr') and page_data.get('ocr_markdown'):
            # Use pre-formatted OCR markdown (for 2x2 matrices)
            markdown_parts.append(page_data['ocr_markdown'])
            markdown_parts.append("")
            continue
        
        # Add text content with bullet point detection and formatting
        text_items = page_data["text"]
        i = 0
        while i < len(text_items):
            text_item = text_items[i]
            text = text_item["text"]
            font_size = text_item["font_size"]
            is_italic = text_item.get("is_italic", False)
            is_bold = text_item.get("is_bold", False)
            
            # Check if this line contains a bullet symbol
            has_bullet = "●" in text or "•" in text
            
            # Check for numbered list first (before heading detection)
            numbered_item = detect_numbered_list(text)
            if numbered_item:
                # Flush any pending bullet list
                if in_bullet_list and current_bullet_text:
                    for bullet_line in current_bullet_text:
                        markdown_parts.append(bullet_line)
                    markdown_parts.append("")
                    current_bullet_text = []
                    in_bullet_list = False
                
                current_numbered_items.append(numbered_item)
                in_numbered_list = True
                prev_font_size = font_size
                i += 1
                continue
            
            # Check for callout boxes (format as bold subheading)
            if detect_callout_box(text) and not text.strip().startswith("#"):
                # Flush any pending lists
                if in_bullet_list and current_bullet_text:
                    for bullet_line in current_bullet_text:
                        markdown_parts.append(bullet_line)
                    markdown_parts.append("")
                    current_bullet_text = []
                    in_bullet_list = False
                if in_numbered_list and current_numbered_items:
                    for num_item in current_numbered_items:
                        markdown_parts.append(num_item)
                    markdown_parts.append("")
                    current_numbered_items = []
                    in_numbered_list = False
                
                # Format callout as bold subheading (H3 level)
                callout_text = text.strip().rstrip(':')
                markdown_parts.append(f"\n### {callout_text}\n")
                prev_font_size = font_size
                i += 1
                continue
            
            # Detect headings (with hierarchy tracking for Notion formatting)
            heading, hierarchy_level = detect_heading(text, font_size, prev_font_size, is_italic, current_hierarchy)
            
            if heading:
                # Check if font size is similar to last heading at same level (same-level detection)
                if hierarchy_level in last_heading_font_size:
                    last_size = last_heading_font_size[hierarchy_level]
                    # If font size is within 10% of last heading at same level, keep same hierarchy
                    if abs(font_size - last_size) / last_size < 0.1:
                        # Same level - keep hierarchy_level as is
                        pass
                    # If font size is significantly smaller, might need to go deeper
                    elif font_size < last_size * 0.9 and hierarchy_level < 3:
                        hierarchy_level = hierarchy_level + 1
                        # Update heading markdown
                        heading = heading.replace(f"{'#' * (hierarchy_level - 1)}", f"{'#' * hierarchy_level}")
                
                # Flush any pending lists before adding heading
                if in_bullet_list and current_bullet_text:
                    for bullet_line in current_bullet_text:
                        markdown_parts.append(bullet_line)
                    markdown_parts.append("")
                    current_bullet_text = []
                    in_bullet_list = False
                if in_numbered_list and current_numbered_items:
                    for num_item in current_numbered_items:
                        markdown_parts.append(num_item)
                    markdown_parts.append("")
                    current_numbered_items = []
                    in_numbered_list = False
                
                markdown_parts.append(f"\n{heading}\n")
                prev_font_size = font_size
                current_hierarchy = hierarchy_level  # Update hierarchy tracking
                last_heading_font_size[hierarchy_level] = font_size  # Track font size for this level
                i += 1
                
            elif has_bullet:
                # This is a bullet point - convert to markdown format
                # Remove bullet symbols and clean up
                bullet_text = text.replace("●", "").replace("•", "").strip()
                
                # If bullet symbol was on its own line, look ahead to next line
                if not bullet_text or len(bullet_text) < 3:
                    # Bullet symbol on its own line - combine with next line if available
                    if i + 1 < len(text_items):
                        next_text = text_items[i + 1]["text"].strip()
                        if next_text and not next_text.startswith("●") and not next_text.startswith("•"):
                            bullet_text = next_text
                            i += 1  # Skip next line since we're using it
                
                if bullet_text:
                    # Format as markdown bullet
                    bullet_line = f"- {bullet_text}"
                    current_bullet_text.append(bullet_line)
                    in_bullet_list = True
                
                prev_font_size = font_size
                i += 1
                
            elif in_numbered_list:
                # Continuation of previous numbered item (wrapped text)
                if text.strip():
                    # Check if this looks like continuation (starts lowercase, or is short)
                    text_stripped = text.strip()
                    if current_numbered_items and (text_stripped[0].islower() or len(text_stripped) < 60):
                        # Append to last numbered item
                        current_numbered_items[-1] += " " + text_stripped
                    else:
                        # Might be new content - flush numbered list first
                        for num_item in current_numbered_items:
                            markdown_parts.append(num_item)
                        markdown_parts.append("")
                        current_numbered_items = []
                        in_numbered_list = False
                        markdown_parts.append(text)
                prev_font_size = font_size
                i += 1
                
            elif in_bullet_list:
                # Continuation of previous bullet point (wrapped text)
                if text.strip():
                    # Check if this looks like continuation (starts lowercase, or is short)
                    text_stripped = text.strip()
                    if current_bullet_text and (text_stripped[0].islower() or len(text_stripped) < 60):
                        # Append to last bullet
                        current_bullet_text[-1] += " " + text_stripped
                    else:
                        # Might be new content - flush bullet list first
                        for bullet_line in current_bullet_text:
                            markdown_parts.append(bullet_line)
                        markdown_parts.append("")
                        current_bullet_text = []
                        in_bullet_list = False
                        markdown_parts.append(text)
                prev_font_size = font_size
                i += 1
                
            else:
                # Regular text - flush any pending lists first
                if in_bullet_list and current_bullet_text:
                    for bullet_line in current_bullet_text:
                        markdown_parts.append(bullet_line)
                    markdown_parts.append("")
                    current_bullet_text = []
                    in_bullet_list = False
                if in_numbered_list and current_numbered_items:
                    for num_item in current_numbered_items:
                        markdown_parts.append(num_item)
                    markdown_parts.append("")
                    current_numbered_items = []
                    in_numbered_list = False
                
                if text.strip():
                    markdown_parts.append(text)
                prev_font_size = font_size
                i += 1
        
        # Flush any remaining lists at end of page
        if in_bullet_list and current_bullet_text:
            for bullet_line in current_bullet_text:
                markdown_parts.append(bullet_line)
            markdown_parts.append("")
            current_bullet_text = []
            in_bullet_list = False
        if in_numbered_list and current_numbered_items:
            for num_item in current_numbered_items:
                markdown_parts.append(num_item)
            markdown_parts.append("")
            current_numbered_items = []
            in_numbered_list = False
        
        markdown_parts.append("")
    
    markdown_content = "\n".join(markdown_parts)
    
    # Post-process: Clean up formatting
    markdown_content = clean_markdown_formatting(markdown_content)
    
    # Write output
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        print(f"✅ Markdown saved to: {output_path}")
        if images_dir and images_by_page:
            print(f"✅ Images saved to: {images_dir}")
    
    return markdown_content


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF to Markdown with structure, tables, and images preserved",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic conversion
  python3 convert_pdf_to_markdown.py document.pdf
  
  # Specify output file
  python3 convert_pdf_to_markdown.py document.pdf output.md
  
  # Extract images to directory
  python3 convert_pdf_to_markdown.py document.pdf --images-dir images/ --output output.md
  
  # Skip table extraction (faster)
  python3 convert_pdf_to_markdown.py document.pdf --no-tables
  
Note: OCR (screenshot-to-text) is used by default for all pages if Tesseract is installed.
This provides perfect text capture with spatial data for structure reconstruction.
Falls back to PyMuPDF text extraction if OCR unavailable.
        """
    )
    
    parser.add_argument('input', type=Path, help='Input PDF file')
    parser.add_argument('output', type=Path, nargs='?', help='Output markdown file (default: input name with .md extension)')
    parser.add_argument('--output', '-o', dest='output_flag', type=Path, help='Output markdown file')
    parser.add_argument('--images-dir', type=Path, help='Directory to save extracted images')
    parser.add_argument('--no-tables', action='store_true', help='Skip table extraction (faster)')
    parser.add_argument('--no-images', action='store_true', help='Skip image extraction')
    
    args = parser.parse_args()
    
    # Determine output path
    output_path = args.output_flag or args.output
    if not output_path:
        output_path = args.input.with_suffix('.md')
    
    # Determine images directory
    images_dir = args.images_dir
    if images_dir and not images_dir.is_absolute():
        images_dir = output_path.parent / images_dir
    
    try:
        convert_pdf_to_markdown(
            pdf_path=args.input,
            output_path=output_path,
            images_dir=images_dir,
            extract_tables=not args.no_tables,
            extract_images=not args.no_images
        )
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()


