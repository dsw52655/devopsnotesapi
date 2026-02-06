from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "notes")
DB_USER = os.getenv("POSTGRES_USER", "notes")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "notes")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS notes (id SERIAL PRIMARY KEY, text TEXT);")
    cur.execute("SELECT text FROM notes;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([r[0] for r in rows])

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO notes (text) VALUES (%s);", (data["text"],))
    conn.commit()
    cur.close()
    conn.close()
    return {"status": "ok"}, 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
