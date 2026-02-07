apple = 25
orange = 30 
jamun = 45
a=int(input("how many Apple: "))
b=int(input("How many oranges: "))
j=int(input("Enter grams of Jamun (100-900, in multiples of 100): "))
print("Shop Bill,Thane West")
apple_cost = a * apple
orange_cost = b * orange
jamun_cost = (j * jamun) * 0.01
total_cost = apple_cost + orange_cost + jamun_cost
print(f"Items:\n{a:03d} *apple(s) Cost:Rs {apple_cost:.2f}")
print(f"{b:3d} *orange(s) Cost:Rs {orange_cost:.2f}")
print(f"{j:03d} grams of jamun Cost:Rs {jamun_cost:.2f}")
print(f"Total Payable Cost:Rs {total_cost:.2f}")
print("Thank you for shopping with us!")
print("Visit again!")
# What does this code do?
# This code calculates the total cost of items purchased in a shop.