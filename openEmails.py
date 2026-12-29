import webbrowser
import socket
import json
from datetime import datetime, timezone

# Load email_status.json
with open("email_status.json", "r", encoding="utf-8") as file:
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

while is_internet_connected():
    answer = input("Open emails? (y/n) (s - school email only): ")
    answer = answer.lower()

    if answer == "y":
        # Update email status to say it opened today
        now_utc = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        email_status["last_opened"] = now_utc

        webbrowser.open("https://mail.google.com/mail/u/3/#inbox") # Professional Email
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox") # School Email
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox") # Personal Email
        exit()

    elif answer == "n":
        exit()

    elif answer == "s":
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox")  # School Email
        exit()