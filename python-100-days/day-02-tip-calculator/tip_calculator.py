
print("Welcome to the Tip Calculator")

cost = float(input("What was the cost of the meal\n"))
Person = int(input("how many people are\n"))
tip = cost / Person * 1.12
print(f"your tip is ${round(tip,3)}")
