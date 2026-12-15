"""#47 Find LCM (Medium)

`LCM(a, b) = (a * b) // GCD(a, b)`.
"""

a = int(input())
b = int(input())
x, y = a, b
while y != 0:
    x, y = y, x % y
print((a * b) // x)
