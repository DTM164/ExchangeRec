#!/usr/bin/env python3
"""Rename HR Bermuda Employment Copilot files to follow taxonomy"""
from pathlib import Path

# File mapping: old_name -> new_name
renames = {
    "HR-Bermuda-Employment-Copilot_Instructions.md": "Instructions_HR_Bermuda-Employment-Copilot.md",
    "SPOKE_HR-Master-Retrieval-Bermuda-Employment.md": "Knowledge_HR_Master-Retrieval-Bermuda-Employment.md",
    # PDFs
    "SPOKE_BMA-Bermuda-Employment-Act-2000.pdf": "Knowledge_HR_BMA-Bermuda-Employment-Act-2000.pdf",
    "SPOKE_XBTO-Employee-Handbook-Bermuda.pdf": "Knowledge_HR_XBTO-Employee-Handbook-Bermuda.pdf",
}

base_path = Path(__file__).parent.parent.parent / "Main" / "04_Spoke_HR-People" / "HR-Bermuda-Employment-Copilot"

print(f"Renaming files in: {base_path}")
print()

for old_name, new_name in renames.items():
    old_path = base_path / old_name
    new_path = base_path / new_name
    
    if old_name == new_name:
        print(f"Unchanged: {old_name}")
    elif old_path.exists():
        if new_path.exists() and new_path != old_path:
            print(f"SKIP (target exists): {old_name} -> {new_name}")
        else:
            old_path.rename(new_path)
            print(f"Renamed: {old_name} -> {new_name}")
    else:
        print(f"Not found: {old_name}")

print("\nRenaming complete.")




