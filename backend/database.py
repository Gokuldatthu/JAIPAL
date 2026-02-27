import sqlite3
import os
from datetime import datetime

# Database path relative to backend folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "database", "stock.db")


def create_table():
    # Ensure the database directory exists
    db_dir = os.path.dirname(DB_PATH)
    os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        stock TEXT,
        current_price REAL,
        predicted_price REAL,
        change_amount REAL,
        percent_change REAL,
        decision TEXT,
        confidence REAL,
        risk TEXT,
        trend TEXT,
        intelligence_score REAL,
        expected_profit REAL,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_prediction(result):
    # Ensure table exists
    create_table()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions (
        stock,
        current_price,
        predicted_price,
        change_amount,
        percent_change,
        decision,
        confidence,
        risk,
        trend,
        intelligence_score,
        expected_profit,
        date
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        result["stock"],
        result["current_price"],
        result["prediction"],
        result["change"],
        result["percent"],
        result["decision"],
        result["confidence"],
        result["risk"],
        result["trend"],
        result["intelligence_score"],
        result["expected_profit"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_predictions():
    create_table()

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM predictions ORDER BY id DESC LIMIT 50")
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]