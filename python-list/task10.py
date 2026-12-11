"""This program deals with the list of tuples and performs
various operations on it
"""

#create list of tuples
students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)]

#loop through the list of tuples and print each student's name and score
for student in students:
    name, score = student
    print(f"Name: {name}, Score: {score}")

# find topper student based on score without lambda function
topper = students[0]
for student in students:
    if student[1] > topper[1]:
        topper = student
print(f"Topper: {topper[0]}, Score: {topper[1]}")
