# PDF to Markdown Converter

Converts PDF files to markdown while preserving structure, tables, images, and formatting for optimal AI readability.

## Features

- **Structure Preservation**: Detects headings based on font size and formatting
- **Table Extraction**: Converts PDF tables to markdown tables (requires pdfplumber)
- **Image Extraction**: Extracts images and saves them with references in markdown
- **Formatting**: Preserves bold and italic text
- **Multi-page Support**: Handles documents with multiple pages
- **Clean Output**: Produces well-formatted markdown optimized for AI reading

## Installation

```bash
# Required
pip install pymupdf

# Optional (for better table extraction)
pip install pdfplumber
```

## Usage

### Basic Conversion

```bash
python3 convert_pdf_to_markdown.py document.pdf
# Creates document.md in same directory
```

### Specify Output File

```bash
python3 convert_pdf_to_markdown.py document.pdf output.md
```

### Extract Images

```bash
python3 convert_pdf_to_markdown.py document.pdf --images-dir images/ --output output.md
# Images saved to images/ directory, referenced in markdown
```

### Skip Table Extraction (Faster)

```bash
python3 convert_pdf_to_markdown.py document.pdf --no-tables
```

### Skip Image Extraction

```bash
python3 convert_pdf_to_markdown.py document.pdf --no-images
```

## Output Format

The script generates markdown with:

1. **Frontmatter**: Source file name and page count
2. **Page Sections**: Each page marked with `## Page N`
3. **Headings**: Auto-detected based on font size (H1, H2, H3)
4. **Tables**: Converted to markdown table format
5. **Images**: Extracted and referenced with `![Image](path)`
6. **Formatting**: Bold (`**text**`) and italic (`*text*`) preserved

## Example Output

```markdown
---
Source: document.pdf
Pages: 5
---

## Page 1

![Image from page 1](images/page_1_image_1.png)

# Main Title

## Section Heading

Regular text with **bold** and *italic* formatting.

### Table 1 (Page 1)

| Column 1 | Column 2 | Column 3 |
| --- | --- | --- |
| Data 1 | Data 2 | Data 3 |
```

## Limitations

- **Complex Layouts**: Multi-column layouts may not preserve perfectly
- **OCR**: Does not perform OCR on scanned PDFs (text must be selectable)
- **Tables**: Requires pdfplumber for accurate table extraction
- **Font Detection**: Heading detection is heuristic-based and may need manual adjustment

## Tips for Best Results

1. **Use pdfplumber**: Install for better table extraction accuracy
2. **Review Output**: Check headings and adjust manually if needed
3. **Image Paths**: Keep images directory relative to markdown file for portability
4. **Large Files**: For very large PDFs, consider splitting or using `--no-images` for faster processing

## Troubleshooting

**"PyMuPDF not installed"**
```bash
pip install pymupdf
```

**Tables not extracted**
```bash
pip install pdfplumber
```

**Images not showing**
- Ensure images directory path is correct
- Check that images were actually extracted (some PDFs embed images differently)


