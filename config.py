import os
os.makedirs("texts", exist_ok=True)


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