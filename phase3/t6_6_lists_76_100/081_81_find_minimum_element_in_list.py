"""#81 Find Minimum Element in List (Easy)

Start with `low = nums[0]` and update whenever `x < low`.
"""

nums = [int(x) for x in input().split()]
low = nums[0]
for i in nums:
    if low>i:
        low=i
print(low)
