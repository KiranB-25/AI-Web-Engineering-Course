"""This programs loop through the marks of students
and determine wether a student is pass or fail
"""

#create a marks list

marks = [78, 45, 92, 33, 67, 88]
count = 0

for mark in marks:
    if mark >= 40:
        count +=1
        print(f"{mark}Pass")
    else:
        print(f"{mark}Fail!")

print("Passed:",count)