"""#74 Function to Calculate Nth Fibonacci (Easy)

Return the `n`-th Fibonacci number (0-indexed: `fib(0)=0, fib(1)=1, fib(6)=8`).
"""

def fib(n):
    if n<=1:
        return n
    a,b = 0,1
    for i in range(2,n+1):
        a,b=b,a+b
    return b
    pass

n = int(input())
print(fib(n))
