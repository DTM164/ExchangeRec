#!/usr/bin/env python3
"""
Canva API Interactive Assistant
Interactive tool to create designs in Canva via API

Usage:
    python3 canva_assistant.py
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from canva_api import (
    get_canva_service, create_design, add_text_element, 
    add_image_element, add_shape_element, get_design_url,
    export_design, list_designs
)

def print_help():
    """Print help message."""
    print("""
🎨 Canva API Assistant

Commands:
  create <type> <title>     - Create new design (e.g., "create Instagram Post My Design")
  add-text <design_id> <text> - Add text to design
  add-image <design_id> <url> - Add image to design
  add-shape <design_id> <type> - Add shape to design
  list                      - List all designs
  export <design_id>       - Export design
  url <design_id>         - Get design edit URL
  help                      - Show this help
  quit                      - Exit

Design Types: Instagram Post, Instagram Story, LinkedIn Post, Facebook Post, Twitter Post, Custom
    """)

def create_design_interactive(service, args):
    """Create a design interactively."""
    if len(args) < 2:
        print("Usage: create <type> <title>")
        print("Example: create Instagram Post 'My First Design'")
        return
    
    design_type = args[0]
    title = ' '.join(args[1:])
    
    print(f"\n🎨 Creating {design_type} design: '{title}'...")
    
    try:
        design = create_design(service, design_type=design_type, title=title)
        design_id = design.get('id')
        design_url = get_design_url(service, design_id)
        
        print(f"✅ Design created successfully!")
        print(f"   Design ID: {design_id}")
        print(f"   Edit URL: {design_url}\n")
        
        return design_id
    except Exception as e:
        print(f"❌ Error creating design: {e}\n")
        return None

def add_text_interactive(service, args):
    """Add text element interactively."""
    if len(args) < 2:
        print("Usage: add-text <design_id> <text>")
        return
    
    design_id = args[0]
    text = ' '.join(args[1:])
    
    print(f"\n📝 Adding text to design {design_id}...")
    
    try:
        element = add_text_element(service, design_id, text)
        print(f"✅ Text added: '{text}'\n")
    except Exception as e:
        print(f"❌ Error adding text: {e}\n")

def list_designs_interactive(service):
    """List all designs."""
    print("\n📋 Listing your designs...\n")
    
    try:
        designs = list_designs(service, limit=20)
        
        if not designs:
            print("   No designs found.\n")
            return
        
        for i, design in enumerate(designs, 1):
            design_id = design.get('id', 'N/A')
            title = design.get('title', 'Untitled')
            print(f"   {i}. {title} (ID: {design_id})")
        
        print()
    except Exception as e:
        print(f"❌ Error listing designs: {e}\n")

def export_design_interactive(service, args):
    """Export design interactively."""
    if len(args) < 1:
        print("Usage: export <design_id> [format]")
        print("Formats: PNG, JPG, PDF")
        return
    
    design_id = args[0]
    format = args[1] if len(args) > 1 else "PNG"
    
    print(f"\n📤 Exporting design {design_id} as {format}...")
    
    try:
        export_url = export_design(service, design_id, format=format)
        print(f"✅ Export ready!")
        print(f"   Download URL: {export_url}\n")
    except Exception as e:
        print(f"❌ Error exporting design: {e}\n")

def get_design_url_interactive(service, args):
    """Get design URL interactively."""
    if len(args) < 1:
        print("Usage: url <design_id>")
        return
    
    design_id = args[0]
    
    try:
        url = get_design_url(service, design_id)
        print(f"\n🔗 Design URL: {url}\n")
    except Exception as e:
        print(f"❌ Error getting URL: {e}\n")

def main():
    """Main interactive loop."""
    print("🎨 Canva API Assistant")
    print("=" * 50)
    
    try:
        service = get_canva_service()
        print("✅ Connected to Canva API\n")
    except Exception as e:
        print(f"❌ Failed to connect: {e}")
        print("\n💡 Make sure you've:")
        print("   1. Created canva_credentials.json in config/")
        print("   2. Run setup_canva_auth.py to authenticate")
        return
    
    print_help()
    
    while True:
        try:
            command = input("canva> ").strip()
            
            if not command:
                continue
            
            if command.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!\n")
                break
            
            if command.lower() == 'help':
                print_help()
                continue
            
            parts = command.split()
            cmd = parts[0].lower()
            args = parts[1:]
            
            if cmd == 'create':
                create_design_interactive(service, args)
            elif cmd == 'add-text':
                add_text_interactive(service, args)
            elif cmd == 'add-image':
                if len(args) < 2:
                    print("Usage: add-image <design_id> <image_url>")
                else:
                    add_image_element(service, args[0], args[1])
                    print(f"✅ Image added\n")
            elif cmd == 'add-shape':
                if len(args) < 2:
                    print("Usage: add-shape <design_id> <shape_type>")
                else:
                    add_shape_element(service, args[0], shape_type=args[1])
                    print(f"✅ Shape added\n")
            elif cmd == 'list':
                list_designs_interactive(service)
            elif cmd == 'export':
                export_design_interactive(service, args)
            elif cmd == 'url':
                get_design_url_interactive(service, args)
            else:
                print(f"❌ Unknown command: {cmd}")
                print("   Type 'help' for available commands\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")

if __name__ == "__main__":
    main()

