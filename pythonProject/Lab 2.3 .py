# Taking the monthly consumption as input and initialize a bill variable

units = int(input())
bill = 0

# Check which usage category and calculating the electricity bill

if units <= 60:
    if units <= 30:
        bill += 400 + units * 30  # """fixed value is 400"""

    else:
        bill += 1450 + (units - 30) * 37  # """fixed value is 550+30*30"""
else:
    bill += 2520  # """in this case units always greater than 60 therefore the first 60 units cost is the minimum bill"""
    if units <= 90:
        bill += 650 + (units - 60) * 42  # """fixed value is 650"""



    elif units <= 180:
        bill += 2760 + (units - 90) * 50

    else:
        bill += 7760 + (units - 180) * 75  # """fixed value is 2000 + 42*30 + 50*90"""

# returning the electricity bill
print(bill)