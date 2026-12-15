"""#69 Function to Check Prime Number (Easy)

Returning `False` immediately inside a loop acts like an early `break` + answer!
"""

def is_prime(n):
    if n<=1:
        return False
    else:
        for i in range(2,int(n**0.5)+1):
            if n%i==0:
                return False
        return True
            
    pass

n = int(input())
print("Prime" if is_prime(n) else "Not Prime")
