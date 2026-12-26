# Write a Pizza Delivery Program to print out final bill based on the conditions below
# Based on uer's order, work out their final bill. use the input() function to get user's preferences and add up the total for their order
# Small size pizza - S: $15.00
# Medium size pizza - M: $20.00
# Large Size Pizza - L: $25.00
# Add pepperoni - Y or N. Y = + $3
#  Add extra cheese:: Y or N + $1
# Program should have size, pepperoni, and extra_cheese

# print("Welcome to Kelefuka Pizza!!!")

# #todo: work out how much they need to pay based on their size choice

# bill = 0

# pizza_size = input("What size of pizza do you want? S for Small, M for Medium, L for Large? ")
# if pizza_size == "S":
#     bill = 15.00
#     print(f"Small size pizza is ${bill}")
# elif pizza_size == "M":
#     bill = 20.00
#     print(f"Medium Size pizza is ${bill}")
# elif pizza_size == "L":
#     bill = 25.00
#     print(f"Large pizza is ${bill}")
# else:
#     print("Please input a valid input: S for Small, M for Medium, and L for Large!")

print("Welcome to Kelefuka Pizza Delivery!!!")

# todo: work out how much they need to pay based on their size choice

bill = 0

pizza_size = input("What size of Pizza do you want - S for Small, M for Medium, and L for Large? ")
pepperoni = input("Do you want to add pepperoni - Y for Yes and N for No? ")
extra_cheese = input("Do you want an extra cheese - Y for Yes and N for No? ")
if pizza_size == "S":
    bill += 15
elif pizza_size == "M":
    bill += 20
elif pizza_size == "L":
    bill += 25
else:
    print("Please select a valid pizza size: S for Small, M for Medium, and L for Large.")
    
# todo: workout the cost using pepperoni request
if pepperoni == "Y":
    if pizza_size == "S":
        bill += 2
    else:
        bill += 3
        
# todo work out final cost based on the extra_cheese
if extra_cheese == "Y":
    bill += 1
    
print(f"Final bill is ${bill}")