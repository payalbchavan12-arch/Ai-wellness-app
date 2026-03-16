import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
password TEXT
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS mood(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user TEXT,
mood TEXT
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS habits(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user TEXT,
habit TEXT
)
""")

print("Database created successfully")