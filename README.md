# Career Pulse

> Let's filter your career.

Career Pulse is a lightweight Python automation tool that watches your Gmail inbox for career-related emails — interview invites, offer letters, shortlisting notices, assessment links — and instantly alerts you on **WhatsApp** and **Telegram** the moment one arrives. No more manually refreshing your inbox during a job search.

## How It Works

1. **Authenticate** with your Gmail account via Google OAuth2.
2. **Poll** the inbox for unread messages on a configurable interval (default: every 30 seconds).
3. **Classify** each email using keyword rules — career-relevant signals (e.g. *interview*, *offer letter*, *shortlisted*, *recruiter*) are accepted, while promotional/spam signals (e.g. *sale*, *discount*, *newsletter*) are rejected outright.
4. **Extract** the company name and job role from the email using regex heuristics, falling back to the sender's domain when no explicit pattern is found.
5. **Notify** you instantly via WhatsApp (Meta Cloud API) and Telegram (Bot API).
6. **Mark as read** and track processed message IDs to avoid duplicate alerts.

## Features

- 📥 Continuous Gmail inbox monitoring via the Gmail API
- 🧠 Keyword-based classifier that separates real career emails from spam/promotions
- 🏢 Automatic company name and job role extraction from email content
- 📲 Instant push alerts via WhatsApp and Telegram
- 🔁 Duplicate-safe processing with automatic "mark as read"
- ⚙️ Configurable polling interval, keywords, and priority senders

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Email access | Gmail API (`google-api-python-client`, `google-auth-oauthlib`) |
| WhatsApp alerts | Meta WhatsApp Cloud API |
| Telegram alerts | Telegram Bot API |
| Scheduling | `schedule` |
| Config | `python-dotenv` |

## Project Structure

```
Career-Pulse/
├── app.py                 # Entry point — polling loop & orchestration
├── gmail_monitor.py        # Gmail API calls, email classification, company/role extraction
├── auth.py                 # Google OAuth2 credential flow & token caching
├── config.py                # Environment variables, keyword lists, priority senders
├── whatsapp_sender.py       # WhatsApp alert sender (Meta Cloud API)
├── telegram_sender.py       # Telegram alert sender (Telegram Bot API)
├── test_meta_whatsapp.py    # Manual test script for WhatsApp alerts
├── requirements.txt          # Python dependencies
└── .env.example              # Environment variable template
```

## Getting Started

### Prerequisites

- Python 3.8+
- A Google Cloud project with the Gmail API enabled
- A Meta developer app with WhatsApp Cloud API access
- A Telegram bot (created via [@BotFather](https://t.me/BotFather))

### Installation

```bash
git clone https://github.com/dipankar292005/Career-Pulse.git
cd Career-Pulse
pip install -r requirements.txt
```

### Configuration

1. Download your Gmail API OAuth client credentials from the Google Cloud Console and save them as `client_secret.json` in the project root.
2. Copy `.env.example` to `.env` and fill in the variables the app actually reads:

```
WHATSAPP_ACCESS_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_TO_NUMBER=
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=
```

### Run

```bash
python app.py
```

On first run, a browser window opens for Google's OAuth consent screen. After you approve access, credentials are cached locally in `token.pickle` so you won't need to log in again.

## Security Notes

- `token.pickle` and `client_secret.json` hold live credentials and **must never be committed to version control** — add both to `.gitignore`.
- If either file has ever been pushed to a public repo, treat those credentials as compromised: revoke access immediately at [Google Account Permissions](https://myaccount.google.com/permissions) and generate fresh ones before continuing to use the app.

## Roadmap Ideas

- Web dashboard for browsing alert history
- Per-user configurable rules via a settings file or UI
- Additional notification channels (Slack, daily email digest)
- Unit tests for the classification and extraction logic

## License

No license specified yet — add one (e.g. MIT) if you'd like others to use or contribute to this project.
