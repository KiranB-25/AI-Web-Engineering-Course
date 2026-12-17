"""This program takes the balance and the package price. If the balance is enough, it prints
“Package activated” and also prints the remaining balance
"""

# create a package price
pacakge_price = 450

#take a balance amount from user as input

bal_amount = int(input("Enter the balance amount..."))

if bal_amount >= 450:
    print("Package activated")
else:
    print("Balance is insufficient!")

# check how much more amount needed
remaining_amount = pacakge_price - bal_amount

#print the remaining amount
print(f"Need {remaining_amount} Rs more!")
