"""#56 Hollow Square Pattern (Easy)

First row (`i==0`), last row (`i==n-1`), first col (`j==0`), and last col (`j==n-1`) print `*`; interior prints `' '`.
"""

n = int(input())
for i in range(1,n+1):
    if i==1 or i==n:
        print("*"*n)
    else:
        print("*"+" "*(n-2)+"*")
