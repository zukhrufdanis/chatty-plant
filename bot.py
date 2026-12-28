import os
import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send(text):
    url = f"https://api.telegram.org/bot9030353492:AAFrbpPUFzbZF9yCYhWsXUX4X-JGdh1519I/sendMessage"
    try:
        r = requests.post(url, data={"chat_id": CHAT_ID, "text": text}, timeout=10)
        print("Sent!" if r.ok else f"Failed: {r.status_code}")
    except requests.RequestException as e:
        print("Network error:", type(e).__name__)  # avoids printing the token

if __name__ == "__main__":
    send("Hello, human. I am your plant. 🌱")