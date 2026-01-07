#!/usr/bin/env python3
"""Rename Brand Copilot files to follow taxonomy"""
from pathlib import Path

# File mapping: old_name -> new_name
renames = {
    "Brand-Copilot_Instructions.md": "Instructions_MK_Brand-Copilot.md",
    "Hub_Master_Retrieval_Brand.md": "Knowledge_MK_Master-Retrieval-Brand-Copilot.md",
    "Hub_About-XBTO_and_Product-Overview_Knowledge-Base.md": "Knowledge_MK_About-XBTO-and-Products.md",
    "Hub_Executive-Bios.md": "Knowledge_MK_Executive-Bios.md",
    "Hub_Visual-Identity.md": "Knowledge_MK_Visual-Identity.md",
    "Hub_Where-to-Find-Brand-Assets.md": "Knowledge_MK_Brand-Assets-Location.md",
    "Hub_XBTO-Messaging-Framework.md": "Knowledge_MK_Messaging-Framework.md",
    "Hub_XBTO-Tone-of-Voice-Guide.md": "Knowledge_MK_Tone-of-Voice.md",
}

# Path to Brand Copilot folder
brand_folder = Path(__file__).parent.parent.parent / "Main" / "00_Hub_Company-Wide" / "MK_Brand-Copilot"

print("Renaming Brand Copilot files...")
print(f"Folder: {brand_folder}")
print()

for old_name, new_name in renames.items():
    old_path = brand_folder / old_name
    new_path = brand_folder / new_name
    
    if old_path.exists():
        old_path.rename(new_path)
        print(f"✓ Renamed: {old_name} → {new_name}")
    else:
        print(f"⚠ Not found: {old_name}")

print()
print("Done!")

