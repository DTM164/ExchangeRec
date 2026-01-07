#!/usr/bin/env python3
"""
Systematic file organizer for Cassidy imports.
Uses file naming taxonomy to automatically determine correct file locations.
"""

import re
from pathlib import Path
import shutil

# Base path
BASE_PATH = Path(__file__).parent.parent.parent.parent.parent.resolve()
IMPORT_FOLDER = BASE_PATH / "XBTO AI" / "4_Files-to-Import"

def extract_taxonomy(filename):
    """Extract taxonomy from filename: prefix, department, assistant, platform, type."""
    # Remove extension
    name = Path(filename).stem
    
    taxonomy = {
        'prefix': None,
        'department': None,
        'assistant': None,
        'platform': None,
        'file_type': None,
        'original_name': filename
    }
    
    # Extract prefix (first word before underscore, or special cases)
    # Handle: Instructions_Cassidy, PRD_, KNW_, WORKFLOW_, ANALYSIS_, KAB_
    prefix_patterns = [
        (r'^Instructions_', 'Instructions'),
        (r'^PRD_', 'PRD'),
        (r'^KNW_', 'KNW'),
        (r'^WORKFLOW_', 'WORKFLOW'),
        (r'^ANALYSIS_', 'ANALYSIS'),
        (r'^KAB_', 'KAB'),
    ]
    
    for pattern, prefix in prefix_patterns:
        if re.match(pattern, name):
            taxonomy['prefix'] = prefix
            break
    
    # Extract platform (Cassidy, CustomGPT, System)
    if 'Cassidy' in name:
        taxonomy['platform'] = 'Cassidy'
    elif 'CustomGPT' in name:
        taxonomy['platform'] = 'CustomGPT'
    elif 'System' in name and taxonomy['prefix'] != 'KNW':
        taxonomy['platform'] = 'System'
    
    # Extract department (CS_, BD_, MK_, HR_, RC_, System_, etc.)
    # Also handle CS- (hyphen) in workflow names
    dept_patterns = [
        (r'CS[_-]', 'CS'),
        (r'BD[_-]', 'BD'),
        (r'MK[_-]', 'MK'),
        (r'HR[_-]', 'HR'),
        (r'RC[_-]', 'RC'),
        (r'BU[_-]', 'BU'),
        (r'IP[_-]', 'IP'),
        (r'System[_-]', 'System'),
        (r'All_System', 'System'),
    ]
    for pattern, dept in dept_patterns:
        if re.search(pattern, name):
            taxonomy['department'] = dept
            break
    
    # Extract assistant name from Instructions or PRD files
    # Pattern: Instructions_Cassidy_[Dept]_[Assistant-Name]_v[N]_[Date]
    # Pattern: PRD_[Dept]_[Assistant-Name]_v[N]_[Date]
    if taxonomy['prefix'] in ['Instructions', 'PRD']:
        dept = taxonomy['department']
        if dept:
            # Extract assistant name (between department and version/date)
            # Handle both underscore and hyphen separators in assistant name
            # Match: CS_Client-Services-Assistant or CS_Client_Services_Assistant
            assistant_match = re.search(rf'{dept}[_-]([A-Za-z0-9][A-Za-z0-9_-]+?)(?:_v\d+|_\d{{4}}-\d{{2}}-\d{{2}}|$)', name)
            if assistant_match:
                taxonomy['assistant'] = assistant_match.group(1)
    
    # Extract assistant from Master-Copilot files (supports both KAB and Master-Copilot for backward compatibility)
    if 'KAB' in name or 'Master-Copilot' in name or taxonomy['prefix'] == 'KAB' or taxonomy['prefix'] == 'Master-Copilot':
        taxonomy['assistant'] = 'Master-Copilot'
        if not taxonomy['department']:
            taxonomy['department'] = 'System'
    
    # For WORKFLOW files, determine assistant from context
    if taxonomy['prefix'] == 'WORKFLOW':
        dept = taxonomy['department']
        if dept == 'CS':
            # CS workflows belong to CS_Client-Services-Assistant
            taxonomy['assistant'] = 'Client-Services-Assistant'
        elif dept:
            # For other departments, try to extract assistant name from filename
            # Pattern: WORKFLOW_[Dept]-[Assistant-Name]-[Topic]
            # Example: WORKFLOW_HR-Onboarding-Process → assistant = "Onboarding-Process"
            # Extract text after department prefix
            match = re.search(rf'{dept}-([A-Za-z0-9][A-Za-z0-9-]+?)(?:_\d{{4}}-\d{{2}}-\d{{2}}|$)', name)
            if match:
                taxonomy['assistant'] = match.group(1)
            else:
                # Fallback: use department default assistant pattern
                taxonomy['assistant'] = f"{dept}-Assistant"
    
    # Determine file type from prefix
    type_mapping = {
        'Instructions': 'instructions',
        'PRD': 'prd',
        'KNW': 'knowledge',
        'WORKFLOW': 'workflow',
        'ANALYSIS': 'analysis',
        'KAB': 'kab_guide'
    }
    taxonomy['file_type'] = type_mapping.get(taxonomy['prefix'], 'other')
    
    return taxonomy

