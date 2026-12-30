import sqlite3
from settings import DB_PATH


def maak_tabellen():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS categorie (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    naam TEXT NOT NULL UNIQUE
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS abonnement (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    naam TEXT NOT NULL,
                    maandprijs REAL NOT NULL,
                    betaaldag INTEGER NOT NULL,
                    actief INTEGER NOT NULL DEFAULT 1,
                    categorie_id INTEGER NOT NULL,
                    FOREIGN KEY (categorie_id) REFERENCES categorie(id)
                )
            """)

            conn.commit()
    except sqlite3.Error as e:
        print(f"Database fout bij aanmaken tabellen: {e}")
