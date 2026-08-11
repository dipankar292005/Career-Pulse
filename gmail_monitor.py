import base64
import re
from googleapiclient.discovery import build
from config import IMPORTANT_KEYWORDS, PRIORITY_SENDERS
from auth import get_gmail_credentials

GMAIL_WEB_BASE = 'https://mail.google.com/mail/u/0/#inbox/'

ROLE_KEYWORDS = [
    'intern', 'engineer', 'developer', 'manager', 'analyst', 'designer',
    'consultant', 'associate', 'executive', 'specialist', 'coordinator',
    'product', 'marketing', 'sales', 'operations', 'support'
]

ROLE_PATTERNS = [
    r'\b(?:position|role|opening|job title|profile|designation)\s*[:\-–]\s*([A-Za-z0-9 &/+-]{4,80})',
    r'\b(?:as|for)\s+(?:the\s+)?([A-Z][A-Za-z0-9 &/+-]{3,80})\b',
]

COMPANY_PATTERNS = [
    r'\b(?:at|from|with|by)\s+([A-Z][A-Za-z0-9 &.\-]{2,80})\b',
    r'\b(?:company|organization|organisation)\s*[:\-]\s*([A-Z][A-Za-z0-9 &.\-]{2,80})\b',
]

def get_gmail_service():
    """Build and return Gmail API service."""
    creds = get_gmail_credentials()
    return build('gmail', 'v1', credentials=creds)

def get_unread_emails(service, max_results=10):
    """Get recent unread emails."""
    try:
        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX'],
            q='is:unread',
            maxResults=max_results
        ).execute()

        messages = results.get('messages', [])
        return messages
    except Exception as e:
        print(f"Error fetching emails: {e}")
        return []

def get_email_details(service, message_id):
    """Get full email details."""
    try:
        message = service.users().messages().get(
            userId='me',
            id=message_id,
            format='full'
        ).execute()

        headers = message['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')

        # Get email body
        body = get_email_body(message['payload'])

        return {
            'id': message_id,
            'subject': subject,
            'sender': sender,
            'body': body,
            'snippet': message.get('snippet', ''),
            'link': build_gmail_link(message_id)
        }
    except Exception as e:
        print(f"Error getting email details: {e}")
        return None

def get_email_body(payload):
    """Extract email body from payload."""
    def decode_data(data):
        missing_padding = len(data) % 4
        if missing_padding:
            data += '=' * (4 - missing_padding)
        try:
            return base64.urlsafe_b64decode(data).decode('utf-8', errors='replace')
        except Exception:
            return ""

    body = ""
    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                return decode_data(part['body']['data'])
            elif part['mimeType'] == 'text/html' and 'data' in part['body']:
                return decode_data(part['body']['data'])
            elif 'parts' in part:
                # Recursively extract from nested parts
                nested_body = get_email_body(part)
                if nested_body:
                    return nested_body
    elif 'body' in payload and 'data' in payload['body']:
        return decode_data(payload['body']['data'])
    return body

def is_important_email(email):

    if not email:
        return False

    text = f"""
    {email['subject']}
    {email['sender']}
    {email['body']}
    {email['snippet']}
    """.lower()

    important_keywords = [
        'selected',
        'congratulations',
        'offer letter',
        'interview',
        'internship',
        'assessment',
        'job offer',
        'shortlisted',
        'recruiter',
        'hiring',
        'career opportunity',
        'technical interview',
        'joining',
        'confirmation',
        'application status',
        'next round'
    ]

    spam_keywords = [
        'sale',
        'discount',
        'offer ending',
        'shopping',
        '50% off',
        'newsletter',
        'subscribe',
        'promotion',
        'advertisement'
    ]

    # Reject spam/promotions
    for spam in spam_keywords:
        if spam in text:
            return False

    # Accept important career emails
    for keyword in important_keywords:
        if keyword in text:
            return True

    return False

def mark_as_read(service, message_id):
    """Mark email as read."""
    try:
        service.users().messages().modify(
            userId='me',
            id=message_id,
            body={'removeLabelIds': ['UNREAD']}
        ).execute()
    except Exception as e:
        print(f"Error marking email as read: {e}")

def extract_company_from_sender(sender, subject='', body=''):
    """Extract company name from sender email, subject, or body."""
    combined_text = f"{subject} {body}"
    company = extract_company_from_text(combined_text)
    if company:
        return company

    match = re.search(r'@([^\s>]+)', sender)
    if match:
        domain = match.group(1)
        domain = domain.replace('mail.', '').replace('email.', '')
        return domain.split('.')[0].capitalize()

    return 'Unknown Company'

def build_gmail_link(message_id):
    """Create a direct Gmail link for a message."""
    return f"{GMAIL_WEB_BASE}{message_id}"

def extract_role_from_text(text):
    """Extract a job role from subject or body text."""
    if not text:
        return None

    normalized = ' '.join(text.split())
    for pattern in ROLE_PATTERNS:
        match = re.search(pattern, normalized, re.IGNORECASE)
        if match:
            role = match.group(1).strip(' .,-')
            return role.title()

    lower_text = normalized.lower()
    for keyword in ROLE_KEYWORDS:
        if keyword in lower_text:
            match = re.search(rf'([A-Z][A-Za-z0-9 &/+-]{{3,80}}{keyword})', text)
            if match:
                return match.group(0).strip(' .,-')
            return keyword.title()

    return None

def extract_company_from_text(text):
    """Extract company name from free-form email text."""
    if not text:
        return None

    normalized = ' '.join(text.split())
    for pattern in COMPANY_PATTERNS:
        match = re.search(pattern, normalized)
        if match:
            company = match.group(1).strip(' .,-')
            return company.title()
    return None