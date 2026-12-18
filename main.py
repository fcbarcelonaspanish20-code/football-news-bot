
import os
import requests
import json

TOKEN = os.environ["RUBIKA_TOKEN"]

url = f"https://botapi.rubika.ir/v3/{TOKEN}/getUpdates"

response = requests.post(url, json={"limit": 100}, timeout=30)

print(json.dumps(response.json(), ensure_ascii=False, indent=2))

    
  
