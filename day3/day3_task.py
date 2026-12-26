# Roller coaster app

print("Welcome to the rollercoaster app!")
height = int(input("What is your height in cm? "))
bill = 0;

# nested if/elif/else

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("How old are you? "))
    if age <= 12:
        bill = 5.00
        print("Child tickets are $5")
    elif age <= 18:
        bill = 7.00
        print("Teens and Youth tickets are $7.0")
    elif age >= 40 and age <= 65:
        bill = 0
        print("You have a free ticket!")
    else:
        bill = 12.00
        print("Adult tickets are $12.00")
        
    need_photo = input("Do you want a photo? Y for Yes and N for No. ")
    if need_photo == "Y":
        bill += 3
    
    print(f"Your final bill is ${bill}")
else:
    print("Sorry you can't ride the roller coaster!")