
import os
import requests

TOKEN = os.getenv("RUBIKA_TOKEN")
CHAT_ID = os.getenv("RUBIKA_CHAT_ID")

if not TOKEN or not CHAT_ID:
    raise ValueError("توکن یا شناسه کانال تنظیم نشده است.")

url = f"https://botapi.rubika.ir/v3/{TOKEN}/sendMessage"

data = {
    "chat_id": CHAT_ID,
    "text": "⚽ ربات اخبار فوتبال با موفقیت راه‌اندازی شد!"
}

response = requests.post(url, json=data, timeout=20)
result = response.json()

print(result)

if result.get("status") == "OK":
    print("پیام با موفقیت ارسال شد.")
else:
    print("خطا در ارسال پیام:", result)
  
