APP_NAME = "Blacklist Parser"
AUTHOR = "Satoshi White"
VERSION = "1.0"

POST_IDS = {
    "MJ": 19862657,      # UID
    "MD": 51310308,      # UID
    "MH": 49680793,      # UID
    "CA": 36067604,      # UID
    "MSP": 44961353,     # UID
    "GHETTO": 21608675,  # Nick
    "MAFIA": 21607615    # Nick
}

DEBUG = False

import os, sys
def get_base_dir() -> str:
    if sys.platform == "win32":
        root = os.environ.get("APPDATA") or os.path.expanduser("~")
    elif sys.platform == "darwin":
        root = os.path.expanduser("~/Library/Application Support")
    else:
        root = os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share")
    return os.path.join(root, APP_NAME)

def get_app_dir() -> str:
    if getattr(sys, "frozen", False) or "compiled" in globals():
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

BASE_PATH = get_base_dir()
TEXTS_PATH = os.path.join(BASE_PATH, "texts")
os.makedirs(TEXTS_PATH, exist_ok=True)