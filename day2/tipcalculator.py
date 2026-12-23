# A program to calculate the tip to be paid in a restaurant and slipt amongst friends
# welcome to the tip calculator
# step 1: bill amount
# step 2: how much percentage tip you want to give - 10, 12, or 15
# add the bill to the final bill
# step 3: how many people are spliting the bill
# step 4: amount each person will pay round it to 2 decimal places

# for step one, create a variable called total_bill to ask for the amount and hold the value

print("Welcome to the Tip Calculator!")
bill = float(input("How much is the bill? $"))
tip = int(input("How many percent do you want to tip - 5, 10, 12, 15? "))
tip_percent = tip / 100

bill_with_tip_percent = bill * tip_percent
total_bill = bill + bill_with_tip_percent

people = int(input("How many people are you splitting the bill with? "))

amount_each_person_pays = round(total_bill / people, 2)

print(f"Each person will pay ${amount_each_person_pays}")