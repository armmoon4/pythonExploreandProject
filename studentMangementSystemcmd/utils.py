# student_result_system/utils.py

import os

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_menu():
    """Prints the main menu to the console."""
    print("========== Student Result Management ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Student Marks")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. View Class Statistics")
    print("7. Exit")
    print("==============================================")

def get_validated_input(prompt, cast_type=str, error_msg="Invalid input. Please try again."):
    """
    Prompts the user for input and validates it against a type.
    """
    while True:
        try:
            value = cast_type(input(prompt))
            return value
        except ValueError:
            print(error_msg)

def format_student_header():
    """Prints a formatted header for the student list."""
    print(f"\n{'Roll':<6} | {'Name':<20} | {'Class':<8} | {'Subject':<15} | {'Marks':<5}")
    print("-" * 60)

def format_student(student):
    """Prints a formatted row for a single student."""
    print(f"{student.roll:<6} | {student.name:<20} | {student.student_class:<8} | {student.subject:<15} | {student.marks:<5}")