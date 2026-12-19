"""#83 Find Second Smallest Element (Medium)

Mirror of #82 using `float('inf')` and `<`.
"""

nums = [int(x) for x in input().split()]
n= set(nums)
n=sorted(n)
print(n[1])
