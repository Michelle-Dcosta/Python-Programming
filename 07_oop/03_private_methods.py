"""
OOP - Private Methods
------------------------
Just like attributes, methods can also be made private by prefixing
them with a double underscore (__). A private method is meant to be
used only inside the class - typically as an internal helper that
other methods rely on.
"""


class FaceBookPost:
    Profile_ID = 10

    def __init__(self, para):
        print(f"Constructor Executed: {para}")

    def like(self):
        self.__privateFn()   # calling the private helper from inside the class - OK
        self.__pic_id = 12356
        self.x = 10
        print("I liked the pic")

    def __privateFn(self):
        print("This is a Private Function")

    def comment(self, comment):
        print(f"comment:{comment}, pic id:{self.__pic_id}")


fbobj = FaceBookPost(123)
fbobj.like()
# The next line would fail if uncommented - private methods can't be
# called from outside the class:
# fbobj.__privateFn()
fbobj.comment("The pic is nice")
print()
