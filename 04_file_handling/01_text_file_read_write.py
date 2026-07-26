"""
Day 4 - File Reading and Writing
----------------------------------
The 'with' statement automatically opens and closes the file for you,
which is safer than open()/close() done manually - the file always
gets closed properly, even if an error occurs inside the block.

Modes: "w" = write (overwrites the file), "a" = append (adds to the
end), "r" = read.
"""

# --- Writing to a file (creates/overwrites sample_text.txt) ---
with open("../data/sample_text.txt", "w") as file_handle:
    file_handle.write("Desire is Irrelevant, I am Machine")

# --- Appending more text without erasing what's already there ---
with open("../data/sample_text.txt", "a") as file_handle:
    file_handle.write("\nDesire is Irrelevant, I am Machine")

# --- Reading the file back ---
with open("../data/sample_text.txt", "r") as file_handle:
    data = file_handle.read()
    print(data)

# 'with' automatically closes the file once the block ends
print(file_handle.closed)  # True
