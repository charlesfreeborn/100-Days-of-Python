# print("Welcome to the ROllercoaster!")
# height = int(input("what is your height? "))

# if height > 120:
#     print("You can ride the rollercoaster!")
# else:
#     print("Sorry, you can't ride the rollercoaster!")
    
# print(f"The modulo of 10 % 3 is {10 % 3}")

# Task 1 - write some code using what you have learnt about modulo to check if a number is an even or odd number. first get the number from a user and use condtionals to check for even or odd number.

# even numbers divide evenly by 2 with no remainder
# odd numbers leave a remainder when divivded by 2.

print("Even or Odd Number Checker!")
pick_number = int(input("Input a number: "))

number_check = pick_number % 2

# use conditionals to check if the number is odd or even

if (number_check == 0):
    print(f"{pick_number} is an even number")
else:
    print(f"{pick_number} is an odd number")

# print(number_check)