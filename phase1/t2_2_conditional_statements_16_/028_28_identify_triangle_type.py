"""#28 Identify Triangle Type (Easy)

All 3 sides equal -> `Equilateral`; any 2 equal -> `Isosceles`; all different -> `Scalene`.
"""

a = int(input())
b = int(input())
c = int(input())
if a==b==c:
    print("Equilateral")
elif a==b or b==c or a==c:
    print("Isosceles")
else:
    print("Scalene")
