#!/usr/bin/env python3
"""
EML Field Extractor
Extracts fields in brackets [ ] from EML files and outputs to CSV.

Usage:
    python3 eml_field_extractor.py <input.eml> [output.csv]
"""

import re
import sys
import csv
import email
from email import policy
from pathlib import Path
from typing import Dict, Optional


def extract_text_from_eml(eml_path: str) -> str:
    """Extract plain text content from EML file."""
    with open(eml_path, 'rb') as f:
        msg = email.message_from_bytes(f.read(), policy=policy.default)
    
    # Try to get plain text body
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                break
    else:
        if msg.get_content_type() == "text/plain":
            body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
    
    return body


def extract_fields(text: str) -> Dict[str, Optional[str]]:
    """Extract fields in brackets from text."""
    fields = {
        'Date': None,
        'Amount': None,
        'Sender Bank Name': None,
        'ABA #': None,
        'Reference #': None,
        'OMAD Reference #': None,
        'Originator Info': None,
        'Other Bank Info': None
    }
    
    # Extract Date from "This funds transfer was received on [date]" or "This funds transfer was received on date"
    # Try with brackets first, then without brackets
    date_match = re.search(r'This funds transfer was received on\s+\[([^\]]+)\]', text, re.IGNORECASE)
    if not date_match:
        # Try without brackets - match date pattern (YYYY-MM-DD or similar)
        date_match = re.search(r'This funds transfer was received on\s+([0-9]{4}-[0-9]{2}-[0-9]{2})', text, re.IGNORECASE)
    if date_match:
        fields['Date'] = date_match.group(1).strip()
    
    # Extract Amount from "for [amount]" or "for amount"
    # Try with brackets first, then without brackets
    amount_match = re.search(r'for\s+\[([^\]]+)\]', text, re.IGNORECASE)
    if not amount_match:
        # Try without brackets - match amount pattern ($X,XXX.XX or similar)
        amount_match = re.search(r'for\s+(\$[0-9,]+\.?[0-9]*)', text, re.IGNORECASE)
    if amount_match:
        fields['Amount'] = amount_match.group(1).strip()
    
    # Extract Sender Bank Name
    sender_match = re.search(r'Name\s*:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if sender_match:
        fields['Sender Bank Name'] = sender_match.group(1).strip()
    
    # Extract ABA #
    aba_match = re.search(r'ABA\s*#\s*:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if aba_match:
        fields['ABA #'] = aba_match.group(1).strip()
    
    # Extract Reference #
    ref_match = re.search(r'Reference\s*#\s*:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if ref_match:
        fields['Reference #'] = ref_match.group(1).strip()
    
    # Extract OMAD Reference #
    omad_match = re.search(r'OMAD\s+Reference\s*#\s*:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if omad_match:
        fields['OMAD Reference #'] = omad_match.group(1).strip()
    
    # Extract Originator Info
    originator_match = re.search(r'Originator\s+Info:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if originator_match:
        fields['Originator Info'] = originator_match.group(1).strip()
    
    # Extract Other Bank Info
    other_bank_match = re.search(r'Other\s+Bank\s+Info:\s*\[([^\]]+)\]', text, re.IGNORECASE)
    if other_bank_match:
        fields['Other Bank Info'] = other_bank_match.group(1).strip()
    
    return fields


def validate_fields(fields: Dict[str, Optional[str]], original_text: str) -> Dict[str, Dict[str, any]]:
    """
    Validate extracted fields against original text.
    Returns validation results for each field.
    """
    validation_results = {}
    
    for field_name, extracted_value in fields.items():
        if extracted_value is None:
            validation_results[field_name] = {
                'status': 'missing',
                'extracted': None,
                'found_in_text': False,
                'message': 'Field not found in input'
            }
        else:
            # Check if extracted value appears in original text
            # Escape special regex characters in the extracted value
            escaped_value = re.escape(extracted_value)
            found_in_text = bool(re.search(escaped_value, original_text, re.IGNORECASE))
            
            # Also check if it appears within brackets (more specific validation)
            bracket_pattern = r'\[' + escaped_value + r'\]'
            found_in_brackets = bool(re.search(bracket_pattern, original_text, re.IGNORECASE))
            
            # Date and Amount don't use brackets in actual format, so accept them as valid if found in text
            if field_name in ['Date', 'Amount']:
                if found_in_text:
                    status = 'valid'
                    message = 'Value found in original text (Date/Amount format does not use brackets)'
                else:
                    status = 'error'
                    message = 'Value not found in original text'
            elif found_in_brackets:
                status = 'valid'
                message = 'Value found in brackets in original text'
            elif found_in_text:
                status = 'warning'
                message = 'Value found in text but not in brackets'
            else:
                status = 'error'
                message = 'Value not found in original text'
            
            validation_results[field_name] = {
                'status': status,
                'extracted': extracted_value,
                'found_in_text': found_in_text,
                'found_in_brackets': found_in_brackets,
                'message': message
            }
    
    return validation_results


def write_csv(fields: Dict[str, Optional[str]], output_path: str):
    """Write extracted fields to CSV file. One row per file, fields as columns."""
    # Define column order (matching extract_fields order)
    column_order = [
        'Date',
        'Amount',
        'Sender Bank Name',
        'ABA #',
        'Reference #',
        'OMAD Reference #',
        'Originator Info',
        'Other Bank Info'
    ]
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Write header row with all field names as columns
        writer.writerow(column_order)
        # Write one data row with all field values
        row_data = [fields.get(field, '') if fields.get(field) else '' for field in column_order]
        writer.writerow(row_data)


def process_eml_file(eml_path: str, output_path: str = None, validate: bool = True) -> Dict:
    """
    Process EML file and extract fields.
    Returns dictionary with fields, validation results, and original text.
    
    Args:
        eml_path: Path to EML file
        output_path: Optional output CSV path (auto-generated if None)
        validate: Whether to validate extracted fields
    
    Returns:
        Dictionary with 'fields', 'validation', 'text', 'output_path'
    """
    if output_path is None:
        output_path = eml_path.replace('.eml', '.csv')
    
    if not Path(eml_path).exists():
        raise FileNotFoundError(f"File not found: {eml_path}")
    
    # Extract text from EML
    text = extract_text_from_eml(eml_path)
    
    # Extract fields
    fields = extract_fields(text)
    
    # Validate fields against original text
    validation = None
    if validate:
        validation = validate_fields(fields, text)
        
        # Check for validation errors/warnings
        errors = [f for f, v in validation.items() if v['status'] == 'error']
        warnings = [f for f, v in validation.items() if v['status'] == 'warning']
        
        if errors:
            print(f"⚠️  Validation errors found for: {', '.join(errors)}")
        if warnings:
            print(f"⚠️  Validation warnings for: {', '.join(warnings)}")
    
    # Write CSV
    write_csv(fields, output_path)
    
    return {
        'fields': fields,
        'validation': validation,
        'text': text,
        'output_path': output_path
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 eml_field_extractor.py <input.eml> [output.csv]")
        sys.exit(1)
    
    eml_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        # Process file
        print(f"Reading EML file: {eml_path}")
        result = process_eml_file(eml_path, output_path, validate=True)
        
        fields = result['fields']
        validation = result['validation']
        output_path = result['output_path']
        
        # Print extraction summary
        print("\nExtracted fields:")
        for field_name, value in fields.items():
            if validation:
                val_status = validation[field_name]
                if val_status['status'] == 'valid':
                    status = "✓"
                elif val_status['status'] == 'warning':
                    status = "⚠"
                elif val_status['status'] == 'error':
                    status = "✗"
                else:
                    status = "✗"
            else:
                status = "✓" if value else "✗"
            
            print(f"  {status} {field_name}: {value if value else '(not found)'}")
            if validation and validation[field_name]['status'] != 'valid' and validation[field_name]['status'] != 'missing':
                print(f"      → {validation[field_name]['message']}")
        
        # Print validation summary
        if validation:
            valid_count = sum(1 for v in validation.values() if v['status'] == 'valid')
            missing_count = sum(1 for v in validation.values() if v['status'] == 'missing')
            warning_count = sum(1 for v in validation.values() if v['status'] == 'warning')
            error_count = sum(1 for v in validation.values() if v['status'] == 'error')
            
            print(f"\nValidation Summary:")
            print(f"  ✓ Valid: {valid_count}")
            print(f"  ✗ Missing: {missing_count}")
            if warning_count > 0:
                print(f"  ⚠ Warnings: {warning_count}")
            if error_count > 0:
                print(f"  ✗ Errors: {error_count}")
        
        print(f"\n✓ CSV file created: {output_path}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()

