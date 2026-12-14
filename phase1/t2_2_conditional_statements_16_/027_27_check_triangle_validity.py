"""#27 Check Triangle Validity (Easy)

Triangle Inequality: sum of any two sides must be strictly greater than the third (`a+b>c and b+c>a and a+c>b`).
"""

a = int(input())
b = int(input())
c = int(input())
if a+b>c and a+c>b and b+c>a:
    print("Valid")
else:
    print("Invalid")
