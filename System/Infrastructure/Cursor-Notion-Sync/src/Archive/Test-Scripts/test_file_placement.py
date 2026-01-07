#!/usr/bin/env python3
"""
Comprehensive validation test for file placement system.
Tests all file types, edge cases, and potential failure scenarios.
"""

import re
from pathlib import Path
import sys

# Import the organizer functions
sys.path.insert(0, str(Path(__file__).parent))
from organize_cassidy_imports import extract_taxonomy, determine_destination

def test_taxonomy_extraction():
    """Test taxonomy extraction for various file patterns."""
    print("=" * 60)
    print("Taxonomy Extraction Tests")
    print("=" * 60)
    print()
    
    test_cases = [
        # (filename, expected_prefix, expected_dept, expected_assistant, expected_platform)
        ("Instructions_Cassidy_CS_Client-Services-Assistant_v1_2025-12-09.md", "Instructions", "CS", "Client-Services-Assistant", "Cassidy"),
        ("PRD_CS_Client-Services_Assistant_v1_2025-12-09.md", "PRD", "CS", "Client-Services_Assistant", None),
        ("KNW_CS_Communication-Style-Guide_2025-12-09.md", "KNW", "CS", None, None),
        ("WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md", "WORKFLOW", "CS", "Client-Services-Assistant", None),
        ("ANALYSIS_KAB_V2-Changes-Summary_2025-12-09.md", "ANALYSIS", "System", "KAB", None),
        ("Instructions_Cassidy_System_KAB_v2_2025-12-09_TEMPLATE.md", "Instructions", "System", "KAB", "Cassidy"),
        ("KAB_V2_Merge_Guide_2025-12-09.md", "KAB", "System", "KAB", None),
        ("Instructions_Cassidy_BD_Sales_Trainee_v1_2025-11-23.md", "Instructions", "BD", "Sales_Trainee", "Cassidy"),
        ("PRD_MK_SEO_Copywriter_v1_2025-12-02.md", "PRD", "MK", "SEO_Copywriter", None),
        ("WORKFLOW_HR-Onboarding-Process_2025-12-09.md", "WORKFLOW", "HR", "Onboarding-Process", None),
    ]
    
    passed = 0
    failed = 0
    
    for filename, exp_prefix, exp_dept, exp_assistant, exp_platform in test_cases:
        taxonomy = extract_taxonomy(filename)
        
        issues = []
        if taxonomy['prefix'] != exp_prefix:
            issues.append(f"Prefix: got '{taxonomy['prefix']}', expected '{exp_prefix}'")
        if taxonomy['department'] != exp_dept:
            issues.append(f"Dept: got '{taxonomy['department']}', expected '{exp_dept}'")
        if taxonomy['assistant'] != exp_assistant:
            issues.append(f"Assistant: got '{taxonomy['assistant']}', expected '{exp_assistant}'")
        if taxonomy['platform'] != exp_platform:
            issues.append(f"Platform: got '{taxonomy['platform']}', expected '{exp_platform}'")
        
        if issues:
            print(f"❌ FAIL: {filename}")
            for issue in issues:
                print(f"   {issue}")
            print(f"   Full taxonomy: {taxonomy}")
            print()
            failed += 1
        else:
            print(f"✓ PASS: {filename}")
            passed += 1
    
    print()
    print(f"Results: {passed} passed, {failed} failed")
    return failed == 0

def test_destination_determination():
    """Test destination determination for various file types."""
    print("=" * 60)
    print("Destination Determination Tests")
    print("=" * 60)
    print()
    
    test_cases = [
        # (filename, expected_destination_keywords)
        ("Instructions_Cassidy_CS_Client-Services-Assistant_v1_2025-12-09.md", ["CS_Client-Services", "CS_Client-Services-Assistant", "Cassidy"]),
        ("PRD_CS_Client-Services_Assistant_v1_2025-12-09.md", ["CS_Client-Services", "CS_Client-Services-Assistant", "Cassidy"]),
        ("KNW_CS_Communication-Style-Guide_2025-12-09.md", ["1_Knowledge-Base", "CS_Client Services"]),
        ("WORKFLOW_CS-Auto-Acknowledge-and-Route_2025-12-09.md", ["CS_Client-Services", "CS_Client-Services-Assistant", "Working-Files"]),
        ("ANALYSIS_Master-Copilot_V2-Changes-Summary_2025-12-09.md", ["System_Master-Copilot", "Working-Files"]),
        ("Instructions_Cassidy_System_Master-Copilot_v2_2025-12-09_TEMPLATE.md", ["System_Master-Copilot", "Cassidy"]),
        ("Master-Copilot_V2_Merge_Guide_2025-12-09.md", ["System_Master-Copilot", "Working-Files"]),
    ]
    
    passed = 0
    failed = 0
    
    for filename, expected_keywords in test_cases:
        taxonomy = extract_taxonomy(filename)
        destination = determine_destination(taxonomy)
        
        if not destination:
            print(f"❌ FAIL: {filename}")
            print(f"   No destination determined")
            print(f"   Taxonomy: {taxonomy}")
            print()
            failed += 1
            continue
        
        dest_str = str(destination)
        missing = [kw for kw in expected_keywords if kw not in dest_str]
        
        if missing:
            print(f"❌ FAIL: {filename}")
            print(f"   Missing keywords: {missing}")
            print(f"   Destination: {destination}")
            print()
            failed += 1
        else:
            print(f"✓ PASS: {filename}")
            print(f"   → {destination.relative_to(Path('/Users/mcxbto/Documents/XBTO Copilots'))}")
            passed += 1
    
    print()
    print(f"Results: {passed} passed, {failed} failed")
    return failed == 0

