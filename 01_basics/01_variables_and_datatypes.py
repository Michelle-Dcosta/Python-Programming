"""
Day 1 - Variables and Data Types
--------------------------------
Python does not require you to declare a variable's type - it figures
it out automatically based on the value you assign (this is called
"dynamic typing"). The type() function tells you what type a variable
currently holds.
"""

# --- Basic variables and their types ---
x = 10          # int
y = 10.5        # float
z = "sachin"    # str

print(" x :", type(x))
print(" y :", type(y))
print(" z :", type(z))

# --- Printing multiple values at once ---
a1 = 10
a2 = 20
a3 = "value :25"
print(a1, a2, a3)

# --- String concatenation ---
# You cannot directly add a string and a number with '+'.
# The number must first be converted to a string using str().
sentence = "The jersey number of Messi is :"
jersey_no = 10
op = sentence + str(jersey_no)
print(op)

# --- Converting strings to numbers ---
x = "10"
y = int(x)  # convert string "10" to the integer 10
print("value:", y, "type:", type(y))

x = "10.5"
print(int(float(x)))  # "10.5" -> 10.5 (float) -> 10 (int, decimal is dropped)

a1 = 10
a2 = 20
print(f"the value of x: {x} and y: {float(y)}")

# --- Swapping two variables (Python trick, no temp variable needed) ---
x = 1
y = 2
x, y = y, x
print(f"x y : {x}{y}")

# --- Characters ---
# Python does not have a separate "char" type - a single character
# is just a string of length 1.
ch = 'a'
print(type(ch))
