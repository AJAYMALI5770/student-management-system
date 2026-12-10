from database.db import db
from utils.inputs import ask_text, ask_number, ask_roll


def find(roll):
    return db.execute("SELECT * FROM students WHERE roll = ?", (roll,)).fetchone()


def show(rows):
    if not rows:
        print("No students found.")
        return
    print(f"\n{'Roll':<8}{'Name':<25}{'Class':<10}{'Phone':<15}{'Marks'}")
    print("-" * 63)
    for roll, name, cls, phone, marks in rows:
        print(f"{roll:<8}{name:<25}{cls:<10}{phone:<15}{marks}")


def add_student():
    roll = ask_roll()
    if find(roll):
        print("That roll number already exists.")
        return
    row = (roll,
           ask_text("Name: "),
           ask_text("Class: "),
           ask_text("Phone (optional): ", ""),
           ask_number("Marks %: ", float, 0, 100))
    with db:
        db.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?)", row)
    print("Student added.")


def view_students():
    show(db.execute("SELECT * FROM students ORDER BY roll").fetchall())


def search_students():
    term = f"%{ask_text('Search name or class: ')}%"
    show(db.execute("SELECT * FROM students WHERE name LIKE ? OR class LIKE ?",
                    (term, term)).fetchall())


def update_student():
    row = find(ask_roll())
    if not row:
        print("Student not found.")
        return
    roll, name, cls, phone, marks = row
    print("Press Enter to keep the current value.")
    name = ask_text(f"Name [{name}]: ", name)
    cls = ask_text(f"Class [{cls}]: ", cls)
    phone = ask_text(f"Phone [{phone}]: ", phone)
    marks = ask_number(f"Marks % [{marks}]: ", float, 0, 100, marks)
    with db:
        db.execute("UPDATE students SET name=?, class=?, phone=?, marks=? WHERE roll=?",
                   (name, cls, phone, marks, roll))
    print("Student updated.")


def delete_student():
    row = find(ask_roll())
    if not row:
        print("Student not found.")
        return
    if input(f"Delete {row[1]}? (y/n): ").strip().lower() == "y":
        with db:
            db.execute("DELETE FROM students WHERE roll = ?", (row[0],))
        print("Student deleted.")


def topper_list():
    cls = ask_text("Class (press Enter for all): ", "")
    show(db.execute("""SELECT * FROM students
                       WHERE ? = '' OR class = ?
                       ORDER BY marks DESC LIMIT 3""", (cls, cls)).fetchall())
