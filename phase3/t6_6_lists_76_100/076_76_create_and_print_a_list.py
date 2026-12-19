"""#76 Create and Print a List (Beginner)

A Python `list` holds ordered items inside square brackets `[]`. You can start with `nums = []` and use `nums.append(x)` inside a loop to add items one by one.
"""

n = int(input())
nums = []
# Loop n times, read an int, and append to nums
for i in range(n):
    num=int(input())
    nums.append(num)
print(*nums)
