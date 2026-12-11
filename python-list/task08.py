"""This program performs the tuple methods"""

#create a tupple

students = ("BSIT-12", "Sara", 88)

roll_no = students[0]
print(f"Roll No: {roll_no}")

# This will raise an error because tuples are immutable
#students[2] = 95

#TypeError: 'tuple' object does not support item assignment

#convert tuple to list to modify it
modified_students = list(students)
modified_students[2] = 95
print(f"Modified Students: {modified_students}")

#covert list back to tuple
students = tuple(modified_students)
print(f"Modified Students Tuple: {students}")
