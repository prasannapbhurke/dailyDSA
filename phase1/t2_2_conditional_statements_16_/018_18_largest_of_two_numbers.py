"""#18 Largest of Two Numbers (Beginner)

Compare `a > b`, `elif b > a`, `else` equal.
"""

a = int(input())
b = int(input())
if a>b:
    print(a)
elif b>a:
    print(b)
else:
    print("Equal")
