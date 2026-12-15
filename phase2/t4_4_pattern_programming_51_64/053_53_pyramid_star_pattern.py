"""#53 Pyramid Star Pattern (Easy)

Row `i` (1..n) needs `n - i` leading spaces and `2 * i - 1` stars.
"""

n = int(input())
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
