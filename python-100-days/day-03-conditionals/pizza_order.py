print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
# Calculating the base bill
if size == "S":
    bill = 15
elif size == "M":
    bill = 20
elif size == "L":
    bill = 25

else:
    print("You typed the wrong choose ")

if pepperoni == "Y":
        bill += 2
if extra_cheese == "Y":
        bill += 3

print(f"Your total is ${bill}")
