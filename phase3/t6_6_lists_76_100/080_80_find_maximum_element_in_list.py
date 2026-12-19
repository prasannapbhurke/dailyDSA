"""#80 Find Maximum Element in List (Easy)

Start with `best = nums[0]` (NOT `0`, because all numbers might be negative!) and update whenever `x > best`.
"""

nums = [int(x) for x in input().split()]
best = nums[0]
for i in nums:
    if i>best:
        best=i
print(best)
