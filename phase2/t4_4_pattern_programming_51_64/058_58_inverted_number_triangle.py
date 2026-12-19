"""#58 Inverted Number Triangle (Beginner)

Outer loop counts `i` from `n` down to `1`; inner loop prints `1..i`.
"""

n = int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
