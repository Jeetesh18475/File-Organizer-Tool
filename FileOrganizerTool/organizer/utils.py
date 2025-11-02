import os
from datetime import datetime

def print_progress_bar(iteration, total, prefix='', suffix='', length=40):
    """Displays a dynamic progress bar in console."""
    percent = int(100 * (iteration / float(total))) if total else 100
    filled = int(length * iteration // total) if total else length
    bar = '█' * filled + '-' * (length - filled)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end='\r')
    if iteration == total:
        print()

def log_action(message, log_file="logs/error_log.txt"):
    """Writes log messages with timestamps."""
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")
