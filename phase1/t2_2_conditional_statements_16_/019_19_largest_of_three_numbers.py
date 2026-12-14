"""#19 Largest of Three Numbers (Easy)

Use `>=` with `and` (`a >= b and a >= c`) so ties are handled cleanly!
"""

a = int(input())
b = int(input())
c = int(input())
if a>=b and a>=c:
    print(a)
elif b>=a and b>=c:
    print(b)
    
else: 
    print(c)
