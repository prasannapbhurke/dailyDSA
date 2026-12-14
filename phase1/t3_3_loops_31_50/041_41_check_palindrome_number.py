"""#41 Check Palindrome Number (Easy)

Save `original = n`, reverse `n` into `rev`, then check `original == rev`.
"""

n = int(input())
original = n
rev = 0
while n>0:
    digit = n%10
    rev = rev * 10 + digit
    n //= 10
if rev == original:
    print("Palindrome")
else:
    print("Not Palindrome")
