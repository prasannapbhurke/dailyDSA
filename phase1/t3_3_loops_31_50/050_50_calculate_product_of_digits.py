"""#50 Calculate Product of Digits (Easy)

Just like Sum of Digits, but start `prod = 1` and multiply `prod *= n % 10`.
"""

n = int(input())
prod = 1
while n>0:
    digit= n%10
    prod*=digit
    n//=10
print(prod)
