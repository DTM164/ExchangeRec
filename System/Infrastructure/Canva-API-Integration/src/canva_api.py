#!/usr/bin/env python3
"""
Canva API - Design Creation Module
Provides programmatic access to create and edit designs in Canva

Usage:
    from canva_api import get_canva_service, create_design, add_text_element
    
    service = get_canva_service()
    design = create_design(service, design_type="Instagram Post", title="My Design")
    add_text_element(service, design['id'], "Hello World", x=100, y=100)
"""

import json
import requests
from pathlib import Path
from typing import Dict, Any, Optional, List
from urllib.parse import urlencode

# Canva API base URL
CANVA_API_BASE = "https://api.canva.com/rest/v1"

def get_canva_service():
    """Get authenticated Canva API service.
    
    Returns:
        Dictionary with API credentials and base URL
    """
    config_path = Path(__file__).parent.parent / "config" / "canva_credentials.json"
    token_path = Path(__file__).parent.parent / "config" / "canva_token.json"
    
    if not config_path.exists():
        raise FileNotFoundError(
            f"Canva credentials not found at {config_path}\n"
            "See setup instructions in CANVA_API_SETUP.md"
        )
    
    # Load credentials
    with open(config_path, 'r') as f:
        credentials = json.load(f)
    
    # Load or refresh token
    token = None
    if token_path.exists():
        try:
            with open(token_path, 'r') as f:
                token_data = json.load(f)
                token = token_data.get('access_token')
        except Exception as e:
            print(f"⚠️  Could not load existing token: {e}")
    
    if not token:
        print("🔐 No valid token found. Please run setup_canva_auth.py first.")
        raise ValueError("No access token. Run setup_canva_auth.py to authenticate.")
    
    return {
        'access_token': token,
        'api_base': CANVA_API_BASE,
        'headers': {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }
    }

def create_design(service: Dict, design_type: str = "Custom", title: str = "New Design", 
                  width: int = 1080, height: int = 1080) -> Dict[str, Any]:
    """Create a new design in Canva.
    
    Args:
        service: Canva service object from get_canva_service()
        design_type: Type of design (e.g., "Instagram Post", "LinkedIn Post", "Custom")
        title: Design title
        width: Design width in pixels
        height: Design height in pixels
    
    Returns:
        Design object with ID and other metadata
    """
    # Map common design types to Canva presets
    design_presets = {
        "Instagram Post": {"width": 1080, "height": 1080},
        "Instagram Story": {"width": 1080, "height": 1920},
        "LinkedIn Post": {"width": 1200, "height": 627},
        "Facebook Post": {"width": 1200, "height": 630},
        "Twitter Post": {"width": 1200, "height": 675},
        "Custom": {"width": width, "height": height}
    }
    
    preset = design_presets.get(design_type, design_presets["Custom"])
    
    url = f"{service['api_base']}/designs"
    payload = {
        "title": title,
        "width": preset["width"],
        "height": preset["height"]
    }
    
    response = requests.post(url, headers=service['headers'], json=payload)
    response.raise_for_status()
    
    return response.json()

def add_text_element(service: Dict, design_id: str, text: str, 
                     x: int = 100, y: int = 100, font_size: int = 24,
                     color: str = "#000000", font_family: Optional[str] = None) -> Dict[str, Any]:
    """Add a text element to a design.
    
    Args:
        service: Canva service object
        design_id: ID of the design
        text: Text content
        x: X position (pixels from left)
        y: Y position (pixels from top)
        font_size: Font size in pixels
        color: Text color (hex code)
        font_family: Font family name (optional)
    
    Returns:
        Element object
    """
    url = f"{service['api_base']}/designs/{design_id}/elements"
    payload = {
        "type": "text",
        "content": text,
        "x": x,
        "y": y,
        "width": len(text) * font_size * 0.6,  # Estimate width
        "height": font_size * 1.2,  # Estimate height
        "style": {
            "fontSize": font_size,
            "color": color
        }
    }
    
    if font_family:
        payload["style"]["fontFamily"] = font_family
    
    response = requests.post(url, headers=service['headers'], json=payload)
    response.raise_for_status()
    
    return response.json()

