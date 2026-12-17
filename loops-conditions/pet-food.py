"""This Program recommends a type of pet food based on the pet's species and age.
(e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).
"""
species = "dog"
age = 3

if species == "dog" and age < 2:
    print("Puppy Food")
elif species == "cat" and age >5:
    print("Senior Cat Food")