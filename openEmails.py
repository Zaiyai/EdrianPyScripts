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

def was_opened_today():
    date_today = datetime_now.date()
    return email_status_last_opened.date() == date_today

def get_date_last_opened():
    if was_opened_today:
        return "Today, " + email_status_last_opened.strftime("%I:%M %p")  
    else:
        email_status_last_opened.strftime("%Y-%m-%d %I:%M %p")

def get_time_since_last_opened():
    time_since = datetime.now().replace(tzinfo=ZoneInfo("Asia/Manila")) - email_status_last_opened
    
    hours_since = int(time_since.total_seconds() // 3600)

    if hours_since >= 24:
        if hours_since < 48: # if shorter than 48 hours
            time_passed_str = "1 day, " + str(hours_since - 24) + " hrs"
        else: # if longer than 48 hours
            days_since = hours_since // 24
            time_passed_str = days_since + " days"

    else: # if less than 24 hours
        time_passed_str = hours_since + " hrs"

    return time_passed_str 
    
while is_internet_connected():
    get_time_since_last_opened()
    print("Last Opened Emails:",
          get_date_last_opened(),
          f"({get_time_since_last_opened()})")
    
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