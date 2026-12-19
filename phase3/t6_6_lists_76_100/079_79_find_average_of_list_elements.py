"""#79 Find Average of List Elements (Beginner)

Average = `total / len(nums)`.
"""

nums = [int(x) for x in input().split()]
total=0
for i in nums:
    total+=i
print(total/len(nums))
