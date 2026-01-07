# Canva API Integration

**Purpose:** Python module for integrating with Canva's API to create designs programmatically. Allows you to describe what you need, and designs are automatically created in Canva.

## Structure

```
Canva-API-Integration/
├── src/              # Python API modules and assistant scripts
├── config/           # Configuration files and documentation
└── README.md         # This file
```

## Capabilities

- **Create Designs** - Programmatically create new designs in Canva
- **Add Elements** - Add text, images, shapes to designs
- **Edit Designs** - Modify existing designs
- **Export Designs** - Download designs as images/PDFs
- **Design Templates** - Use templates as starting points

## Quick Start

### 1. Setup (One-Time)

See `config/CANVA_API_SETUP.md` for complete setup instructions.

**Quick steps:**
1. Create Canva app in [Canva Developers Portal](https://www.canva.dev/)
2. Get API credentials (Client ID, Client Secret)
3. Set up OAuth authentication
4. Authenticate: `python3 src/setup_canva_auth.py`

### 2. Usage Examples

**Create Design:**
```python
from canva_api import get_canva_service, create_design

service = get_canva_service()
design = create_design(
    service,
    design_type="Instagram Post",
    title="My Design"
)
```

**Add Elements:**
```python
from canva_api import add_text_element, add_image_element

add_text_element(service, design_id, "Hello World", x=100, y=100)
add_image_element(service, design_id, image_url, x=200, y=200)
```

**Export Design:**
```python
from canva_api import export_design

export_url = export_design(service, design_id, format="PNG")
```

### 3. Interactive Assistant

Use the interactive assistant to test and create designs:

```bash
python3 src/canva_assistant.py
```

**Workflow:**
1. Run assistant script
2. Describe what you want (e.g., "Create Instagram post with blue background and white text saying 'Hello'")
3. Assistant creates design in Canva
4. Get design URL to view/edit

## Integration with Cursor

**How It Works:**
1. You ask me (in Cursor) what design you need
2. I use the Canva API module to create the design
3. Design is created in your Canva account
4. I provide you with the design URL

**Example Conversation:**
```
You: "Create a LinkedIn post with harperOS branding, headline 'AI Transformation for Fintech', and a CTA button"

Me: 
1. Authenticates with Canva API
2. Creates new design (LinkedIn Post template)
3. Adds text elements with your content
4. Applies harperOS brand colors
5. Adds CTA button
6. Returns: "Design created! View at: [URL]"
```

## API Documentation

- [Canva Developers Portal](https://www.canva.dev/)
- [Connect APIs Documentation](https://www.canva.dev/docs/connect/)
- [Design Editing API](https://www.canva.dev/docs/apps/design-editing/)
- [Apps SDK](https://www.canva.dev/docs/)

## Configuration Files

- `canva_credentials.json` - OAuth client credentials
- `canva_token.json` - Access token (not committed)

## Related Infrastructure

- **Google-Workspace-Integration** - Similar API integration pattern
- **Canva Knowledge File** - Complete Canva guide and reference

