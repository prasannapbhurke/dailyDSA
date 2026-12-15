"""#44 Print Prime Numbers in a Range (Medium)

Nested loop: outer loop iterates `num` from `start` to `end`; inner loop checks if `num` is prime.
"""

start = int(input())
end = int(input())
for i in range(max(2,start),end+1):
    for j in range(2,int(i**0.5)+1):
        if i%j==0:
            break
    else:
        print(i,end=" ")