def add_image_element(service: Dict, design_id: str, image_url: str,
                     x: int = 100, y: int = 100, width: Optional[int] = None,
                     height: Optional[int] = None) -> Dict[str, Any]:
    """Add an image element to a design.
    
    Args:
        service: Canva service object
        design_id: ID of the design
        image_url: URL of the image
        x: X position
        y: Y position
        width: Image width (optional, maintains aspect ratio if not provided)
        height: Image height (optional)
    
    Returns:
        Element object
    """
    url = f"{service['api_base']}/designs/{design_id}/elements"
    payload = {
        "type": "image",
        "url": image_url,
        "x": x,
        "y": y
    }
    
    if width:
        payload["width"] = width
    if height:
        payload["height"] = height
    
    response = requests.post(url, headers=service['headers'], json=payload)
    response.raise_for_status()
    
    return response.json()

def add_shape_element(service: Dict, design_id: str, shape_type: str = "rectangle",
                     x: int = 100, y: int = 100, width: int = 200, height: int = 100,
                     color: str = "#000000") -> Dict[str, Any]:
    """Add a shape element to a design.
    
    Args:
        service: Canva service object
        design_id: ID of the design
        shape_type: Type of shape ("rectangle", "circle", "ellipse")
        x: X position
        y: Y position
        width: Shape width
        height: Shape height
        color: Fill color (hex code)
    
    Returns:
        Element object
    """
    url = f"{service['api_base']}/designs/{design_id}/elements"
    payload = {
        "type": "shape",
        "shape": shape_type,
        "x": x,
        "y": y,
        "width": width,
        "height": height,
        "style": {
            "fill": color
        }
    }
    
    response = requests.post(url, headers=service['headers'], json=payload)
    response.raise_for_status()
    
    return response.json()

def get_design(service: Dict, design_id: str) -> Dict[str, Any]:
    """Get design details.
    
    Args:
        service: Canva service object
        design_id: ID of the design
    
    Returns:
        Design object
    """
    url = f"{service['api_base']}/designs/{design_id}"
    response = requests.get(url, headers=service['headers'])
    response.raise_for_status()
    
    return response.json()

def export_design(service: Dict, design_id: str, format: str = "PNG",
                 quality: str = "high") -> str:
    """Export a design as an image.
    
    Args:
        service: Canva service object
        design_id: ID of the design
        format: Export format ("PNG", "JPG", "PDF")
        quality: Export quality ("low", "medium", "high")
    
    Returns:
        URL to download the exported design
    """
    url = f"{service['api_base']}/designs/{design_id}/exports"
    payload = {
        "format": format.lower(),
        "quality": quality
    }
    
    response = requests.post(url, headers=service['headers'], json=payload)
    response.raise_for_status()
    
    export_data = response.json()
    return export_data.get('url', '')

def get_design_url(service: Dict, design_id: str) -> str:
    """Get the Canva editor URL for a design.
    
    Args:
        service: Canva service object
        design_id: ID of the design
    
    Returns:
        URL to edit the design in Canva
    """
    design = get_design(service, design_id)
    return design.get('edit_url', f"https://www.canva.com/design/{design_id}/edit")

def list_designs(service: Dict, limit: int = 50) -> List[Dict[str, Any]]:
    """List all designs in your Canva account.
    
    Args:
        service: Canva service object
        limit: Maximum number of designs to return
    
    Returns:
        List of design objects
    """
    url = f"{service['api_base']}/designs"
    params = {"limit": limit}
    
    response = requests.get(url, headers=service['headers'], params=params)
    response.raise_for_status()
    
    return response.json().get('data', [])

