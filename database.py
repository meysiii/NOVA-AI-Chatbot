import sqlite3
DB = "nova_tasks.db"

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER DEFAULT 0)")

def add_task(title):
    with sqlite3.connect(DB) as con:
        con.execute("INSERT INTO tasks(title) VALUES(?)", (title,))

def list_tasks():
    with sqlite3.connect(DB) as con:
        return con.execute("SELECT id,title,done FROM tasks ORDER BY id DESC").fetchall()

def complete_task(task_id):
    with sqlite3.connect(DB) as con:
        con.execute("UPDATE tasks SET done=1 WHERE id=?", (task_id,))
