"""#40 Reverse a Number (Easy)

Build `rev = rev * 10 + (n % 10)` while `n > 0` and `n //= 10`.
"""

n = int(input())
rev = 0
while n>0:
    digit = n % 10
    rev = rev *10 + digit
    n//=10
print(rev)
