"""This program creates and access the item of the list
and perform  various list methods
"""

#create a fruit list
fruits = ["mango", "guava", "banana", "apple", "orange", "grapes", "peach"]

#print the type and lenght of the list
print(type(fruits))
print(len(fruits))

#print the first item of the list
print(fruits[0])

#print the second-last item using negative indexing
print(fruits[-2])

#print first three items of list using slicing 
print(fruits[1:4])

#print the last three items from index 4 to end
print(fruits[4:])

#print the last two elements of list using negative indexing
print(fruits[-3:-1])

