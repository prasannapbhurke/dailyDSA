"""#38 Count Digits in a Number (Easy)

Repeatedly divide `n //= 10` in a `while n > 0:` loop, incrementing `count` each step. Handle `n == 0` -> 1 digit.
"""

n = int(input())
if n==0:
    print(1)
else:
    count = 0
    while n>0:
        n//=10
        count+=1
    print(count)
