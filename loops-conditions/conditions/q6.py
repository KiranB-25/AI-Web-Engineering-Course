"""This program assigns 1 to 'Monday'
and 7 to saturday and takes a number as input
from the user and checks the number prints the 
relevant day assign to that number
"""

#take a number as input from the user 
num = int(input("Enter a number..."))

if num == 1:
    print("It's Monday...")
elif num == 2:
    print("It's Tuesday...")
elif num == 3:
    print("It's Wednesday...")
elif num == 4:
    print("It's Thursday...")
elif num == 5:
    print("It's Friday...")
elif num == 6:
    print("It's Saturday...")
elif num == 5:
    print("It's Sunday...")
else:
    print("Invalid Day!")

