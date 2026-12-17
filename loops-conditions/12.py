"""This Program keeps checking until
the password get strong
"""

while True:
    password = input("Enter a password: ")

    has_digit = False
    has_upper = False

    # Loop over every character in the password
    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True

    # Check all three rules
    if len(password) >= 8 and has_digit and has_upper:
        print("Password accepted")
        break
    else:
        print("Weak password. Try again.")
