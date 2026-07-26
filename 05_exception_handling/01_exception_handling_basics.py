"""
Day 4 - Exception Handling
----------------------------
try/except lets your program handle errors gracefully instead of
crashing. 'finally' always runs, whether or not an error happened -
useful for cleanup code like closing a database connection.
"""

print("This is before Exception")
a = 1
b = 0
try:
    x = a / b
except Exception as e:
    print(e)  # "division by zero"
print("This is after Exception")
print()

# --- Catching a specific exception type (more precise than the generic Exception) ---
a = 1
b = 0
try:
    x = a / b
except ZeroDivisionError as e:
    print(e)
print()

# --- A TypeError: you can't add a string and a float directly ---
a = "The Value Is"
b = 2.5
try:
    x = a + b
except Exception as e:
    print(e)
print()

a = "The Value Is"
b = 0
try:
    x = a + b
except TypeError as e:
    print(e)
print()

# --- NameError: using a variable/name that was never defined ---
a = "The Value Is"
b = 0
try:
    print(exception)  # 'exception' does not exist
except Exception as e:
    print("name Error")
print()

# --- 'finally' always runs, even if there's no exception ---
try:
    pass
    # Imagine a database connection is opened here
except Exception as e:
    print("name Error")
finally:
    # This always executes - great for cleanup, like closing a connection
    pass
print()
