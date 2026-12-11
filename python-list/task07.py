"""This program checks and explains if the list is a copy or 
not"""

# create a list
a = [1, 2, 3]

b = a
c = a.copy()
a.append(4)
print(a)
print(b)
print(c)