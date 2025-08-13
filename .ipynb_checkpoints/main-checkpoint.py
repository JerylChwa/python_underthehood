"""
Pyhthon uses a reference count for memory management.
Objects created in Python have a reference count variable that keeps track number of references pointing to the variable.
When count reaches 0, memory occupied by object is released.
"""
import sys

a = []
b = a 
print(sys.getrefcount(a))

