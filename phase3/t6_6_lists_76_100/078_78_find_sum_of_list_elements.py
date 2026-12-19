"""#78 Find Sum of List Elements (Beginner)

`[int(x) for x in input().split()]` converts a line of space-separated numbers into a list of ints. Then loop and add each element to `total`.
"""

nums = [int(x) for x in input().split()]
total = 0
for i in nums:
    total += i
print(total)
