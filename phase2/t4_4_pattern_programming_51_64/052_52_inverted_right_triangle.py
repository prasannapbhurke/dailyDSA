"""#52 Inverted Right Triangle (Beginner)

Outer loop counts down from `n` to `1`: `range(n, 0, -1)`.
"""

n = int(input())
for i in range(n,0,-1):
    print("*"*i)
