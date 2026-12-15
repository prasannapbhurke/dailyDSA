"""#73 Function to Find GCD (Medium)

Wrap the Euclidean algorithm in `def gcd(a, b):`.
"""

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a = int(input())
b = int(input())
print(gcd(a, b))
