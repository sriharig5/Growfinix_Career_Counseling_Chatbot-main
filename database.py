import sqlite3
import os

os.makedirs("database", exist_ok=True)

def create_db():

    conn = sqlite3.connect(
        "database/chat_history.db"
    )

    conn.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        skill TEXT,
        career TEXT,
        salary TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_chat(
    name,
    skill,
    career,
    salary
):

    conn = sqlite3.connect(
        "database/chat_history.db"
    )

    conn.execute(
        """
        INSERT INTO chats
        (
            name,
            skill,
            career,
            salary
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            name,
            skill,
            career,
            salary
        )
    )

    conn.commit()
    conn.close()