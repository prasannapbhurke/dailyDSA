"""#32 Print Numbers from N to 1 (Beginner)

`range(n, 0, -1)` counts backwards by `-1` down to `1`.
"""

n = int(input())
for i in range(n,0,-1):
    print (i, end=" ")
