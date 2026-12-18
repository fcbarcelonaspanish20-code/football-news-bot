
import os
import requests
import feedparser
import xml.etree.ElementTree as ET

TOKEN = os.environ["RUBIKA_TOKEN"]
CHAT_ID = os.environ["RUBIKA_CHAT_ID"]

SOURCES = [
    "site:varzesh3.com فوتبال",
    "site:footballi.net فوتبال",
    "site:tarafdari.com فوتبال"
]

def send_message(text):
    url = f"https://botapi.rubika.ir/v3/{TOKEN}/sendMessage"
    response = requests.post(
        url,
        json={"chat_id": CHAT_ID, "text": text},
        timeout=20
    )
    response.raise_for_status()
    result = response.json()

    if result.get("status") != "OK":
        raise RuntimeError(result)

def get_news(query):
    url = "https://news.google.com/rss/search"
    response = requests.get(
        url,
        params={
            "q": query,
            "hl": "fa",
            "gl": "IR",
            "ceid": "IR:fa"
        },
        timeout=20
    )
    response.raise_for_status()
    return feedparser.parse(response.content).entries

def main():
    seen = set()

    for query in SOURCES:
        for item in get_news(query)[:5]:
            link = item.get("link", "")
            title = item.get("title", "")

            if not link or not title or link in seen:
                continue

            seen.add(link)

            message = (
                f"⚽ اخبار فوتبال\n\n"
                f"📰 {title}\n\n"
                f"🔗 {link}\n"
                f"🌍 منبع: اخبار فوتبال"
            )

            send_message(message)

if __name__ == "__main__":
    main()
    
  
