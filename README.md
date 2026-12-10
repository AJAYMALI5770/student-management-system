# Student Management System

A command-line student records manager built with Python and SQLite. It lets you maintain student details and review class or marks results from an interactive menu.

## Features

- Add students with a unique roll number, name, class, optional phone number, and marks.
- List all students, or search by name or class.
- Update or delete a student's record.
- View the top three students by marks for a class or across all classes.
- Validate roll numbers and marks before saving.
- Store records locally in SQLite; no third-party packages are required.

## Requirements

- Python 3

## Run

From the project directory, run:

```bash
python main.py
```

On Windows, you can also use:

```powershell
py main.py
```

Use the numbered menu to choose an operation. Select **7. Exit** to close the application.

## Data storage

On first run, the application creates `data/students.db` and initializes the students table automatically. The database is local to your machine and is ignored by Git so student records are not included when you publish the source code. Back up this file separately if you need to preserve your records.

## Project structure

```text
.
├── main.py                 # Menu and application entry point
├── database/
│   └── db.py               # SQLite connection and table initialization
├── students/
│   └── operations.py       # Student record operations and reports
├── utils/
│   └── inputs.py           # Input and value validation
└── data/                   # Local SQLite database (ignored by Git)
```
