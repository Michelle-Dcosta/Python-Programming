"""
Day 2 - Variable-Length Arguments and Lambda Functions
--------------------------------------------------------
*args lets a function accept any number of positional arguments,
collected into a tuple. A lambda is a small, unnamed function
written in a single line - handy for short, throwaway logic.
"""


def mean(*args):
    """Accepts any number of numbers and returns their average and sum."""
    n = len(args)
    s = 0
    for i in range(n):
        s += args[i]
    avg = s / n
    return avg, s


avg, s = mean(1, 3, 7, 11, 13, 17)
print(f"average:{avg} and sum : {s}")

# --- Lambda function: a quick one-line function for the area of a circle ---
area = lambda r: 3.14 * (r ** 2)
print("area:", area(10))
