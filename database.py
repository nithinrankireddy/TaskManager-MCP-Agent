
import sqlite3
from pathlib import Path

# Keep the database beside this Python file
DB_PATH = Path(__file__).with_name("tasks.db")


# Create database and table
def init_db():
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending'
        )
    """)

    conn.commit()
    conn.close()


# Add a new task
def create_task(title, description=""):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.execute(
        "INSERT INTO tasks (title, description) VALUES (?, ?)",
        (title, description)
    )

    task_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return task_id


# Retrieve all tasks
def get_tasks():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT * FROM tasks ORDER BY id"
    ).fetchall()

    tasks = [dict(row) for row in rows]

    conn.close()

    return tasks


# Mark a task as completed
def mark_task_completed(task_id):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.execute(
        "UPDATE tasks SET status = 'completed' WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    return updated
