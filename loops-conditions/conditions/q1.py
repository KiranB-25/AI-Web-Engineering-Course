"""This program takes number as input
and checks wether the number is positive , negative or zero
"""

# take a number as input from user
num = int(input("Enter a number..."))

if num > 0:
    print("Number is positive..")
elif num < 0:
    print("Number is negative..")
else:
    print("Zero")