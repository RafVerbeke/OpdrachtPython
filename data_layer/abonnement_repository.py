import sqlite3
from settings import DB_PATH
from domain.abonnement import Abonnement


def get_all_abonnementen():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, naam, maandprijs, betaaldag, actief, categorie_id
                FROM abonnement
                ORDER BY naam
            """)
            rows = cursor.fetchall()
            return [Abonnement(*row) for row in rows]
    except sqlite3.Error as e:
        print(f"Database fout bij ophalen abonnementen: {e}")
        return []


def get_abonnementen_by_categorie(categorie_id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, naam, maandprijs, betaaldag, actief, categorie_id
                FROM abonnement
                WHERE categorie_id = ?
                ORDER BY naam
            """, (categorie_id,))
            rows = cursor.fetchall()
            return [Abonnement(*row) for row in rows]
    except sqlite3.Error as e:
        print(f"Database fout bij filteren abonnementen: {e}")
        return []


def get_abonnement_by_id(abonnement_id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, naam, maandprijs, betaaldag, actief, categorie_id
                FROM abonnement
                WHERE id = ?
            """, (abonnement_id,))
            row = cursor.fetchone()
            return Abonnement(*row) if row else None
    except sqlite3.Error as e:
        print(f"Database fout bij opzoeken abonnement: {e}")
        return None


def add_abonnement(naam, maandprijs, betaaldag, categorie_id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO abonnement (naam, maandprijs, betaaldag, actief, categorie_id)
                VALUES (?, ?, ?, 1, ?)
            """, (naam, maandprijs, betaaldag, categorie_id))
            conn.commit()
            return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"Database fout bij toevoegen abonnement: {e}")
        return None


def update_maandprijs(abonnement_id, nieuwe_prijs):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE abonnement SET maandprijs = ? WHERE id = ?",
                (nieuwe_prijs, abonnement_id)
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Database fout bij wijzigen maandprijs: {e}")
        return False


def set_actief_status(abonnement_id, actief):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE abonnement SET actief = ? WHERE id = ?",
                (actief, abonnement_id)
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Database fout bij wijzigen status: {e}")
        return False


def delete_abonnement(abonnement_id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM abonnement WHERE id = ?",
                (abonnement_id,)
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Database fout bij verwijderen abonnement: {e}")
        return False
