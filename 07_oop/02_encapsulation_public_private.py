"""
OOP - Encapsulation (Public vs Private Attributes)
-----------------------------------------------------
Encapsulation means bundling data with the methods that operate on
it, and controlling access to that data from outside the class.

Python convention:
- self.attribute        -> public, accessible from anywhere
- self.__attribute      -> private (Python "name-mangles" it internally
                            to _ClassName__attribute), meant to be
                            accessed only from inside the class

Python doesn't truly *forbid* access to private attributes the way
some languages do - it just makes it inconvenient on purpose, as a
signal that "you probably shouldn't touch this directly".
"""


# --- Public attribute: freely accessible from outside the class ---
class FaceBookPost:
    Profile_ID = 10

    def __init__(self, para):
        self.pic_id = 12356  # public attribute
        print(f"Constructor Executed: {para}")


fbobj = FaceBookPost(123)
print(fbobj.pic_id)  # works fine - pic_id is public
print()


# --- Private attribute: name-mangled, not meant to be accessed directly ---
class FaceBookPostPrivate:
    Profile_ID = 10

    def __init__(self, para):
        self.__pic_id = 12356  # private attribute (double underscore prefix)
        print(f"Constructor Executed: {para}")

    def comment(self, comment):
        # Private attributes CAN be accessed from inside the class itself
        print(f"comment:{comment}, pic id:{self.__pic_id}")


fbobj = FaceBookPostPrivate(123)
# The next line would raise an AttributeError if uncommented, because
# __pic_id is private and Python renames it internally:
# print(fbobj.__pic_id)
fbobj.comment("The pic is nice")
print()
