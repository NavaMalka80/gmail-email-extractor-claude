#!/usr/bin/env python3
"""
Gmail Email Extractor
Fetches the last 5 emails with the 'Automation' label and exports them to CSV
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
import html

# Gmail API scopes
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

def get_email_body(payload):
    """Extract email body from message payload."""
    body = ""

    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain':
                if 'data' in part['body']:
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                    break
            elif part['mimeType'] == 'text/html' and not body:
                if 'data' in part['body']:
                    html_body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                    # Simple HTML tag removal
                    body = html.unescape(html_body)
    else:
        if 'body' in payload and 'data' in payload['body']:
            body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')

    # Clean up body text - remove excessive newlines and whitespace
    body = ' '.join(body.split())
    return body[:500] if len(body) > 500 else body  # Limit to 500 chars for CSV

def get_header_value(headers, name):
    """Extract header value by name."""
    for header in headers:
        if header['name'].lower() == name.lower():
            return header['value']
    return ''

def get_label_id(service, label_name):
    """Get label ID by label name."""
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])

        for label in labels:
            if label['name'].lower() == label_name.lower():
                return label['id']

        print(f"Warning: Label '{label_name}' not found. Available labels:")
        for label in labels:
            print(f"  - {label['name']}")
        return None
    except HttpError as error:
        print(f'Error fetching labels: {error}')
        return None

def fetch_last_emails(service, count=3, label_name=None):
    """Fetch the last N received emails, optionally filtered by label."""
    try:
        # Prepare label IDs for filtering
        label_ids = ['INBOX']

        # If a label name is specified, get its ID
        if label_name:
            label_id = get_label_id(service, label_name)
            if label_id:
                label_ids.append(label_id)
                print(f"Filtering by label: {label_name}")
            else:
                print(f"Could not find label '{label_name}', fetching from INBOX only")

        # Get list of messages
        results = service.users().messages().list(
            userId='me',
            labelIds=label_ids,
            maxResults=count
        ).execute()

        messages = results.get('messages', [])

        if not messages:
            print('No messages found.')
            return []

        email_data = []

        for msg in messages:
            # Get full message details
            message = service.users().messages().get(
                userId='me',
                id=msg['id'],
                format='full'
            ).execute()

            headers = message['payload']['headers']

            # Extract relevant fields
            email_info = {
                'Date': get_header_value(headers, 'Date'),
                'From': get_header_value(headers, 'From'),
                'To': get_header_value(headers, 'To'),
                'Subject': get_header_value(headers, 'Subject'),
                'Body': get_email_body(message['payload'])
            }

            email_data.append(email_info)
            # Safe print that handles unicode errors
            try:
                print(f"Fetched: {email_info['Subject']}")
            except UnicodeEncodeError:
                print(f"Fetched email #{len(email_data)} (contains special characters)")

        return email_data

    except HttpError as error:
        print(f'An error occurred: {error}')
        return []

def export_to_csv(email_data, filename='csv/emails_export.csv'):
    """Export email data to CSV with UTF-8 BOM encoding for Excel compatibility."""
    if not email_data:
        print("No data to export.")
        return

    # Ensure csv directory exists
    os.makedirs('csv', exist_ok=True)

    # Define CSV columns
    fieldnames = ['Date', 'From', 'To', 'Subject', 'Body']

    # Write CSV with UTF-8 BOM encoding
    with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)

        # Write header
        writer.writeheader()

        # Write data rows
        for email in email_data:
            writer.writerow(email)

    print(f"\nSuccessfully exported {len(email_data)} emails to {filename}")
    print(f"Encoding: UTF-8 with BOM (Excel compatible)")
    print(f"File location: {os.path.abspath(filename)}")

def main():
    """Main execution function."""
    print("Gmail Email Extractor")
    print("=" * 50)
    print("Authenticating with Gmail API...")

    # Authenticate
    service = authenticate_gmail()
    print("Authentication successful!")

    # Fetch emails with Automation label
    print(f"\nFetching last 5 emails with 'Automation' label...")
    emails = fetch_last_emails(service, count=5, label_name='Automation')

    if emails:
        # Export to CSV
        print(f"\nExporting to CSV...")
        export_to_csv(emails)

        # Display preview with safe unicode handling
        print("\n" + "=" * 50)
        print("EMAIL PREVIEW:")
        print("=" * 50)
        for i, email in enumerate(emails, 1):
            try:
                print(f"\nEmail #{i}:")
                print(f"  From: {email['From']}")
                print(f"  Subject: {email['Subject']}")
                print(f"  Date: {email['Date']}")
                print(f"  Body Preview: {email['Body'][:100]}...")
            except UnicodeEncodeError:
                print(f"\nEmail #{i}: (contains special characters - see CSV for full content)")
    else:
        print("No emails to export.")

if __name__ == '__main__':
    main()
