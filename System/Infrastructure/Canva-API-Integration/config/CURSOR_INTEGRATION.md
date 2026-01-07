# Canva API Integration with Cursor

## Overview

This integration allows you to describe what design you need in Cursor, and I'll automatically create it in Canva using the API.

## How It Works

**Workflow:**
1. You ask me (in Cursor) what design you need
2. I use the Canva API module to create the design programmatically
3. Design is created in your Canva account
4. I provide you with the design URL to view/edit

## Example Conversations

### Example 1: Simple Instagram Post

**You:** "Create an Instagram post with harperOS branding, headline 'AI Transformation for Fintech', and a CTA button"

**Me:**
```python
# I'll run this code:
from canva_api import get_canva_service, create_design, add_text_element, add_shape_element

service = get_canva_service()
design = create_design(service, design_type="Instagram Post", title="AI Transformation Post")
design_id = design['id']

# Add headline
add_text_element(service, design_id, "AI Transformation for Fintech", 
                 x=540, y=400, font_size=48, color="#FFFFFF")

# Add CTA button (as shape with text)
add_shape_element(service, design_id, "rectangle", 
                  x=340, y=600, width=400, height=80, color="#007AFF")
add_text_element(service, design_id, "Learn More", 
                 x=540, y=640, font_size=24, color="#FFFFFF")

# Get edit URL
from canva_api import get_design_url
url = get_design_url(service, design_id)
```

**Response:** "✅ Design created! View and edit at: [URL]"

### Example 2: LinkedIn Post with Image

**You:** "Create a LinkedIn post with title '5 Ways AI Transforms Fintech', add our logo image, and use harperOS brand colors"

**Me:**
```python
service = get_canva_service()
design = create_design(service, design_type="LinkedIn Post", title="5 Ways AI Transforms Fintech")

# Add title
add_text_element(service, design_id, "5 Ways AI Transforms Fintech",
                 x=600, y=200, font_size=36, color="#1A1A1A")

# Add logo (you provide image URL)
logo_url = "https://your-logo-url.com/logo.png"
add_image_element(service, design_id, logo_url, x=50, y=50, width=100, height=100)

# Get URL
url = get_design_url(service, design_id)
```

**Response:** "✅ LinkedIn post created! [URL]"

## Setup Requirements

**Before using this integration:**

1. **Set up Canva API:**
   - Follow `CANVA_API_SETUP.md` to create app and get credentials
   - Run `python3 src/setup_canva_auth.py` to authenticate

2. **Verify credentials exist:**
   - `config/canva_credentials.json` (Client ID, Secret)
   - `config/canva_token.json` (Access token - auto-generated)

## Usage in Cursor

**Just ask me what you need:**

- "Create an Instagram post with [description]"
- "Make a LinkedIn post with [content]"
- "Design a [type] with [elements]"

**I'll:**
1. Use the Canva API module
2. Create the design programmatically
3. Add all requested elements
4. Return the design URL

## Available Design Types

- Instagram Post (1080x1080)
- Instagram Story (1080x1920)
- LinkedIn Post (1200x627)
- Facebook Post (1200x630)
- Twitter Post (1200x675)
- Custom (specify dimensions)

## Element Types

**Text:**
- Specify: text content, position, font size, color

**Images:**
- Provide: image URL, position, size

**Shapes:**
- Rectangle, circle, ellipse
- Position, size, color

## Brand Colors

**harperOS Brand Colors (for reference):**
- Primary: [Add your brand colors here]
- Secondary: [Add your brand colors here]
- Text: [Add your brand colors here]

I can apply these automatically when you mention "harperOS branding."

## Limitations

**Current Implementation:**
- Basic design creation and element addition
- May need adjustment based on actual Canva API endpoints
- Some features may require Canva Pro/Enterprise

**Future Enhancements:**
- Template-based designs
- Advanced styling options
- Batch design creation
- Design variations

## Troubleshooting

**"Credentials not found":**
- Run setup: `python3 src/setup_canva_auth.py`
- Check `config/canva_credentials.json` exists

**"Authentication failed":**
- Re-run setup script
- Check Client ID/Secret are correct
- Verify OAuth redirect URI matches

**"Design creation failed":**
- Check Canva API documentation for exact endpoints
- Verify you have required permissions
- May need Canva Pro for some features

## Next Steps

1. **Complete API setup** (follow CANVA_API_SETUP.md)
2. **Test with assistant:** `python3 src/canva_assistant.py`
3. **Start using in Cursor:** Just ask me to create designs!

---

**Note:** The API implementation may need adjustment based on Canva's actual API structure. The foundation is in place - we'll refine based on actual API documentation and testing.

