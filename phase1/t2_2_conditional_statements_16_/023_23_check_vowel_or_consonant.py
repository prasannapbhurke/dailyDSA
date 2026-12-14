"""#23 Check Vowel or Consonant (Beginner)

Convert to lowercase with `.lower()` and check `if ch in 'aeiou':`.
"""

ch = input().strip().lower()
if ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")
