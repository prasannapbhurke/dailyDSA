"""#31 Print Numbers from 1 to N (Beginner)

`range(1, n + 1)` starts at 1 and stops BEFORE `n + 1` (so it includes `n`).
"""

n = int(input())
for i in range(1, n+1):
    print(i, end=" ")
