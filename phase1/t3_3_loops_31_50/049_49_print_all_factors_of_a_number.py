"""#49 Print All Factors of a Number (Easy)

Loop `i` from `1` to `n`: if `n % i == 0`, then `i` is a factor.
"""

n = int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i, end=" ")
