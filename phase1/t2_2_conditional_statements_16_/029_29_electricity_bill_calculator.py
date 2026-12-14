"""#29 Electricity Bill Calculator (Medium)

Slab pricing: first 100 units @ ₹5/unit, next 100 units (101-200) @ ₹7/unit, above 200 @ ₹10/unit.
"""

units = int(input())
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10
print(bill)
