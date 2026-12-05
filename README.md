# Taskboard — Task Management Web App

A personal task board for turning a crowded to-do list into a clearer plan. Add tasks, set due dates and priorities, update progress, and search or filter the list.

## Features
- Create tasks with title, description, due date and priority
- Update status: Pending, In Progress or Completed
- Search task titles and descriptions
- Filter tasks by status
- Delete tasks with confirmation
- Dashboard counts for each task status
- SQLite database created automatically

## Built with
Python, Flask, SQLite, HTML and CSS.

## Run locally
Python 3.9+ recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install Flask and start the app:

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Project structure
```text
Task_Management_Web_App/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

Tasks are stored locally in `tasks.db`, which is excluded from Git. Before deploying publicly, configure a strong secret key, turn off debug mode, and add authentication and CSRF protection.
