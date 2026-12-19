"""#57 Number Triangle (Beginner)

Row `i` prints numbers `1` through `i` separated by spaces.
"""

n = int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
