"""#22 Check Divisibility by 5 and 11 (Beginner)

Use `and` to require both `n % 5 == 0` and `n % 11 == 0`.
"""

n = int(input())
if n%5==0 and n%11==0:
    print("Yes")
else:
    print("No")
