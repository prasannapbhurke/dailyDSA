"""#30 Simple Calculator Using Conditions (Easy)

Read two numbers and an operator string (`+`, `-`, `*`, `/`) and branch with `if/elif`.
"""

a = int(input())
b = int(input())
op = input().strip()
if op=="+":
    print(a+b)
elif op=="-":
    print(a-b)
elif op=="*":
    print(a*b)
elif op=="/":
    if b ==0:
        print("Error")
    else:
        print(a//b)
