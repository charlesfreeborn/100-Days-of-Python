# Day 1 Demo Project.
# A project to auto-generate a band name for you by asking you for the name of your city and your pet's name.

# Instuctions
# 1. Create a greeting for your program
# 2. Ask the user for the city that they grew up in and store it in a variable
# 3. Ask the user for the name of their pet and store in a variable
# 4. combine the name of city and pet and show them their band name

print("Hi, welcome to Charles Freeborn's band name auto-generator")
city_name = input("What city did you grow up in?" + "\n")
pet_name = input("What is the name of your pet?" + "\n")
band_name = city_name + " " + pet_name
print("The name of your band is " + band_name)
