"""
Day 2 - Functions Basics
-------------------------
Functions let you package up reusable logic. These examples show:
- the 'global' keyword (modifying a variable outside the function)
- functions with parameters
- functions returning multiple values at once (as a tuple)
"""


def area():
    """Calculates area using a hard-coded radius, and creates a
    global variable 'p' so it can be used outside the function too."""
    r = 10
    global p
    p = 3.14
    return p * (r ** 2)


re = area()
print(p)  # 'p' is accessible here because 'global' made it so
print()


p = 3.14


def area(r):
    """A cleaner version: takes the radius as a parameter instead
    of hard-coding it, and reads 'p' from the outer/global scope."""
    return p * (r ** 2)


t = 10
re = area(t)
print(re)


def calculator(a, b):
    """Returns three results at once - Python packs them into a tuple,
    which can then be 'unpacked' into three separate variables."""
    x = a + b
    y = a * b
    z = a / b
    return x, y, z


i, j, k = calculator(10, 2)
print(i, j, k)
