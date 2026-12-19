"""#82 Find Second Largest Element (Medium)

Track two variables `first` and `second` (initialized to `-inf`). If `x > first`: `second = first; first = x`. Else if `first > x > second`: `second = x`.
"""

nums = [int(x) for x in input().split()]
n = set(nums)
n=sorted(n)
print(n[-2])
