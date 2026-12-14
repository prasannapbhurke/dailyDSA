"""#21 Check Leap Year (Easy)

A year is a leap year if `(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)`.
"""

year = int(input())
if (year%4==0 and year%100 !=0)or (year%400==0):
    print("Leap")
else:
    print("Not Leap")
