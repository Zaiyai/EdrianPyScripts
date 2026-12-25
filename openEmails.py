import webbrowser
import socket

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
        webbrowser.open("https://mail.google.com/mail/u/3/#inbox") # Professional Email
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox") # School Email
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox") # Personal Email
        exit()

    elif answer == "n":
        exit()

    elif answer == "s":
        webbrowser.open("https://mail.google.com/mail/u/1/#inbox")  # School Email
        exit()