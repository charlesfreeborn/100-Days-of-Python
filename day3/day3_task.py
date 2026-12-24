# Roller coaster app

print("Welcome to the rollercoaster app!")
height = int(input("What is your height in cm? "))

# nested if/elif/else

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("How old are you? "))
    if age <= 12:
        print("You pay $5")
    elif age <= 18:
        print("You pay $7.0")
    else:
        print("You pay $12.00")
else:
    print("Sorry you can't ride the roller coaster!")