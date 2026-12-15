"""#46 Find GCD (Medium)

Euclidean algorithm: while `b != 0`: `a, b = b, a % b`. When `b == 0`, `a` is the GCD!
"""

a = int(input())
b = int(input())
while b!=0:
    a,b=b,a%b
print(a)
