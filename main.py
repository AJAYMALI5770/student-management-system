from database.db import db
from students.operations import (add_student, view_students, search_students,
                                 update_student, delete_student,
                                 topper_list)


def main():
    actions = {"1": add_student, "2": view_students, "3": search_students,
               "4": update_student, "5": delete_student,
               "6": topper_list}
    while True:
        print("\n=== Student Management System ===")
        print("1. Add\n2. View all\n3. Search\n4. Update\n5. Delete\n6. Topper list\n7. Exit")
        choice = input("Choose: ").strip()
        if choice == "7":
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Invalid choice.")
    db.close()


if __name__ == "__main__":
    main()
