"""#75 Menu-Driven Calculator Using Functions (Easy)

Write separate functions `add`, `sub`, `mul`, `div` and dispatch to them based on the choice `1..4`.
"""

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a // b if b != 0 else "Error"

choice = int(input())
a = int(input())
b = int(input())
# Call the right function
if choice ==1:
    print(add(a,b))
elif choice ==2:
    print(sub(a,b))
elif choice ==3:
    print(mul(a,b))
elif choice ==4:
    print(div(a,b))
