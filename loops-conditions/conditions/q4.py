"""This program takes a number as input from user 
and checks wether it is divisible by 5 and 11
"""

#take a number as input from user
num = int(input("Enter a number..."))

#check wether number is divisible by 5 and 11

if num % 5 == 0 and num % 11 == 0:
    print("Yes")
else:
    print("No!")

