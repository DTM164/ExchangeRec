#!/usr/bin/env python3
"""Rename Risk & Compliance files to follow taxonomy"""
from pathlib import Path

# File mapping: old_name -> new_name
renames = {
    "Risk-and-Compliance_Instructions.md": "Instructions_RC_Risk-Compliance-Policies-SOPs.md",
    "SPOKE_RC-Master-Retrieval.md": "Knowledge_RC_Master-Retrieval-Risk-Compliance.md",
    "SPOKE_RC-Frameworks-01_Compliance-Risk-Core.md": "Knowledge_RC_Frameworks-Compliance-Risk-Core.md",
    "SPOKE_RC-Frameworks-02_FinCrime-Token-Methodologies.md": "Knowledge_RC_Frameworks-FinCrime-Token-Methodologies.md",
    "SPOKE_RC-Policies-01_Conduct-Employee_Governance.md": "Knowledge_RC_Policies-Conduct-Employee-Governance.md",
    "SPOKE_RC-Policies-02_AML-Sanctions-TravelRule.md": "Knowledge_RC_Policies-AML-Sanctions-TravelRule.md",
    "SPOKE_RC-Policies-03_Risk-Token-Custody-PEP.md": "Knowledge_RC_Policies-Risk-Token-Custody-PEP.md",
    "SPOKE_RC-Procedures-01A_SOPs-Onboarding-Screening.md": "Knowledge_RC_SOPs-Onboarding-Screening.md",
    "SPOKE_RC-Procedures-01B_SOPs-DueDiligence-Reporting.md": "Knowledge_RC_SOPs-DueDiligence-Reporting.md",
    "SPOKE_RC-Procedures-01C_SOPs-ThirdParty-TravelRule.md": "Knowledge_RC_SOPs-ThirdParty-TravelRule.md",
    "SPOKE_RC-ProcessMaps.md": "Knowledge_RC_Process-Maps.md",
    "Deployment-Readiness-Checklist.md": "Deployment-Readiness-Checklist.md",  # Keep as-is
}

base_path = Path(__file__).parent.parent.parent / "Main" / "05_Spoke_Risk-Compliance" / "Risk-Compliance-Policies-SOPs"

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




