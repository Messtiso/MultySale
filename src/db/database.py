import os
import sqlite3
from pathlib import Path


# Resolve the database relative to the project root so the app works from any
# working directory. Set MULTYSELL_DB to use a different file.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = Path(os.environ.get("MULTYSELL_DB", PROJECT_ROOT / "database" / "multysell.db"))


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            brand TEXT,
            category TEXT,
            size TEXT,
            condition TEXT,
            colour TEXT,
            price REAL,
            photo_path TEXT,
            status TEXT DEFAULT 'not listed',
            listed_platforms TEXT,
            sold_price REAL,
            sold_platform TEXT
            )
            """)
    
    connection.commit()
    connection.close()