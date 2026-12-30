import sqlite3
import os

def connect_database():

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect("database/skills.db")

    return conn


def create_table():

    conn = connect_database()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_name TEXT NOT NULL,
            category TEXT NOT NULL,
            target_hours REAL NOT NULL,
            completed_hours REAL DEFAULT 0
        )
    """)

    conn.commit()

    conn.close()