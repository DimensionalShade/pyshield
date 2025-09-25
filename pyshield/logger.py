import datetime
import os

LOG_FILE = "/data/data/com.termux/files/usr/tmp/pyshield.log"

def log_event(message):
    timestamp = datetime.datetime.now().isoformat()
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")
