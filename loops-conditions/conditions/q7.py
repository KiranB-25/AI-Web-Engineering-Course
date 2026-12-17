"""This program takes a bill amount as input 
from the user and calcuates and prints the discount
final price
"""
#take a price as input from the user 
bill_amount = float(input("Enter the bill amount....."))

if bill_amount >= 5000:
    dis_amount = 10
elif 2000 <= bill_amount <= 4999:
    dis_amount = 5
else:
    dis_amount = 0

discount = bill_amount * (dis_amount / 100)
final_price = bill_amount - discount

print(f"Discount : {discount} Final Price : {final_price}")

