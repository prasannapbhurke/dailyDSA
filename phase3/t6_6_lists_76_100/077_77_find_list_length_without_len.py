"""#77 Find List Length (Without len) (Beginner)

Before using `len(nums)`, practice traversing a list with `for x in nums:` and counting items.
"""

nums = list(map(int,input().split()))
count = 0
# Loop over nums and increment count
for i in nums:
    count+=1
print (count)
