"""#51 Right Triangle Star Pattern (Beginner)

Outer loop `i` (1..n) controls rows; row `i` has `i` stars (`'*' * i`).
"""

n = int(input())
for i in range(1,n+1):
    print("*" *i)
