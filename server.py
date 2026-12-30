import os
import sqlite3
from dotenv import load_dotenv
from flask import Flask, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise SystemExit("API_KEY is missing in .env")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024  # bytes
limiter = Limiter(get_remote_address, app=app, storage_uri="memory://")


def save(moisture):
    db = sqlite3.connect("plant.db")
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS readings "
                   "(time TEXT DEFAULT CURRENT_TIMESTAMP, moisture INTEGER)")
        db.execute("INSERT INTO readings (moisture) VALUES (?)", (moisture,))
    db.close()

@app.post("/moisture")
@limiter.limit("30 per minute")
def receive():
    if request.headers.get("X-API-Key") != API_KEY:
        return {"error": "unauthorized"}, 401

    data = request.get_json(silent=True)
    value = data.get("moisture") if isinstance(data, dict) else None
    if type(value) is not int or not 0 <= value <= 100:
        return {"error": "moisture must be an integer from 0 to 100"}, 400

    save(value)
    return {"saved": value}, 201

@app.get("/latest")
def latest():
    db = sqlite3.connect("plant.db")
    row = db.execute("SELECT moisture FROM readings "
                     "ORDER BY rowid DESC LIMIT 1").fetchone()
    db.close()
    return {"moisture": row[0] if row else None}

@app.get("/")
def home():
    return """
<meta charset="utf-8">
<h1>Chatty Plant 🌱</h1>
<h2 id="value">Waiting for data...</h2>
<script>
async function update() {
  const box = document.getElementById("value");
  try {
    const data = await (await fetch("/latest")).json();
    box.textContent = data.moisture === null
      ? "No readings yet"
      : "Soil moisture: " + data.moisture + "%";
  } catch {
    box.textContent = "Server offline";
  }
  setTimeout(update, 1000);
}
update();
</script>
"""

if __name__ == "__main__":
    app.run(port=5000)