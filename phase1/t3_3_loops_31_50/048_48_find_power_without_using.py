"""#48 Find Power Without Using ** (Easy)

Multiply `ans = 1` by `base` exactly `exp` times in a `for` loop.
"""

base = int(input())
exp = int(input())
ans = 1
for i in range(exp):
    ans=ans*base
print(ans)
