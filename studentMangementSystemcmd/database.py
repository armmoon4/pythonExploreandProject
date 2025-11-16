# student_result_system/database.py

import json
from student import Student  # Import the Student class blueprint

FILE_NAME = "students.json"

def save_data(students):

    try:
        # We use __dict__ to get the object's properties as a dictionary
        with open(FILE_NAME, "w") as f:
            json.dump([s.__dict__ for s in students], f, indent=4)
    except IOError as e:
        print(f"Error saving data: {e}")

def load_data():
    """
    Converts each dictionary from the JSON back into a Student object.
    """
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            # Use list comprehension and dictionary unpacking (**)
            # to create Student objects from the loaded data
            return [Student(**s) for s in data]
    except FileNotFoundError:
        # If the file doesn't exist, return an empty list
        return []
    except json.JSONDecodeError:
        # If the file is empty or corrupt, return an empty list
        return []
    except IOError as e:
        print(f"Error loading data: {e}")
        return []