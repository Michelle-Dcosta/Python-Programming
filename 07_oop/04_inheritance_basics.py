"""
OOP - Inheritance Basics
---------------------------
Inheritance lets a class (the "child"/"subclass") reuse the
attributes and methods of another class (the "parent"/"superclass"),
without rewriting that code.

Below, 'student' inherits everything from 'citizen' just by writing
'class student(citizen):'. Since 'student' has no code of its own
(just 'pass'), it behaves exactly like a 'citizen'.
"""


class citizen:
    def __init__(self):
        self.First_name = "Krishna"
        self.Last_name = "Shetty"

    def FullName(self):
        print(f"{self.First_name}  {self.Last_name}")


class student(citizen):
    pass  # 'pass' means "do nothing extra" - student inherits everything as-is


Student_obj = student()
Student_obj.FullName()  # this method comes entirely from the citizen class
print()
