# student_result_system/student.py

class Student:
    def __init__(self, roll, name, student_class, subject, marks):
        self.roll = roll
        self.name = name
        self.student_class = student_class
        self.subject = subject
        self.marks = marks

    def __repr__(self):
        return (f"Student(roll={self.roll}, name='{self.name}', "
                f"student_class='{self.student_class}', marks={self.marks})")