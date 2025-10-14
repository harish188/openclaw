import json
import os
from datetime import datetime

LOG_FILE = "logs/emails.json"

def log_email(subject, body, recipients, status="sent"):
    os.makedirs("logs", exist_ok=True)
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "subject": subject,
        "body": body,
        "recipients": recipients,
        "status": status
    }
    try:
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r") as f:
                data = json.load(f)
        else:
            data = []
        data.append(entry)
        with open(LOG_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print("Error logging email:", e)

def get_all_emails():
    try:
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r") as f:
                return json.load(f)
    except:
        pass
    return []
