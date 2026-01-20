import sqlite3

def init_db(db_name="health.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS health (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        berat REAL,
        tinggi REAL,
        tekanan TEXT,
        catatan TEXT
    )
    """)
    conn.commit()
    conn.close()

def get_connection(db_name="health.db"):
    return sqlite3.connect(db_name)
