"""#43 Check Prime Number (Easy)

A prime > 1 has no divisors from `2` up to `int(n ** 0.5)`. Use `break` as soon as a divisor is found.
"""

n = int(input())
if n<=1:
        print("Not Prime")
else:
    for i in range(2,int(n**0.5)+1):    
        if n % i==0:
            print("Not Prime")
            break
    else:
        print("Prime")
