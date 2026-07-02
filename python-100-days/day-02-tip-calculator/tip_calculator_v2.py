# print("Welcome to the rollercoaster!")
# height = int(input("What is your height in cm? "))

print("Welcome to the tip calculator")
bill = float(input("What was the total bill?\n"))
people = int(input("How many people?\n"))
tip = int(input("What percentage tip would you like to give? 10, 12, 15\n"))
billWithTip = tip / 100 + bill
total = billWithTip/people
totalperperson = billWithTip/people
print(f"total bill with tip = {billWithTip}")
print(f"your tip per person is ${round(total,2)}")
print(f"you total per person is ${round(totalperperson,2)}")