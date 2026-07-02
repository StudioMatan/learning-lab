# print("start")
# height = int(input("What is you height\n"))
# age = int(input("your age\n"))
# if height >= 120:
#     print("you can ride")
#     if age >= 18:
#         print("you pay $12")
#     elif age >=12:
#         print("pat $7")
#     else:
#         print("pay $5")
# else:
#     print("too short")

weight = 85
height = 1.85

bmi = weight / (height ** 2)

# 🚨 Do not modify the values above
# Write your code below 👇

if bmi >=18.5:
    if bmi<25:
        print("normal weight\n")
    elif bmi >= 25:
        print("overweight\n")
else:
    print("unswerweight")