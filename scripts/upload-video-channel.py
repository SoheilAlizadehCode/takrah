#!/usr/bin/env python3
"""آپلود ویدیو در کانال @takrahTop با Bot API (requests multipart)."""
import sys

import requests

TOKEN = ""
with open("/home/z/my-project/scripts/telegram-token.txt") as f:
    for line in f:
        if line.startswith("BOT_TOKEN="):
            TOKEN = line.strip().split("=", 1)[1]

VIDEO = "/home/z/my-project/download/takrah-reel-ai-image-tools.mp4"
CAPTION = (
    "🎬 با یک جمله فارسی، عکس حرفه‌ای بساز — بدون پول و بدون کارت بانکی!\n\n"
    "۷ ابزار رایگان تولید تصویر + ترفند طلایی پرامپت‌نویسی\n\n"
    "📖 مقالهٔ کامل:\nhttps://takrah.top/article/ai-image-generation-free-tools\n\n"
    "#هوش_مصنوعی #تولید_عکس #تک_راه"
)

url = f"https://api.telegram.org/bot{TOKEN}/sendVideo"
with open(VIDEO, "rb") as fh:
    r = requests.post(
        url,
        data={
            "chat_id": "@takrahTop",
            "caption": CAPTION,
            "width": "720",
            "height": "1280",
            "supports_streaming": "true",
        },
        files={"video": ("takrah-reel.mp4", fh, "video/mp4")},
        timeout=180,
    )

print(r.status_code)
print(r.text[:500])
if not r.json().get("ok"):
    sys.exit(1)
print("UPLOADED")
