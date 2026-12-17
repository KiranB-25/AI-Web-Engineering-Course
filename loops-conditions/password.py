"""This program checks wether the password
strength is 'weak', 'medium' or 'strong'
"""

password = "12345"

if len(password) < 6:
    print("Password strenght is waek!")
elif 6 <= len(password) < 10:
    print("Password strenght is medium!")
elif len(password) >= 10:
    print("Password strenght is strong...")