def determine_destination(taxonomy):
    """Determine destination path based on taxonomy."""
    base = BASE_PATH / "XBTO AI"
    
    # Master-Copilot files (System assistant)
    if taxonomy['assistant'] == 'KAB' or taxonomy['assistant'] == 'Master-Copilot' or (taxonomy['prefix'] and ('KAB' in taxonomy['prefix'] or 'Master-Copilot' in taxonomy['prefix'])):
        if taxonomy['file_type'] == 'instructions':
            # Instructions_Cassidy_System_Master-Copilot_v2_* → All_System/System_Master-Copilot/Cassidy/
            return base / "2_Assistants-and-Workflows" / "All_System" / "System_Master-Copilot" / "Cassidy"
        elif taxonomy['file_type'] in ['kab_guide', 'analysis']:
            # Master-Copilot_* or ANALYSIS_Master-Copilot_* → All_System/System_Master-Copilot/Cassidy/Working-Files/
            return base / "2_Assistants-and-Workflows" / "All_System" / "System_Master-Copilot" / "Cassidy" / "Working-Files"
    
    # Knowledge files (KNW_*)
    if taxonomy['prefix'] == 'KNW':
        dept = taxonomy['department'] or 'All_System'
        # Map department to knowledge base folder
        dept_mapping = {
            'CS': 'CS_Client Services',
            'BD': 'BD_Sales',
            'MK': 'MK_Marketing',
            'HR': 'HR_People',
            'RC': 'RC_Risk-Compliance',
            'BU': 'BU_Business',
            'IP': 'IP_Individual Productivty',
            'System': 'All_System'
        }
        kb_dept = dept_mapping.get(dept, dept)
        return base / "1_Knowledge-Base" / kb_dept
    
    # Instructions and PRD files
    if taxonomy['prefix'] in ['Instructions', 'PRD']:
        dept = taxonomy['department']
        assistant = taxonomy['assistant']
        platform = taxonomy['platform'] or 'Cassidy'
        
        if not dept or not assistant:
            return None  # Cannot determine
        
        # Map department to folder structure
        dept_folder = {
            'CS': 'CS_Client-Services',
            'BD': 'BD_Sales',
            'MK': 'MK_Marketing',
            'HR': 'HR_People',
            'RC': 'RC_Risk-Compliance',
            'BU': 'BU_Business',
            'IP': 'IP_Individual-Productivity',
            'System': 'All_System'
        }
        
        dept_path = dept_folder.get(dept, dept)
        
        # Normalize assistant name (replace underscores with hyphens for folder name)
        assistant_normalized = assistant.replace('_', '-')
        
        # Build assistant folder name: [Dept]_[Assistant-Name]
        assistant_folder = f"{dept}_{assistant_normalized}"
        
        return base / "2_Assistants-and-Workflows" / dept_path / assistant_folder / platform
    
    # Workflow files (WORKFLOW_*)
    if taxonomy['prefix'] == 'WORKFLOW':
        dept = taxonomy['department']
        assistant = taxonomy['assistant']
        if not dept:
            return None
        
        # Map department to folder structure
        dept_folder = {
            'CS': 'CS_Client-Services',
            'BD': 'BD_Sales',
            'MK': 'MK_Marketing',
            'HR': 'HR_People',
            'RC': 'RC_Risk-Compliance',
            'BU': 'BU_Business',
            'IP': 'IP_Individual-Productivity',
            'System': 'All_System'
        }
        
        dept_path = dept_folder.get(dept, dept)
        
        # Build assistant folder name
        if assistant:
            assistant_folder = f"{dept}_{assistant}"
        elif dept == 'CS':
            assistant_folder = "CS_Client-Services-Assistant"
        else:
            assistant_folder = f"{dept}_{dept}-Assistant"  # Fallback
        
        return base / "2_Assistants-and-Workflows" / dept_path / assistant_folder / "Cassidy" / "Working-Files"
    
    # Analysis files (ANALYSIS_*)
    if taxonomy['prefix'] == 'ANALYSIS':
        # ANALYSIS_Master-Copilot_* → Master-Copilot Working-Files
        if 'KAB' in taxonomy['original_name'] or 'Master-Copilot' in taxonomy['original_name']:
            return base / "2_Assistants-and-Workflows" / "All_System" / "System_Master-Copilot" / "Cassidy" / "Working-Files"
        
        # ANALYSIS_[Dept]_* → Department assistant Working-Files
        dept = taxonomy['department']
        if dept:
            # Map department to folder structure
            dept_folder = {
                'CS': 'CS_Client-Services',
                'BD': 'BD_Sales',
                'MK': 'MK_Marketing',
                'HR': 'HR_People',
                'RC': 'RC_Risk-Compliance',
                'BU': 'BU_Business',
                'IP': 'IP_Individual-Productivity',
                'System': 'All_System'
            }
            dept_path = dept_folder.get(dept, dept)
            
            # Default assistant pattern (can be refined if needed)
            if dept == 'CS':
                assistant_folder = "CS_Client-Services-Assistant"
            else:
                assistant_folder = f"{dept}_{dept}-Assistant"  # Fallback
            
            return base / "2_Assistants-and-Workflows" / dept_path / assistant_folder / "Cassidy" / "Working-Files"
    
    return None