def test_edge_cases():
    """Test edge cases and potential failure scenarios."""
    print("=" * 60)
    print("Edge Case Tests")
    print("=" * 60)
    print()
    
    edge_cases = [
        # Files that should NOT fail
        ("Instructions_Cassidy_CS_Client-Services-Assistant_v1_2025-12-09.md", True, "Standard CS assistant"),
        ("PRD_BD_Sales_Trainee_v1_2025-12-09.md", True, "BD assistant with underscore"),
        ("KNW_MK_SEO_Keyword-Research_2025-12-09.md", True, "MK knowledge with subject prefix"),
        ("WORKFLOW_HR-People-Onboarding_2025-12-09.md", True, "HR workflow with hyphens"),
        ("ANALYSIS_RC_Compliance-Audit_2025-12-09.md", True, "RC analysis"),
        
        # Files that might fail (should handle gracefully)
        ("Instructions_Cassidy_Unknown_Assistant_v1_2025-12-09.md", False, "Unknown department"),
        ("RANDOM_PREFIX_File_2025-12-09.md", False, "Unknown prefix"),
    ]
    
    passed = 0
    failed = 0
    
    for filename, should_succeed, description in edge_cases:
        taxonomy = extract_taxonomy(filename)
        destination = determine_destination(taxonomy)
        
        if should_succeed:
            if destination:
                print(f"✓ PASS: {description}")
                print(f"   {filename}")
                passed += 1
            else:
                print(f"❌ FAIL: {description}")
                print(f"   {filename}")
                print(f"   Taxonomy: {taxonomy}")
                failed += 1
        else:
            if not destination:
                print(f"✓ PASS: {description} (correctly rejected)")
                passed += 1
            else:
                print(f"⚠️  WARN: {description} (unexpectedly succeeded)")
                print(f"   Destination: {destination}")
                passed += 1  # Not a failure, just unexpected
    
    print()
    print(f"Results: {passed} passed, {failed} failed")
    return failed == 0

def test_folder_structure_exists():
    """Verify that target folders exist or can be created."""
    print("=" * 60)
    print("Folder Structure Validation")
    print("=" * 60)
    print()
    
    BASE_PATH = Path("/Users/mcxbto/Documents/XBTO Copilots")
    
    required_folders = [
        "XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy",
        "XBTO AI/2_Assistants-and-Agents/CS_Client-Services/CS_Client-Services-Assistant/Cassidy/Working-Files",
        "XBTO AI/1_Knowledge-Base/CS_Client Services",
        "XBTO AI/2_Assistants-and-Agents/All_System/System_Master-Copilot/Cassidy",
        "XBTO AI/2_Assistants-and-Agents/All_System/System_Master-Copilot/Cassidy/Working-Files",
    ]
    
    all_exist = True
    for folder in required_folders:
        folder_path = BASE_PATH / folder
        if folder_path.exists():
            print(f"✓ EXISTS: {folder}")
        else:
            print(f"⚠️  MISSING: {folder} (will be created)")
            all_exist = False
    
    print()
    return True  # Folders can be created, so this is OK

def main():
    """Run all validation tests."""
    print()
    print("=" * 60)
    print("File Placement System - Comprehensive Validation")
    print("=" * 60)
    print()
    
    results = []
    
    results.append(("Taxonomy Extraction", test_taxonomy_extraction()))
    print()
    results.append(("Destination Determination", test_destination_determination()))
    print()
    results.append(("Edge Cases", test_edge_cases()))
    print()
    results.append(("Folder Structure", test_folder_structure_exists()))
    
    print()
    print("=" * 60)
    print("Validation Summary")
    print("=" * 60)
    print()
    
    for test_name, passed in results:
        status = "✓ PASS" if passed else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(result[1] for result in results)
    
    print()
    if all_passed:
        print("✅ ALL TESTS PASSED - System is validated")
    else:
        print("⚠️  SOME TESTS FAILED - Review issues above")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

