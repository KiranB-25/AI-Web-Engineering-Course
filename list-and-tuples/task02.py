"""This program deals with the mixed data types in list
and perform various list methods on them
"""

#create a list with mixed data type
student = ["Hamza", 20, True, 3.45]

#print student
print(student)

#print the type of each item in the list using index
print(type(student[0]))
print(type(student[1]))
print(type(student[2]))
print(type(student[3]))

#make a list of cities from tuple using the list() constructor
cities = list(("Lahore", "Multan", "Quetta"))
print(type(cities))