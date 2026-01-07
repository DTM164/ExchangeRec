#!/usr/bin/env python3
"""Rename HR UAE Employment Copilot files to follow taxonomy"""
from pathlib import Path

# File mapping: old_name -> new_name
renames = {
    "HR-UAE-Employment-Copilot_Instructions.md": "Instructions_HR_UAE-Employment-Copilot.md",
    "SPOKE_HR-Master-Retrieval-UAE-Employment.md": "Knowledge_HR_Master-Retrieval-UAE-Employment.md",
    "SPOKE_XBTO-Employee-Handbook-UAE.md": "Knowledge_HR_XBTO-Employee-Handbook-UAE.md",
    "HR-UAE-Employment-Copilot-Summary.md": "Knowledge_HR_UAE-Employment-Copilot-Summary.md",
    "UAE-Copilot-Deployment-Info.md": "Knowledge_HR_UAE-Copilot-Deployment-Info.md",
    "Deployment-Readiness-Checklist.md": "Deployment-Readiness-Checklist.md",  # Keep as-is
    # PDFs
    "SPOKE_ADGM-Data-Protection-Regulations-2021.pdf": "Knowledge_HR_ADGM-Data-Protection-Regulations-2021.pdf",
    "SPOKE_ADGM-Employment-Regulations-2024-Consolidated.pdf": "Knowledge_HR_ADGM-Employment-Regulations-2024-Consolidated.pdf",
    "SPOKE_ADGM-Whistleblower-Protections-2024.pdf": "Knowledge_HR_ADGM-Whistleblower-Protections-2024.pdf",
}

base_path = Path(__file__).parent.parent.parent / "Main" / "04_Spoke_HR-People" / "HR-UAE-Employment-Copilot"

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




