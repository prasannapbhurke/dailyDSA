"""#72 Function to Calculate Power (Easy)

Functions can have default arguments like `def power(base, exp=2):`.
"""

def power(base, exp=2):
    res = 1
    for i in range(exp):
        res = res * base
    return res
    pass

base = int(input())
exp = int(input())
print(power(base, exp))
