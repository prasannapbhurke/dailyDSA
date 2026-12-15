"""#68 Function to Calculate Factorial (Easy)

Encapsulate the factorial loop inside `def factorial(n):`.
"""

def factorial(n):
    fact=1
    for i in range(2,n+1):
        fact *= i
    return fact
    pass

n = int(input())
print(factorial(n))
