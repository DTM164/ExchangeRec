#!/usr/bin/env python3
"""Rename Regulatory BMA Copilot files to follow taxonomy"""
from pathlib import Path

# File mapping: old_name -> new_name
renames = {
    "Regulatory-BMA-Copilot_Instructions.md": "Instructions_RC_Regulatory-BMA-Copilot.md",
    "SPOKE_BMA-Master-Retrieval.md": "Knowledge_RC_Master-Retrieval-BMA-Regulations.md",
    "BMA-Copilot-Summary.md": "Knowledge_RC_BMA-Copilot-Summary.md",
    "Deployment-Readiness-Checklist.md": "Deployment-Readiness-Checklist.md",  # Keep as-is
    # PDFs
    "SPOKE_BMA-Code-of-Practice.pdf": "Knowledge_RC_BMA-Code-of-Practice.pdf",
    "SPOKE_BMA-Custody-Code-of-Practice.pdf": "Knowledge_RC_BMA-Custody-Code-of-Practice.pdf",
    "SPOKE_BMA-Custody-Rules.pdf": "Knowledge_RC_BMA-Custody-Rules.pdf",
    "SPOKE_BMA-Cyber-Risk-Management.pdf": "Knowledge_RC_BMA-Cyber-Risk-Management.pdf",
    "SPOKE_BMA-Digital-Asset-Business-Act.pdf": "Knowledge_RC_BMA-Digital-Asset-Business-Act.pdf",
    "SPOKE_BMA-Investment-Business-Act.pdf": "Knowledge_RC_BMA-Investment-Business-Act.pdf",
    "SPOKE_BMA-Statement-of-Principles.pdf": "Knowledge_RC_BMA-Statement-of-Principles.pdf",
    "SPOKE_XBTO-Information-Security-Policy.pdf": "Knowledge_RC_XBTO-Information-Security-Policy.pdf",
    "SPOKE_XBTO-Marketing-Compliance-Policy.pdf": "Knowledge_RC_XBTO-Marketing-Compliance-Policy.pdf",
}

base_path = Path(__file__).parent.parent.parent / "Main" / "05_Spoke_Risk-Compliance" / "RC_Regulatory-BMA-Copilot"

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

