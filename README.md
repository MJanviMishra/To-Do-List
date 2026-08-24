# TaskFlow – To-Do List Application

A modern desktop **To-Do List application** built with **Python, CustomTkinter, and SQLite**. TaskFlow provides a clean dark-themed interface for creating, managing, searching, filtering, and tracking daily tasks.

> **Developed by Janavi**

---

## ✨ Features

### 📋 Task Management

* Create new tasks
* Edit existing tasks
* Delete tasks
* Mark tasks as completed
* Clear all completed tasks
* Add task descriptions
* Set task priorities
* Set optional due dates

### 🔎 Search & Filtering

* Search tasks by title
* Search tasks by description
* Search tasks by priority
* Filter by:

  * All Tasks
  * Pending
  * Completed
  * High Priority

### 📊 Task Statistics

The dashboard displays real-time statistics:

* **Total Tasks**
* **Pending Tasks**
* **Completed Tasks**
* **High Priority Tasks**

### 🎨 Modern UI

* Dark modern interface
* Responsive desktop layout
* Sidebar navigation
* Card-based task design
* CustomTkinter widgets
* Light/Dark appearance switch
* Modern blue accent theme
* Scrollable task area
* Separate task creation/editing dialog

### 💾 Persistent Storage

Task data is stored locally using **SQLite**, so tasks remain available after closing and reopening the application.

---

## 🛠️ Tech Stack

| Technology    | Purpose                      |
| ------------- | ---------------------------- |
| Python        | Core programming language    |
| CustomTkinter | Modern GUI                   |
| Tkinter       | Dialogs and message boxes    |
| SQLite        | Local database               |
| datetime      | Date validation and handling |

---

## 📂 Project Structure

```text
TaskFlow/
│
├── main.py
├── database.py
├── task_manager.py
├── requirements.txt
├── README.md
├── LICENSE
│
└── database/
    └── tasks.db
```

### File Responsibilities

#### `main.py`

Contains the main graphical user interface.

Responsibilities include:

* Application window
* Sidebar navigation
* Dashboard statistics
* Search functionality
* Task cards
* Add/Edit task dialogs
* Task filtering
* Task deletion
* Completion status
* Appearance switching

#### `database.py`

Responsible for initializing and managing the SQLite database structure.

Typical responsibilities:

* Database connection
* Table creation
* Database initialization

#### `task_manager.py`

Contains the application's task-management logic.

Responsibilities include:

* Creating tasks
* Retrieving tasks
* Updating tasks
* Deleting tasks
* Changing task status
* Calculating task statistics
* Removing completed tasks

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/taskflow.git
```

Move into the project directory:

```bash
cd taskflow
```

---

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate it using PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate again:

```powershell
.venv\Scripts\Activate.ps1
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install CustomTkinter directly:

```bash
pip install customtkinter
```

---

## ▶️ Run the Application

Run the following command:

```bash
python main.py
```

The TaskFlow desktop application will open in a separate window.

---

## 📝 Creating a Task

Click the:

```text
+ Add Task
```

button.

You can provide:

* Task Title
* Description
* Priority
* Due Date

Example:

```text
Task Title: Complete Python Project
Description: Finish the To-Do List application
Priority: High
Due Date: 2026-08-30
```

Click **Create Task** to save it.

---

## ✏️ Editing a Task

Each task contains an edit button:

```text
✎
```

Clicking it opens the task editor.

You can update:

* Title
* Description
* Priority
* Due Date

Click **Update Task** to save the changes.

---

## ✅ Completing a Task

Use the checkbox displayed on the left side of each task.

When a task is completed:

* The checkbox is selected
* The task is visually marked as completed
* The task appears under the **Completed** filter
* Completed statistics are updated automatically

---

## 🗑️ Deleting Tasks

Click the delete button:

```text
🗑
```

A confirmation dialog will appear before permanently deleting the task.

---

## 🔍 Searching Tasks

Use the search bar at the top:

```text
🔍 Search tasks...
```

Search works across:

* Task title
* Description
* Priority

Results update while typing.

---

## 🎯 Task Filters

TaskFlow provides four filters:

