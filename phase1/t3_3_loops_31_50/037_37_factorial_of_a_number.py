"""#37 Factorial of a Number (Easy)

Multiply `ans = 1` by every integer from `1` to `n`. Note: `0! = 1`.
"""

n = int(input())
ans = 1
for i in range(1,n+1):
    ans*=i
print(ans)
