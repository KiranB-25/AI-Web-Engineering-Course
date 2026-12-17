"""This program checks the voting
eligibilty of person
"""

#take person age as input
age = int(input("Enter your age..."))
remaining_years = 18 - age

if age >= 18:
    print("can vote!")
else:
    print(f"Wait {remaining_years} more years!")
