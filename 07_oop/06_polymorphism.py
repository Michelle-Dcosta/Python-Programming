"""
OOP - Polymorphism
---------------------
Polymorphism means "many forms" - the same function or method name
can behave differently depending on what it's used with.

Example 1: the built-in len() function works on strings, lists,
tuples, and dictionaries - but does something slightly different
internally for each type.

Example 2: a custom class where behavior changes based on the
argument passed to the constructor.
"""

# --- len() behaves differently depending on the data type ---
name = "ABC"
print(len(name))  # length of a string -> number of characters

list_data = [10, 20, 30, 40, 50]
print(len(list_data))  # length of a list -> number of elements

tuple_data = (10, 20, 30)
print(len(tuple_data))  # length of a tuple -> number of elements

dict_data = {"name": "ABC", "USN": "123456"}
print(len(dict_data))  # length of a dictionary -> number of key-value pairs
print()


# --- A class where the constructor decides which behavior to use ---
class Movement:
    def __init__(self, animal):
        if animal == "cat":
            print(self.cat())
        elif animal == "snake":
            print(self.snake())
        elif animal == "kangaroo":
            print(self.kangaroo())

    def cat(self):
        return "walk"

    def snake(self):
        return "crawl"

    def kangaroo(self):
        return "jump"


p = Movement("kangaroo")  # prints "jump"
print()
