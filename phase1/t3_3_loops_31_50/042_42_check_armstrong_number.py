"""#42 Check Armstrong Number (Medium)

An Armstrong number equals the sum of its digits each raised to the power of the number of digits (e.g., `153 = 1^3 + 5^3 + 3^3`).
"""

n = int(input())
temp = n
total = 0
digits = len(str(n))

while n > 0:
    digit = n % 10
    total += digit ** digits
    n //= 10

if total == temp:
    print("Armstrong")
else:
    print("Not Armstrong")
