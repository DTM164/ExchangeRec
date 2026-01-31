"""
Process all months: Run statement and activity loaders for Feb 2025 - Jan 2026.
January 2025 is already done.
"""
import subprocess
import sys
from pathlib import Path

# Months to process (January 2025 already done)
MONTHS_TO_PROCESS = [
    '2025-02', '2025-03', '2025-04', '2025-05', '2025-06',
    '2025-07', '2025-08', '2025-09', '2025-10', '2025-11', '2025-12',
    '2026-01'
]

def run_loader(script_name, month):
    """Run a loader script for a specific month."""
    script_path = Path(__file__).parent / script_name
    result = subprocess.run(
        [sys.executable, str(script_path), '--month', month],
        capture_output=True,
        text=True
    )
    return result.returncode == 0, result.stdout, result.stderr

def main():
    print('=' * 80)
    print('  BATCH PROCESSOR: Statements and Activities for All Months')
    print('=' * 80)
    
    results = {
        'statements_success': [],
        'statements_failed': [],
        'activities_success': [],
        'activities_failed': []
    }
    
    total = len(MONTHS_TO_PROCESS)
    
    for i, month in enumerate(MONTHS_TO_PROCESS, 1):
        print(f'\n[{i}/{total}] Processing {month}...')
        print('-' * 40)
        
        # Run statement loader
        print(f'  Running load_statements.py...')
        success, stdout, stderr = run_loader('load_statements.py', month)
        if success:
            # Extract key summary line
            for line in stdout.split('\n'):
                if 'Total Closing USD' in line or '[COMBINED]' in line or '[OUTPUT]' in line:
                    print(f'    {line.strip()}')
            results['statements_success'].append(month)
        else:
            print(f'    FAILED: {stderr[:200] if stderr else "Unknown error"}')
            results['statements_failed'].append(month)
        
        # Run activity loader
        print(f'  Running load_activities_v2.py...')
        success, stdout, stderr = run_loader('load_activities_v2.py', month)
        if success:
            # Extract key summary line
            for line in stdout.split('\n'):
                if '[COMBINED]' in line or '[OUTPUT]' in line:
                    print(f'    {line.strip()}')
            results['activities_success'].append(month)
        else:
            print(f'    FAILED: {stderr[:200] if stderr else "Unknown error"}')
            results['activities_failed'].append(month)
    
    # Final summary
    print('\n' + '=' * 80)
    print('  FINAL SUMMARY')
    print('=' * 80)
    print(f'\nStatements:')
    print(f'  Success: {len(results["statements_success"])} months')
    print(f'  Failed: {len(results["statements_failed"])} months')
    if results['statements_failed']:
        print(f'  Failed months: {results["statements_failed"]}')
    
    print(f'\nActivities:')
    print(f'  Success: {len(results["activities_success"])} months')
    print(f'  Failed: {len(results["activities_failed"])} months')
    if results['activities_failed']:
        print(f'  Failed months: {results["activities_failed"]}')
    
    print('\n' + '=' * 80)
    if not results['statements_failed'] and not results['activities_failed']:
        print('  ALL MONTHS PROCESSED SUCCESSFULLY!')
    else:
        print('  SOME MONTHS FAILED - Review errors above')
    print('=' * 80)

if __name__ == "__main__":
    main()
