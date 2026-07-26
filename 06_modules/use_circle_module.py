"""
Day - Using a Custom Module
------------------------------
Demonstrates importing the Circle class/object from circle_module.py
and using its methods.
"""

from circle_module import Circle

area = Circle.area_of_circle(15)
print(f"Area of circle: {area}")

cir = Circle.circumferance_of_circle(15)
print(f"Circumferance of circle: {cir}")
