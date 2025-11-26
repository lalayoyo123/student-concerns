from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS concerns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    concern TEXT NOT NULL,
                    name TEXT,
                    date TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    concern = data.get("concern")
    name = data.get("name", "Anonymous")
    
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO concerns (concern, name, date) VALUES (?, ?, ?)",
              (concern, name, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

    return jsonify({"message": "Concern submitted successfully!"})

@app.route("/admin", methods=["GET"])
def admin():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM concerns")
    results = c.fetchall()
    conn.close()

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
