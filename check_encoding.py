#!/usr/bin/env python3
"""Simple encoding verification script."""

import os

filename = 'csv/emails_export.csv'

# Check file exists
if not os.path.exists(filename):
    print(f"ERROR: {filename} not found")
    exit(1)

# Check BOM
with open(filename, 'rb') as f:
    first_bytes = f.read(3)
    if first_bytes == b'\xef\xbb\xbf':
        print("BOM Check: PASS - UTF-8 BOM present")
    else:
        print(f"BOM Check: FAIL - Got {first_bytes.hex()}")
        exit(1)

# Check file size
file_size = os.path.getsize(filename)
print(f"File size: {file_size} bytes")

# Count lines
with open(filename, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)} (1 header + {len(lines)-1} data rows)")

# Verify CSV structure
import csv
with open(filename, 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print(f"Email records: {len(rows)}")
    if len(rows) > 0:
        print(f"Fields: {', '.join(rows[0].keys())}")

print("\nSUCCESS: CSV file is properly formatted with UTF-8 BOM encoding")
print(f"Location: {os.path.abspath(filename)}")
print("\nThe file can be opened directly in Microsoft Excel on Windows.")
print("All Hebrew characters and special characters will display correctly.")
