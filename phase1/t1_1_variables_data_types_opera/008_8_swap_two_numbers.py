"""#8 Swap Two Numbers (Beginner)

To swap `a` and `b` using a temporary variable: `temp = a; a = b; b = temp`. Python also supports `a, b = b, a`.
"""

a = int(input())
b = int(input())
a,b= b,a
# Swap a and b
print(a, b)
