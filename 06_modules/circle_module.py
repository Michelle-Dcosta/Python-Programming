"""
Day - Custom Modules
----------------------
Any .py file can be imported as a "module" in another file. This file
defines a Circle class with methods to compute area and circumference,
and creates one ready-to-use instance of it at the bottom (a common
pattern for small utility modules).
"""


class Circle:
    def __init__(self):
        self.pie = 3.14  # approximation of pi

    def area_of_circle(self, r):
        return self.pie * (r ** 2)

    def circumferance_of_circle(self, r):
        return 2 * self.pie * r


# Create one shared Circle object so other files can just call
# Circle.area_of_circle(...) after importing it, without having to
# construct their own instance first.
Circle = Circle()
