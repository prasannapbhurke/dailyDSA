"""#33 Print Even Numbers up to N (Beginner)

`range(2, n + 1, 2)` steps by 2 starting from 2.
"""

n = int(input())
for i in range(2, n+1 ,2):
    print(i, end=" ")
