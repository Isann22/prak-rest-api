from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DATABASE = Path(__file__).with_name("sensor.db")


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL NOT NULL,
            created_at TEXT NOT NULL
        )""")


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/sensors/temperature")
def save_temperature():
    data = request.get_json(silent=True) or {}
    temperature = data.get("temperature")
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
        return jsonify(error="temperature harus berupa angka"), 400
    if not -50 <= temperature <= 100:
        return jsonify(error="temperature di luar rentang yang diizinkan"), 400

    created_at = datetime.now(timezone.utc).isoformat()
    with get_db() as db:
        cursor = db.execute(
            "INSERT INTO readings (temperature, created_at) VALUES (?, ?)",
            (temperature, created_at),
        )
        reading_id = cursor.lastrowid
    return jsonify(id=reading_id, temperature=temperature, created_at=created_at), 201


@app.get("/api/sensors/temperature")
def list_temperatures():
    limit = max(1, min(request.args.get("limit", default=20, type=int), 100))
    with get_db() as db:
        rows = db.execute(
            "SELECT id, temperature, created_at FROM readings ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
