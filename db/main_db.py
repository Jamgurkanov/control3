import sqlite3
from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TASKS)
    conn.commit()
    conn.close()


def add_task(task):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (task, completed) VALUES (?, ?)",
        (task, 0)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id


def get_tasks(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "completed":
        cursor.execute("SELECT id, task, completed FROM tasks WHERE completed = 1")
    elif filter_type == "uncompleted":
        cursor.execute("SELECT id, task, completed FROM tasks WHERE completed = 0")
    else:
        cursor.execute("SELECT id, task, completed FROM tasks")

    tasks = cursor.fetchall()
    conn.close()
    return tasks


def update_task(task_id, new_task=None, completed=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if new_task is not None and completed is not None:
        cursor.execute(
            "UPDATE tasks SET task = ?, completed = ? WHERE id = ?",
            (new_task, completed, task_id)
        )
    elif new_task is not None:
        cursor.execute(
            "UPDATE tasks SET task = ? WHERE id = ?",
            (new_task, task_id)
        )
    elif completed is not None:
        cursor.execute(
            "UPDATE tasks SET completed = ? WHERE id = ?",
            (completed, task_id)
        )

    conn.commit()
    conn.close()


def delete_completed_tasks():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE completed = 1")
    conn.commit()
    conn.close()
