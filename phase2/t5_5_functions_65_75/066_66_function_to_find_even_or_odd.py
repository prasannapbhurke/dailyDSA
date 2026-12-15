"""#66 Function to Find Even or Odd (Beginner)

Functions can return strings like `'Even'` or `'Odd'`.
"""

def check_even_odd(n):
    if n%2==0:
        return "Even"
    return "Odd"
    pass

n = int(input())
print(check_even_odd(n))
