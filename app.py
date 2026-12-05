
import os
import sqlite3
from pathlib import Path
from functools import wraps
from datetime import date

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, g
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-key")

DB = Path(__file__).with_name("tasks.db")


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db


def initialize():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                due_date TEXT,
                priority TEXT NOT NULL DEFAULT 'Medium',
                status TEXT NOT NULL DEFAULT 'Pending'
            )
        """)

        columns = [
            row["name"]
            for row in db.execute("PRAGMA table_info(tasks)").fetchall()
        ]

        if "user_id" not in columns:
            db.execute(
                "ALTER TABLE tasks ADD COLUMN user_id INTEGER REFERENCES users(id)"
            )


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    status = request.args.get("status", "All")
    q = request.args.get("q", "").strip()

    sql = "SELECT * FROM tasks WHERE user_id=?"
    args = [user_id]

    if status in ("Pending", "In Progress", "Completed"):
        sql += " AND status=?"
        args.append(status)

    if q:
        sql += " AND (title LIKE ? OR description LIKE ?)"
        args.extend([f"%{q}%", f"%{q}%"])

    sql += """
        ORDER BY
        CASE status
            WHEN 'Pending' THEN 1
            WHEN 'In Progress' THEN 2
            ELSE 3
        END,
        CASE priority
            WHEN 'High' THEN 1
            WHEN 'Medium' THEN 2
            ELSE 3
        END,
        due_date IS NULL, due_date
    """

    with connect() as db:
        tasks = db.execute(sql, args).fetchall()

        counts = {
            "total": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE user_id=?", (user_id,)
            ).fetchone()[0],
            "pending": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE user_id=? AND status='Pending'",
                (user_id,)
            ).fetchone()[0],
            "progress": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE user_id=? AND status='In Progress'",
                (user_id,)
            ).fetchone()[0],
            "completed": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE user_id=? AND status='Completed'",
                (user_id,)
            ).fetchone()[0]
        }

    return render_template(
        "index.html",
        tasks=tasks,
        counts=counts,
        status_filter=status,
        search=q,
        today=date.today().isoformat(),
        username=session["username"]
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if len(username) < 3:
            flash("Username must contain at least 3 characters.", "error")
        elif "@" not in email or len(email) > 254:
            flash("Enter a valid email address.", "error")
        elif len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
        else:
            try:
                with connect() as db:
                    db.execute(
                        "INSERT INTO users(username,email,password) VALUES(?,?,?)",
                        (username, email, generate_password_hash(password))
                    )
                flash("Account created! Please log in.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("That username or email is already registered.", "error")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("index"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        with connect() as db:
            user = db.execute(
                "SELECT * FROM users WHERE email=?", (email,)
            ).fetchone()

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("index"))

        flash("Incorrect email or password.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


@app.post("/add")
@login_required
def add():
    user_id = session["user_id"]
    title = request.form.get("title", "").strip()

    if not title:
        flash("A task title is required.", "error")
        return redirect(url_for("index"))

    priority = request.form.get("priority", "Medium")
    if priority not in ("Low", "Medium", "High"):
        priority = "Medium"

    with connect() as db:
        db.execute("""
            INSERT INTO tasks
            (title, description, due_date, priority, user_id)
            VALUES (?, ?, ?, ?, ?)
        """, (
            title,
            request.form.get("description", "").strip(),
            request.form.get("due_date") or None,
            priority,
            user_id
        ))

    flash("Task added to your list.", "success")
    return redirect(url_for("index"))


@app.post("/task/<int:task_id>/status")
@login_required
def update_status(task_id):
    status = request.form.get("status")

    if status not in ("Pending", "In Progress", "Completed"):
        flash("Invalid status.", "error")
    else:
        with connect() as db:
            result = db.execute("""
                UPDATE tasks SET status=?
                WHERE id=? AND user_id=?
            """, (status, task_id, session["user_id"]))

        if result.rowcount:
            flash("Task status updated.", "success")
        else:
            flash("Task not found.", "error")

    return redirect(url_for("index"))


@app.post("/task/<int:task_id>/delete")
@login_required
def delete(task_id):
    with connect() as db:
        result = db.execute("""
            DELETE FROM tasks WHERE id=? AND user_id=?
        """, (task_id, session["user_id"]))

    if result.rowcount:
        flash("Task deleted.", "success")
    else:
        flash("Task not found.", "error")

    return redirect(url_for("index"))


initialize()

if __name__ == "__main__":
    app.run(debug=True)
