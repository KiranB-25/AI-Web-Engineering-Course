"""This program prints the grade report
using for loop
"""

#create a student dictionary

students = {"Ali"  : 85,
            "Sara" : 92,
            "Ahmed": 76,
            "Hina" : 58, 
            "Bilal": 64
            }

#create a variable to store marks and calculate average
total = 0

for name , marks in students.items():
    total +=marks 

    if marks >= 80:
        grade = 'A'
    elif marks >= 70:
        grade = 'B'
    elif marks >= 60:
        grade = 'C'
    else:
         grade = 'F'

    print(name, grade, end=" ")

#calculate average       
avg = total / len(students)
print(f"\nClass Average : {avg} ")