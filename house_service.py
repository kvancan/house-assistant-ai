import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("house.db")


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, name TEXT NOT NULL, due TEXT, done INTEGER DEFAULT 0)")
    db.execute("CREATE TABLE IF NOT EXISTS devices (id INTEGER PRIMARY KEY, name TEXT UNIQUE, enabled INTEGER DEFAULT 0)")
    db.executemany("INSERT OR IGNORE INTO devices(name,enabled) VALUES(?,?)",
                   [("Salon ışığı", 0), ("Klima", 0), ("Mutfak ışığı", 0)])
    db.commit()
    return db


def tasks():
    with connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM tasks ORDER BY done,due,id")]


def add_task(name, due):
    if not name.strip():
        raise ValueError("Görev adı boş olamaz.")
    with connect() as db:
        db.execute("INSERT INTO tasks(name,due) VALUES(?,?)", (name.strip(), due))


def set_done(task_id, done):
    with connect() as db:
        db.execute("UPDATE tasks SET done=? WHERE id=?", (int(done), task_id))


def devices():
    with connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM devices ORDER BY id")]


def set_device(device_id, enabled):
    with connect() as db:
        db.execute("UPDATE devices SET enabled=? WHERE id=?", (int(enabled), device_id))
