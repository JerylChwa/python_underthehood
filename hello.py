import main

"""
When runnning hello.py, because it imports main.py, pycache will store the bytecode so that it does not have to 
recompile the next time it runs hello.py

But what if change main.py?

When we do import main
CPython first loooks in pycache, looks at the compiled bytecode, which contains header + bytecode itself
It first checks the header to check if
1. If the file still exists 
2. Has modification / time stamp changed -> if yes then it will recompile, otherwise no need to recompile
"""