import os
import requests
from dotenv import load_dotenv
import json
import time


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")


def send(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        keyboard = {"keyboard": [[{"text": "/status"}]],
            "resize_keyboard": True, "is_persistent": True}
        data = {"chat_id": CHAT_ID, "text": text, "reply_markup": json.dumps(keyboard)}
        r = requests.post(url, data=data, timeout=10)
    except requests.RequestException as e:
        print("Network error:", type(e).__name__)  # avoids printing the token

last_update_id = 0

def get_commands(wait=0):
    global last_update_id
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    try:
        r = requests.get(url, params={"offset": last_update_id + 1, "timeout": wait}, timeout=wait + 10)
        updates = r.json().get("result", [])
    except requests.RequestException as e:
        print("Network error:", type(e).__name__)
        time.sleep(1)
        return []

    commands = []
    for update in updates:
        last_update_id = update["update_id"]
        message = update.get("message", {})
        if str(message.get("chat", {}).get("id")) == CHAT_ID:  # only you
            commands.append(message.get("text"))
    return commands

if __name__ == "__main__":
    send("Hello, human. I am your plant. 🌱")