### All Tasks

Displays every task.

### Pending

Displays tasks that are not completed.

### Completed

Displays completed tasks.

### High Priority

Displays tasks whose priority is set to **High**.

---

## 📊 Dashboard

TaskFlow automatically calculates task statistics.

```text
Total Tasks     Pending     Completed     High Priority
     10             6            4              3
```

These values update whenever tasks are created, edited, completed, or deleted.

---

## 📅 Due Date Validation

TaskFlow accepts dates in the following format:

```text
YYYY-MM-DD
```

Example:

```text
2026-08-30
```

Invalid date formats are rejected before the task is saved.

---

## 🌓 Appearance Mode

TaskFlow starts in dark mode and provides an appearance switch in the header.

Users can switch between:

* Dark Mode
* Light Mode

---

## 💾 Database

TaskFlow uses **SQLite** for local data persistence.

The application initializes the database when it starts:

```python
initialize_database()
```

Tasks are stored locally, meaning the application does not require an internet connection or external database server.

---

## 🔄 Application Workflow

```text
                    ┌─────────────────┐
                    │    Start App    │
                    └────────┬────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │ Initialize SQLite   │
                  │     Database        │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │    TaskFlow GUI     │
                  └──────────┬──────────┘
                             │
             ┌───────────────┼────────────────┐
             │               │                │
             ▼               ▼                ▼
        Create Task      Search/Filter    Manage Task
             │               │                │
             ▼               ▼          ┌─────┴─────┐
        TaskManager       Display        │           │
             │             Tasks        Edit      Delete
             ▼                            │           │
         SQLite                           └─────┬─────┘
                                               │
                                               ▼
                                             SQLite
```

---

## 🧩 Architecture

TaskFlow follows a simple separation of responsibilities:

```text
┌───────────────────────────┐
│          main.py          │
│       GUI / Interface     │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│      task_manager.py      │
│     Business Logic        │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│       database.py         │
│      SQLite Storage       │
└───────────────────────────┘
```

This structure keeps the graphical interface separate from task-management and database operations.

---

## 🔐 Data & Privacy

TaskFlow is designed as a local desktop application.

* No account required
* No cloud database required
* No external API required
* Tasks are stored locally
* No internet connection required for core functionality

---

## 📸 Screenshots

Add screenshots of the application here after running it.

Recommended screenshots:

```text
screenshots/
├── dashboard.png
├── add-task.png
├── edit-task.png
└── filters.png
```

Example Markdown:

```markdown
![TaskFlow Dashboard](screenshots/dashboard.png)
```

---

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
customtkinter
```

Tkinter and SQLite are included with standard Python installations in typical Python distributions.

---

## 🐛 Troubleshooting

### `ModuleNotFoundError: No module named 'customtkinter'`

Run:

```bash
pip install customtkinter
```

---

### PowerShell Virtual Environment Error

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then:

```powershell
.venv\Scripts\Activate.ps1
```

---

### Application Does Not Start

Make sure you are running the command from the project directory:

```bash
python main.py
```

You can verify your Python version:

```bash
python --version
```

Python 3.9+ is recommended.

---

## 🚧 Future Improvements

Possible future enhancements include:

* [ ] Task categories
* [ ] Task sorting
* [ ] Calendar-based task view
* [ ] Recurring tasks
* [ ] Desktop notifications
* [ ] Drag-and-drop task ordering
* [ ] Export tasks to CSV
* [ ] Import tasks from CSV
* [ ] Task completion progress
* [ ] Dark/light theme persistence
* [ ] Backup and restore database
* [ ] User authentication
* [ ] Multi-user support

---

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

* Python GUI development
* Object-Oriented Programming
* SQLite database integration
* CRUD operations
* Event-driven programming
* Form validation
* Search and filtering
* Application state management
* Modular Python development
* Desktop application UI design

---

## 👩‍💻 Developer

**Janavi**

Developed as part of the **CodSoft Python Programming Internship – Task 1**.

---

## 📄 License

This project is available under the **MIT License**.

See the `LICENSE` file for more information.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

```text
TaskFlow
A simple, modern and productive way to manage your daily tasks.
```
