import sqlite3

def create_database():
    connection = sqlite3.connect("study.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_name TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

create_database()