def organize_files(dry_run=True):
    """Organize files from import folder to correct locations."""
    if not IMPORT_FOLDER.exists():
        print(f"❌ Import folder not found: {IMPORT_FOLDER}")
        return
    
    files = list(IMPORT_FOLDER.glob("*.md"))
    if not files:
        print("No .md files found in import folder")
        return
    
    print("=" * 60)
    print("File Organization Analysis")
    print("=" * 60)
    print()
    
    moves = []
    
    for file_path in files:
        taxonomy = extract_taxonomy(file_path.name)
        destination = determine_destination(taxonomy)
        
        if not destination:
            print(f"⚠️  Cannot determine destination: {file_path.name}")
            print(f"   Taxonomy: {taxonomy}")
            print()
            continue
        
        moves.append({
            'source': file_path,
            'destination': destination / file_path.name,
            'taxonomy': taxonomy
        })
    
    # Display plan
    print("File Organization Plan:")
    print()
    for move in moves:
        rel_source = move['source'].relative_to(BASE_PATH)
        rel_dest = move['destination'].relative_to(BASE_PATH)
        print(f"📄 {move['source'].name}")
        print(f"   From: {rel_source}")
        print(f"   To:   {rel_dest}")
        print(f"   Type: {move['taxonomy']['prefix']} | Dept: {move['taxonomy']['department']} | Assistant: {move['taxonomy']['assistant']}")
        print()
    
    if dry_run:
        print("=" * 60)
        print("DRY RUN - No files moved")
        print("Run with --execute to move files")
        print("=" * 60)
        return
    
    # Execute moves
    print("=" * 60)
    print("Moving files...")
    print("=" * 60)
    print()
    
    for move in moves:
        move['destination'].parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(move['source']), str(move['destination']))
        print(f"✓ Moved: {move['source'].name} → {move['destination'].relative_to(BASE_PATH)}")
    
    print()
    print("=" * 60)
    print(f"Complete: {len(moves)} files moved")
    print("=" * 60)

if __name__ == "__main__":
    import sys
    dry_run = '--execute' not in sys.argv
    organize_files(dry_run=dry_run)

