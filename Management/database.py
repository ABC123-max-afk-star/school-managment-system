import sqlite3

def connect():
    conn = sqlite3.connect("school.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll TEXT,
            name TEXT,
            class TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert(roll, name, cls):
    conn = sqlite3.connect("school.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO students VALUES (NULL, ?, ?, ?)", (roll, name, cls))
    conn.commit()
    conn.close()

def view():
    conn = sqlite3.connect("school.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete(student_id):
    conn = sqlite3.connect("school.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

def search(roll="", name=""):
    conn = sqlite3.connect("school.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE roll=? OR name=?", (roll, name))
    rows = cur.fetchall()
    conn.close()
    return rows