"""This program takes a character as input and 
finds its types
"""

char = input(("Enter a character..."))

if char.isdigit():
    print("Digit")
elif char.isalpha():
    if char.lower() in 'aeiou':
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Special Character")
