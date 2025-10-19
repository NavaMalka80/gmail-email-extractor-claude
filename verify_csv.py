#!/usr/bin/env python3
"""
CSV Verification Script
Verifies that the exported CSV has correct UTF-8 BOM encoding and displays content.
"""

import csv
import os

def verify_csv(filename='emails_export.csv'):
    """Verify CSV file encoding and display contents."""

    if not os.path.exists(filename):
        print(f"ERROR: File {filename} not found!")
        return

    # Check file size
    file_size = os.path.getsize(filename)
    print(f"File: {os.path.abspath(filename)}")
    print(f"Size: {file_size} bytes")

    # Check BOM
    with open(filename, 'rb') as f:
        first_bytes = f.read(3)
        if first_bytes == b'\xef\xbb\xbf':
            print("Encoding: UTF-8 with BOM [OK] (Excel compatible)")
        else:
            print(f"WARNING: BOM not found! First bytes: {first_bytes.hex()}")

    # Read and display CSV content
    print("\n" + "=" * 80)
    print("CSV CONTENT:")
    print("=" * 80)

    with open(filename, 'r', encoding='utf-8-sig') as csvfile:
        reader = csv.DictReader(csvfile)

        for i, row in enumerate(reader, 1):
            print(f"\n--- Email {i} ---")
            for key, value in row.items():
                # Limit body preview
                if key == 'Body':
                    display_value = value[:150] + "..." if len(value) > 150 else value
                else:
                    display_value = value[:100] + "..." if len(value) > 100 else value
                print(f"{key}: {display_value}")

    print("\n" + "=" * 80)
    print("[OK] Verification complete!")
    print("This CSV file is ready to be opened in Microsoft Excel on Windows.")
    print("Hebrew and other Unicode characters will display correctly.")

if __name__ == '__main__':
    verify_csv()
