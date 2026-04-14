import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)""")

cur.execute("INSERT INTO admin (username, password) VALUES ('admin','admin123')")

conn.commit()
conn.close()
