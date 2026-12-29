import os
import sqlite3
from dotenv import load_dotenv
from flask import Flask, request

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise SystemExit("API_KEY is missing in .env")

app = Flask(__name__)

def save(moisture):
    db = sqlite3.connect("plant.db")
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS readings "
                   "(time TEXT DEFAULT CURRENT_TIMESTAMP, moisture INTEGER)")
        db.execute("INSERT INTO readings (moisture) VALUES (?)", (moisture,))
    db.close()

@app.post("/moisture")
def receive():
    if request.headers.get("X-API-Key") != API_KEY:
        return {"error": "unauthorized"}, 401

    data = request.get_json(silent=True)
    value = data.get("moisture") if isinstance(data, dict) else None
    if type(value) is not int or not 0 <= value <= 100:
        return {"error": "moisture must be an integer from 0 to 100"}, 400

    save(value)
    return {"saved": value}, 201

if __name__ == "__main__":
    app.run(port=5000)