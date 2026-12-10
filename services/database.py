import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "incluia.db"

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con=sqlite3.connect(DB_PATH)
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT, subject TEXT, level TEXT, objective TEXT, content TEXT,
            created_at TEXT)""")
        con.execute("""CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student TEXT, activity TEXT, correct INTEGER, created_at TEXT)""")

def add_lesson(title,subject,level,objective,content):
    with connect() as con:
        con.execute("INSERT INTO lessons(title,subject,level,objective,content,created_at) VALUES(?,?,?,?,?,?)",
                    (title,subject,level,objective,content,datetime.now().strftime("%Y-%m-%d %H:%M")))

def get_lessons():
    with connect() as con:
        return con.execute("SELECT id,title,subject,level,objective,content FROM lessons ORDER BY id DESC").fetchall()

def save_result(student,activity,correct):
    with connect() as con:
        con.execute("INSERT INTO results(student,activity,correct,created_at) VALUES(?,?,?,?)",
                    (student,activity,int(correct),datetime.now().strftime("%Y-%m-%d %H:%M")))

def get_recent_results():
    with connect() as con:
        return con.execute("SELECT id,student,activity,correct,created_at FROM results ORDER BY id DESC LIMIT 50").fetchall()

def get_stats():
    with connect() as con:
        total,success=con.execute("SELECT COUNT(*), COALESCE(SUM(correct),0) FROM results").fetchone()
    return {"attempts":total,"success_rate":round(success/total*100) if total else 0}
