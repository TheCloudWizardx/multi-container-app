from flask import Flask, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_PATH = '/data/app.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS visits 
                 (id INTEGER PRIMARY KEY, timestamp TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Record visit
    from datetime import datetime
    c.execute("INSERT INTO visits (timestamp) VALUES (?)", 
              (datetime.now().isoformat(),))
    conn.commit()
    
    # Count total visits
    c.execute("SELECT COUNT(*) FROM visits")
    count = c.fetchone()[0]
    conn.close()
    
    return f"<h1>Visit #{count}</h1><p>Data persists even if container restarts!</p>"

@app.route('/visits')
def visits():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM visits ORDER BY id DESC LIMIT 10")
    visits = c.fetchall()
    conn.close()
    return jsonify(visits)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
