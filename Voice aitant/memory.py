import sqlite3

# Connect database
conn = sqlite3.connect("memory.db")

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    key TEXT PRIMARY KEY,
    value TEXT
)
""")

conn.commit()


def save_memory(key, value):

    cursor.execute(
        "REPLACE INTO memory (key, value) VALUES (?, ?)",
        (key, value)
    )

    conn.commit()


def get_memory(key):

    cursor.execute(
        "SELECT value FROM memory WHERE key=?",
        (key,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return None