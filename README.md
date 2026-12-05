# Taskboard – Task Management Web App

Have you ever had so many things to do that you end up forgetting half of them? That's exactly why I built **Taskboard**.

Taskboard is a web-based task management application designed to make organising everyday work a little easier. I wanted to build something simple, clean, and practical where users can manage their tasks, keep track of deadlines, and monitor their progress without unnecessary complexity.

With Taskboard, you can create an account, maintain your own task list, set priorities, track progress, and stay organised.

## Live Demo

🚀 **Try Taskboard:** [https://taskboard-app-ij26.onrender.com](https://taskboard-app-ij26.onrender.com)

Create an account, log in, and explore the application!

*Note: The application is hosted on Render's free tier, so it may take a little time to load after a period of inactivity.*

## Features

- **User Registration & Login:** Create an account and securely log in to access your personal task board.
- **Personal Task Management:** Each user has a separate task list, keeping tasks private between accounts.
- **Create Tasks:** Add tasks with a title, description, due date, and priority.
- **Track Progress:** Update task status between Pending, In Progress, and Completed.
- **Set Priorities:** Organise tasks based on Low, Medium, and High priority.
- **Search Tasks:** Find tasks quickly using keywords from their titles or descriptions.
- **Filter Tasks:** View all tasks or filter them based on their current status.
- **Delete Tasks:** Remove tasks you no longer need with a confirmation prompt.
- **Dashboard Overview:** View the total number of tasks along with separate counts for pending, in-progress, and completed tasks.

## How It Works

I built Taskboard using Flask as the backend framework and SQLite for database management.

Users can register and log in to their accounts before accessing their personal dashboard. Once logged in, they can add new tasks, update their status, search and filter their task list, or delete tasks.

The application handles these operations through Flask routes and stores task information in the database. Passwords are stored as secure hashes rather than plain text, and task records are associated with individual user accounts.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Frontend structure |
| CSS3 | Styling and layout |
| Werkzeug | Password hashing and security utilities |
| Gunicorn | Production application server |
| Render | Cloud deployment and hosting |

## Getting Started

Want to run Taskboard on your own computer? Follow these steps.

### 1. Clone the repository

```bash
git clone https://github.com/keerthika1606/Task-Management-Web-App.git
cd Task-Management-Web-App
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open Taskboard

Visit the following URL in your browser:

```text
http://127.0.0.1:5000
```

Register an account and start managing your tasks!

## Project Structure

```text
Task-Management-Web-App/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
│
├── static/
│   └── style.css
│
└── tasks.db  (created automatically)
```

*Note: The database file is generated automatically when the application runs and is excluded from Git.*

## What I Learned

Building Taskboard helped me understand how a complete web application works, from handling user requests to storing and retrieving information from a database.

Some of the concepts I worked with include:

- Building backend functionality using Python and Flask.
- Designing routes and handling GET and POST requests.
- Implementing user registration and login.
- Using password hashing for secure credential storage.
- Connecting Flask with SQLite.
- Performing CRUD operations (Create, Read, Update, Delete).
- Implementing search and filtering functionality.
- Designing responsive web pages using HTML and CSS.
- Deploying a Flask application using Gunicorn and Render.

## Future Enhancements

There is still room to make Taskboard better. Some improvements I would like to explore include:

- Adding task reminders and email notifications.
- Introducing calendar-based task views.
- Adding task analytics and productivity insights.
- Improving the dashboard with more visualisations.
- Moving to a persistent cloud database for production use.

---

**Built with Python, Flask, SQLite, HTML & CSS.**

This project was developed as a hands-on learning experience to explore full-stack web application development and build something useful in the process.

Thanks for checking out Taskboard!