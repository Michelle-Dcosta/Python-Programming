"""
OOP - Classes and Objects Basics
-----------------------------------
A class is a blueprint for creating objects. 'self' refers to the
specific object the method is being called on, which is how each
object keeps track of its own data.

Key terms used below:
- Member Variable (a.k.a. class attribute): defined directly inside
  the class body, shared by all objects (e.g. Profile_ID).
- Constructor (__init__): runs automatically when an object is
  created, usually used to set up initial values.
- Member Function (a.k.a. instance attribute set via self.x): created
  inside a method using self.x = ..., unique to each object.
"""


class FaceBookPost:
    Profile_ID = 10  # Member Variable - shared by every object of this class

    def __init__(self, para):
        print(f"Constructor Executed: {para}")

    def like(self):
        self.x = 10  # creates an attribute unique to this object
        print("I liked the pic")

    def comment(self, comment):
        print(f"comment:{comment}, x:{self.x}")


fbobj = FaceBookPost(123456)  # creating an object calls __init__ automatically
fbobj.like()                   # this must run before comment(), since it creates self.x
fbobj.comment("The pic is nice")
print(fbobj.Profile_ID)        # accessing the shared class variable
print()
