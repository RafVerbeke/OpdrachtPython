import sqlite3
from settings import DB_PATH
from domain.categorie import Categorie


def get_all_categories():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, naam FROM categorie ORDER BY naam")
            rows = cursor.fetchall()
            return [Categorie(*row) for row in rows]
    except sqlite3.Error as e:
        print(f"Database fout bij ophalen categorieën: {e}")
        return []


def get_categorie_by_id(categorie_id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, naam FROM categorie WHERE id = ?",
                (categorie_id,)
            )
            row = cursor.fetchone()
            return Categorie(*row) if row else None
    except sqlite3.Error as e:
        print(f"Database fout bij opzoeken categorie: {e}")
        return None


def add_categorie(naam):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO categorie (naam) VALUES (?)",
                (naam,)
            )
            conn.commit()
            return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Database fout bij toevoegen categorie: {e}")
        return None
