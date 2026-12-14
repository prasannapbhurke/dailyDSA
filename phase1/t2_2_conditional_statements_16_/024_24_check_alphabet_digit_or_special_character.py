"""#24 Check Alphabet, Digit or Special Character (Easy)

Strings have built-in checks: `ch.isalpha()` and `ch.isdigit()`.
"""

ch = input().strip()
if ch.isalpha():
    print("Alphabet")
elif ch.isdigit():
    print("Digit")
else:
    print("Special")
