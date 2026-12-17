from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)
DB = "notes.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

# Create table if it doesn't exist
with get_db() as conn:
    conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL, created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Note cannot be empty"}), 400
    with get_db() as conn:
        cur = conn.execute("INSERT INTO notes (text) VALUES (?)", (text,))
        conn.commit()
        note_id = cur.lastrowid
    return jsonify({"id": note_id, "text": text}), 201

@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM notes ORDER BY created_at DESC").fetchall()
    return jsonify([dict(r) for r in rows])

if __name__ == "__main__":
    app.run(debug=True)
