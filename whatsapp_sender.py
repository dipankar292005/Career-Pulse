import requests
from datetime import datetime
from config import (
    WHATSAPP_ACCESS_TOKEN,
    WHATSAPP_PHONE_NUMBER_ID,
    WHATSAPP_TO_NUMBER
)

def send_whatsapp_alert(company, subject, role=None, link=None):

    url = f"https://graph.facebook.com/v18.0/{WHATSAPP_PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {WHATSAPP_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    current_time = datetime.now().strftime("%d %b %Y | %I:%M %p")

    message = f"""
🚀 New Important Email

🏢 Company: {company}

💼 Role: {role}

📩 Subject:
{subject}

📅 {current_time}

✅ Confirmation Email Detected

🔗 Open Gmail:
{link}
"""

    data = {
        "messaging_product": "whatsapp",
        "to": WHATSAPP_TO_NUMBER,
        "type": "text",
        "text": {
            "body": message
        }
    }

    response = requests.post(url, headers=headers, json=data)

    print(response.text)