"""#70 Function to Reverse a Number (Easy)

Return the reversed integer from `def reverse_num(n):`.
"""

def reverse_num(n):
    rev=0
    while n > 0:
        digit = n%10
        rev = rev *10 + digit
        n //= 10 
    return rev

n = int(input())
print(reverse_num(n))
