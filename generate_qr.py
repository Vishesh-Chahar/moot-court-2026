import pandas as pd
import qrcode
import os
import re

# =========================
# CONFIG
# =========================
EXCEL_PATH = r"C:\Kaam\projects\newbinness\kanav moot\Final Participants 2026.xlsx"
TEAM_CODE_COL = "Team Code"
BASE_URL = "https://abc827e1b5ee.ngrok-free.app/person"  # CHANGE to server IP when deploying
OUTPUT_DIR = "qrs"

# =========================
# LOAD DATA
# =========================
df = pd.read_excel(EXCEL_PATH, dtype=str)
df.columns = df.columns.str.strip()
df[TEAM_CODE_COL] = df[TEAM_CODE_COL].str.strip()

# =========================
# UTILS
# =========================
def url_safe(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", text)

# =========================
# GENERATE QRS
# =========================
os.makedirs(OUTPUT_DIR, exist_ok=True)

for team_code in df[TEAM_CODE_COL]:
    safe_code = url_safe(team_code)
    url = f"{BASE_URL}/{safe_code}/view"

    img = qrcode.make(url)
    img.save(f"{OUTPUT_DIR}/{safe_code}.png")

print("✅ QR codes generated in ./qrs")
