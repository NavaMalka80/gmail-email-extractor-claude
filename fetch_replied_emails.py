#!/usr/bin/env python3
"""
Gmail Replied-To Email Extractor
Fetches the last 10 emails the user has SENT (replied to) and exports recipient addresses to CSV
with UTF-8 BOM encoding for Excel compatibility, including full Hebrew character support.
"""

import os
import csv
import base64
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Gmail API scopes - need readonly access
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate_gmail():
    """Authenticate and return Gmail API service."""
    creds = None
    token_path = 'private/token.json'
    credentials_path = 'private/client_secret_344282316767-5mf0mp2qr4agnorh6oosecubrdrnkujn.apps.googleusercontent.com.json'

    # Load existing token if available
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    # If credentials are invalid or don't exist, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)

        # Save credentials for future use
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    return build('gmail', 'v1', credentials=creds)

def get_header_value(headers, name):
    """Extract header value by name."""
    for header in headers:
        if header['name'].lower() == name.lower():
            return header['value']
    return ''

def parse_email_addresses(email_string):
    """
    Parse email addresses from a header field.
    Handles formats like: "Name <email@example.com>" or "email@example.com"
    Returns list of email addresses.
    """
    if not email_string:
        return []

    import re
    # Extract all email addresses using regex
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, email_string)
    return emails

def fetch_sent_emails(service, count=10):
    """Fetch the last N sent emails from the SENT folder."""
    try:
        print(f"Fetching last {count} sent emails...")

        # Query for sent emails using the SENT label
        results = service.users().messages().list(
            userId='me',
            labelIds=['SENT'],
            maxResults=count
        ).execute()

        messages = results.get('messages', [])

        if not messages:
            print('No sent messages found.')
            return []

        email_data = []
        seen_recipients = set()  # Track unique recipients

        print(f"Found {len(messages)} sent messages. Processing...")

        for idx, msg in enumerate(messages, 1):
            # Get full message details
            message = service.users().messages().get(
                userId='me',
                id=msg['id'],
                format='full'
            ).execute()

            headers = message['payload']['headers']

            # Extract relevant fields
            date_str = get_header_value(headers, 'Date')
            to_str = get_header_value(headers, 'To')
            subject = get_header_value(headers, 'Subject')

            # Check if this is a reply (has In-Reply-To or References header)
            in_reply_to = get_header_value(headers, 'In-Reply-To')
            references = get_header_value(headers, 'References')
            is_reply = bool(in_reply_to or references)

            # Parse recipient email addresses
            recipient_emails = parse_email_addresses(to_str)

            # Process each recipient
            for recipient_email in recipient_emails:
                # Create entry for each unique recipient
                email_info = {
                    'Date Sent': date_str,
                    'To (Recipient Email)': recipient_email,
                    'Subject': subject,
                    'Is Reply': 'Yes' if is_reply else 'No',
                    'Original To Field': to_str  # Keep full To field for reference
                }

                email_data.append(email_info)

                # Track unique recipient
                seen_recipients.add(recipient_email)

            # Safe print that handles unicode errors
            try:
                print(f"  [{idx}/{len(messages)}] Subject: {subject[:60]}...")
                print(f"       To: {to_str[:60]}...")
            except UnicodeEncodeError:
                print(f"  [{idx}/{len(messages)}] Email with special characters")

        print(f"\nProcessed {len(messages)} sent emails")
        print(f"Found {len(seen_recipients)} unique recipient(s)")
        print(f"Total entries: {len(email_data)}")

        return email_data

    except HttpError as error:
        print(f'An error occurred: {error}')
        return []

def export_to_csv(email_data, filename='csv/replied_to_emails.csv'):
    """Export email data to CSV with UTF-8 BOM encoding for Excel compatibility."""
    if not email_data:
        print("No data to export.")
        return

    # Ensure csv directory exists
    os.makedirs('csv', exist_ok=True)

    # Define CSV columns
    fieldnames = ['Date Sent', 'To (Recipient Email)', 'Subject', 'Is Reply', 'Original To Field']

    # Write CSV with UTF-8 BOM encoding (utf-8-sig)
    # BOM ensures Excel on Windows recognizes UTF-8 encoding
    # Use CRLF line endings for Windows compatibility
    with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)

        # Write header
        writer.writeheader()

        # Write data rows
        for email in email_data:
            writer.writerow(email)

    print(f"\nSuccessfully exported {len(email_data)} email entries to {filename}")
    print(f"Encoding: UTF-8 with BOM (Excel compatible)")
    print(f"File location: {os.path.abspath(filename)}")

    # Verify BOM was written
    with open(filename, 'rb') as f:
        first_bytes = f.read(3)
        if first_bytes == b'\xef\xbb\xbf':
            print(f"UTF-8 BOM verified: File will open correctly in Excel on Windows")
        else:
            print(f"Warning: BOM not found in file")

def main():
    """Main execution function."""
    print("=" * 70)
    print("Gmail Replied-To Email Extractor")
    print("=" * 70)
    print("This script extracts the last 10 emails you SENT (replied to)")
    print("and exports recipient email addresses to CSV format.")
    print("=" * 70)

    print("\nAuthenticating with Gmail API...")

    # Authenticate
    service = authenticate_gmail()
    print("Authentication successful!")

    # Fetch sent emails
    print(f"\nFetching sent emails from SENT folder...")
    emails = fetch_sent_emails(service, count=10)

    if emails:
        # Export to CSV
        print(f"\nExporting to CSV...")
        export_to_csv(emails)

        # Display preview with safe unicode handling
        print("\n" + "=" * 70)
        print("PREVIEW OF EXTRACTED DATA:")
        print("=" * 70)

        # Show first 5 entries as preview
        preview_count = min(5, len(emails))
        for i, email in enumerate(emails[:preview_count], 1):
            try:
                print(f"\nEntry #{i}:")
                print(f"  Date Sent: {email['Date Sent'][:50]}")
                print(f"  To: {email['To (Recipient Email)']}")
                print(f"  Subject: {email['Subject'][:60]}")
                print(f"  Is Reply: {email['Is Reply']}")
            except UnicodeEncodeError:
                print(f"\nEntry #{i}: (contains special characters - see CSV for full content)")

        if len(emails) > preview_count:
            print(f"\n... and {len(emails) - preview_count} more entries in the CSV file")
    else:
        print("No sent emails found to export.")

    print("\n" + "=" * 70)
    print("DONE!")
    print("=" * 70)

if __name__ == '__main__':
    main()
