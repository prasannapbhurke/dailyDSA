"""#71 Function to Check Palindrome (Easy)

Notice how functions compose! `is_palindrome(n)` can compare `n == reverse_num(n)`.
"""

def is_palindrome(n):
    s= str(n)
    return s==s[::-1]


n = int(input())
print("Palindrome" if is_palindrome(n) else "Not Palindrome")
