import os
from dotenv import load_dotenv

load_dotenv()

# Google API
GOOGLE_CLIENT_SECRET_FILE = 'client_secret.json'
GOOGLE_SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

# Telegram
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# Meta WhatsApp Cloud API
WHATSAPP_ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN')
WHATSAPP_PHONE_NUMBER_ID = os.getenv('WHATSAPP_PHONE_NUMBER_ID')
WHATSAPP_TO_NUMBER = os.getenv('WHATSAPP_TO_NUMBER')

# Monitoring
CHECK_INTERVAL_SECONDS = 30  # Check every 30 seconds

# Keywords for filtering
IMPORTANT_KEYWORDS = [
    

    # Job confirmation
    'selected',
    'congratulations',
    'offer letter',
    'job offer',
    'you are selected',
    'shortlisted',

    # Internship
    'internship',
    'intern',
    'summer intern',

    # Interview
    'interview',
    'interview invitation',
    'technical interview',
    'hr interview',

    # Assessments
    'assessment',
    'online test',
    'coding challenge',

    # Recruiter / HR
    'recruiter',
    'hr team',
    'hiring team',
    'talent acquisition',

    # Work opportunities
    'opportunity',
    'application status',
    'next round',
    'career opportunity',

    # Confirmation style
    'confirmed',
    'scheduled',
    'final round',
    'joining',
]


# Senders to prioritize (can be customized)
PRIORITY_SENDERS = [
    'hr@', 'recruiter@', 'careers@', 'jobs@', 'hiring@', 'linkedin',
    'invitations@', 'noreply@linkedin', 'hello@', 'support@'
]