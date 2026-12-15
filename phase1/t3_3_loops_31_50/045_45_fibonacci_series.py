"""#45 Fibonacci Series (Easy)

Start with `a, b = 0, 1`. Repeat `n` times: print `a`, then update `a, b = b, a + b`.
"""

n = int(input())
a, b = 0, 1
for i in range(1,n+1):
    print(a, end=" ")
    a,b=b,a+b
