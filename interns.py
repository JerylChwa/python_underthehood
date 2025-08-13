# a = "hello"
# b = "hello"
# a is b returns True
# a == b returns True


# a = "ab"
# b = "a" + "b"
# a is b returns True
# a == b returns True

# a = "ab"
# b = "".join(["a", "b"])
# a is b returns False 
# a == b returns True


"""
The current implementation keeps an array of integer objects for all integers between -5 and 256. 
When you create an int in that range you actually just get back a reference to the existing object.

tldr interned range is between -5 and 256 
"""
# a = 256
# b = 256
# a is b returns True
# a == b returns True

# a = 257
# b = 257
# CPython’s compiler sees it at parse time and stores it in the co_consts tuple for that code object.
# When your code runs, Python reuses that pre-created object instead of making a new one.
# If the same literal appears multiple times in the same module/function, CPython may point them all to the same PyObject.
# This is why two 257 literals can be is-equal — they’re actually the same object created at compile time.

# def f():
#     return int("257")

# def g():
#     return int("257")

# f() is g() return False as 257 falls outside the interning range of -5 to 256
# If you construct from a string, Python must parse and allocate a new integer object, 
# so it’s a fresh PyObject with a different memory address.

def f():
    return int("256")
def g():
    return int("256")
# f() is g() returns True as 256 is within the interning range of -5 to 256


