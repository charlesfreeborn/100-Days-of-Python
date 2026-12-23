# A program to calculate the total bill amount to be paid 

# A program to calculate the tip to be paid in a restaurant and slipt amongst friends
# welcome to the tip calculator
print("The Tip Calculator!")

# step 1: bill amount

bill_amount = float(input("What's the bill amount? $"))

# step 2: how much percentage tip you want to give - 10, 12, or 15

tip = float(input("How many percentage tip you want to give - 5, 10, 12, 15? "))
tip_pecentage = float(tip / 100)

# multiply amount to the tip percentage 

bill_amount_tip = float(bill_amount * tip_pecentage)

# add the bill to the final bill
total_amount = float(bill_amount_tip + bill_amount)

# step 3: how many people are spliting the bill

people = int(input("How many persons are spliting the bill? "))
# step 4: amount each person will pay round it to 2 decimal places
amount_per_person = round(total_amount/people, 2)


print(f"The amount each person will pay is ${amount_per_person}")



