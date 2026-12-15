"""#67 Function to Find Maximum of Three Numbers (Easy)

Pass three parameters `def max_of_three(a, b, c):` and return the largest.
"""

def max_of_three(a, b, c):
    if a>=b and a>c:
        return a
    elif b>=a and b>c:
        return b
    else:
        return c
    pass

a = int(input())
b = int(input())
c = int(input())
print(max_of_three(a, b, c))
