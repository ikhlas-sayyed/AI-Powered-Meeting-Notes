import sqlite3

conn = sqlite3.connect("meetings.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS meetings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    transcript TEXT,
    summary TEXT,
    action_items TEXT
)
''')
conn.commit()

def save_meeting(filename, transcript, summary, action_items):
    cursor.execute(
        "INSERT INTO meetings (filename, transcript, summary, action_items) VALUES (?, ?, ?, ?)",
        (filename, transcript, summary, ', '.join(action_items))
    )
    conn.commit()
    return cursor.lastrowid

def search_meetings(query):
    cursor.execute(
        "SELECT id, filename, summary FROM meetings WHERE transcript LIKE ?", 
        ('%' + query + '%',)
    )
    return cursor.fetchall()
