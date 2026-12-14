"""#35 Sum of First N Numbers (Beginner)

Keep an accumulator `total = 0` and add `i` in each iteration.
"""

n = int(input())
total = 0
for i in range(1,n+1):
    total+=i
print(total, end=" ")
