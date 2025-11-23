# CCC Career Notifier

An automated script that monitors new job listings on the Christchurch City Council (CCC) careers website and sends email notifications when new positions are posted.

## Features

- 🔄 Automatic monitoring every 10 minutes
- 📧 Email notifications for new job listings
- 📝 CSV-based job tracking to prevent duplicate notifications
- 🔍 Keyword-based job filtering

## Requirements

- [Home Assistant](https://www.home-assistant.io/)
- [AppDaemon](https://appdaemon.readthedocs.io/)
- Python dependencies: `requests`, `beautifulsoup4`

## Installation

1. Copy `ccc_career.py` to your AppDaemon apps directory
2. Ensure `history.csv` is in the same directory
3. Configure email notifications (see below)
4. Restart AppDaemon

## Configuration

### Email Notification Setup

This project uses Gmail SMTP. You can use any SMTP-compatible email service.

#### Step 1: Create Gmail App Password

1. Visit [Gmail App Passwords](https://support.google.com/mail/answer/185833?hl=en)
2. Generate a new app password for Home Assistant

#### Step 2: Configure Secrets

Add to `~/config/secrets.yaml`:

```yaml
email_password: your_app_password_here
```

#### Step 3: Configure SMTP Notification

Add to the `notify` block in `~/config/configuration.yaml`:

```yaml
notify:
  - name: name_of_the_notify_service_here
    platform: smtp
    server: smtp.gmail.com
    port: 587
    timeout: 15
    sender: your_email_address_here
    encryption: starttls
    username: your_email_address_here
    password: !secret email_password
    recipient:
      - recipient_email_address_here
    sender_name: sender_name_here
```

**Note:** Update `name_of_the_notify_service_here` in both the configuration file and `ccc_career.py` (line 44) to match your chosen service name.

## Usage

Once configured, the script automatically:

1. Checks for new job listings every 10 minutes
2. Compares listings against `history.csv`
3. Sends email notifications for new positions
4. Updates the history file to track processed jobs

## Customization

Edit `ccc_career.py` to customize:

- `KEYWORD`: Change the job search term (default: `'data'`)
- Schedule interval: Modify the `600` seconds parameter in the `run_every` method
- Notification service: Update the service name in the `send_email_to` method

## Files

- `ccc_career.py` - Main AppDaemon script
- `history.csv` - Job listing history database
- `README.md` - This documentation

## License

MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
