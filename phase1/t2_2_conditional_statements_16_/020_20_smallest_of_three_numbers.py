"""#20 Smallest of Three Numbers (Easy)

Same pattern as largest, just flip `>=` to `<=`!
"""

a = int(input())
b = int(input())
c = int(input())
if a<=b and a<=c:
    print(a)
elif b<=a and b<=c:
    print(b)
    
else: 
    print(c)
