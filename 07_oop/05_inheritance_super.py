"""
OOP - Inheritance with super()
----------------------------------
When a subclass defines its own __init__, it OVERRIDES the parent's
__init__ - the parent's version won't run automatically anymore.
super() lets the subclass explicitly call the parent's version too,
so you get the parent's setup AND your own extra logic.

There are two common ways to call a parent's method explicitly:
1. super().method_name()          <- the standard, recommended way
2. ParentClassName.method_name(self)  <- also works, but less common
"""


class citizen:
    def __init__(self):
        self.First_name = "Krishna"
        self.Last_name = "Shetty"

    def FullName(self):
        print(f"{self.First_name}  {self.Last_name}")


# --- Approach 1: using super() for both the constructor and a method ---
class student(citizen):
    def __init__(self):
        super().__init__()   # runs citizen's __init__ first, so First_name/Last_name get set
        super().FullName()   # calls citizen's FullName() method


Student_obj = student()
print()


# --- Approach 2: calling the parent class method directly by name ---
class student2(citizen):
    def __init__(self):
        super().__init__()
        citizen.FullName(self)  # equivalent to super().FullName(), just written differently


Student_obj = student2()
print()
