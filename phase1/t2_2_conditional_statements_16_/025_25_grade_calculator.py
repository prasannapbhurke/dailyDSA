"""#25 Grade Calculator (Easy)

`elif` checks ranges from highest to lowest: >=90 A, >=80 B, >=70 C, >=60 D, else F.
"""

marks = int(input())
if marks>=90:
    print("A")
elif marks>=80:
    print("B")
elif marks>=70:
    print("C")
elif marks>=60:
    print("D")
else:
    print("F")
