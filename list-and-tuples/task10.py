"""This program joins two lists using the + operator 
and the extend() method.
"""

# create two lists
a = [1, 2, 3]
b = [4, 5]

# join using + creates a brand new list
c = a + b
print(c, a)

# join using extend() changes the original list 'a' directly
a.extend(b)
print(a)

# Difference: '+' joins two lists and makes a new list without changing the old ones,
#  while 'extend()' adds the items directly into the first list and changes it.
