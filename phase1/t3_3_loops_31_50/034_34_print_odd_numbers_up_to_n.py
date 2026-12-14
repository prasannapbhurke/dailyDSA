"""#34 Print Odd Numbers up to N (Beginner)

`range(1, n + 1, 2)` steps by 2 starting from 1.
"""

n = int(input())
for i in range(1,n+1,2):
    print(i, end=" ")
