"""
Day 1/2 - Loops and Pattern Printing
-------------------------------------
range(start, stop, step) generates a sequence of numbers.
These examples use nested loops to build simple patterns,
which is a classic way to practice loop logic.
"""

# --- Counting backwards from 7 to 0 ---
for i in range(7, -1, -1):
    print(f"{i}")

# --- Simple star pattern: 4 rows of 5 stars ---
for i in range(4):
    for j in range(5):
        print("*", end="")
    print()  # move to the next line after each row

# --- Increasing star pattern (triangle) ---
for i in range(7):
    for j in range(i):
        print("*", end="")
    print()

# --- Checkerboard pattern using (row + col) % 2 ---
for i in range(4):
    for j in range(4):
        if (i + j) % 2 == 0:
            print("x", end="")
        else:
            print("o", end="")
    print()
print()

# --- Same checkerboard pattern, written with nested if-else instead ---
for i in range(4):
    for j in range(4):
        if (i) % 2 == 0:
            if (j) % 2 == 0:
                print("x", end="")
            else:
                print("o", end="")
        else:
            if (j) % 2 == 0:
                print("o", end="")
            else:
                print("x", end="")
    print()

# --- Caesar cipher style shift: shift each letter back by 1 in the alphabet ---
st = "SBIVM"
print("name:", end="")
for ch in st:
    print(chr((ord(ch)) - 1), end="")
print()
