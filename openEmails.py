import webbrowser
import socket
import json
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

datetime_now = datetime.now(timezone.utc).astimezone(ZoneInfo("Asia/Manila"))

# Load email_status.json
with open("data/email_status.json", "r", encoding="utf-8") as file:
    email_status = json.load(file)

email_status_last_opened = datetime.fromisoformat(email_status["last_opened"])

def is_internet_connected(host="1.1.1.1", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
        return True
    except OSError:
        return False

def emails_opened_today():
    date_today = datetime_now.date()
    return email_status_last_opened.date() == date_today

def get_date_emails_last_opened():
    if emails_opened_today:
        return "Today, " + email_status_last_opened.strftime("%I:%M %p")  
    else:
        email_status_last_opened.strftime("%Y-%m-%d %I:%M %p")

while is_internet_connected():
    print("Last Opened Emails: " + get_date_emails_last_opened())
    answer = input("Open emails? (y/n) (s - school email only): ")
    answer = answer.lower()

    if answer == "y":
        # Update email status to say it opened today
        now_utc = datetime_now.isoformat()
        email_status["last_opened"] = now_utc
        with open("data/email_status.json", "w", encoding="utf-8") as file:
            json.dump(email_status, file, indent=4)

        webbrowser.open("https://mail.google.com/mail/u/3/#inbox") # Professional Email
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox") # School Email
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox") # Personal Email
        exit()

    elif answer == "n":
        exit()

    elif answer == "s":
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox")  # School Email
        exit()