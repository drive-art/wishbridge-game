import os
import subprocess
import hashlib
import time
from datetime import datetime

SANDBOX_DIR = "sandbox"
TARGET_FILE = "main.py"
LOG_FILE = "logs/dev.log"

def log(msg):
    os.makedirs("logs", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now()}] {msg}\n")

def run_sandbox_test():
    try:
        result = subprocess.run(
            ["python", f"{SANDBOX_DIR}/{TARGET_FILE}"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except:
        return False

def propose_update(code):
    os.makedirs("proposals", exist_ok=True)
    filename = f"proposals/proposal_{int(time.time())}.py"
    with open(filename, "w") as f:
        f.write(code)
    log(f"New proposal created: {filename}")

print("Dev loop ready.")
