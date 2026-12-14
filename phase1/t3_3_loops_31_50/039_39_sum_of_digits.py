"""#39 Sum of Digits (Easy)

`n % 10` extracts the last digit; `n //= 10` removes it.
"""

n = int(input())
total = 0
while n>0:
    digit = n%10
    total+=digit
    n//=10
print(total)
