import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
TRACK_FILE = os.path.join(DATA_DIR, "downloaded.txt")
TARGET_FILE = os.path.join(DATA_DIR, "targets.json")

# Icons
INFO = "ℹ️"
OK = "✅"
WARN = "⚠️"
ERR = "❌"
FILE = "📁"
SAVE = "💾"
IMG = "🖼️"
REPORT = "📄"
PLOT = "📈"
STATS = "📊"
SIGNAL = "📡"
RESULT = "📋"
SEARCH = "🔍"
DARK = "🌙"
LIGHT = "☀️"
GUIDE = "📘"
RUN = "🚀"
QUIT = "🚪"
SIZE = "📦"
TIME = "⏱️"
STAR = "⭐"
BEST = "🥇"
AUTO = "🤖"
DOWNL = "📥"
TARGET = "⊕"
DUP = "🔁"


def load_downloaded():
    if not os.path.exists(TRACK_FILE):
        return set()
    with open(TRACK_FILE, "r") as f:
        return set(line.strip() for line in f)


def save_downloaded(filename):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(TRACK_FILE, "a") as f:
        f.write(filename + "\n")


def format_time(seconds):
    if seconds < 60:
        return f"{seconds:.1f} s"
    elif seconds < 3600:
        return f"{seconds / 60:.1f} min"
    else:
        return f"{seconds / 3600:.1f} h"


def format_size(size):
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"
