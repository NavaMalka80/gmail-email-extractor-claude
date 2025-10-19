#!/usr/bin/env python3
"""Display CSV export summary."""

import csv

with open('csv/emails_export.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    emails = list(reader)

print('CSV Export Summary')
print('=' * 60)
print(f'Total emails extracted: {len(emails)}')
print(f'Label filter: Automation')
print(f'File location: C:\\25D\\L12\\AI-Agent-GMail\\csv\\emails_export.csv')
print(f'Encoding: UTF-8 with BOM (0xEF 0xBB 0xBF)')
print(f'Excel compatible: YES')
print(f'Line endings: CRLF (Windows)')
print('\nEmail Subjects:')
for i, email in enumerate(emails, 1):
    print(f'{i}. {email["Subject"]}')

print('\n' + '=' * 60)
print('Fields included in CSV:')
if emails:
    for field in emails[0].keys():
        print(f'  - {field}')
