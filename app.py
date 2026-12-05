from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import date

app = Flask(__name__)
app.secret_key = "replace-this-before-deployment"
DB = Path(__file__).with_name("tasks.db")

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def initialize():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            due_date TEXT,
            priority TEXT NOT NULL DEFAULT 'Medium',
            status TEXT NOT NULL DEFAULT 'Pending'
        )""")

@app.route("/")
def index():
    status = request.args.get("status", "All")
    q = request.args.get("q", "").strip()
    sql, args = "SELECT * FROM tasks WHERE 1=1", []
    if status in ("Pending", "In Progress", "Completed"):
        sql += " AND status=?"
        args.append(status)
    if q:
        sql += " AND (title LIKE ? OR description LIKE ?)"
        args += [f"%{q}%", f"%{q}%"]
    sql += """ ORDER BY CASE status WHEN 'Pending' THEN 1
        WHEN 'In Progress' THEN 2 ELSE 3 END,
        CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,
        due_date IS NULL, due_date"""
    with connect() as db:
        tasks = db.execute(sql, args).fetchall()
        counts = {
            "total": db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0],
            "pending": db.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'").fetchone()[0],
            "progress": db.execute("SELECT COUNT(*) FROM tasks WHERE status='In Progress'").fetchone()[0],
            "completed": db.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'").fetchone()[0]
        }
    return render_template("index.html", tasks=tasks, counts=counts,
                           status_filter=status, search=q, today=date.today().isoformat())

@app.post("/add")
def add():
    title = request.form.get("title", "").strip()
    if not title:
        flash("A task title is required.", "error")
        return redirect(url_for("index"))
    priority = request.form.get("priority", "Medium")
    if priority not in ("Low", "Medium", "High"):
        priority = "Medium"
    with connect() as db:
        db.execute("INSERT INTO tasks(title,description,due_date,priority) VALUES(?,?,?,?)",
                   (title, request.form.get("description","").strip(),
                    request.form.get("due_date") or None, priority))
    flash("Task added to your list.", "success")
    return redirect(url_for("index"))

@app.post("/task/<int:task_id>/status")
def update_status(task_id):
    status = request.form.get("status")
    if status not in ("Pending", "In Progress", "Completed"):
        flash("Invalid status.", "error")
    else:
        with connect() as db:
            db.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))
        flash("Task status updated.", "success")
    return redirect(url_for("index"))

@app.post("/task/<int:task_id>/delete")
def delete(task_id):
    with connect() as db:
        db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    flash("Task deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize()
    app.run(debug=True)
