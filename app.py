import time
import schedule
from gmail_monitor import get_gmail_service, get_unread_emails, get_email_details, is_important_email, mark_as_read, extract_company_from_sender, extract_role_from_text
from whatsapp_sender import send_whatsapp_alert
from telegram_sender import send_telegram_alert
from config import CHECK_INTERVAL_SECONDS

# Track processed emails to avoid duplicates
processed_emails = set()

def check_emails():
    """Check for new important emails and send alerts."""
    print("Checking for new emails...")

    service = get_gmail_service()
    unread_emails = get_unread_emails(service)

    for email_info in unread_emails:
        message_id = email_info['id']

        if message_id in processed_emails:
            continue

        email = get_email_details(service, message_id)
        if email:
            print(f"Email: {email['subject']} | From: {email['sender']}")
            if is_important_email(email):
                print(f"  ✓ Marked as important - sending alert")
                company = extract_company_from_sender(email['sender'], email['subject'], email['body'])
                role = extract_role_from_text(f"{email['subject']} {email['body']}")

                send_whatsapp_alert(company, email['subject'], role, email.get('link'))
 
                send_telegram_alert(
    company,
    email['subject'],
    role,
    email.get('link')
)

                # Mark as read after processing
                mark_as_read(service, message_id)
            else:
                print(f"  ✗ Not marked as important - skipping")

        # Mark as processed regardless
        processed_emails.add(message_id)

    print(f"Checked {len(unread_emails)} unread emails.")

def main():
    """Main function to run the monitoring system."""
    print("Gmail to WhatsApp Alert System Started")
    print(f"Checking emails every {CHECK_INTERVAL_SECONDS} seconds...")

    # Initial check
    check_emails()

    # Schedule periodic checks
    schedule.every(CHECK_INTERVAL_SECONDS).seconds.do(check_emails)

    # Run the scheduler
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()