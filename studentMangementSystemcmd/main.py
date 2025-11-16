# student_result_system/main.py

import database
import utils
from student import Student


def find_student_by_roll(students_list, roll):
    """Helper function to find a student by roll number."""
    for student in students_list:
        if student.roll == roll:
            return student
    return None


def add_student(students_list):
    """Handles the logic for adding a new student."""
    utils.clear_screen()
    print("--- Add New Student ---")

    # Get validated inputs
    roll = utils.get_validated_input("Enter Roll Number: ", int, "Roll must be an integer.")

    # --- Validation Logic ---
    if find_student_by_roll(students_list, roll):
        print("\nError: A student with this roll number already exists.")
        return

    name = utils.get_validated_input("Enter Name: ")
    student_class = utils.get_validated_input("Enter Class (e.g., '10A'): ")
    subject = utils.get_validated_input("Enter Subject: ")
    marks = utils.get_validated_input("Enter Marks: ", int, "Marks must be an integer.")

    # --- Create and Save ---
    new_student = Student(roll, name, student_class, subject, marks)
    students_list.append(new_student)
    database.save_data(students_list)
    print(f"\nSuccess: Student '{name}' added.")


def view_all_students(students_list):
    """Displays all student records in a tabular format."""
    utils.clear_screen()
    print("--- View All Students ---")

    if not students_list:
        print("No student records found.")
        return

    utils.format_student_header()
    for student in students_list:
        utils.format_student(student)


def update_student_marks(students_list):
    """Handles the logic for updating a student's marks."""
    utils.clear_screen()
    print("--- Update Student Marks ---")

    roll = utils.get_validated_input("Enter Roll Number to update: ", int)
    student = find_student_by_roll(students_list, roll)

    if not student:
        print(f"\nError: Student with roll number {roll} not found.")
        return

    utils.format_student_header()
    utils.format_student(student)

    print(f"\nCurrent Marks for {student.name}: {student.marks}")
    new_marks = utils.get_validated_input("Enter New Marks: ", int, "Marks must be an integer.")

    student.marks = new_marks
    database.save_data(students_list)
    print(f"\nSuccess: Marks updated for {student.name}.")


def delete_student(students_list):
    """Handles the logic for deleting a student."""
    utils.clear_screen()
    print("--- Delete Student ---")

    roll = utils.get_validated_input("Enter Roll Number to delete: ", int)
    student = find_student_by_roll(students_list, roll)

    if not student:
        print(f"\nError: Student with roll number {roll} not found.")
        return

    utils.format_student_header()
    utils.format_student(student)

    confirm = input(f"\nAre you sure you want to delete {student.name} (roll {roll})? (y/n): ").lower()

    if confirm == 'y':
        students_list.remove(student)
        database.save_data(students_list)
        print(f"\nSuccess: Student {student.name} has been deleted.")
    else:
        print("\nDeletion cancelled.")


def search_student(students_list):
    """Handles the logic for searching for a student."""
    utils.clear_screen()
    print("--- Search Student ---")

    choice = input("Search by (1) Roll Number or (2) Name? ")

    if choice == '1':
        roll = utils.get_validated_input("Enter Roll Number: ", int)
        student = find_student_by_roll(students_list, roll)
        if student:
            utils.format_student_header()
            utils.format_student(student)
        else:
            print(f"\nNo student found with roll number {roll}.")

    elif choice == '2':
        name_query = input("Enter Name to search: ").lower()
        results = [s for s in students_list if name_query in s.name.lower()]

        if results:
            utils.format_student_header()
            for student in results:
                utils.format_student(student)
        else:
            print(f"\nNo students found matching the name '{name_query}'.")
    else:
        print("\nInvalid choice.")


def view_statistics(students_list):
    """Calculates and displays class statistics."""
    utils.clear_screen()
    print("--- Class Statistics ---")

    if not students_list:
        print("No student data available to calculate statistics.")
        return

    total_students = len(students_list)
    marks_list = [s.marks for s in students_list]

    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    # Find all students who achieved the highest/lowest marks
    top_performers = [s.name for s in students_list if s.marks == highest_marks]
    lowest_performers = [s.name for s in students_list if s.marks == lowest_marks]

    print(f"Total Students:   {total_students}")
    print(f"Average Marks:    {average_marks:.2f}")
    print(f"Highest Marks:    {highest_marks} (Scored by: {', '.join(top_performers)})")
    print(f"Lowest Marks:     {lowest_marks} (Scored by: {', '.join(lowest_performers)})")


def main():
    """Main application loop."""
    # Load data from the file when the application starts
    students_list = database.load_data()

    while True:
        utils.clear_screen()
        utils.display_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            add_student(students_list)
        elif choice == '2':
            view_all_students(students_list)
        elif choice == '3':
            update_student_marks(students_list)
        elif choice == '4':
            delete_student(students_list)
        elif choice == '5':
            search_student(students_list)
        elif choice == '6':
            view_statistics(students_list)
        elif choice == '7':
            print("\nExiting program. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 7.")

        # Pause the screen so the user can read the output
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()